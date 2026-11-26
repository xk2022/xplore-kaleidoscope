---
id: XK-DOC-0046
kind: document
title: 任務、分支與合併
status: reference
source: doc/04_engineering/development-workflow.md
---

# 任務、分支與合併

文件版本 1.0 · [原始文件](../doc/04_engineering/development-workflow.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/development-workflow.md) · 原文待核事項見[遷移報告](../migration-report.md)

1. 讀取目標庫的 README、適用的 AGENTS.md、套件與 CI 設定。確認需求、目標分支、驗收條件與本次授權的交付方式。
2. 從目標庫指定的整合分支建立工作分支。提交訊息用 feat、fix、docs 或 ci 說明主要變更；提交前檢視差異與實際測試結果。
3. 推送後以 PR 說明目的、影響範圍、驗證命令、結果與待確認事項。合併前核對 base、head 與實際檔案差異，依該庫設定完成審查及必要檢查。

| 約定交付方式 | 完成條件 |
| --- | --- |
| 本機預覽 | 可重現啟動步驟、預覽網址與實測紀錄 |
| 推送分支 | 遠端分支可讀，提交 SHA 與受測版本一致 |
| 合併 | PR 已合併，目標分支可讀取預期變更 |
| 部署 | 核對環境、實際發布版本、可用網址與主要流程；留意目標分支可能觸發自動部署 |

**回報範例（格式示意）**：調整詢價表單欄位提示；已實測空白與合法輸入。建置命令及結果填於 PR。提交為 `<SHA>`，合併至 `<目標分支>`，CI 結果為 `<狀態或連結>`；尚待確認事項為 `<具體項目>`。

[測試與發布](testing-and-release.md) · [Week 03 Git 工作流程](../doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-03/05_github-workflow_%E9%96%8B%E7%99%BC%E8%88%87%E7%89%88%E6%9C%AC%E7%AE%A1%E7%90%86%E8%A6%8F%E7%AF%84.md)
