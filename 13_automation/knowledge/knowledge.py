"""XK 本地檢索。只有 build 會寫入可重建的產物。"""
import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from common import load_yaml

ROOT = Path(__file__).resolve().parents[2]
POLICY = Path("13_automation/knowledge/sources.json")
CACHE = Path(".xk-knowledge")
CITATION = ("id", "path", "version", "status", "sha256", "source", "decisions")
FORMAT = "xk-fts-1"
CJK = r"\u3400-\u9fff\uf900-\ufaff"
WORDS = re.compile(f"[{CJK}]+|[a-z0-9]+", re.I)
STOP = {"哪些", "什麼", "在哪", "哪裡", "是否", "請問", "如何", "有何", "某項", "的是"}
ALIASES = {"評估": "pending", "待驗證": "pending", "正式採用": "confirmed",
           "核准": "confirmed", "原始依據": "原始文件", "分類": "目錄"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def tokens(text):
    for word in WORDS.findall(text.casefold()):
        if re.match(f"[{CJK}]", word):
            yield from word
            yield from (word[i:i+2] for i in range(len(word)-1))
        else:
            yield word


def terms(query):
    parts = list(tokens(query))
    if len(query.strip()) > 1:
        parts = [p for p in parts if not re.fullmatch(f"[{CJK}]", p) and p not in STOP]
    for word, synonym in ALIASES.items():
        if word in query:
            parts.extend(t for t in tokens(synonym) if len(t) > 1)
    return list(dict.fromkeys(parts))


def documents(root, additional_policy=None):
    policy = json.loads((root / POLICY).read_text())
    if additional_policy is not None:
        extra = json.loads((root / additional_policy).read_text())
        if policy.keys() & extra.keys():
            raise ValueError("索引來源重複")
        policy.update(extra)
    docs = {}
    by_path = {}
    for rel, rule in sorted(policy.items()):
        path = root / rel
        if (len(Path(rel).parts) < 2 or not re.fullmatch(r"0[1-9]_\w+|10_decisions|11_templates", Path(rel).parts[0])
                or path.suffix != ".md" or path.resolve() != path or not path.is_file()):
            raise ValueError("來源清單含無效路徑")
        # 先讀有限長度的欄位，限制或歷史來源不讀取正文。
        with path.open("rb") as stream:
            if stream.readline(5).rstrip() != b"---":
                raise ValueError("來源內容已變動，請審閱索引範圍後重建")
            header = []
            for _ in range(100):
                line = stream.readline(4097)
                if not line or len(line) > 4096:
                    raise ValueError("索引來源 metadata 格式不符")
                if line.rstrip() == b"---":
                    break
                header.append(line)
            else:
                raise ValueError("索引來源 metadata 過長")
            meta = load_yaml(b"".join(header).decode())
            if not isinstance(meta, dict):
                raise ValueError("索引來源 metadata 格式不符")
            if (meta.get("indexable", True) is not True or meta.get("visibility", "public") != "public"
                    or meta.get("status") not in {"reference", "pending", "confirmed"}):
                continue
            stream.seek(0)
            raw = stream.read()
        if digest(raw) != rule["sha256"]:
            raise ValueError("來源內容已變動，請審閱索引範圍後重建")
        lines = raw.decode().splitlines()
        if not lines or lines[0] != "---":
            raise ValueError("正式文件缺少 metadata")
        end = lines.index("---", 1)
        ident = meta["id"]
        if ident != rule["id"] or ident in docs:
            raise ValueError("索引來源 ID 不符或重複")
        version = meta.get("version")
        if not version:
            found = re.search(r"^文件版本 ([\d.]+)", "\n".join(lines[end+1:]), re.M)
            version = found[1] if found else "sha256:" + rule["sha256"]
        sections = []
        start = end + 1
        for i in range(start + 1, len(lines)+1):
            if i == len(lines) or re.match(r"^#{1,6} ", lines[i]):
                while start < i and not lines[start].strip():
                    start += 1
                if start < i:
                    sections.append((start+1, i, "\n".join(lines[start:i])))
                start = i
        explicit = meta.get("decision", [])
        docs[ident] = dict(id=ident, path=rel, title=meta["title"], kind=meta["kind"],
                           status=meta["status"], version=version, source=meta.get("source", rel),
                           tags=sorted(set(rule["tags"] + meta.get("tags", []))),
                           sha256=rule["sha256"], decisions=[], sections=sections,
                           explicit=[explicit] if isinstance(explicit, str) else explicit)
        by_path[path] = docs[ident]
    for doc in docs.values():
        refs = set(doc.pop("explicit"))
        for _, _, body in doc["sections"]:
            for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", body):
                if "://" in target:
                    continue
                dest = (root / doc["path"]).parent / unquote(target)
                linked = by_path.get(dest.resolve())
                if linked and linked["kind"] == "decision" and linked != doc:
                    refs.add(linked["id"])
        if any(x not in docs or docs[x]["kind"] != "decision" for x in refs):
            raise ValueError("引用決議不在可檢索範圍")
        doc["decisions"] = sorted(refs)
        source = root / doc["source"]
        if not source.resolve().is_relative_to(root) or not source.is_file():
            raise ValueError("引用來源路徑不存在")
    return docs


def index_rows(docs):
    return [{k: v for k, v in docs[i].items() if k != "sections"} for i in sorted(docs)]


def stamp(rows):
    return digest((FORMAT + encode(rows)).encode())


def build(root):
    docs = documents(root)
    rows = index_rows(docs)
    cache = root / CACHE
    cache.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        tmp = Path(tmp)
        db = sqlite3.connect(tmp / "knowledge.sqlite")
        try:
            db.execute("CREATE TABLE build_info (stamp TEXT)")
            db.execute("INSERT INTO build_info VALUES (?)", (stamp(rows),))
            db.execute("CREATE VIRTUAL TABLE passages USING fts5(title, heading, body, doc UNINDEXED, start UNINDEXED)")
            for doc in docs.values():
                for line, _, body in doc["sections"]:
                    header = body.splitlines()[0].lstrip("# ")
                    # 文件層級的標籤只計入主段落，避免短小附錄搶佔排名。
                    intro = line == doc["sections"][0][0]
                    title = doc["title"]+" "+" ".join(doc["tags"]) if intro else ""
                    plain = re.sub(r"\]\([^)]*\)", "]", body)
                    fields = [title, header, plain]
                    db.execute("INSERT INTO passages VALUES (?,?,?,?,?)",
                               [*(" ".join(tokens(v)) for v in fields), doc["id"], line])
            db.commit()
        finally:
            db.close()
        (tmp/"index.json").write_text(json.dumps({"generated": True, "documents": rows}, ensure_ascii=False, indent=2)+"\n")
        for name in ("index.json", "knowledge.sqlite"):
            os.replace(tmp/name, cache/name)
    return {"documents": len(docs), "passages": sum(len(d["sections"]) for d in docs.values())}


def passage(doc, section):
    start, end, body = section
    return {"citation": {**{k: doc[k] for k in CITATION}, "start": start, "end": end},
            "title": doc["title"], "kind": doc["kind"], "tags": doc["tags"], "text": body}


class Knowledge:
    def __init__(self, root):
        self.docs = documents(root)
        dbpath = root / CACHE / "knowledge.sqlite"
        self.db = sqlite3.connect(dbpath.as_uri()+"?mode=ro", uri=True)
        try:
            if self.db.execute("SELECT stamp FROM build_info").fetchone() != (stamp(index_rows(self.docs)),):
                raise ValueError("資料庫已過期，請重建")
        except Exception:
            self.db.close()
            raise

    def lookup(self, ident, kind=None):
        doc = self.docs.get(ident)
        if not doc or (kind and doc["kind"] != kind):
            return []
        return [passage(doc, s) for s in doc["sections"]]

    def search(self, query, kind=None, status=None, tag=None, decision=None, limit=5):
        if re.fullmatch(r"XK-(?:DEC|DOC|PRJ|SVC)-\d{4}", query, re.I):
            matches = [(query.upper(), None)]
        else:
            words = terms(query)
            if not words:
                return []
            match = " OR ".join('"'+word+'"' for word in words)
            matches = self.db.execute("SELECT doc,start FROM passages WHERE passages MATCH ? ORDER BY bm25(passages,14,4,1), rowid", (match,))
        results = []
        for ident, line in matches:
            doc = self.docs.get(ident)
            if (not doc or kind and kind != doc["kind"] or status and status != doc["status"]
                    or tag and tag not in doc["tags"] or decision and decision not in doc["decisions"]):
                continue
            section = next((s for s in doc["sections"] if line is None or s[0] == line), None)
            if section:
                results.append(passage(doc, section))
            if len(results) >= limit:
                break
        return results

    def verify(self, citation):
        doc = self.docs.get(citation.get("id"))
        return bool(doc and all(citation.get(k) == doc[k] for k in CITATION)
                    and any((s[0], s[1]) == (citation.get("start"), citation.get("end")) for s in doc["sections"]))

    def services(self):
        rows = self.lookup("XK-DOC-0030")
        return [{"code": m[1], "name": m[2].strip(), "citation": row["citation"]}
                for row in rows for m in re.finditer(r"^\| (R\d{2}) ([^|]+)\|", row["text"], re.M)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build")
    for name in ("search", "retrieve"):
        p = sub.add_parser(name)
        p.add_argument("query")
        for key in ("kind", "status", "tag", "decision"):
            p.add_argument("--"+key)
        p.add_argument("--limit", type=int, default=5, choices=range(1, 51), metavar="1..50")
    for name in ("lookup-document", "lookup-decision"):
        sub.add_parser(name).add_argument("id")
    sub.add_parser("list-services")
    sub.add_parser("verify-citation").add_argument("citation", help="引用物件 JSON，或 - 從 stdin 讀入")
    args = parser.parse_args()
    if args.command == "build":
        print(encode(build(ROOT)))
        return 0
    api = Knowledge(ROOT)
    try:
        if args.command in ("search", "retrieve"):
            rows = api.search(args.query, args.kind, args.status, args.tag, args.decision, args.limit)
            if args.command == "search":
                words = terms(args.query)
                for row in rows:
                    lines = [s for s in row["text"].splitlines() if s.strip() and not s.startswith("文件版本 ")]
                    if lines:
                        best = max(range(len(lines)), key=lambda i: sum(w in lines[i].casefold() for w in words))
                        row["text"] = "\n".join(lines[best:best+3])[:300]
        elif args.command.startswith("lookup-"):
            rows = api.lookup(args.id, "decision" if args.command == "lookup-decision" else None)
        elif args.command == "list-services":
            rows = api.services()
        else:
            citation = json.loads(sys.stdin.read() if args.citation == "-" else args.citation)
            valid = isinstance(citation, dict) and api.verify(citation)
            print(encode({"valid": valid}))
            return 0 if valid else 1
        print(encode({"results": rows, "count": len(rows), "message": "" if rows else "查無來源，待確認"}))
        return 0
    finally:
        api.db.close()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, sqlite3.Error, KeyError) as exc:
        print("知識檢索失敗：" + str(exc), file=sys.stderr)
        sys.exit(2)
