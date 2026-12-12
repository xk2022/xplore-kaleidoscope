# Little Me（XKS-2026-0002）Stage 4 九卡拆卡進度與五點連動追蹤表

- **初始化時間**：2026-12-12 10:12 (Asia/Taipei)
- **最後更新**：2026-12-12 19:12 (Asia/Taipei)｜九卡 PR #8 E2E 全鏈路整合、安全稽核補強、SBOM 與 OpenAPI 契約合入 dev（repo PR #27，Merge `87f8357`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`）｜2026-12-12 18:45｜契約補丁 PR #4e 後台契約缺口 G1–G4 補齊並接通後台合入 dev（repo PR #26，Merge `3d73e1a`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`）｜2026-12-12 18:28｜九卡 PR #7 管理後台 UI 合入 dev（repo PR #25，Merge `868adf3`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`；後端契約缺口 G1–G4 呈報）｜2026-12-12 18:06｜契約補丁 PR #4d 公開商品 API 補齊數值 `variantId` 並接通前台 `storefront.ts` 合入 dev（repo PR #24，Merge `3069157`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`）｜2026-12-12 17:58｜九卡 PR #6b 前台購物車／R1–R5 混單結帳／查單／匯款回報 UI 合入 dev（repo PR #23，Merge `796749e`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`）｜2026-12-12 17:38｜九卡 PR #4c 出貨／取消／退款／IG 手動單／預購到貨／商店設定合入 dev（repo PR #22，Merge `6f9b404`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`）｜九卡 PR #4b 結帳建單／匯款回報／S-01 加密合入 dev（repo PR #21，Merge `6282c9f`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`）｜九卡 PR #4a 商品／庫存／Lookbook 核心 API 合入 dev（repo PR #20，Merge `cc1242f`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`）｜九卡 PR #3 認證與權限骨架合入 dev（repo PR #18，Merge `4a28a96`，董事長 t504s2036 核准 JDBC SCA 風險接受單後 GATE 2 雙 PASS）｜九卡 PR #6 前台商城頁面與購物互動合入 dev（repo PR #19，Merge `4792c5b`，GATE 2 雙 PASS，GM 依 [t500u] 授權 `--merge`）
- **專案倉**：`https://github.com/xk2022/xk-app-littleme`（基準分支：`dev`；標準雙親 `--merge`，禁 Squash/Rebase）
- **開發主責**：`DEVELOPER_AGENT`（Codex Cloud `Default environment` via `gpt-relay`）
- **審查角色**：`QA_AGENT` ＋ `SECURITY_AGENT`（GATE 2 獨立雙審）➔ 董事長 `CHAIRMAN-APPROVED <SHA>`

## 九卡 SOP 追蹤看板

