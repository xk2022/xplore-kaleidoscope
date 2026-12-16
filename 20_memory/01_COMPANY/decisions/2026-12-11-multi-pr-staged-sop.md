# 2026-12-11 多 PR 階段性開發拆卡原則正式入庫為全公司標準 SOP 裁示

- **決議編號**：`DEC-2026-1211-05`
- **日期**：2026-12-11（Asia/Taipei）
- **裁示者**：董事長 陳祿元（逐項拍板，工單 `XS-59`）
- **執行與維護**：工程開發部（`DEVELOPER_AGENT`）拆卡與執行；XK SYSTEM 總經理（策衡 Marcus｜XK SYSTEM 總經理）覆核；總經理幕僚（治理文書）入庫
- **狀態**：`APPROVED`（董事長正式核准入庫，即日起為全公司標準 SOP）
- **適用範圍**：`Little Me`（`XKS-2026-0002`／`PROJ-2026-002-little-me`）及後續所有 XK SYSTEM 專案之 Stage 3 以上程式開發
- **關聯決議**：`DEC-2026-1211-01`（Stage 3+ 派工必經 `DEVELOPER_AGENT` 交底）、`DEC-2026-1211-04`（Codex 專屬授權 `DEVELOPER`、GM 轉覆核）
- **關聯規範**：`XK-DOC-0046`（分支與合併：僅標準 Merge Commit）、`XK-DOC-0048`（固定首層目錄結構與 `AGENTS.md`）、`XK-DOC-0056`（Codex 任務單）、`XK-DOC-0023` 方案 B、`LL-2026-002`

---

## 一、 拍板條文

1. 董事長核准「多 PR 階段性開發拆卡原則（9 張功能邊界標準卡＋`20_memory` 五點連動）」**正式入庫為 XK SYSTEM 全公司標準 SOP**，適用 Little Me 與後續所有專案。
2. 拆卡基準為**功能／架構邊界**與**可獨立驗收**，**非固定時間或固定行數**；不得將整案壓成單一巨型 PR。
3. 拆卡、交底包產出與派工由工程開發部 `DEVELOPER`／`DEVELOPER_AGENT` 負責，並依 `DEC-2026-1211-04` 執行；總經理（策衡 Marcus｜XK SYSTEM 總經理）負責覆核。

---

## 二、 9 張標準階段卡（功能／架構邊界）

| 卡號 | 標準階段卡 | 邊界說明 |
| :--: | :-- | :-- |
| PR #1 | Repo 骨架與 CI/CD | 建立 `XK-DOC-0048` 八項固定首層目錄（含 `.gitkeep`）、`README.md`、`AGENTS.md` 與 CI 設定 |
| PR #2 | 基礎資料模型與 DB Migration | 核心資料表與 Flyway migration 腳本 |
| PR #3 | 認證與權限骨架 | 登入、身分驗證與角色權限基礎 |
| PR #4 | 核心領域 API | 核心業務領域之後端 API（DTO、Service 分層、單元測試） |
| PR #5 | 前端基礎框架與設計系統 | 前端框架、Layout、RWD 與共用元件／樣式 |
| PR #6 | 核心使用者流程前台 | 面向使用者之核心流程頁面與 API 串接 |
| PR #7 | 管理後台與設定 | 營運／管理後台功能與系統設定 |
| PR #8 | 整合／E2E 測試與安全稽核 | 前後端整合、E2E 測試、資安檢核與獨立 QA（GATE 2） |
| PR #9 | 部署與驗收文件 | 部署設定、驗收佐證、操作與交接文件 |

- 實際專案**可依範圍增減或細分**卡片（例如後端依領域拆為多張子卡），但**不得把整案壓成單一巨型 PR**，亦不得跳過 PR #1 骨架卡直接派工。
- 每張卡須有明確範圍邊界、前置相依與驗收標準，並可獨立送審。

---

## 三、 每張 PR 必守規範

1. **`XK-DOC-0046`**：一律以標準 two-parent Merge Commit（`--merge`）合入 `dev`，**禁用 Squash Merge／Rebase**，保留可見合併路線。
2. **`XK-DOC-0048`**：維持八項固定首層目錄結構，並於目標 Repo 之 `AGENTS.md` 明載公司開發規範。
3. **`XK-DOC-0023` 方案 B**：零憑證、零個資、零華威／遠雄資料。
4. **獨立驗收**：每張 PR 須經獨立 QA（GATE 2）審查，開發者不自驗。

