---
id: XK-DOC-0056
kind: document
title: Codex 任務單
status: confirmed
version: "1.1"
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

> **AI 使用提示**：本文件為標準唯讀派工母版，**嚴禁直接修改本檔案填入個案任務**。執行派工時若「操作授權」表中有任何欄位留白（`＿＿`），**AI 必須一律視為「略過」（不執行該動作）**（一般工程工作分支的安全持久化依 INFRA-002 V7 方案 C 預設授權；明確禁止或存在意外觸發風險則停止請示），嚴禁自行推論授權。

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

### 畫面操作流程圖繪製規範（ASCII Flow Diagram）

描述多分支畫面操作或狀態切換時，統一使用由上而下的文字樹狀流程圖（`│`、`├─`、`└─`、`─→`），每個步驟以簡潔動詞開頭（如「點擊」、「輸入」、「顯示」、「開啟」、「切換」、「呼叫」）：

```text
使用者進入主畫面
    │
    ├─ 輸入查詢條件 ─→ 點擊「查詢」─→ 呼叫列表 API ─→ 顯示查詢結果清單
    ├─ 點擊「新增」─→ 開啟新增對話框 ─→ 填寫資料 ─→ 點擊「儲存」─→ 重新整理清單
    └─ 點擊「刪除」─→ 顯示確認對話框 ─→ 確認刪除 ─→ 重新整理清單
```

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


## AI 開發與 CI 資源治理（必填）

先讀[公司 INFRA-001／002](../06_engineering/development-workflow.md)。填寫風險等級、L0–L4 適用範圍、本機命令與結果、遠端觸發時機、Artifact 保存期限、正式證據位置與 SHA、未執行原因。Draft 不反覆觸發完整 CI；release 必要遠端檢查未通過不得驗收或合併，AQG 依正式規範。以降低遠端用量 80% 為目標，不得降低品質門檻。

## GitHub 持久化（必填）

記錄 Base/Head/Tree SHA、工作分支 URL、遠端讀回結果、PR、WIP/測試狀態、備份位置與 checksum。每個里程碑及暫停前保存；工作區路徑不是正式交付。一般安全保存依公司方案 C 及任務授權；若明確禁止 Push 或有意外觸發風險，停止請示。main/dev/sit/uat 與工作分支無 CI/CD；release 正式 PR 才執行。未保存標記 REMOTE_PERSISTENCE_BLOCKED。