| 卡號 | 任務範圍 | 工作分支 | PR 連結 | Head SHA | GATE 1 自測 | GATE 2 審查 | 狀態 |
| :--: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **PR #1** | Repo 骨架（XK-DOC-0048 八項，CI 選配） | `feat/XKS-2026-0002-pr1-repo-skeleton` | [PR #4](https://github.com/xk2022/xk-app-littleme/pull/4) | `bfe7c0c` ➔ merge `2214a36` | PASS（`docs/evidence/pr1-gate1.md`） | QA+SEC 雙 PASS（核准：`2026-12-12T10:27:50+08:00`） | `MERGED` |
| **PR #2** | 基礎資料模型與 Flyway V1–V3（21 表） | `feat/XKS-2026-0002-pr2-db-schema-flyway` | [PR #16](https://github.com/xk2022/xk-app-littleme/pull/16) | `1049b9b` ➔ merge `7c954ee` | PASS（`docs/evidence/pr2-gate1.md`；48 測試 0 失敗） | QA+SEC 雙 PASS（含 ARCH v0.2 新增表 SECURITY 補審） | `MERGED` |
| **PR #3** | 認證與權限骨架（upms-min 單租戶＋member；Flyway V4 7 表＋S-02 外鍵） | `feat/XKS-2026-0002-pr3-auth-upms-member` | [PR #18](https://github.com/xk2022/xk-app-littleme/pull/18) | `58e6dbd` ➔ merge `4a28a96` | PASS（`docs/evidence/pr3-gate1.md`；97 測試 0 失敗，含 PR #2 48 項零回歸） | QA PASS；SECURITY 原 FAIL（JDBC SCA 例外）→ 董事長 t504s2036 核准方案 A、`docs/security/sca-exceptions.md` 入庫後改判 PASS | `MERGED` |
| **PR #4**（4a） | 核心領域 API：商品／規格／尺寸表／試穿紀錄／預購批號／庫存異動／Lookbook（公開＋後台；Flyway V5） | `feat/XKS-2026-0002-pr4a-catalog-inventory-lookbook-api` | [PR #20](https://github.com/xk2022/xk-app-littleme/pull/20) | `006cae0` ➔ merge `cc1242f` | PASS（`docs/evidence/pr4a-gate1.md`；114 測試 0 失敗，含 PR #2＋#3 97 項零回歸） | QA PASS；SECURITY PASS（R3 首行、獨立乾淨 clone） | `MERGED`（4a-2 待續） |
| **PR #4**（4b） | 購物車檢核、結帳建單（R1–R5 混單雙運費）、訂單查詢、匯款回報、S-01 欄位加密（Flyway V6） | `feat/XKS-2026-0002-pr4b-checkout-orders-payment-s01` | [PR #21](https://github.com/xk2022/xk-app-littleme/pull/21) | `6d0cd3d` ➔ merge `6282c9f` | PASS（`docs/evidence/pr4b-gate1.md`；149 測試 0 失敗，含既有 114 項零回歸） | QA PASS；SECURITY PASS（R3 首行、獨立乾淨 clone） | `MERGED` |
| **PR #4**（4c） | 出貨、取消／逾期釋放、退款、IG 手動單、預購到貨入庫、公開／後台商店設定（Flyway V7） | `feat/XKS-2026-0002-pr4c-fulfillment-refunds-ig-settings` | [PR #22](https://github.com/xk2022/xk-app-littleme/pull/22) | `184af7b` ➔ merge `6f9b404` | PASS（`docs/evidence/pr4c-gate1.md`；170 測試 0 失敗，含既有 149 項零回歸） | QA PASS；SECURITY PASS（R3 首行、獨立乾淨 clone） | `MERGED` |
| **PR #5** | 前端基礎框架與設計系統（Figma token＋ui 元件庫＋Storefront／Admin Shell＋API client） | `feat/XKS-2026-0002-pr5-frontend-design-system` | [PR #17](https://github.com/xk2022/xk-app-littleme/pull/17) | `e25d6c9` ➔ merge `3fa7592` | PASS（`docs/evidence/pr5-gate1.md`；46 測試 0 失敗） | QA+SEC 雙 PASS | `MERGED` |
| **PR #6** | 核心使用者流程前台（首頁、商品列表分頁、商品詳情規格／試穿／尺寸表、Lookbook 僅供搭配、手機 Drawer、storefront adapter） | `feat/XKS-2026-0002-pr6-storefront-pages` | [PR #19](https://github.com/xk2022/xk-app-littleme/pull/19) | `46a917c` ➔ merge `4792c5b` | PASS（`docs/evidence/pr6-gate1.md`；62 測試 0 失敗，含既有 46 項） | QA+SEC 雙 PASS（獨立 clone；後端實接待 PR #4a–#4c） | `MERGED` |
| **PR #6b** | 前台購物車、R1–R5 混單結帳、訪客／會員查單與匯款回報 UI（串接 PR #3／#4b／#4c 共 13 支端點） | `feat/XKS-2026-0002-pr6b-storefront-cart-checkout-orders` | [PR #23](https://github.com/xk2022/xk-app-littleme/pull/23) | `1f8e3c1` ➔ merge `796749e` | PASS（`docs/evidence/pr6b-gate1.md`；92 測試 0 失敗，含既有 62 項） | QA+SEC 雙 PASS（獨立 clone；真實端到端待後端補 `variantId`） | `MERGED` |
| **PR #4d** | 契約補丁：公開商品 API 補齊數值 `variantId` 並接通前台 `storefront.ts` | `feat/XKS-2026-0002-pr4d-public-variant-id-contract` | [PR #24](https://github.com/xk2022/xk-app-littleme/pull/24) | `013a3a8` ➔ merge `3069157` | PASS（`docs/evidence/pr4d-gate1.md`；後端 172、前台 94 測試 0 失敗） | QA+SEC 雙 PASS（獨立 clone） | `MERGED` |
| **PR #7** | 管理後台 UI（`frontend/admin`：認證、總覽、商品、庫存、Lookbook、訂單作業、IG 手動單、設定） | `feat/XKS-2026-0002-pr7-admin-ui` | [PR #25](https://github.com/xk2022/xk-app-littleme/pull/25) | `37d6547` ➔ merge `868adf3` | PASS（`docs/evidence/pr7-gate1.md`；admin 141 測試 0 失敗） | QA+SEC 雙 PASS（獨立 clone） | `MERGED` |
| **PR #4e** | 契約補丁：後台契約缺口 G1–G4（`orderItemId`、訂單 `keyword`／`source`／`inventoryConfirmed`、總覽摘要、全規格庫存）後端端點補齊並接通 `frontend/admin` | `feat/XKS-2026-0002-pr4e-admin-contract-gaps` | [PR #26](https://github.com/xk2022/xk-app-littleme/pull/26) | `19ec938` ➔ merge `3d73e1a` | PASS（`docs/evidence/pr4e-gate1.md`；後端 185、後台 152 測試 0 失敗） | QA+SEC 雙 PASS（獨立 clone） | `MERGED` |
| **PR #8** | E2E 全鏈路整合測試、安全稽核補強、SBOM 與 OpenAPI 契約 | `feat/XKS-2026-0002-pr8-e2e-security-audit-sbom` | [PR #27](https://github.com/xk2022/xk-app-littleme/pull/27) | `af6fc92` ➔ merge `87f8357` | PASS（`docs/evidence/pr8-gate1.md`；backend 195、E2E 14 步驟） | QA+SEC 雙 PASS（獨立 clone） | `MERGED` |
| **PR #9** | 部署與驗收文件（僅文件，不自動部署） | 待切 | — | — | — | — | `QUEUED` |

