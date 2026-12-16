---
id: XK-DOC-0043
kind: document
title: APP 維運規範 v1.0
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.0"
source: "doc/99_archive/04_engineering/app-operations-standard.md"
decision: "2026-11-25.md"
related:
  - XK-DOC-0023
  - XK-DOC-0040
  - XK-DOC-0041
  - XK-DOC-0044
visibility: internal
indexable: true
---

# APP 維運規範 v1.0

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：交付與驗收以 [testing-and-release.md](../06_engineering/testing-and-release.md) 為準，本檔不另定規則。

[原始文件](../doc/99_archive/04_engineering/app-operations-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-operations-standard.md)

> **AI 維運與災難復原最高紅線**：
>
> 1. **日誌與手冊零憑證原則**：應用程式日誌（Logs）與交付維運手冊（Runbook）**嚴禁寫入或印出任何密碼、API Key、Token 或真實客戶敏感資料**（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。
> 2. **資料庫回復紅線**：資料庫結構變更回復必須事前評估向前／向後相容性，**嚴禁以任意逆向 Migration（Down Migration）作為預設回復方式**（應優先透過已驗證映像切回搭配相容 Schema 或快照還原）。
> 3. **未驗證還原不上線**：正式環境（`PRD`）首次上線前，**必須實際執行一次備份還原演練並留存紀錄**；未通過演練前不得宣稱維運機制就緒。

---

## 1. 基準定位與個案邊界

以下規範為所有 `xk-app-*` 新案之預設維運基準；實際服務水準協議（SLA）、日誌與備份保留週期、RPO／RTO 指標及維護預算依個案合約（對應服務代碼 `R05`）確認。

## 2. 監控、日誌與備份標準

| 維運面向               | 強制標準與執行細節                                                                                                                                                                                           |
| :--------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **健康檢查與監控**     | 健康檢查統一沿用 `/actuator/health`（見 [API 契約](../06_engineering/api-and-data.md) `XK-DOC-0040`）；持續監控服務可用性、錯誤率、API 回應時間、容器資源（CPU／記憶體）、資料庫儲存容量及每日備份執行結果。 |
| **結構化日誌規範**     | 日誌必須包含**時間戳記（含時區）、服務名稱、請求識別碼（Request / Trace ID）與錯誤摘要**；嚴禁記錄憑證、Session Token 或個人隱私欄位。                                                                       |
| **資料備份與還原演練** | 正式資料庫（`PRD`）**至少每日自動備份一次**，備份檔必須加密並異地保存於**與主機不同的故障域（Failure Domain）**；首次正式上線前必須完成還原演練。                                                            |

## 3. 版本回復、安全更新與交付手冊

- **發布前回復準備（Rollback Readiness）**：每次發布前必須留存受測通過的容器映像版本（`commit SHA` / `digest`）、最新資料備份與明確回復計畫，確保應用程式可隨時安全切回已驗證映像（同步遵循 [APP 部署規範](../06_engineering/app-deployment-standard.md) `XK-DOC-0041`）。
- **安全維護與事故追蹤**：完整記錄安全更新（Security Patches）、系統異常處理、事故時間線（Incident Timeline）及改善事項；定期掃描相依套件漏洞並盤點帳號存取權限。
- **標準交付維運手冊（Runbook）必填項目**：交付客戶或內部接手時，維運手冊必須包含：**系統網址、負責人聯絡窗口、環境配置架構、當前運行版本、監控告警入口、備份與還原步驟、例行更新程序及緊急事故處理流程**（再次重申：**嚴禁在文件中存放密碼或金鑰**）。

## 關聯文件

- [APP 部署規範 v1.1](../06_engineering/app-deployment-standard.md)（`XK-DOC-0041`） · [APP 測試與品質規範 v1.0](../06_engineering/app-testing-standard.md)（`XK-DOC-0044`）

## INFRA-002 規劃補充

雲端平台成本、環境與備份候選見 [雲端主機與部署平台規範候選](../06_engineering/cloud-hosting-standard.md)（`XK-DOC-0067`）；本規範的正式環境還原與維運要求維持。

INFRA-002 V7 環境命名統一 DEV/SIT/UAT/PROD，歷史 STG/PRD 依個案映射；部署來源、固定版本與核准依 [Git 開發規範](../06_engineering/development-workflow.md)。既有維運及回復門檻不降低。
