"""預設比對；--write 僅寫入專用的 generated JSON。"""
import argparse
import json
import sys
from pathlib import Path

from common import ROOT, records
from validate_frontmatter import check as metadata_check
from validate_ids import check as id_check
from validate_schema import check as schema_check


def generate(root, write=False):
    for check in (metadata_check, id_check, schema_check):
        errors = list(check(root))
        if errors:
            return errors
    catalog = sorted((dict(data, path=path) for path, data in records(root)), key=lambda d: d["id"])
    outputs = {}
    for name, kind in (("documents", None), ("services", "service"), ("projects", "project"), ("decisions", "decision")):
        selected = [row for row in catalog if kind is None or row["kind"] == kind]
        payload = {"generated": True, "registry": name, "entries": selected}
        path = Path("12_data/generated") / f"{name}.json"
        outputs[path] = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    errors = []
    for path, content in outputs.items():
        dest = root / path
        if dest.exists():
            try:
                existing = json.loads(dest.read_text())
            except ValueError:
                existing = None
            if not isinstance(existing, dict) or existing.get("generated") is not True or existing.get("registry") != path.stem:
                errors.append(f"{path}: 已有人工作品或產物標記錯誤")
                continue
            if dest.read_text() == content:
                continue
        if not write:
            errors.append(f"{path}: 索引缺少或已過期")
    if write and not errors:
        for path, content in outputs.items():
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    try:
        errors = generate(ROOT, parser.parse_args().write)
    except (ValueError, OSError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(error, file=sys.stderr)
    print(f"generate_registries: {len(errors)} 個錯誤")
    raise SystemExit(bool(errors))