## `20_memory` 五點連動初始化狀態

1. **任務卡 YAML**：`20_memory/02_TASKS/active/XKS-2026-0002.yaml` — 已初始化 `stage4_multi_pr_tracking` 欄位。
2. **專案進度檔**：本檔 `20_memory/03_PROJECTS/PROJ-2026-002-little-me/stage4-pr-tracking.md` — 已建立。
3. **QA 審查報告落點**：`xk2022/xk-app-littleme` `docs/evidence/` 及各 PR 審查留言（PR #1 建置目錄 `.gitkeep` 後啟用）。
4. **每日日誌**：`20_memory/04_DAILY_LOG/2026-12-12.md` — 已同步補記 PR #1 啟動。
5. **結案／審批紀錄**：`20_memory/05_APPROVALS/` — 依 `XK-DEC-0009` R6 僅於階段驗收、結案或董事長核准點寫入（既有關聯審批單：`APR-2026-0002`）。

## 九卡對齊 Stage 1–2 補件與 Figma 高保真檔（XS-94，2026-12-12；已合入專案倉 dev：repo PR #7，Merge `bacda3b`）

- **對齊來源**：專案倉 `docs/stage1-2/`（立項評估、深化版 6+3、官網健檢、視覺提案簡報；xk-app-littleme PR #6）、總部庫 Stage 1–2 補件（本庫 PR #64）、Figma 高保真設計檔 https://www.figma.com/design/vcIyMw5KukobDyq0w7qi8l（version `2431919700273636192`）。
- **落點**：九卡正本在專案倉 `docs/architecture-and-pr-plan.md` §六（v0.3）與共用基準 `docs/stage4-card-alignment-baseline.md`（xk-app-littleme PR #7，分支 `doc/XS-94-littleme-9cards-stage1-2-align`，**已於 2026-12-12 13:40 合入 dev，Merge `bacda3b`**）。本表為進度看板，卡片內容以專案倉為準；商務金額與合約留本庫，不入專案倉。
- **統一規格**：主色 `#4C512B`、襯線標題、4:5、嚴禁 `Inter`；兩舊倉前台 6 路由＋後台 6 分頁＋穿搭預覽零遺漏；疊加新功能（`/products`、`/search`、`/account`、`/size-guide`、`/policy`）已於 2026-12-12 獲董事長核准（C2＝A）；後端 Spring Boot 4.2.x；全程標準 `--merge`。

| 卡號 | 對齊重點（一句） | 相關裁示（皆已於 2026-12-12 拍板） |
| :--: | :--- | :---: |
| PR #1 | 已合入；骨架暫用色非基準，於 PR #5 取代 | — |
| PR #2 | Schema 納入試穿紀錄、僅供搭配穿搭項、訂單來源通路、結帳冪等鍵、IG 手動單付款空白；預購欄位隔離 | C1 |
| PR #3 | JDBC 42.7.15 SCA 前置；顧客會員屬疊加、未核准僅留介面 | C2 |
| PR #4 | 4a 穿搭預覽 API／CSV／上傳；4b 重試原訂單冪等＋匯款末五碼＋IG 手動接單；4c 人工核款／退款／出貨 | C1、C2 |
| PR #5 | token 與 21 主元件逐項對齊 Figma，取代骨架暫用色，含展示模式提示列 | C5 |
| PR #6 | 前台 6 路由逐張對 Figma 12 畫面；疊加 5 頁未核准不實作；預購下單入口未裁示不出現 | C1、C2、C3 |
| PR #7 | 後台 6 分頁＋穿搭預覽對 Figma 8 畫面（242px／570px／5-8-11px）；預購到貨面板待裁示 | C1 |
| PR #8 | E2E 涵蓋 IG 手動接單與重試原訂單；視覺回歸對照 Figma | C1、C2 |
| PR #9 | 操作手冊涵蓋後台全分頁；政策頁範本屬疊加；不自動部署 | C2 |

**C1–C5 已於 2026-12-12 全數拍板**（見下節「C1–C5 裁示結果」），原【待董事長核准後執行】裁示項已結案。

## C1–C5 裁示結果（2026-12-12 董事長拍板；專案倉基準檔 §5 已同步，repo PR #14）

| 編號 | 議題 | 裁示 | 專案倉落點 |
| :-: | --- | --- | --- |
| C1 | 預購到貨與混單範圍 | **方案 A**：首期納入預購，併走 Change Request 由 OPS 重估，不自行調價；R1–R5（現貨免登入、預購強制登入、登入後才顯示預購按鈕、混單雙運費勾選、去結帳兩筆運費詢問；無發票拆分）為最終規則 | repo PR #8（Merge `3ff2b9e`） |
| C2 | 疊加新功能 5 頁 | **方案 A**：首期一次啟用（2027-01-22 PRD 凍結前完成） | repo PR #9（Merge `3efea58`）、PR #10（實作，Merge `df28b34`） |
| C3 | 路由命名與訂單查詢 | **方案 C**：全面採 PRD 路由 `/cart／/checkout／/orders/lookup`，「訂單編號＋手機／Email」雙重比對 | repo PR #11（Merge `d81f166`）、PR #13（實作，Merge `f5677a6`） |
| C4 | IG 手動接單、運送方式、運費與匯款說明文字 | **方案 A**：先依舊倉零遺漏與預設示意值推進；店主確認中（不阻擋開發；PRD 凍結前回填） | repo PR #12（Merge `e02cf95`） |
| C5 | DESIGN 偏離項 | **方案 A**：頁尾小字加深至 WCAG AA、保留後台暖白底；已過關 | repo PR #12 |