---

## 四、 `20_memory` 五點連動

每張 PR 之開立、審查、退修與合併，須同步連動下列五處紀錄：

| 節點 | 紀錄位置 | 連動內容 |
| :--: | :-- | :-- |
| 1 | **任務卡 YAML**（`20_memory/02_TASKS/active/<XKS-ID>.yaml`） | 逐卡記錄 PR 編號、分支、PR 連結、commit SHA、QA 判定與合併狀態 |
| 2 | **專案進度檔**（`20_memory/03_PROJECTS/<PROJ-ID>/`） | 該案拆卡表與整體進度 |
| 3 | **QA 審查報告**（專案 Repo `docs/evidence/` 或 PR 審查紀錄） | 每張 PR 之實測輸出與獨立 QA 判定 |
| 4 | **每日日誌**（`20_memory/04_DAILY_LOG/YYYY-MM-DD.md`） | 當日 PR 開立、退修與合併事件 |
| 5 | **結案／審批紀錄**（`20_memory/05_APPROVALS/`） | 階段驗收、結案與董事長審批結果 |

---

## 五、 權責

- **工程開發部 `DEVELOPER`／`DEVELOPER_AGENT`**：負責拆卡、產出各卡交底包（含 `XK-DOC-0048` 八項首層目錄與 `XK-DOC-0056` 檢核），並依 `DEC-2026-1211-04` 直接發送 Codex 開發任務。
- **總經理（策衡 Marcus｜XK SYSTEM 總經理）**：覆核拆卡、交底包與交付，不代送 Codex 任務。
- **品保／資安**：獨立審查（GATE 2），不使用 Codex。

---

## 六、 同步更新文件

- `xplore-kaleidoscope`：`20_memory/04_DAILY_LOG/2026-12-11.md` 補記本決議。
- `company-brain-docs`：`02_ORGANIZATION/ORG_AND_RACI.md`、`01_EXECUTIVE/GM_ROUTING_MANUAL.md`、`02_ORGANIZATION/prompts/DEVELOPER_AGENT.md` 補入本 SOP 引用。

---

## 七、 不變事項

- `DEC-2026-1211-01`（嚴禁 GM 略過 `DEVELOPER_AGENT`）與 `DEC-2026-1211-04`（Codex 僅 `DEVELOPER` 可用）維持有效。
- 合併 `main`、UAT 與 Production 發布仍須董事長正式核准。
- 資安（`XK-DOC-0023` 方案 B）：本檔零憑證、零底價、零姓名以外個資、零華威／遠雄資料。

---

## 八、 補充：適用邊界與 Stage 3 順序（2026-12-11 晚間董事長拍板 R2／R6；`DEC-2026-1211-06`）

**R6 適用邊界**（以下為對本 SOP 的補明，不改變前述 9 卡標準）：

1. **單一功能小修補可單 PR**：範圍明確、單一功能邊界的小修補不強制拆 9 卡，可單 PR 並仍遵守兩親 `--merge` 與獨立 QA。
2. **hotfix 與 doc 走原路徑**：`hotfix/*` 依 `XK-DOC-0046` §2 緊急修正路徑；`doc/*` 文件 PR 走文件路徑，皆不套用 9 卡拆分。
3. **PR #1／#9 不自動建 CI 或部署**：PR #1（Repo 骨架）的 CI/CD 字樣僅指骨架選配，`.github/workflows/` 於骨架階段為選配（R4），真正 CI 經授權後由 `ci/*` 加入；PR #9（部署與驗收文件）僅產出文件，**不自動觸發任何部署**，部署仍須對應環境的當次人工核准。
4. **`05_APPROVALS` 僅於階段驗收／核准點寫入**：五點連動中的節點 5 不必每卡寫入；僅在階段驗收、結案或董事長核准點寫入簽核紀錄。

**R2 Stage 3 順序（1 → 2 → 3）**：① 先開專案倉（Little Me 沿用既有 `xk-shop-little-me`）→ ② 技術規格（PRD／架構／API／DB）移入專案倉 `docs/`，總部庫僅留索引、不雙頭維護；商務報價、毛利核算、合約與審批單留總部庫 → ③ 工程師對著真實 repo 拆卡。

> 正式條文依 PR 合併後之 `XK-DEC-0009` 與 `XK-DOC-0046` v1.12 為準（兩邊並記）。
