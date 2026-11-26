from common import documents, metadata, run


def check():
    for path in documents():
        try:
            data = metadata(path)
            for key in ("id", "title", "kind", "status"):
                if not isinstance(data.get(key), str) or not data[key].strip():
                    yield f"{path}: 缺少有效的 {key}"
        except ValueError as exc:
            yield f"{path}: {exc}"


if __name__ == "__main__":
    run(check)
