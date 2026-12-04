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

[測試與發布](testing-and-release.md) · [Week 03 Git 工作流程](../doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-03/05_github-workflow.md)

## INFRA-001｜AI-Native CI/CD 治理（2026-12-04 核准方向）

適用所有 XK SYSTEM 現有及新建 Repository、AI/Codex 任務及客戶交付庫。節省遠端資源而非減少必要驗證；既有合約、安全及分支保護要求優先。

| 層級 | 時機 | 要求 |
| --- | --- | --- |
| L0 | 每次修改 | 本機語法、lint、型別檢查（適用項） |
| L1 | 功能修改 | 本機受影響單元及契約測試 |
| L2 | 任務卡完成 | 本機完整適用測試、build、整合與證據 |
| L3 | PR 正式驗收 | 最新 head SHA 的必要遠端完整 CI；變更後重驗 |
| L4 | main 整合、發布與交付 | 必要整合檢查；發布前完整適用 E2E、安全、migration、部署與 smoke 驗收 |

開發分支 Push 與 Draft PR 預設不觸發完整遠端 CI；保留必要輕量檢查。Ready for Review、手動核准及正式發布觸發相應品質關卡；main 不重複執行無必要工作，但須驗證合併結果。純文件只跑文件驗證；前後端依變更與依賴範圍選擇測試，無法判定影響時擴大驗證。付款、退款、庫存、權限、派工、證照、資料庫 migration、共用模組及安全設定不得省略完整適用測試。不得繞過 required checks、偽造成功或以本機結果冒充遠端結果。額度不足則標記 BLOCKED_CI，維持 Draft 或待驗收，不得擅自合併或發布。

Workflow 應避免 push/pull_request 重複觸發，使用 concurrency 取消過時的非發布執行，依路徑及依賴判定工作，保證必要 status check 可正確回報且不得把未執行的必要測試標為成功。評估 reusable workflows，先試點再逐庫遷移，保留回滾方案。

| Artifact | 預設保存 |
| --- | --- |
| 一般 CI 報告與 build 產物 | 1 天 |
| PR 報告、失敗截圖與 trace | 3 天 |
| 正式驗收、UAT、交付證據 | 依合約及治理要求封存至已授權隔離儲存 |

僅上傳必要檔案；一般成功執行不重複上傳大型截圖或完整證據包。正式證據保留原始失敗與重測、命令、結果、SHA、環境、時間、checksum 與可讀取位置；先驗證封存可讀性再依核准政策清理。不得擅刪既有證據、提交機密或客戶資料至公共庫。新增現金支出為零；查核 Actions 超額預算及停止機制，未核准不得採購或修改計費設定。

### KPI 與對齊驗收

以導入前最近完整 30 日為基線，導入後完整 30 日比較同範圍的完整遠端 CI 次數、GitHub-hosted Runner 計費分鐘、Actions 計費儲存 GB-hours，各自目標降低至少 80%；公式為 (基線－實際)/基線。另記任務量、發布量、每任務用量及例外；基線為零或資料缺失標記不可計算，不得宣稱達標。正式必要驗收及正式證據保存率均為 100%。每週回報趨勢，月度驗收；品質與成本衝突時保留品質關卡並呈報偏差。

INFRA-001A 盤點所有庫、觸發條件、required checks、Artifact 與基線；B 保存治理；C 五級驗證；D 試點及逐庫 Workflow 對齊；E 共用工作流程；F 授權 NAS/self-hosted runner 安全與成本評估（不部署）；G 週報與月度 KPI。各庫須提交對齊 PR，更新 AGENTS/README、任務卡、Workflow、驗收及回滾證據；未完成列為待對齊，不得宣稱已完成。優先處理活躍庫，正式交付庫保留原品質門檻。禁止未核准部署、採購或刪除證據。
