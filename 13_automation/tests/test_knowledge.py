import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "knowledge"))
import knowledge as k


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        policy = json.loads((k.ROOT/k.POLICY).read_text())
        for rel in [k.POLICY, *policy]:
            dest = self.root/rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(k.ROOT/rel, dest)
        for rel in policy:
            source = k.load_yaml((self.root/rel).read_text().split("---", 2)[1])["source"]
            dest = self.root/source
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.touch()
        k.build(self.root)
        self.api = k.Knowledge(self.root)
        self.addCleanup(self.api.db.close)

    def test_acceptance_questions(self):
        cases = [
            ("XK 正式服務分類是什麼？", "XK-DOC-0030", "R06 AI SaaS"),
            ("R01 的交付範圍有哪些？", "XK-SVC-0001", "一個主頁"),
            ("XK 的正式品牌色票在哪裡？", "XK-DOC-0035", "#172554"),
            ("哪些技術已正式採用？", "XK-DEC-0002", "Maven、Flyway、pgvector 選型 | Confirmed"),
            ("哪些技術仍在評估？", "XK-DEC-0002", "認證方案 | TODO Pending"),
            ("S01～S06 與 R01～R06 有何歷史關係？", "XK-DOC-0030", "歷史英文服務目錄另用 S01～S06"),
            ("某項正式決議的原始依據在哪裡？", "XK-DEC-0002", "原始文件"),
        ]
        for query, ident, evidence in cases:
            with self.subTest(query=query):
                row = self.api.search(query, kind="decision" if query.startswith("某項") else None)[0]
                self.assertEqual(row["citation"]["id"], ident)
                self.assertIn(evidence, row["text"])
                self.assertTrue(self.api.verify(row["citation"]))
                c = row["citation"]
                original = (self.root/c["path"]).read_text().splitlines()
                self.assertEqual(row["text"], "\n".join(original[c["start"]-1:c["end"]]))

    def test_cli_features(self):
        self.assertEqual([s["code"] for s in self.api.services()], [f"R0{i}" for i in range(1, 7)])
        self.assertTrue(self.api.search("Flyway", decision="XK-DEC-0002", kind="document", status="reference", tag="架構"))
        self.assertTrue(self.api.search("色"))
        self.assertFalse(self.api.search("qzxnonexistent"))
        self.assertFalse(self.api.search("XK-DOC-8888"))
        self.assertFalse(self.api.lookup("XK-SVC-0001", "decision"))
        self.assertEqual(self.api.search("XK-DOC-0035")[0]["citation"]["id"], "XK-DOC-0035")

    def test_tampered_citations(self):
        c = self.api.lookup("XK-DEC-0003")[0]["citation"]
        for key in k.CITATION + ("start", "end"):
            self.assertFalse(self.api.verify(dict(c, **{key: "wrong"})))

    def test_excluded_sources_and_revocation(self):
        rel = "05_brand/color-palette.md"
        policy = json.loads((self.root/k.POLICY).read_text())
        del policy[rel]
        (self.root/k.POLICY).write_text(k.encode(policy))
        (self.root/rel).write_text("PRIVATE_SYNTHETIC_CANARY")
        with self.assertRaisesRegex(ValueError, "過期"):
            k.Knowledge(self.root)
        k.build(self.root)
        for path in (self.root/k.CACHE).iterdir():
            self.assertNotIn(b"PRIVATE_SYNTHETIC_CANARY", path.read_bytes())
        api = k.Knowledge(self.root)
        self.addCleanup(api.db.close)
        self.assertEqual(api.lookup("XK-DOC-0035"), [])

    def test_changed_file_denied(self):
        p = self.root/"05_brand/color-palette.md"
        p.write_text("PRIVATE_SYNTHETIC_CANARY")
        with self.assertRaisesRegex(ValueError, "審閱"):
            k.Knowledge(self.root)

    def test_historical_and_restricted_metadata(self):
        rel = "05_brand/color-palette.md"
        p = self.root/rel
        initial = p.read_text()
        for change in ("status: archived", "status: deprecated", "status: reference\nindexable: false",
                       "status: reference\nvisibility: confidential"):
            p.write_text(initial.replace("status: reference", change))
            policy = json.loads((self.root/k.POLICY).read_text())
            policy[rel]["sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
            (self.root/k.POLICY).write_text(k.encode(policy))
            self.assertNotIn("XK-DOC-0035", k.documents(self.root))

    def test_reproducible_and_readonly(self):
        before = {p.name: p.read_bytes() for p in (self.root/k.CACHE).iterdir()}
        k.build(self.root)
        after = {p.name: p.read_bytes() for p in (self.root/k.CACHE).iterdir()}
        self.assertEqual(before, after)
        with self.assertRaises(k.sqlite3.OperationalError):
            self.api.db.execute("DELETE FROM build_info")
