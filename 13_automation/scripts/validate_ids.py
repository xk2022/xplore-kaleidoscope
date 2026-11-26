import re
from common import ID_PATTERN, documents, metadata, run


def check():
    seen = {}
    for path in documents():
        value = metadata(path).get("id")
        if not isinstance(value, str) or not re.fullmatch(ID_PATTERN, value):
            yield f"{path}: ID 格式錯誤 {value!r}"
        elif value in seen:
            yield f"{path}: ID {value} 與 {seen[value]} 重複"
        else:
            seen[value] = path


if __name__ == "__main__":
    run(check)
