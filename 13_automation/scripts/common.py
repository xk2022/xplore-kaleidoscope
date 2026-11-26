"""正式文件、YAML 登錄與驗證診斷的共用介面。"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
KINDS = ("document", "decision", "service", "project")
ID_PATTERN = r"^XK-(DOC|DEC|SVC|PRJ)-[0-9]{4}$"


class UniqueLoader(yaml.SafeLoader):
    pass


def mapping(loader, node):
    keys = set()
    for key, _ in node.value:
        name = loader.construct_object(key)
        if not isinstance(name, str) or name in keys:
            raise ValueError("YAML 欄名重複或格式錯誤")
        keys.add(name)
    return yaml.SafeLoader.construct_mapping(loader, node)


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)


def load_yaml(text):
    try:
        return yaml.load(text, Loader=UniqueLoader)
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        raise ValueError(f"YAML 語法錯誤，第 {mark.line + 1} 行" if mark else "YAML 語法錯誤") from None


def files(root, suffixes):
    for path in sorted(root.rglob("*")):
        parts = path.relative_to(root).parts
        if parts[0] == "doc" or any(s.startswith(".") or s == "__pycache__" for s in parts):
            continue
        if path.is_file() and path.suffix.lower() in suffixes:
            yield path


def metadata(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("缺少完整 YAML front matter")
    return load_yaml("\n".join(lines[1:lines.index("---", 1)]))


def records(root, examples=False):
    for path in files(root, {".md", ".yaml", ".yml"}):
        rel = path.relative_to(root).as_posix()
        is_example = rel.startswith("12_data/examples/")
        if is_example and not examples:
            continue
        try:
            data = metadata(path) if path.suffix.lower() == ".md" else load_yaml(path.read_text())
            items = data if isinstance(data, list) and path.suffix.lower() != ".md" else [data]
            for i, item in enumerate(items):
                where = rel + (f"[{i}]" if isinstance(data, list) else "")
                if not isinstance(item, dict):
                    raise ValueError("登錄項目須為 mapping")
                yield where, item
        except (ValueError, OSError) as exc:
            raise ValueError(f"{rel}: {exc}") from None


def legacy_versions(root):
    p = root / "13_automation/legacy-versions.json"
    return json.loads(p.read_text()) if p.exists() else {}


def run(check):
    try:
        errors = list(check(ROOT))
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{Path(sys.argv[0]).stem}: {len(errors)} 個錯誤")
    raise SystemExit(bool(errors))