另：董事長 2026-12-12 裁示本案**持續推進**（前置條件具備即往前做，不因 12/28、1/22 等原定里程碑而擱置）。

## 專案倉 xk-app-littleme 已合入 dev 之 PR 清單（2026-12-12，皆標準雙親 `--merge`、保留分支）

| repo PR | 內容 | Head SHA | Merge SHA | 合併時間（UTC+8） |
| :-: | --- | :-: | :-: | --- |
| #4 | 九卡 PR #1 Repo 骨架 | `bfe7c0c` | `2214a36` | 10:27 |
| #5 | docs：同步 UI/UX 設計規格草稿至 main | `f45e2d0` | `da7de8e` | 11:52 |
| #6 | Stage 1–2 補件（`docs/stage1-2/`） | `117884f` | `5c8358d` | 13:40 |
| #7 | 九卡對齊 Stage 1–2 與 Figma（基準檔）XS-94 | `b463e48` | `bacda3b` | 13:40 |
| #8 | R1–R5 與 C1 裁示 XS-95 | `ddf5a27` | `3ff2b9e` | 13:40 |
| #9 | C2 裁示方案 A XS-95 | `66e6c16` | `3efea58` | 13:41 |
| #10 | **疊加新功能 5 頁實作** XS-97（`/products／/search／/account／/size-guide／/policy`） | `fd78faf` | `df28b34` | 13:52 |
| #11 | C3 裁示方案 C（PRD 路由）XS-98 | `b9164da` | `d81f166` | 14:02 |
| #12 | C4／C5 裁示與店主確認清單 XS-99 | `5821e5f` | `e02cf95` | 14:02 |
| #13 | **C3 路由＋R1–R5 現貨／預購購物規則實作** XS-101（`CHAIRMAN-APPROVED 7481a7e`；lint／tsc／build／7 項單元測試通過，桌機 1440／手機 390 互動驗證見 `docs/evidence/xs101-frontend-verification.md`） | `7481a7e` | `f5677a6` | 14:28 |
| #14 | Stage 3 規格補齊 XS-106（ARCH v0.2、Figma UI/UX 規格、GM 審查、交底檢核表；`CHAIRMAN-APPROVED`） | `70ca40e` | `b79866c` | 15:08 |
| #15 | 九卡明細優化 v0.8 XS-107（`CHAIRMAN-APPROVED 0af6978`） | `0af6978` | `0c42326` | 15:23 |
| #16 | **九卡 PR #2 基礎資料模型與 Flyway V1–V3**（QA＋SECURITY GATE 2 雙 PASS；依 [t500u]／[t503u] Stage 4 授權由 GM 主動 `--merge`，`GM-AUTHORIZED-MERGE 1049b9b`） | `1049b9b` | `7c954ee` | 15:47 |
| #17 | **九卡 PR #5 前端基礎框架與設計系統**（QA＋SECURITY GATE 2 雙 PASS；依 [t500u]／[t503u] Stage 4 授權由 GM 主動 `--merge`，`GM-AUTHORIZED-MERGE e25d6c9`） | `e25d6c9` | `3fa7592` | 16:04 |

> GM 審查 F-04 **已結案**：repo PR #10（`fd78faf`）、#13（`7481a7e`）、#14（`70ca40e`）均已補留 R3 首行格式 `Reviewer: QA+SECURITY｜<SHA>｜PASS｜GATE2 隔離` 回溯審查留言。

## Stage 3 規格補齊（XS-104 查核 → XS-106，2026-12-12；待董事長核准）

