---
id: XK-DOC-0017
kind: document
title: AI 跨庫開發與文件維護最高準則
status: pending
publication_status: pending
version: "1.8"
source: "XK-DEC-0009; XK-DEC-0007; XK-DEC-0006 INFRA-002 V8; XK-DEC-0005 未取代部分; XK-DOC-0068 v1.3; XK-DEC-0015 長期 B 候選（未生效）"
---

# AGENTS.md｜XK SYSTEM AI 協作與開發最高準則

> **長期 B 索引候選｜publication_status: pending。** 既有 [main v1.7](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/AGENTS.md) 的正式效力保留；本次僅新增 §2 第 5 項末尾之 DOC0046 §1.3 路由，須與長期 B 正文完成正式程序後才生效，不適用 PR #104 單次 C 例外。

本儲存庫為探索萬象科技（Xplore Kaleidoscope / XK SYSTEM）之唯一正式規範庫（SSOT）。所有 AI Agent（如 Codex）在本庫維護文件，或於其他儲存庫（`xk-website`、`xk-app-*` 等）開發程式時，必須嚴格遵守以下規則。

## 1. 跨 Repo 開發必讀路由（依任務讀取）

在目標程式庫動手寫程式前，先讀取該庫的 `README.md` 與 `AGENTS.md`，並依任務性質讀取本庫對應規範：

- **開新專案與命名**：必讀 [網站專案 Repo 命名規範](06_engineering/website-repository-naming.md)（`XK-DOC-0049`）與 [README 範本](06_engineering/website-project-readme-template.md)（`XK-DOC-0048`）。
- **技術選型與架構**：必讀 [架構選擇與系統分工](06_engineering/architecture.md)（`XK-DOC-0045`）與 [APP 開發規範](06_engineering/app-development-standard.md)（`XK-DOC-0042`）。
- **後端 API 與資料庫**：必讀 [API 契約與資料變更](06_engineering/api-and-data.md)（`XK-DOC-0040`）。後端版本固定 **Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31；2026-12-12 董事長裁示固定為後續所有專案標準版本，取代已於 2026/06/30 結束免費支援的 3.5.x）**，見 [架構選擇與系統分工](06_engineering/architecture.md)（`XK-DOC-0045`）第 3 節。
- **前端品牌與視覺**：必讀 [Logo V2.0 規範](05_brand/logo-guidelines.md)（`XK-DOC-0034`）、[品牌色票](05_brand/color-palette.md)（`XK-DOC-0035`）與 [字體排版](05_brand/typography.md)（`XK-DOC-0037`）。
- **文案與服務介紹**：必讀 [公司簡介](01_company/profile.md)（`XK-DOC-0026`）、[品牌識別](05_brand/brand-identity.md)（`XK-DOC-0036`）與 [服務目錄](03_services/README.md)（`XK-DOC-0030`）。
- **測試、Git 流程與發布**：必讀 [任務、分支與合併](06_engineering/development-workflow.md)（`XK-DOC-0046`）與 [測試、交付與發布](06_engineering/testing-and-release.md)（`XK-DOC-0047`）。

## 2. 跨庫執行最高紅線

