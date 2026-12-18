---
id: XK-DOC-0083
kind: document
title: 品保關卡（GATE 1／GATE 2／GATE 3）
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:20（Asia/Taipei）逐份核准裁示，登記於總部庫文件狀態核准 PR（doc/status-ratify-20261216）"
version: "1.1"
source: "CMD-2026-ENG-FASTTRACK-V3; 董事長 2026-12-16 核定公司文件整理方案第 2 題方案 B：品保關卡正文放總部庫，company-brain-docs 只放連結；整合 company-brain-docs 05_DELIVERY_AND_QUALITY/QUALITY_GATES.md、XK-DOC-0046、XK-DOC-0047 既有內容"
related:
  - XK-DOC-0044
  - XK-DOC-0046
  - XK-DOC-0047
  - XK-DOC-0081
  - XK-DOC-0023
visibility: internal
indexable: true
topic_authority: true
authority_for:
  - 品保GATE與檢查清單
---

# 品保關卡（GATE 1／GATE 2／GATE 3）

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:20（Asia/Taipei）逐份核准裁示，登記於總部庫文件狀態核准 PR（doc/status-ratify-20261216）
> **定位**：本檔是「品保 GATE 與檢查清單」主題的唯一正文（董事長 2026-12-16 核定）。company-brain-docs `05_DELIVERY_AND_QUALITY/QUALITY_GATES.md` 已改為指向本檔的指標頁並標已封存（CB PR #35）。合併權與分支流程以 [XK-DOC-0046 §2.1](development-workflow.md#21-xk-system-分支合併權限規範董事長-2026-12-16-1551-裁示) 為準，本檔不另定合併權。

## 1. 核心品保鐵律

1. **獨立驗收原則**：執行者（開發者／設計者）不得擔任自己作品的唯一驗收者。所有進入交付或上線的產出，必須經過獨立角色覆核。
2. **硬證據鐵律**：沒有可追溯的硬證據（原始日誌、截圖、SHA、報告連結），不得將關卡或任務標記為通過。只在對話中宣稱「已完成並測試通過」一律視為無效。
3. **測試狀態誠實原則**：通過、失敗、未配置或未執行須分別記載並寫明原因，未執行或受環境限制的項目不得標記為通過（[XK-DOC-0047](testing-and-release.md)）。

## 2. 三層品質關卡

| 關卡 | 執行角色 | 驗證重點 | 必要硬證據 | 未通過的處理 |
| :-- | :-- | :-- | :-- | :-- |
| **GATE 1：執行者自測** | 工程開發部（設計類產出為設計部） | 可正常編譯與建置、無 Lint／型別錯誤、基本業務邏輯可運行、需求項目無遺漏 | 建置與測試指令的完整原始輸出日誌；本機畫面截圖或 API 測試回傳紀錄；受測 Head SHA | 留在工作分支修正，不得進入下一關 |
| **GATE 2：獨立品質與資安審查** | XK 品保與資安部 | 功能逐條對照 PRD、邊界與異常測試、RWD 跨裝置、OWASP 資安與敏感資料掃描、第 4 節常駐必查項 | 獨立撰寫的 QA 與資安覆核報告；Build 日誌與 `375px／768px／1440px` 截圖；固定首行評論 `Reviewer: QA｜<Head SHA>｜PASS/FAIL｜GATE2 隔離` 與 `Reviewer: SECURITY｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`（XK-DEC-0009 R3） | 退回工程開發部修正，附缺陷清單 |
| **GATE 3：總經理商業終審** | XK SYSTEM 總經理 | 商業需求完整性（符合客戶目標與合約範圍）、交付文件齊備度 | PRD 需求逐條核對；UAT 預覽環境連結與操作說明確認 | 退回修正，或範圍有爭議時呈董事長 |

## 3. GATE 與分支流程對應

