from common import records, run


def check(root):
    docs = list(records(root))
    index = {d["id"]: d for _, d in docs if isinstance(d.get("id"), str)}
    for path, data in docs:
        for field in ("related", "decision", "supersedes"):
            if field not in data:
                continue
            refs = data[field] if isinstance(data[field], list) else [data[field]]
            for ref in refs:
                target = index.get(ref) if isinstance(ref, str) else None
                if target is None:
                    yield f"{path}: {field} 引用目標不存在"
                elif ref == data.get("id"):
                    yield f"{path}: {field} 不可引用自己"
                elif field in ("decision", "supersedes") and target.get("kind") != "decision":
                    yield f"{path}: {field} 目標須為決議"
                elif field == "supersedes" and (data.get("kind") != "decision" or target.get("status") != "superseded"):
                    yield f"{path}: supersedes 須由決議引用已標為 superseded 的決議"


if __name__ == "__main__":
    run(check)
