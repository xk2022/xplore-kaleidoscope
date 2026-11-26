import json
import subprocess
from functools import lru_cache
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

from common import files, run


class HtmlTargets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("id", "name"):
            if attrs.get(key):
                self.ids.add(attrs[key])
        key = {"a": "href", "img": "src"}.get(tag)
        if attrs.get(key):
            self.urls.append(attrs[key])


@lru_cache(maxsize=256)
def parse(path):
    proc = subprocess.run(["pandoc", "-f", "gfm", "-t", "json", str(path)], capture_output=True)
    if proc.returncode:
        raise ValueError(f"{path}: Markdown 解析失敗")
    html = HtmlTargets()
    def walk(node):
        if isinstance(node, list):
            for child in node:
                walk(child)
        elif isinstance(node, dict):
            kind, data = node.get("t"), node.get("c")
            if kind == "Header":
                html.ids.add(data[1][0])
            elif kind in ("Link", "Image"):
                html.urls.append(data[-1][0])
            elif kind in ("RawInline", "RawBlock") and data[0] == "html":
                html.feed(data[1])
            if kind not in ("Code", "CodeBlock"):
                walk(data)
    walk(json.loads(proc.stdout)["blocks"])
    return html


def check(root):
    parse.cache_clear()
    paths = sorted(set(files(root, {".md"})) | set((root / "doc").rglob("*.md")))
    for path in paths:
        name = path.relative_to(root)
        for number, url in enumerate(parse(path).urls, 1):
            u = urlsplit(url)
            if u.scheme or u.netloc:
                continue
            part = unquote(u.path)
            dest = path if not part else ((root if part.startswith("/") else path.parent) / part.lstrip("/")).resolve()
            if not dest.is_relative_to(root) or not dest.exists():
                yield f"{name}: 庫內連結目標不存在或超出儲存庫（第 {number} 個連結）"
                continue
            if u.fragment and dest.is_dir():
                dest = dest / "README.md"
            if u.fragment and dest.suffix.lower() == ".md":
                if not dest.exists() or unquote(u.fragment) not in parse(dest).ids:
                    yield f"{name}: Markdown 錨點不存在（第 {number} 個連結）"


if __name__ == "__main__":
    run(check)
