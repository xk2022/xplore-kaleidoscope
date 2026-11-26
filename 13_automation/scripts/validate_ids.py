import re

from common import ID_PATTERN, records, run


def check(root):
    seen = {}
    for path, data in records(root):
        value = data.get("id")
        if not isinstance(value, str) or not re.fullmatch(ID_PATTERN, value):
            yield f"{path}: ID 格式錯誤"
        elif value in seen:
            yield f"{path}: ID 與 {seen[value]} 重複"
        else:
            seen[value] = path


if __name__ == "__main__":
    run(check)
