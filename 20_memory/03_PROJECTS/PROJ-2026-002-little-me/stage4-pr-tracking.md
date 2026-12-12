# Little Me（XKS-2026-0002）Stage 4 九卡拆卡進度與五點連動追蹤表

- **初始化時間**：2026-12-12 10:12 (Asia/Taipei)
- **最後更新**：2026-12-12 14:50 (Asia/Taipei)｜XS-106
- **專案倉**：`https://github.com/xk2022/xk-app-littleme`（基準分支：`dev`；標準雙親 `--merge`，禁 Squash/Rebase）
- **開發主責**：`DEVELOPER_AGENT`（Codex Cloud `Default environment` via `gpt-relay`）
- **審查角色**：`QA_AGENT` ＋ `SECURITY_AGENT`（GATE 2 獨立雙審）➔ 董事長 `CHAIRMAN-APPROVED <SHA>`

## 九卡 SOP 追蹤看板

| 卡號 | 任務範圍 | 工作分支 | PR 連結 | Head SHA | GATE 1 自測 | GATE 2 審查 | 狀態 |
| :--: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **PR #1** | Repo 骨架（XK-DOC-0048 八項，CI 選配） | `feat/XKS-2026-0002-pr1-repo-skeleton` | [PR #4](https://github.com/xk2022/xk-app-littleme/pull/4) | `bfe7c0c` ➔ merge `2214a36` | PASS（`docs/evidence/pr1-gate1.md`） | QA+SEC 雙 PASS（核准：`2026-12-12T10:27:50+08:00`） | `MERGED` |
| **PR #2** | 基礎資料模型與 DB Migration | 待切 | — | — | — | — | `QUEUED` |
| **PR #3** | 認證與權限骨架（前置：`SEC-F01` JDBC SCA） | 待切 | — | — | — | — | `QUEUED` |
| **PR #4** | 核心領域 API | 待切 | — | — | — | — | `QUEUED` |
| **PR #5** | 前端基礎框架與設計系統 | 待切 | — | — | — | — | `QUEUED` |
| **PR #6** | 核心使用者流程前台 | 待切 | — | — | — | — | `QUEUED` |
| **PR #7** | 管理後台與設定 | 待切 | — | — | — | — | `QUEUED` |
| **PR #8** | 整合／E2E 測試與安全稽核 | 待切 | — | — | — | — | `QUEUED` |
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

> 注意（GM 審查 F-04）：repo PR #10、#13 之 PR 留言僅見董事長核准，**未見 R3 首行格式之 QA／SECURITY GATE 2 獨立審查留痕**；九卡 PR #2 啟動前須補。

## Stage 3 規格補齊（XS-104 查核 → XS-106，2026-12-12；待董事長核准）

- **查核（XS-104）**：Stage 3 主幹流程已對齊，但查出 4 項缺口：架構／DB 規格過時、缺現行 UI/UX 規格、審查／交底未留痕、狀態未同步。
- **補齊 PR**：[xk-app-littleme PR #14](https://github.com/xk2022/xk-app-littleme/pull/14)（分支 `doc/XS-106-stage3-specs-and-status-sync` → `dev`，Head `e313442`，**未合併，待 GATE 2 與董事長核准**；合併須標準雙親 `--merge`）。
- **內容**：`architecture-and-db-spec.md` v0.2（C1＝A 預購與 R1–R5、表名對齊 PRD §七、四共通欄位、PR #2 欄位）、新增 `ui-ux-figma-spec.md`（現行有效；舊 `ui-ux-design-spec.md` 標廢止）、新增 `stage3-gm-prd-review.md`（GM 審查，有條件通過）與 `developer-handoff-checklist.md`、`AGENTS.md` §二改為 Stage 4 進行中、基準檔 v0.6 與 `docs/stage1-2/` 同步 C1–C5 已拍板。
- **下一步**：PR #14 核准合併 → 補 repo PR #10／#13 GATE 2 留痕 → DEVELOPER 交底檢核 → 啟動九卡 PR #2（基礎資料模型與 Flyway migration）。