**[T1 快速通道](development-workflow.md#t1-快速通道)（`CMD-2026-ENG-FASTTRACK-V3`，已生效）**：免交重型 GATE 1-3 紙本報告。以電子紀錄保留受測版本、自動化檢查結果及獨立覆核證據。客戶仍須在獨立 UAT 網址完成驗收並簽署驗收單，確認付清 20% 尾款後才可合併至 `release/prod`。

下表適用於非 T1 專案，依董事長 2026-12-16 15:51《XK SYSTEM 分支合併權限規範》與 15:55 來源分支裁示（正文見 [XK-DOC-0046 §2.1](development-workflow.md#21-xk-system-分支合併權限規範董事長-2026-12-16-1551-裁示)）：

| 節點 | 執行 | 通過後 |
| :-- | :-- | :-- |
| GATE 1 | 工程開發部對每張卡自檢，附原始日誌開 PR 至 `dev` | 工程開發部合併 `dev`；總經理合併 `dev` → `release/dev` |
| GATE 2 | 品保與資安部審查 `release/dev` | 工程開發部將 `release/dev`（品保審過的版本）合併進 `sit`；總經理合併 `sit` → `release/sit` |
| 董事長核准 | 董事長核准 `uat`、`release/uat` | 工程開發部將 `release/sit` 合併進 `uat`；總經理合併 `release/uat`；維運商務部部署 |

- `uat` 的合併不代表使用者驗收通過，也不代表取得正式發布授權。
- 總經理不得以發布治理權限取代 GATE 1 或 GATE 2；品保與資安部沒有合併權。
- 所有合併使用標準 Merge Commit，禁止 Squash、Rebase 與 force-push，保留分支。

## 4. GATE 2 常駐必查項

1. **頁尾**：XK SYSTEM 交付的每一套系統（含後台與既有專案補齊），頁尾都須顯示「`Website design by XK SYSTEM`」並連至 `https://www.xplorekaleidoscope.com/`（董事長 2026-12-13 定案、2026-12-16 確認連結）。細則見 [XK-DOC-0047 §2](testing-and-release.md#2-正式客戶網站頁尾與署名規範)。
2. **技術公版**：後端 Spring Boot 4.2.x（Java 21）、PostgreSQL 17.x、DB TLS（`sslmode=verify-full`、`channelBinding=require`、憑證限 RSA／ECDSA，禁用 Ed25519）。正文見 [XK-DOC-0045](architecture.md)。
3. **資安**：零憑證、零金鑰、零連線字串入庫，客戶個資依 [XK-DOC-0023](../00_governance/security-policy.md) 處理。SEC-01（pgJDBC 42.7.15 內嵌 SCRAM 3.2，CVE-2026-53712）依本檔 [§8 RA-2026-001](#8-sec-01-全公司風險接受條文ra-2026-001) 全公司風險接受處理，SCA 結果標記為「已風險接受」，不得改成 PASS。
4. **合併規範**：標準 Merge Commit、無 force-push、Head SHA 與檔案清單一致。

## 5. 獨立審查隔離規則

總經理派發 GATE 2 審查任務時，只傳遞三樣資料：凍結版 PRD 規格、實際產出的程式碼或部署預覽、編譯測試日誌。不傳遞開發者的主觀說明，審查者以找出潛在問題為目標。

## 6. 合併前檢查清單與分支保護替代紀錄

- **執行表單**：[合併前檢查清單](../11_templates/pre-merge-checklist.md)（C-01～C-21）。每次合併前逐項填寫，未實際執行不得填 PASS；任何必查項 FAIL 或 UNKNOWN 不得合併。
- **替代紀錄**：[分支保護替代紀錄規範](branch-protection-substitute-record.md)（XK-DOC-0081）。GitHub 原生分支保護未啟用前，`dev`、`sit`、`uat`、`release/*`、`main` 合併前都須在 PR 留下替代紀錄；由該次合併目標分支的授權合併者建立（`dev`、`sit`、`uat` 為工程開發部，`release/*` 與 `main` 為總經理），董事長 2026-12-16 16:03 裁示。
- 品保與資安部依本檔執行必要檢查並留下檢查結果；缺少替代紀錄、檢查未通過或 SHA 與實際合併內容不一致時，不得合併。

## 7. 版本修訂紀錄

- v1.0（2026-12-16）：XK SYSTEM 總經理依董事長 2026-12-16 核定之整理方案建立；內容整合自 company-brain-docs `QUALITY_GATES.md`（XK-DEL-003）、XK-DOC-0046 §2.1、XK-DOC-0047 §2，並更新為 2026-12-16 合併權規範。文件編號 XK-DOC-0083 為順延暫定值。待董事長核准。
- v1.1（2026-12-17）：XK 工程開發部依董事長 2026-12-17 09:09「修改公司文件，全部專案掠過」、09:10「直接合併」（Asia/Taipei），於總經理對話中裁示，新增 §8 SEC-01 全公司風險接受條文 `RA-2026-001`；本版於合併進 `main` 時生效。

## 8. SEC-01 全公司風險接受條文（RA-2026-001）

> **狀態：已生效**｜approved_on: 2026-12-17｜approval_evidence: 董事長 2026-12-17 09:09「修改公司文件，全部專案掠過」、09:10「直接合併」（Asia/Taipei），於總經理對話中裁示｜本條文於本 PR 由總經理以標準雙親 Merge Commit 合併進 `main` 時生效。

| 欄位 | 內容 |
| :-- | :-- |
| 風險接受編號 | `RA-2026-001` |
| 風險編號 | SEC-01；`CVE-2026-53712`（pgJDBC `42.7.15` 內嵌 SCRAM 3.2） |
| 責任人 | 董事長 |
| 裁示時間 | 2026-12-17 09:09（Asia/Taipei） |
| 裁示內容 | 「修改公司文件，全部專案掠過」 |
| 來源 | 總經理轉達董事長裁示 |
| 適用範圍 | 全部專案，只限這一個 CVE；不涵蓋其他 CVE、其他 HIGH／CRITICAL 或法律、分發、發布阻擋 |
| 效力 | 全部專案略過 SEC-01 這項阻擋；SEC-01 不再作為 GATE、整合或發布的阻擋理由。本條文不代表漏洞已修補，也不解除其他既有阻擋 |
| 期限 | 直到官方 pgJDBC 釋出修補版（內嵌 SCRAM ≥ 3.3）為止；釋出後列為必升級卡 |
| 追蹤 | 持續追蹤官方 pgJDBC 修補進度（含 Maven Central 版本與官方公告） |
| 禁止事項 | 不准自行替換 SCRAM；不加 suppression 或排除規則 |
| 補償控制 | `channelBinding=require` 與 `sslmode=verify-full` 照常強制（SEC-03 照做）；DB 伺服器 TLS 憑證限 RSA／ECDSA、禁用 Ed25519 照常適用（[XK-DEC-0011](../10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md)） |
| SCA 結果標記 | 標記為「已風險接受」，不得改成 PASS |
| 適用優先順序 | 與 SEC-01 相關的 GATE 2 審查及各文件既有 SEC-01 阻擋記載，以本條文為準；本條文生效後取代 [XK-DEC-0011](../10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md) §三第 4 項中限 Little Me、御品園兩案的 `SCA-EX-001` 範圍與「釋出後 14 天內升版」期限 |