1. **最小權限與授權邊界**：僅修改任務授權範圍；一般安全保存與符合 [V8 DEV 條件](06_engineering/development-workflow.md#21-一般-dev-持續整合預先授權) 的 PR／Merge Commit 至 dev 已有持續授權，不重問。公司 main、其他異動分支、所有 Release／CI／部署／採購仍依各自授權，明確整合禁令不得繞過。
2. **客戶資料絕對隔離**：客戶端程式碼、憑證與真實專案資料一律留在各自的獨立個案庫，嚴禁寫入本知識庫或公開 Repo。
3. **事實與狀態誠實原則**：嚴禁將展示原型、本機 Pilot 或規劃中項目宣稱為「已正式商業上線」；未實際執行測試並留存證據的項目，嚴禁標記為通過。
4. **重大變更須有管理依據**：涉及 `R01～R06` 服務定義、新政策、未核准 pending 轉正式或跨庫架構遷移時先取得核准；已明確核准決策直接落文，不重複審批。
5. **寫入分級、覆核與合併（`XK-DEC-0009`，2026-12-11 董事長拍板）**：依 [XK-DOC-0046 v1.12](06_engineering/development-workflow.md) §1.2 三級寫入矩陣——A 級 `20_memory/**` 授權直推 `main`；B 級（`confirmed` 規範、`10_decisions/`、`company-brain-docs`）一律 `doc/<XS或XKS編號>-<slug>` PR；C 級程式倉 PR 進 `dev`。單帳號覆核採 §1.3 固定首行 PR COMMENT，董事長核准留 `CHAIRMAN-APPROVED <SHA>`；一律標準 Merge Commit（`--merge`），AI 不得自行合併 B 級 PR。分支統一 `<type>/<XS或XKS編號>-<slug>`、Commit 採 Conventional Commits。 **新增索引（publication_status: pending）**：純文件獨立覆核之載體、角色獨立性、固定 Base／Head／候選 Merge Tree、唯讀來源、獨立執行紀錄及適用限制，依 [XK-DOC-0046 §1.3](06_engineering/development-workflow.md#13-單帳號-pr-覆核格式xk-dec-0009-r3)；獨立對話不自動成立，候選不得驗收自身，產品、安全關鍵與 UAT／PROD 驗收仍依原規範。
6. **專案狀態同步（強制）**：各部門於任務結案、PR 送審或階段交付前，須同步更新專案主狀態表與對應 GitHub Issue 狀態標籤，禁止僅留散落日誌。專案主狀態表見 [PROJECT_MASTER_STATUS.md](20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md)，統一狀態標籤為 `進行中`、`待董事長拍板`、`卡關`、`已完成`。
7. **專案歷程記錄規範（方案 A，`XK-DOC-0077`，董事長 2026-12-13 核定，【待董事長核准後執行】）**：Stage 1–2 文件暫放總部庫；進 Stage 3 開新 repo 時將工程規格、PRD、UIUX 整批搬入專案 repo，其後進行中紀錄一律於專案 repo 作業；總部庫專案資料夾只留 1 張極簡索引頁；報價單與合約草稿留總部庫；總部庫僅於 4 里程碑節點一次開 PR 登記。與第 6 點之銜接：已適用專案之進行中狀態以專案 repo 與總部庫主追蹤 Issue 反映，總部庫主狀態表僅於 4 里程碑更新。全文與過渡原則見 [專案歷程記錄規範（方案 A）](00_governance/project-lifecycle-record-standard.md)。

## 3. V9品質契約與 V8 持續治理

V9 已依 [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43) 於 2026-12-08 14:42:39（Asia/Taipei）正式合併生效。停止獨立 AQG／Publisher 義務，不新增 App、PAT 或憑證；保留歷史 AQG、403、失敗及核准紀錄，不批次改為 L3_PASS。L3 為[工具無關正式發布證據驗收](06_engineering/development-workflow.md#41-l3-正式發布證據驗收)，適用測試、安全、獨立覆核、實際強制 Checks、保護／有效有限補償、管理核准、產物／環境／回滾證據均須具備。Actions 可選不等於可繞過平台 Required Checks；PR 文字不是原生 Checks。

依[狀態契約](06_engineering/development-workflow.md#42-狀態契約與發布判定)區分 L3_PASS／RELEASE_READY／L4_PASS／RELEASED；CI_PASS 僅限實際 CI。BLOCKED_CI 事實保留，逐產品判實際缺失是否阻擋；L3 通過但未執行 L4 不能稱發布完成。以下 V8 治理繼續保留：

依 [XK-DOC-0046 v1.12](06_engineering/development-workflow.md) 與 [XK-DEC-0006](10_decisions/2026-12-08-infra-002-v8.md)，V8 已依 [PR #42](https://github.com/xk2022/xplore-kaleidoscope/pull/42) 正式生效；V9不改此既有事實。所有任務從 GitHub 已保存來源開發；結束、暫停、交接及重要里程碑前，強制安全 Commit／Push 遠端獨立工作分支並讀回 SHA／Tree、提供 URL。WIP／FAIL／BLOCKED 在安全條件成立後也須保存；不把本機、對話或即將到期 Artifact 當唯一紀錄。一般保存不逐案請示，禁止憑證、敏感及未授權客戶資料入 Git。

一般 DEV 完成適用本機 L0～L2、獨立覆核、固定 Base／Head／候選 Merge Tree 且無適用整合阻擋後，自動 Push、PR 至 dev、Merge Commit 及遠端 dev SHA／Tree 讀回；任務單 Merge 留白不推翻此持續授權。禁止直接 Push dev、Force Push、改寫共享歷史或刪工作分支。Base／Head 改變先重核候選與受影響驗收；不合格成果保存工作分支，不稱 DEV PASS。發布或法律 hold 與 DEV 整合分別判斷，明確整合禁令及實際安全問題不略過。

main／dev／sit／uat／一般工作分支的 Push、PR、Merge 均不觸發 CI/CD。日常 DEV 授權不含 release/dev；四個 release 的晉升、CI/CD、套件與各環境部署須對應管理授權，UAT／PROD 分別人工核准，不因環境曾啟用而自動發布。保存不等於 Release 授權。

每庫一次性外部安全基線依0046 §3.1；已確認、未變且有效證據沿用，僅設定／權限變更、失效或異常觸發時重驗。403不等於不存在整合，未知不改PASS；具體保存阻擋列缺少管理證據及最小補救，不重問已成立授權。依 [XK-DOC-0068 v1.3 候選](06_engineering/engineering-persistence.md) 保存必要任務、測試、失敗／重測、覆核、PR／Merge、適用Hash及回滾，不強制日常全部歷史雙備份。ENGINEERING_PERSISTENCE_BLOCKED 只限定未保存成果，安全／合約／產品發布門檻分別維持。

產品 main 僅在 release/dev、release/sit、release/uat、release/prod 發布里程碑完成後同步必要文件；日常異動留原分支，不合併程式分支、不觸發 CI/CD。公司及純文件庫仍依授權文件 PR 更新。

平台支援時 main／release/* 必須啟用強制分支保護。免費私有庫確因方案限制無法啟用時，僅依 XK-DOC-0046 第 1.1 節的 13 項控制，經管理者核准並完成前後驗收後登記 `COMPENSATING_CONTROL_PASS`；須保存適用 Repository、分支、責任人、期限及複核條件。禁止直接 Push main／release/*，一律 PR、固定 Base／Head／候選 Merge Tree、獨立覆核及管理授權、合併後遠端 SHA／Tree 讀回；平台保護可用或條件改變時停止沿用例外並重新驗收。流程補償不等同平台保護，不降低產品安全、L0～L4、適用 CI／平台強制檢查及發布門檻，也不把未執行項目或既有阻擋標記為通過。

V8 正式合併後，各產品於下次工程啟動強制讀取；不批次觸發全庫 CI/CD。原 V7 日常保存逐次授權、一般 DEV 逐案 Merge 及 DEV／SIT 由日常開發自動 release 的衝突解讀由 V8 取代，歷史來源保留。一般 DEV 整合依上述持續授權，其餘產品合併／發布與敏感原件複製、證據清理均不自動授權。
