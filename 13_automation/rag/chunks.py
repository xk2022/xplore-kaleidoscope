"""以 Markdown 區塊為單位切片；行號對應正式來源。"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"knowledge"))
import knowledge as ks

EXTRA = Path("13_automation/rag/sources.json")
HEAD = re.compile(r"^(#{1,6})\s+(.+)")
LIST = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")


def blocks(lines):
    i = 0
    while i < len(lines):
        start = i
        line = lines[i]
        i += 1
        fence = re.match(r"^\s*(`{3,}|~{3,})", line)
        heading = HEAD.match(line)
        if fence:
            while i < len(lines):
                i += 1
                if re.fullmatch(r"\s*"+fence[1][0]+"{"+str(len(fence[1]))+r",}\s*", lines[i-1]):
                    break
        elif heading:
            yield start, i, heading
            continue
        elif line.strip().startswith("|"):
            while i < len(lines) and lines[i].strip().startswith("|"):
                i += 1
        elif LIST.match(line):
            while i < len(lines):
                if LIST.match(lines[i]) or lines[i].startswith((" ", "\t")):
                    i += 1
                elif not lines[i].strip() and i+1 < len(lines) and (LIST.match(lines[i+1]) or lines[i+1].startswith(" ")):
                    i += 1
                else:
                    break
        elif not line.strip():
            continue
        else:
            while i < len(lines) and lines[i].strip() and not (
                HEAD.match(lines[i]) or LIST.match(lines[i]) or lines[i].lstrip().startswith(("|", "```", "~~~"))
            ):
                i += 1
        yield start, i, None


def split(doc, size, overlap):
    if size < 1 or not 0 <= overlap < size:
        raise ValueError("chunk_size 必須大於 overlap 且 overlap 不得為負")
    sections = doc["sections"]
    if not sections:
        return
    offset = sections[0][0]
    lines = [""]*(sections[-1][1]-offset+1)
    for first, last, body in sections:
        lines[first-offset:last-offset+1] = body.splitlines()
    stack, group = [], []
    def emit():
        a,b = group[0][0],group[-1][1]
        return {**{k:doc[k] for k in ks.CITATION}, "kind":doc["kind"], "tags":doc["tags"],
                "title":doc["title"], "heading":[v for _,v in stack], "start":offset+a,
                "end":offset+b-1,"text":"\n".join(lines[a:b])}
    for a,b,h in blocks(lines):
        if h:
            if group:
                yield emit()
            group=[]
            level=len(h[1])
            stack=[v for v in stack if v[0]<level]+[(level,h[2])]
        elif group and len("\n".join(lines[group[0][0]:b]))>size:
            yield emit()
            keep=[v for v in group if len("\n".join(lines[v[0]:group[-1][1]]))<=overlap
                  and len("\n".join(lines[v[0]:b]))<=size]
            group=keep
        group.append((a,b))
    if group:
        yield emit()
