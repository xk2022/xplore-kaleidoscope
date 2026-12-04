---
id: XK-DOC-0054
kind: document
title: 接案與交付範本
status: confirmed
version: "1.0"
source: "doc/06_templates/README.md"
related:
  - XK-DOC-0055
  - XK-DOC-0056
  - XK-DOC-0057
  - XK-DOC-0058
visibility: internal
indexable: true
---

# 接案與交付範本

[原始文件](../doc/06_templates/README.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/06_templates/README.md) · 原文待核事項見[遷移報告](../migration-report.md)

挑選符合本次工作的範本，**複製到獨立個案庫（Client Repo）文件後填寫**。以「專案名稱」與「版本號」串起需求、報價、任務和驗收紀錄（內部展示案可從需求單直接建立 Codex 任務）。

| 何時使用           | 範本                                                       | 誰填寫                 | 交給誰、用來做什麼                                     |
| :----------------- | :--------------------------------------------------------- | :--------------------- | :----------------------------------------------------- |
| **第一次討論網站** | [網站需求單](website-brief.md)（`XK-DOC-0058`）            | 客戶與訪談人           | 提案人據以估算範圍，列出待確認項目與頁尾款式           |
| **範圍可估價**     | [提案與報價單](proposal-and-quotation.md)（`XK-DOC-0057`） | 提案人                 | 客戶確認費用、雙方分工、修改輪數、交付與驗收條件       |
| **準備開發實作**   | [Codex 任務單](codex-task.md)（`XK-DOC-0056`）             | 專案負責人             | Codex 或工程師依約定的互動邊界、素材來源與授權範圍執行 |
| **交付與結案**     | [驗收與交接單](acceptance-and-handoff.md)（`XK-DOC-0055`） | 工程師記錄，驗收人確認 | 接手人取得受測 `commit SHA`、實測證據與尚待處理事項    |
