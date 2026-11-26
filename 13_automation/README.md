---
id: XK-DOC-0015
kind: document
title: 自動化驗證
status: reference
---

# 自動化驗證

本區保留給自動化驗證。未來收錄範圍依[遷移計畫](../migration-plan.md)逐批確認。

於庫根目錄執行。需要 Python 3.9 以上與 Pandoc（用於解析 Markdown 連結）。

```bash
python -m pip install PyYAML jsonschema
for task in frontmatter ids links schema; do
  python "13_automation/scripts/validate_${task}.py" || exit 1
done
```

退出碼 0 表示通過。錯誤列出檔案與欄位、ID 或失效路徑。預設驗證新版 Markdown，舊 doc/ 的相對連結問題見盤點表。連結檢查涵蓋庫內檔案與目錄，外部網址與頁內錨點另行查核。
