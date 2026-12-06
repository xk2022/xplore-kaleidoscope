---
id: XK-DOC-0017
kind: document
title: AI 跨庫開發與文件維護最高準則
status: confirmed
version: "1.3"
source: "XK-DEC-0005; XK-DOC-0068 v1.0"
---

# AGENTS.md｜XK SYSTEM AI 協作與開發最高準則

本儲存庫為探索萬象科技（Xplore Kaleidoscope / XK SYSTEM）之唯一正式規範庫（SSOT）。所有 AI Agent（如 Codex）在本庫維護文件，或於其他儲存庫（`xk-website`、`xk-app-*` 等）開發程式時，必須嚴格遵守以下規則。

## 1. 跨 Repo 開發必讀路由（依任務讀取）

在目標程式庫動手寫程式前，先讀取該庫的 `README.md` 與 `AGENTS.md`，並依任務性質讀取本庫對應規範：

- **開新專案與命名**：必讀 [網站專案 Repo 命名規範](06_engineering/website-repository-naming.md)（`XK-DOC-0049`）與 [README 範本](06_engineering/website-project-readme-template.md)（`XK-DOC-0048`）。
- **技術選型與架構**：必讀 [架構選擇與系統分工](06_engineering/architecture.md)（`XK-DOC-0045`）與 [APP 開發規範](06_engineering/app-development-standard.md)（`XK-DOC-0042`）。
- **後端 API 與資料庫**：必讀 [API 契約與資料變更](06_engineering/api-and-data.md)（`XK-DOC-0040`）。
- **前端品牌與視覺**：必讀 [Logo V2.0 規範](05_brand/logo-guidelines.md)（`XK-DOC-0034`）、[品牌色票](05_brand/color-palette.md)（`XK-DOC-0035`）與 [字體排版](05_brand/typography.md)（`XK-DOC-0037`）。
- **文案與服務介紹**：必讀 [公司簡介](01_company/profile.md)（`XK-DOC-0026`）、[品牌識別](05_brand/brand-identity.md)（`XK-DOC-0036`）與 [服務目錄](03_services/README.md)（`XK-DOC-0030`）。
- **測試、Git 流程與發布**：必讀 [任務、分支與合併](06_engineering/development-workflow.md)（`XK-DOC-0046`）與 [測試、交付與發布](06_engineering/testing-and-release.md)（`XK-DOC-0047`）。

## 2. 跨庫執行最高紅線

1. **最小權限與授權邊界**：僅修改任務明確指定的檔案；未獲明確「合併」或「部署」授權前，嚴禁執行 `git merge` 或觸發部署。
2. **客戶資料絕對隔離**：客戶端程式碼、憑證與真實專案資料一律留在各自的獨立個案庫，嚴禁寫入本知識庫或公開 Repo。
3. **事實與狀態誠實原則**：嚴禁將展示原型、本機 Pilot 或規劃中項目宣稱為「已正式商業上線」；未實際執行測試並留存證據的項目，嚴禁標記為通過。
4. **遇重大變更交由負責人確認**：涉及 `R01～R06` 服務定義調整、待確認事項（`pending`）轉正式決議，或跨庫架構遷移時，一律輸出提案交由負責人確認。

## 3. INFRA-002 V7 強制執行

依 [XK-DOC-0046 v1.7](06_engineering/development-workflow.md)：main 純文件；dev/sit/uat 異動；僅 release/dev、release/sit、release/uat、release/prod 具 CI/CD 資格。方案 C 解除通用 NO_REMOTE，保留產品安全、驗收及發布阻擋。GitHub 為日常工程主要持久化平台；重要里程碑、暫停、交接及結束前安全檢查、受控 Commit/Push、遠端 SHA 讀回並提供 URL，版本發布以 Tag 追溯；Codex 虛擬硬碟不得為唯一交付。依 [XK-DOC-0068 v1.0](06_engineering/engineering-persistence.md) 保存必要測試、失敗、重測、版本與驗收紀錄；日常不強制 Mirror、Bundle、ZIP、Google Drive 雙備份或永久全部 CI Artifact。額外保全僅適用不可重建交付物、合約要求、重大遷移及必要營運備份。必要成果未保存標記 ENGINEERING_PERSISTENCE_BLOCKED（相容舊 REMOTE_PERSISTENCE_BLOCKED），限定受影響成果，不得冒稱完成；非必要歷史封存不得阻擋其他安全獨立工程。保存與實際產品發布分別判定，正式 DB 備份、安全、客戶隔離、必要測試及回滾門檻不變。任務授權、敏感資料與外部自動觸發須先核對；未核准 Merge/Deploy 不執行。

產品 main 僅在 release/dev、release/sit、release/uat、release/prod 發布里程碑完成後同步必要文件；日常異動留原分支，不合併程式分支、不觸發 CI/CD。公司及純文件庫仍依授權文件 PR 更新。

平台支援時 main／release/* 必須啟用強制分支保護。免費私有庫確因方案限制無法啟用時，僅依 XK-DOC-0046 第 1.1 節的 13 項控制，經管理者核准並完成前後驗收後登記 `COMPENSATING_CONTROL_PASS`；須保存適用 Repository、分支、責任人、期限及複核條件。禁止直接 Push main／release/*，一律 PR、固定 Base／Head／候選 Merge Tree、獨立覆核及管理授權、合併後遠端 SHA／Tree 讀回；平台保護可用或條件改變時停止沿用例外並重新驗收。流程補償不等同平台保護，不降低產品安全、L0～L4、AQG、CI、發布門檻，也不把未執行項目或既有阻擋標記為通過。

XK-DOC-0068 生效後統一適用各產品，不再逐案申請相同日常保存例外；各產品下次工程啟動時讀取最新公司規範，不發起全庫批次修改或非必要 CI/CD。不授權敏感 API 原件複製、清理既有證據、產品合併或部署。
