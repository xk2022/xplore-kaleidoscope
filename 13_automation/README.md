---
id: XK-DOC-0015
kind: document
title: 自動化驗證
status: reference
---

# 自動化驗證

在儲存庫根目錄執行下列指令。CI 使用 Python 3.12 與 Pandoc 的 GitHub Flavored Markdown 解析器。

```bash
python -m pip install -r 13_automation/requirements.txt
for check in frontmatter ids schema links references; do
  python "13_automation/scripts/validate_${check}.py" || exit 1
done
python 13_automation/scripts/generate_registries.py
python -m unittest discover -s 13_automation/tests -v
```

每支腳本皆可單獨執行。索引比對失敗時，以 `python 13_automation/scripts/generate_registries.py --write` 更新四份產物，再檢視差異。工具只寫入具有正確產物標記的專用位置或新檔案。

[品質報告與例外](quality-report.md) · [文件欄位](../00_governance/metadata-schema.md) · [CI 工作流程](../.github/workflows/knowledge-quality.yml)

公司文件唯讀檢索、SQLite 建庫與引用驗證請見[本地知識搜尋](knowledge/README.md)。

公司知識混合搜尋、唯讀問答與五個 Agent 工具見[M5 操作說明](rag/README.md)。
