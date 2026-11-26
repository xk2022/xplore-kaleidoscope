import json
import yaml
from jsonschema import Draft202012Validator
from common import ROOT, documents, metadata, run


def check():
    validators = {}
    for kind in ("document", "decision", "service", "project"):
        path = ROOT / "12_data/schemas" / f"{kind}.schema.json"
        schema = json.loads(path.read_text())
        Draft202012Validator.check_schema(schema)
        validators[kind] = Draft202012Validator(schema)
    records = [(p, metadata(p), None) for p in documents()]
    for kind in validators:
        path = ROOT / "12_data/examples" / f"{kind}.yaml"
        records.append((path, yaml.safe_load(path.read_text()), kind))
    for path, data, expected in records:
        kind = data.get("kind") if isinstance(data, dict) else None
        if kind not in validators or (expected and expected != kind):
            yield f"{path}: 無效的 kind {kind!r}"
            continue
        for error in validators[kind].iter_errors(data):
            yield f"{path}: {error.json_path} {error.message}"


if __name__ == "__main__":
    run(check)
