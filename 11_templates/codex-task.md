---
id: XK-DOC-0056
kind: document
title: Codex 任務單
status: confirmed
version: "1.0"
source: "doc/06_templates/codex-task.md"
related:
  - XK-DOC-0017
  - XK-DOC-0046
  - XK-DOC-0048
visibility: internal
indexable: false
---

# Codex 任務單

[原始文件](../doc/06_templates/codex-task.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/06_templates/codex-task.md) · 原文待核事項見[遷移報告](../migration-report.md)

> **AI 使用提示**：本文件為標準唯讀派工母版，**嚴禁直接修改本檔案填入個案任務**。執行派工時若「操作授權」表中有任何欄位留白（`＿＿`），**AI 必須一律視為「略過」（不執行該動作）**，嚴禁自行推論授權。

請在 `<owner/repo>` 依下列條件完成「＿＿」。基準分支為 `＿＿`，工作分支為 `＿＿`，PR 目標為 `＿＿`。先讀取目標 Repo 的 README、適用的 AGENTS.md 與套件設定。

## 本次要交付的功能

- 使用者與目標：＿＿。
- 需求單／已確認提案、素材路徑及授權：＿＿。
- 修改範圍與排除項目：＿＿。
- 資料來源、外部連結、是否儲存或實際傳送：＿＿。

| 驗收情境               | 操作                       | 預期結果           |
| ---------------------- | -------------------------- | ------------------ |
| 主要流程               | 從＿＿進入，點選／填寫＿＿ | ＿＿               |
| 輸入錯誤或外部服務失敗 | ＿＿                       | 提示＿＿；保留＿＿ |
| 手機與鍵盤操作         | 在＿＿寬度，以＿＿完成＿＿ | ＿＿               |

## 操作授權

逐項填「執行」或「略過」，並填寫適用目標。

| 動作     | 本次授權 | 目標                   |
| -------- | -------- | ---------------------- |
| 本機預覽 | ＿＿     | 啟動方式與預覽環境＿＿ |
| Push     | ＿＿     | 遠端與工作分支＿＿     |
| 建立 PR  | ＿＿     | base／head ＿＿        |
| Merge    | ＿＿     | 目標分支與合併條件＿＿ |
| 部署     | ＿＿     | 平台、環境與網址＿＿   |

交付時回報主要變更、實際執行的 lint／型別檢查／測試／建置與結果、受測 SHA、預覽方式及待確認事項。以[驗收與交接單](acceptance-and-handoff.md)記錄證據。[工程交付流程](../06_engineering/development-workflow.md)

建站與搬移任務請核對[共用首層結構](../06_engineering/website-project-readme-template.md)，並從 `frontend/` 實測安裝、建置與展示輸出。
