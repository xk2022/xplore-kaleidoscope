import json
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

from common import KINDS, files, records, run


def check(root):
    for path in files(root, {".json"}):
        try:
            json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            yield f"{path.relative_to(root)}: JSON 語法錯誤，第 {exc.lineno} 行第 {exc.colno} 欄"
    validators = {}
    for kind in KINDS:
        path = Path("12_data/schemas") / f"{kind}.schema.json"
        try:
            schema = json.loads((root / path).read_text())
            if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
                raise ValueError("必須宣告 Draft 2020-12")
            Draft202012Validator.check_schema(schema)
        except (ValueError, SchemaError) as exc:
            yield f"{path}: Schema 定義錯誤 ({type(exc).__name__})"
            continue
        validators[kind] = Draft202012Validator(schema)
    for path, data in records(root, examples=True):
        kind = data.get("kind")
        if not isinstance(kind, str) or kind not in validators:
            yield f"{path}: kind 找不到可用 Schema"
            continue
        if path.startswith("12_data/examples/") and Path(path).stem != kind:
            yield f"{path}: 範例類型與檔名不符"
        for error in validators[kind].iter_errors(data):
            if error.validator == "required":
                missing = [k for k in error.validator_value if k not in data]
                yield f"{path}: {error.json_path} 缺少必要欄位 {', '.join(missing)}"
            else:
                yield f"{path}: {error.json_path} 不符合 {error.validator} 規則"


if __name__ == "__main__":
    run(check)