- **查核（XS-104）**：Stage 3 主幹流程已對齊，但查出 4 項缺口：架構／DB 規格過時、缺現行 UI/UX 規格、審查／交底未留痕、狀態未同步。
- **補齊 PR**：[xk-app-littleme PR #14](https://github.com/xk2022/xk-app-littleme/pull/14)（分支 `doc/XS-106-stage3-specs-and-status-sync` → `dev`，Head `70ca40e`，**已於 15:08 標準雙親 `--merge` 合入 `dev`，Merge `b79866c`**）。
- **內容**：`architecture-and-db-spec.md` v0.2（C1＝A 預購與 R1–R5、表名對齊 PRD §七、四共通欄位、PR #2 欄位）、新增 `ui-ux-figma-spec.md`（現行有效；舊 `ui-ux-design-spec.md` 標廢止）、新增 `stage3-gm-prd-review.md`（GM 審查，有條件通過）與 `developer-handoff-checklist.md`、`AGENTS.md` §二改為 Stage 4 進行中、基準檔 v0.6 與 `docs/stage1-2/` 同步 C1–C5 已拍板。
- **進度**：PR #14 已合併 → PR #10／#13／#14 GATE 2 留痕已補 → DEVELOPER 交底檢核已完成（見 repo PR #16 描述）→ 九卡 PR #2 已合入 `dev`（見下節）。

## 九卡 PR #2 基礎資料模型與 Flyway migration（2026-12-12 15:47 UTC+8 合入 dev）

- **PR**：[xk-app-littleme PR #16](https://github.com/xk2022/xk-app-littleme/pull/16)（`feat/XKS-2026-0002-pr2-db-schema-flyway` → `dev`；Head `1049b9b`；Merge `7c954ee`，parents＝`0c42326`＋`1049b9b`；來源分支保留；Merge tree＝Head tree）。
- **授權**：董事長 [t500u]／[t503u] Stage 4 主動合併 `dev` 授權；QA、SECURITY 以 R3 首行格式各留 GATE 2 PASS，GM 留 `GM-AUTHORIZED-MERGE 1049b9b` 後以 `gh pr merge --merge --match-head-commit` 合併（未用 Squash／Rebase／刪分支）。
- **內容**：Flyway `V1__catalog_and_inventory`（10 表）、`V2__orders_payment_fulfillment`（8 表）、`V3__members_system_audit`（3 表＋會員 FK）；`BaseEntity`（新倉 PR #2 範圍）＋21 Entity／21 Repository；R1／R2 CHECK、R4／R5 觸發器、只增不改觸發器、分批出貨上限觸發器；`ddl-auto: validate`、`clean-disabled`。
- **GATE 1**：`mvn -B verify` exit 0，48 測試 0 失敗（Flyway 5、約束／觸發器 34、Repository 8、Health 1）；OpenJDK 21.0.13.1、Spring Boot 4.2.0、Flyway 12.11.0、內嵌 PostgreSQL 17.12。測試抓到並修正 R4 觸發器 NULL 比較缺陷。
- **Q-A4 定案**：舊 `ig_order` DRAFT／CONFIRMED → `PENDING_PAYMENT`（以 `inventory_confirmed_at` 區分未／已確認扣庫）、CANCELLED → `CANCELLED`；`payment_status` NULL → `payment_state` NULL（付款狀態空白）、UNPAID／PAID 同名、TEST_ONLY 僅 DEMO；揀貨欄位延至 PR #4c 增量 migration。
- **SECURITY 補審（ARCH v0.2 新增表）**：`checkout_groups`／`shipment_items`／`preorder_batches`／`product_fit_records` 皆無個資、PASS；後續追蹤 S-01（PR #4b：`*_enc` AES-GCM＋HMAC 雜湊）、S-02（PR #3：密碼雜湊演算法與後台帳號 FK）、S-03（PR #9：DB 帳號非 owner、`audit_logs.ip` 保存期限）。
- **下一張卡**：九卡 PR #3（認證與權限骨架；前置 `SEC-F01` JDBC SCA 已維持 `42.7.15`）。

## 九卡 PR #5 前端基礎框架與設計系統（2026-12-12 16:04 UTC+8 合入 dev）

- **PR**：[xk-app-littleme PR #17](https://github.com/xk2022/xk-app-littleme/pull/17)（`feat/XKS-2026-0002-pr5-frontend-design-system` → `dev`；Head `e25d6c9`；Merge `3fa7592`，parents＝`7c954ee`＋`e25d6c9`；Merge tree＝預期合併 tree；來源分支保留）。
- **授權**：董事長 [t500u]／[t503u]；QA、SECURITY 以 R3 首行各留 GATE 2 PASS（獨立乾淨 clone 重跑），GM 留 `GM-AUTHORIZED-MERGE e25d6c9` 後 `gh pr merge --merge --match-head-commit`（未 Squash／Rebase／刪分支）。
- **內容**：Figma 15 色＋占位色 token、字級、商城 0px／後台 5·8·11px 圓角、4:5；`components/ui/` 14 類元件；`StorefrontShell`（DemoModeBar S-09＋SiteHeader／SiteFooter S-07）與後台 `AdminShell`（242px）；`lib/api/` 統一 fetch client（四欄位 `ApiResponse<T>`、`ApiError`、timeout、Auth 注入點、`NEXT_PUBLIC_API_BASE_URL`）；Metadata／JSON-LD 輔助、字串集中。
- **GATE 1**：storefront lint 0／typecheck 0／test 46 pass（含既有 R1–R5 7 項）／build OK；admin lint 0／build OK；PR #10／#13 路由 200、舊路由 308 照常；WCAG AA 自動測試全過（頁尾 10.91:1）。
- **規格偏離**：派工單色票（#FAF8F5／霧玫瑰焦糖、圓角、陰影）屬已廢止 `ui-ux-design-spec.md`，依現行 `ui-ux-figma-spec.md`＋Figma 實作；Mobile Bottom Nav Figma 未繪製，不自創。
- **邊界**：僅 `frontend/` 與 `docs/evidence/pr5-gate1.md`；未動 `backend/`（與 PR #3 零衝突）；無新套件、未部署、零費用、零敏資。
- **下一步**：前端線 F → 九卡 PR #6（核心使用者流程前台，Mock 依 PR #4 契約）。
| #19 | **九卡 PR #6 前台商城頁面與購物互動**（QA＋SECURITY GATE 2 雙 PASS；依 [t500u]／[t503u] Stage 4 授權由 GM 主動 `--merge`，`GM-AUTHORIZED-MERGE 46a917c`） | `46a917c` | `4792c5b` | 16:16 |
| #18 | **九卡 PR #3 認證與權限骨架**（董事長 t504s2036 核准 pgJDBC 42.7.15 風險接受單；QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE 58e6dbd`） | `58e6dbd` | `4a28a96` | 16:26 |
| #20 | **九卡 PR #4a 商品、規格、尺寸表、試穿紀錄、預購批號、庫存與 Lookbook 核心 API**（QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE 006cae0`） | `006cae0` | `cc1242f` | 16:46 |
| #21 | **九卡 PR #4b 購物車檢核、結帳建單 R1–R5、訂單查詢、匯款回報與 S-01 欄位加密**（QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE 6d0cd3d`） | `6d0cd3d` | `6282c9f` | 17:15 |
| #22 | **九卡 PR #4c 出貨、取消／逾期釋放、退款、IG 手動單、預購到貨入庫與商店設定 API**（QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE 184af7b`） | `184af7b` | `6f9b404` | 17:37 |
| #23 | **九卡 PR #6b 前台購物車、R1–R5 混單結帳、訪客／會員查單與匯款回報 UI**（QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE 1f8e3c1`） | `1f8e3c1` | `796749e` | 17:54 |
| #24 | **契約補丁 PR #4d 公開商品 API 補齊數值 `variantId` 並接通前台 `storefront.ts`**（QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE 013a3a8`） | `013a3a8` | `3069157` | 18:02 |
| #25 | **九卡 PR #7 管理後台 UI（`frontend/admin`）**（QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE 37d6547`） | `37d6547` | `868adf3` | 18:25 |
| #26 | **契約補丁 PR #4e 後台契約缺口 G1–G4 後端端點／欄位補齊並接通 `frontend/admin`**（QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE 19ec938`） | `19ec938` | `3d73e1a` | 18:41 |
| #27 | **九卡 PR #8 E2E 全鏈路整合、安全稽核補強、SBOM 與 OpenAPI 契約**（QA＋SECURITY GATE 2 雙 PASS；`GM-AUTHORIZED-MERGE af6fc92`） | `af6fc92` | `87f8357` | 19:09 |

## SCA 例外追蹤

- **SCA-EX-001**（`docs/security/sca-exceptions.md`）：pgJDBC 42.7.15 內嵌 SCRAM 3.2 → GHSA-p9jg-fcr6-3mhf／CVE-2026-53712 HIGH；董事長 2026-12-12 卡片 t504s2036 核准。補償：正式環境 `sslmode=verify-full`＋`channelBinding=require`、DB 憑證限 RSA／ECDSA、私有網段、驅動迴歸測試；**pgJDBC 42.7.16（或內嵌 SCRAM ≥ 3.2.1／3.3）釋出後 14 天內升版**並重跑 SCA 閘門；第二套掃描器與 SBOM 待 PR #8。

## 九卡 PR #4a 商品／庫存／Lookbook 核心 API（2026-12-12 16:46 UTC+8 合入 dev）

- **PR**：[xk-app-littleme #20](https://github.com/xk2022/xk-app-littleme/pull/20)｜Head `006cae0`｜Merge `cc1242f`（parents＝`4a28a96`、`006cae0`，雙親 `--merge`，保留遠端分支）
- **端點**：公開 `GET /api/v1/public/products`（分類／現貨／預購／關鍵字／顏色／尺寸／價格篩選、排序、分頁標頭）、`/products/{slug}`（R3 匿名 preorderPurchasable=false）、`/lookbooks`、`/lookbooks/{slug}`（可售 vs 僅供搭配）；後台商品／圖片／規格／預購設定／試穿紀錄／尺寸表／預購批號／Lookbook CRUD（軟刪除）＋ `POST/GET /api/v1/admin/inventory/movements`（原子條件式更新防負庫存與超賣、只增不改異動帳＋稽核）
- **Flyway V5**：products.category 可空分類代碼（Q-A1 未凍結不建表）＋ p_manage_catalog／p_manage_inventory 授 OWNER／STAFF
- **驗證**：獨立乾淨 clone `mvn -B verify` 114／0／0／0（新增 17，含 12 執行緒併發扣減）；gitleaks no leaks；pom 未變更
- **既有修正**：ProductVariant @SQLDelete 補版本條件（PR #2 潛在缺陷，規格軟刪除首次使用時發現）
- **後續**：子卡 4a-2（盤點差異／缺貨 CSV、圖片上傳）、4b（建單）、4c（會員訂單／預購到貨）；公開端點限流列 PR #8

## 九卡 PR #4b 結帳建單／匯款回報／S-01 加密（2026-12-12 17:15 UTC+8 合入 dev）

- **PR**：[xk-app-littleme #21](https://github.com/xk2022/xk-app-littleme/pull/21)｜Head `6d0cd3d`｜Merge `6282c9f`（parents＝`cc1242f`、`6d0cd3d`，雙親 `--merge`，保留遠端分支）
- **端點**：`POST /api/v1/public/cart/quote`（後端計價、現貨／預購各一筆運費）、`/public/orders`（R1 現貨，冪等＋原子預留）、`/member/checkouts`（R2／R4／R5 混單；不同意拆單 409 不建單、同意兩張單兩筆運費）、`/public/orders/lookup`（C3 一致錯誤＋限流）、`/member/orders[/{orderNo}]`（防 IDOR）、匯款回報 public／member（末五碼）、後台 `/admin/orders`、`/admin/payment-reports`、`confirm-payment`／`reject-payment`（p_manage_orders）
- **Flyway V6**：買家 PII 密文＋盲索引欄、查單雜湊、匯款回報補欄與有效回報唯一索引、p_manage_orders 授 OWNER／STAFF
- **S-01（SEC-03）**：AES-256-GCM＋HMAC-SHA256 盲索引，JDK 內建、零新相依；金鑰只走環境變數、缺漏 fail fast；DB 僅存遮罩姓名與密文
- **驗證**：獨立乾淨 clone `mvn -B verify` 149／0／0／0（新增 35，含併發超賣、IDOR、防列舉、401／403）；gitleaks no leaks；pom 未變更
- **後續**：4c（IG 手動訂單、取消／逾期釋放、出貨、退款、設定 API）、PR #8（共用限流、XFF、日誌遮罩、金鑰輪替、OpenAPI）、PR #6b 前台串接；運費與付款期限金額待店主於後台設定

## 九卡 PR #4c 出貨／取消／退款／IG 手動單／預購到貨／商店設定（2026-12-12 17:37 UTC+8 合入 dev）

- **PR**：[xk-app-littleme #22](https://github.com/xk2022/xk-app-littleme/pull/22)｜Head `184af7b`｜Merge `6f9b404`（parents＝`6282c9f`、`184af7b`，雙親 `--merge`，保留遠端分支）
- **端點**：取消 `/admin/orders/{id}/cancel`、`/member/orders/{orderNo}/cancel`、逾期 `/admin/orders/release-overdue`；出貨 `/admin/orders/{id}/shipments`、`/admin/shipments/{id}/status`、`complete`、`ready-to-ship`；退款 `/admin/orders/{id}/refunds`、`/admin/refunds/{id}/complete`（OWNER）；IG `/admin/manual-orders`（confirm-stock／cancel-restore）；到貨 `/admin/preorder-batches/{id}/arrival`；設定 `/public/store-settings`、`/admin/settings/*`（OWNER）
- **Flyway V7**：shipments 狀態、refund_items、退款防超付觸發器、預購防重複轉入欄、兩個 OWNER 專屬權限
- **驗證**：獨立乾淨 clone `mvn -B verify` 170／0／0／0（新增 21，含 8 執行緒併發取消、6 執行緒併發退款、DB 無明文 PII）；gitleaks no leaks；pom 未變更
- **後續**：PR #7（IG 收款與出貨、多批號預購配貨、後台頁面）、PR #8（匯款帳號設定、逾期排程啟用、限流／日誌遮罩、OpenAPI）、4a-2

## 九卡 PR #6b 前台購物車／R1–R5 混單結帳／查單／匯款回報 UI（2026-12-12 17:54 UTC+8 合入 dev）

- **PR**：[xk-app-littleme PR #23](https://github.com/xk2022/xk-app-littleme/pull/23)，Head `1f8e3c1`，Merge `796749e`（parents `6f9b404`＋`1f8e3c1`，來源分支保留）
- **內容**：`lib/api/commerce.ts` 13 支端點對齊 PR #3／#4b／#4c；`/cart` 後端試算兩批運費、免運進度、R3 登入返回、R4／R5；`/checkout` 4 欄＋條款＋拆單確認＋冪等鍵＋一次性查詢碼；`/orders/lookup` 兩種查單＋404 防列舉＋429；`/account/orders` 列表／明細／匯款回報／取消
- **驗證**：獨立乾淨 clone storefront lint／typecheck／build OK、test 92／92（新增 30）；admin lint／build OK；gitleaks no leaks；npm audit 0；package.json 未變更
- **契約缺口**：公開 `VariantView` 未回數值 `variantId` → 需後端小卡補欄位才能真實端到端結帳（前端已預留通道）

## 契約補丁 PR #4d 公開商品 API 補齊數值 variantId 並接通前台 storefront.ts（2026-12-12 18:02 UTC+8 合入 dev）

- **PR**：[xk-app-littleme PR #24](https://github.com/xk2022/xk-app-littleme/pull/24)，Head `013a3a8`，Merge `3069157`（parents `796749e`＋`013a3a8`，來源分支保留）
- **內容**：公開商品詳情 `variants[].variantId`（Long＝`product_variants.id`），既有 `sku` 與欄位保留；前台 `storefront.ts` api 模式映射至 `ProductVariant.variantId`，缺失或非法值安全忽略為 undefined
- **驗證**：獨立乾淨 clone `mvn -B verify` 172／172（新增 2：以公開詳情 variantId 試算 200、訪客建單 201）；storefront lint／typecheck／build OK、test 94／94（新增 2）；gitleaks no leaks；npm audit 0；pom／package 檔／Flyway 未變更

## 九卡 PR #7 管理後台 UI（2026-12-12 18:25 UTC+8 合入 dev）

- **PR**：[xk-app-littleme PR #25](https://github.com/xk2022/xk-app-littleme/pull/25)，Head `37d6547`，Merge `868adf3`（parents `3069157`＋`37d6547`，來源分支保留）
- **內容**：React 19＋Vite 7 後台 9 條路由（`/login`、`/`、`/products`、`/inventory`、`/lookbook`、`/orders`、`/orders/:id`、`/ig-orders`、`/settings`）；38 支 `/api/v1/admin/**` 端點型別逐欄對齊 DTO；Token 僅分頁 sessionStorage、自動換發、登出完整清除；側欄依 `p_*` 權限
- **驗證**：獨立乾淨 clone admin lint／typecheck／build OK、Vitest 141／141；storefront build OK、94／94；gitleaks no leaks；npm audit 0；backend、storefront 0 檔
- **後端契約缺口（呈報）**：G1 `OrderLineView` 缺 `orderItemId`；G2 訂單列表無 `keyword`；G3 無全規格庫存／總覽端點；G4 無 IG 單篩選與 `inventoryConfirmed` → 建議後端小卡 PR #4e

## 契約補丁 PR #4e 後台契約缺口 G1–G4 補齊並接通 frontend/admin（2026-12-12 18:41 UTC+8 合入 dev）

- **PR**：[xk-app-littleme PR #26](https://github.com/xk2022/xk-app-littleme/pull/26)，Head `19ec938`，Merge `3d73e1a`（parents `868adf3`＋`19ec938`，來源分支保留）
- **內容**：G1 後台訂單明細 `orderItemId`（僅後台回應，前台／會員／訪客不含）→ 後台分批出貨與逐品項退款回補；G2／G4 訂單列表 `keyword`（訂單編號；Email／手機僅盲索引精準比對）與 `source` 篩選、詳情 `inventoryConfirmed`；G3 `GET /admin/dashboard/summary` 與 `GET /admin/inventory/variants`（分頁＋低庫存／關鍵字／預購批號），總覽與庫存改直呼、移除前 100 款降級
- **驗證**：獨立乾淨 clone `mvn -B verify` 185／185（既有 172 零回歸＋新增 13）；admin lint／typecheck／build OK、Vitest 152／152（基準 141：移除 1 個被取代之測試、其餘改寫／新增）；gitleaks（git＋dir）no leaks；npm audit 0；storefront、Flyway V1–V7、pom／package 檔 0 變更
- **後續**：PR #8 整合／E2E 與安全稽核（含手機／Email 精準搜尋稽核與限流評估、G6 Refresh Token HttpOnly Cookie、商品照片／尺寸表／試穿紀錄管理畫面、Figma 視覺回歸）

## 九卡 PR #8 E2E 全鏈路整合、安全稽核補強、SBOM 與 OpenAPI 契約（2026-12-12 19:09 UTC+8 合入 dev）

- **PR**：[xk-app-littleme PR #27](https://github.com/xk2022/xk-app-littleme/pull/27)，Head `af6fc92`，Merge `87f8357`（parents `3d73e1a`＋`af6fc92`，來源分支保留）
- **內容**：`tests/e2e` 黑箱全鏈路 14 步驟（variantId → R1–R5 試算 → 訪客／會員下單 → 查單防列舉＋末五碼 → 後台 RBAC → 總覽／全規格庫存 → 核帳 → 逐品項分批出貨 → 退款逐品項回補（超退擋下）→ IG 手動單扣庫 → 設定更新）＋後端 `FullChainE2ETest`；安全標頭與日誌遮罩測試；後台 keyword 搜尋稽核＋限流；`docs/security/pr8-security-audit.md`（G6、OWASP Top 10 2021、SCA-EX-001）；CycloneDX SBOM `docs/security/sbom/`；`docs/api/openapi.yaml`（66 路徑／84 操作）＋契約測試
- **驗證**：獨立乾淨 clone backend 195／195（既有 185＋新增 10）、storefront 94／94、admin 152／152、E2E SUITE PASS；gitleaks no leaks；npm audit 0；OSV 未核准 HIGH／CRITICAL 0（僅 SCA-EX-001；pgJDBC 上游仍 42.7.15）；Flyway、pom／package、SecurityConfig、frontend 0 變更
- **後續**：PR #9 部署與驗收文件（含 Dependency-Check、共享限流）；Stage 5 G6 HttpOnly Cookie／CSP／HSTS 待核准；商品照片／尺寸表／試穿紀錄畫面、Figma 視覺回歸延續
