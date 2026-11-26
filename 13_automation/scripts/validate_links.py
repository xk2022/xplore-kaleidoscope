from common import broken_links, documents, run


def check():
    for path in documents():
        for url in broken_links(path):
            yield f"{path}: 找不到連結目標 {url}"


if __name__ == "__main__":
    run(check)
