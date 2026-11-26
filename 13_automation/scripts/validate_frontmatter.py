import re

from common import KINDS, legacy_versions, records, run


def check(root):
    legacy = legacy_versions(root)
    for path, data in records(root):
        for key in ("id", "title", "kind", "status"):
            if not isinstance(data.get(key), str) or not data[key].strip():
                yield f"{path}: {key} 缺少或格式錯誤"
        kind = data.get("kind")
        if kind not in KINDS or data.get("type", kind) != kind:
            yield f"{path}: type 或 kind 不相符"
        statuses = ("reference", "pending", "confirmed", "deprecated", "archived") + (("superseded",) if kind == "decision" else ())
        if data.get("status") not in statuses:
            yield f"{path}: status 不受支援"
        if "version" not in data and path in legacy and legacy[path] == data.get("id"):
            continue
        if not re.fullmatch(r"[0-9]+\.[0-9]+(?:\.[0-9]+)?", str(data.get("version", ""))) or not isinstance(data.get("version"), str):
            yield f"{path}: version 須為引號包住的版本字串，如 1.0"


if __name__ == "__main__":
    run(check)
