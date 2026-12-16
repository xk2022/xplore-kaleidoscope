---
id: XK-DOC-0001
kind: document
title: 探索萬象科技公司知識庫
status: confirmed
version: "2.4"
source: "XK-DEC-0007 候選; XK-DEC-0006; XK-DEC-0005 未被取代部分"
---

# 探索萬象科技公司知識庫（XK SYSTEM Knowledge Base）

> **生效狀態：已生效**｜生效時間 2026-12-15 17:36（台北）。依據：董事長核准 [PR #111](https://github.com/xk2022/xplore-kaleidoscope/pull/111)（[`CHAIRMAN-APPROVED 26bbf42`](https://github.com/xk2022/xplore-kaleidoscope/pull/111#issuecomment-7730185772)），合併 commit `2ccc677`，[正式生效證據](https://github.com/xk2022/xplore-kaleidoscope/blob/4358857f2dc478a91133df38011662f675c39c15/20_memory/02_TASKS/evidence/XKS-2026-0011/publication-2026-12-15.json)，[Issue #110](https://github.com/xk2022/xplore-kaleidoscope/issues/110) 記錄總部治理 EFFECTIVE。原「候選／pending」字樣為起草時狀態，屬歷史文字。董事長 2026-12-16 裁示：已核定文件一律標示已生效並註明核定日。

> **Explore Possibilities. Create Digital Value.**  
> **Building Digital Solutions with Web, Java & AI.**

本儲存庫為**探索萬象科技（Xplore Kaleidoscope / XK SYSTEM）**之唯一正式規範庫（Single Source of Truth, SSOT）。所有 AI Agent（如 Codex）與協作者在本庫維護文件，或於其他程式碼儲存庫（`xk-website`、`xk-website-showcase`、`xk-app-*` 等）進行開發、設計與提案時，一律以本庫確認（`confirmed`）文件為最高執行準則。

> **AI 進入本庫第一步（Mandatory First Step）**：  
> 執行任何任務前，請先閱讀根目錄的 **[AGENTS.md（AI 跨庫開發與文件維護最高準則）](AGENTS.md)**（`XK-DOC-0017`），並依下方導航表精準讀取對應領域規範。[V8 已依 PR #42 正式生效](https://github.com/xk2022/xplore-kaleidoscope/pull/42)。[V9／XK-DEC-0007](10_decisions/2026-12-08-infra-002-v9.md) 已依 PR #43 實際合併並完整讀回生效，後續合併治理依 DEC0009；歷史候選文字與實證差異見 [DOC0072 Phase0](06_engineering/shared-module-inventory.md)。一般安全 Commit／Push 為持續授權；合併權依 [XK SYSTEM 分支合併權限規範](06_engineering/development-workflow.md#21-xk-system-分支合併權限規範董事長-2026-12-16-1551-裁示)（董事長 2026-12-16 15:51 裁示，已生效）：dev、sit、uat 由 XK 工程開發部合併；release/dev、release/sit、release/uat、release/prod 及 main 只由總經理合併；品保與資安部沒有合併權；全公司所有分支（含 `doc/*`）一律採用標準 Merge Commit（`--merge`），保留完整分支合併軌跡，禁用 Squash Merge 與 Rebase（依董事長 2026-12-11 裁示）；所有Release／CI／部署仍另核准。歷史衝突指令不作現行執行依據。

---

## 1. 全庫目錄與 AI 任務導航總表

| 目錄                  | 唯一正式入口（SSOT）                                       | 核心內容與 AI 使用邊界                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| :-------------------- | :--------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`00_governance/`**  | [文件治理與架構](00_governance/README.md)（`XK-DOC-0002`） | 文件維護（`XK-DOC-0019`）、命名與編號（`XK-DOC-0020`）、欄位規格（`XK-DOC-0021`）、AI 使用紅線（`XK-DOC-0022`）與資料保護（`XK-DOC-0023`）。                                                                                                                                                                                                                                                                                                                                                       |
| **`01_company/`**     | [公司資料](01_company/README.md)（`XK-DOC-0003`）          | 情境路由、[對外標準公司簡介](01_company/profile.md)（`XK-DOC-0026`，對外文案 SSOT）與[經營里程碑](01_company/roadmap.md)（`XK-DOC-0029`）。                                                                                                                                                                                                                                                                                                                                                        |
| **`02_business/`**    | [經營與商業模式](02_business/README.md)（`XK-DOC-0004`）   | [商業模式與營收目標](02_business/business-model.md)（`XK-DOC-0027`，**限內部排程試算，嚴禁對外揭露**）與[客戶分類](02_business/customer-segmentation.md)（`pending`）。                                                                                                                                                                                                                                                                                                                            |
| **`03_services/`**    | [服務目錄](03_services/README.md)（`XK-DOC-0005`）         | 六大服務分類 `R01～R06` 總覽、[定價策略](03_services/pricing.md)（`XK-DOC-0031`，嚴禁外洩底價）、[客戶開發與訪談](03_services/customer-development.md)與[R01 網站建置方案](03_services/website-packages.md)（`XK-SVC-0001`）。                                                                                                                                                                                                                                                                     |
| **`04_products/`**    | [自有產品](04_products/README.md)（`XK-DOC-0006`）         | 產品進度總表、[AI Business Assistant](04_products/ai-assistant.md)（`XK-PRJ-0002`）與[服飾電商核心](04_products/fashion-commerce.md)（`XK-PRJ-0003`）。                                                                                                                                                                                                                                                                                                                                            |
| **`05_brand/`**       | [品牌資產](05_brand/README.md)（`XK-DOC-0007`）            | [Logo V2.0 規範](05_brand/logo-guidelines.md)（`XK-DOC-0034`，**嚴禁使用 `v1/`**）、[品牌色票](05_brand/color-palette.md)、[品牌識別](05_brand/brand-identity.md)與[字體排版](05_brand/typography.md)。                                                                                                                                                                                                                                                                                            |
| **`06_engineering/`** | [工程規範](06_engineering/README.md)（`XK-DOC-0008`）      | 開發閱讀順序與任務路由、[架構選型](06_engineering/architecture.md)、[API 與資料契約](06_engineering/api-and-data.md)、[APP 開發／測試／部署標準](06_engineering/app-development-standard.md)、[AI 整合](06_engineering/ai-integration.md)、[Git 工作流程與 CI 節流](06_engineering/development-workflow.md)、[測試與發布](06_engineering/testing-and-release.md)、[Repo 命名規範](06_engineering/website-repository-naming.md)與[README 範本](06_engineering/website-project-readme-template.md)。 |
| **`07_operations/`**  | [營運作業](07_operations/README.md)（`XK-DOC-0009`）       | [APP 維運規範 v1.0](07_operations/app-operations-standard.md)（`XK-DOC-0043`，健康檢查、無憑證日誌、每日加密備份與還原演練）。                                                                                                                                                                                                                                                                                                                                                                     |
| **`08_projects/`**    | [專案總覽與索引](08_projects/README.md)（`XK-DOC-0010`）   | [XK 公司官網](08_projects/official-website/overview.md)（`XK-PRJ-0001`）、[技術案例](08_projects/case-studies/overview.md)與[作品展示對照表](08_projects/case-studies/landing-pages.md)（`XK-DOC-0052`，對應 Showcase Hub 23 件作品）。                                                                                                                                                                                                                                                            |
| **`09_knowledge/`**   | [知識條目](09_knowledge/README.md)（`XK-DOC-0011`）        | [公司文件工作索引](09_knowledge/work-index.md)（`XK-DOC-0060`，依具體工作場景快速查找唯一對應規範）。                                                                                                                                                                                                                                                                                                                                                                                              |
| **`10_decisions/`**   | [決議紀錄](10_decisions/README.md)（`XK-DOC-0012`）        | `Confirmed` / `TODO Pending` 狀態規則與正式決議文件（`XK-DEC-0001`～`XK-DEC-0008`，其中 `XK-DEC-0007` 為 V9、`XK-DEC-0008` 為共用模組架構決議；**同一議題以後續決議為準**）。                                                                                                                                                                                                                                                                                                                                                                                  |
| **`11_templates/`**   | [工作範本](11_templates/README.md)（`XK-DOC-0013`）        | 接案串接總表、[網站需求單](11_templates/website-brief.md)、[提案與報價單](11_templates/proposal-and-quotation.md)、[Codex 任務單](11_templates/codex-task.md)與[驗收與交接單](11_templates/acceptance-and-handoff.md)（**唯讀母版，複製至個案庫後填寫**）。                                                                                                                                                                                                                                        |

---

## 2. 跨庫生態系統對照（Repositories）

本知識庫僅維護公司級規範、公開公司簡介與展示索引；實際程式碼、CI/CD 紀錄、個案驗收證據與客戶私有資料一律留存在各獨立儲存庫中：

| 儲存庫                                | 定位與公開網址                                             | 狀態與管理邊界                                                       |
| :------------------------------------ | :--------------------------------------------------------- | :------------------------------------------------------------------- |
| **`xk2022/xplore-kaleidoscope`**      | 公司規範庫與品牌資產（本庫）                               | 唯讀規範基準（SSOT），嚴禁寫入真實客戶資料或憑證。                   |
| **`xk2022/company-brain-docs`**       | AI 部門團隊派工與日常文件（派工路由、員工名冊、SOP、範本） | 依[公司文件存放分工](00_governance/repository-authority-split.md)（`XK-DOC-0070`）分工；兩庫衝突時以本庫 `confirmed` 文件為準。 |
| **`xk2022/xk-website`**               | 官方企業形象網站（`https://xplorekaleidoscope.com`）       | `production` 持續維護（保留既有 Repo 名稱，不觸發改名或 DNS 變更）。 |
| **`xk2022/xk-website-showcase`**      | 中央作品展示中心（`https://xplorekaleidoscope.com`）       | 集中託管 23 件展示作品（採公開來源與 SHA-256 靜態快照雙軌發布）。    |
| **`xk2022/xk-ai-business-assistant`** | 自有產品：企業文件問答助理（`XK-PRJ-0002` / `R06`）        | 內部試辦與問答驗收階段，尚未開放正式商業訂閱。                       |
| **`xk2022/codex-xk-apparel-store`**   | 自有產品：服飾電商核心原型「衣序 SELECT」（`XK-PRJ-0003`） | 概念互動預覽與本機 Pilot 整合階段，非正式營運商城。                  |

---

## 3. 核心協作紅線摘要

1. **資料與隔離**：範例一律使用合成資料（`example.com`），真實客戶資料與憑證嚴禁進入本庫或公開 Repo（見 [資料保護](00_governance/security-policy.md)）。
2. **歷史與原稿**：早期 M1／M2 原始中英文文件集中封存於 `doc/99_archive/`，僅供歷史溯源，AI 嚴禁直接引用作為現行規範；早期的 `12_data/` 與 `13_automation/` 已移除，不再保留於本庫。
3. **事實誠實原則**：部署成功、展示預覽或本機測試通過，均不等於正式商業上線或全部驗收關閉；任何指標與狀態必須具備可核對之實測證據。

## V8／V9 治理沿革（下列為原候選過程）

[任務、分支與合併 v1.9 候選](06_engineering/development-workflow.md) 定義強制GitHub保存、一般DEV持續整合及Release獨立管理授權；[工程持久化 v1.2 候選](06_engineering/engineering-persistence.md) 定義必要工程／驗收紀錄。已確認、未變且有效的外部整合基線沿用，未知不冒充PASS。工作區不是唯一交付，WIP／FAIL／BLOCKED也須在安全條件成立後保存。V8不自動解除產品安全、法律、合約或發布阻擋，不批次觸發全庫CI/CD；正式生效以實際公司PR合併及遠端讀回為據。

V9 候選只將 L3 改為工具無關正式發布證據驗收，停止獨立 AQG／Publisher 依賴；實際 Required Checks、完整測試、安全、發布授權與 L4 保留。[差異及精確部分取代](10_decisions/2026-12-08-infra-002-v9.md#精確取代範圍及-v8--v9-差異) 不代表已生效或產品已發布。

## 共用模組V2.0候選

[DEC0013](10_decisions/XK-DEC-0013-shared-modules-v2.md)／[DOC0071](06_engineering/shared-module-development-standard.md)為XKS-2026-0009本次B級修訂候選；董事長精確Head核准、實際Merge及遠端生效讀回前不開始三庫工程。

## 三階段技術資產與產品化戰略候選入口（2026-12-14）

[公司主戰略 DOC0078](04_products/product-development-strategy.md) 統一投資、三階段及商業邊界；[五大產業路線 DOC0079](04_products/industry-product-roadmap.md)、[技術設計 DOC0074](06_engineering/shared-modules-product-plan.md#三階段戰略技術設計候選2026-12-14)、[能力目錄 DOC0080](06_engineering/shared-capability-catalog.md)、[工程路線 DOC0069](06_engineering/shared-module-roadmap.md)、[查核矩陣 DOC0072](06_engineering/shared-module-inventory.md#三階段戰略查核與規範衝突矩陣2026-12-14) 與 [ADR0014 候選](10_decisions/XK-DEC-0014-three-stage-product-strategy.md) 各有唯一責任。全部新增內容為 pending 候選，未授權工程／改名／新庫／發布，不把原 PR #103／#32 當現行規範；本輪不合併 main。原始備案全文保留。

> **本輪發布前驗收狀態（2026-12-14）**：戰略Q1～Q4 A/A/A/A已核准，非最終Head合併令；PR104為主庫整合入口，吸收103有效規範／實證，能力資料唯一[DOC0080 Catalog](06_engineering/shared-capability-catalog.md)，原103／brain32分支不改不關不合。正式QA／Security待適用隔離角色，publication仍candidate；brain純引用更新外部基線UNKNOWN為獨立待辦，不繞過正式角色或實際必要依賴。
