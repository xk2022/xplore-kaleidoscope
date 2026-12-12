# Little Me（XKS-2026-0002）Stage 4 九卡拆卡進度與五點連動追蹤表

- **初始化時間**：2026-12-12 10:12 (Asia/Taipei)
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

## 九卡對齊 Stage 1–2 補件與 Figma 高保真檔（XS-94，2026-12-12；【待董事長核准後生效】）

- **對齊來源**：專案倉 `docs/stage1-2/`（立項評估、深化版 6+3、官網健檢、視覺提案簡報；xk-app-littleme PR #6）、總部庫 Stage 1–2 補件（本庫 PR #64）、Figma 高保真設計檔 https://www.figma.com/design/vcIyMw5KukobDyq0w7qi8l（version `2431919700273636192`）。
- **落點**：九卡正本在專案倉 `docs/architecture-and-pr-plan.md` §六（v0.3）與共用基準 `docs/stage4-card-alignment-baseline.md`（xk-app-littleme PR #7，分支 `doc/XS-94-littleme-9cards-stage1-2-align`，**未合併**）。本表為進度看板，卡片內容以專案倉為準；商務金額與合約留本庫，不入專案倉。
- **統一規格**：主色 `#4C512B`、襯線標題、4:5、嚴禁 `Inter`；兩舊倉前台 6 路由＋後台 6 分頁＋穿搭預覽零遺漏；疊加新功能（`/products`、`/search`、`/account`、`/size-guide`、`/policy`）須待董事長核准；後端 Spring Boot 4.2.x；全程標準 `--merge`。

| 卡號 | 對齊重點（一句） | 待裁示 |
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

**【待董事長核准後執行】裁示項**：C1 預購到貨（與 PRD §5.2／AGENTS.md「預購不移植」衝突；建議 A 納入＋Change Request，最遲 2027-01-22）；C2 疊加 5 頁啟動時機（建議 A 2027-01-22 前一次核准）；C3 路由命名；C4 店主待確認項；C5 DESIGN 偏離項。詳見專案倉基準檔 §5。
