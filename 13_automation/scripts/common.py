"""公司知識庫驗證的共用讀取與錯誤處理。"""
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[2]
ID_PATTERN = r"^XK-(DOC|DEC|SVC|PRJ)-[0-9]{4}$"


def documents():
    return sorted(p for p in ROOT.rglob("*.md")
                  if not any(part.startswith(".") for part in p.relative_to(ROOT).parts)
                  and p.relative_to(ROOT).parts[0] != "doc")


def metadata(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("缺少完整 YAML front matter")
    data = yaml.safe_load("\n".join(lines[1:lines.index("---", 1)]))
    if not isinstance(data, dict):
        raise ValueError("文件欄位須為 YAML mapping")
    return data


def links(path):
    result = subprocess.run(["pandoc", "-f", "gfm", "-t", "json", str(path)],
                            capture_output=True, text=True, check=True)
    def walk(node):
        if isinstance(node, list):
            for child in node:
                yield from walk(child)
        elif isinstance(node, dict):
            if node.get("t") in ("Link", "Image"):
                yield node["c"][-1][0]
            yield from walk(node.get("c"))
    return walk(json.loads(result.stdout)["blocks"])


def broken_links(path):
    for url in links(path):
        if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", url):
            continue
        target = urlsplit(url)
        if target.scheme or target.netloc or not target.path:
            continue
        base = ROOT if target.path.startswith("/") else path.parent
        dest = (base / unquote(target.path).lstrip("/")).resolve()
        if not dest.is_relative_to(ROOT) or not dest.exists():
            yield url


def run(check):
    errors = []
    try:
        errors.extend(check())
    except (ValueError, OSError, subprocess.SubprocessError, yaml.YAMLError) as exc:
        errors.append(str(exc))
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{Path(sys.argv[0]).stem}: {len(errors)} 個錯誤")
    raise SystemExit(bool(errors))
