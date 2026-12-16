# 2026-12-11 開發派工流程治理裁示（Stage 3+ 必經 DEVELOPER_AGENT 交底）

- **決議編號**：`DEC-2026-1211-01`
- **日期**：2026-12-11（Asia/Taipei）
- **裁示者**：董事長 陳祿元
- **執行與維護**：XK SYSTEM 總經理（策衡 Marcus｜XK SYSTEM 總經理）、工程開發部（`DEVELOPER_AGENT`）
- **狀態**：`CONFIRMED`（即日起強制生效）
- **關聯規範**：`XK-DOC-0046`（分支與合併）、`XK-DOC-0048`（固定首層目錄結構）、`XK-DOC-0056`（Codex 任務單）、`XK-ORG-001`／`XK-ORG-002`、`LL-2026-002`

---

## 一、 強制派工鐵律

1. **禁止略過工程開發部**：未來所有 **Stage 3 及以上**之程式開發派工，**禁止總經理（策衡 Marcus｜XK SYSTEM 總經理）直接略過工程開發部（`DEVELOPER_AGENT`）向 Codex 或任何外部代理派工**。
2. **必經 `DEVELOPER_AGENT` 接收與交底**：所有開發任務必須先由 `DEVELOPER_AGENT` 接收完整技術規格與公司工程規範，完成「交底與派工包檢核」後，始得轉派 Codex（`Default environment`）或其他外部開發代理執行。
3. **固定首層目錄結構強制納入（`XK-DOC-0048`）**：凡新建或改版專案之程式分支（`LP`、`CORP`、`BRAND`、`SHOP`、`APP`），`DEVELOPER_AGENT` 交底包與目標 Repo 之 `AGENTS.md` **必須明載八項不可變首層目錄**：
   - `README.md`
   - `AGENTS.md`
   - `.github/workflows/`（未啟用 CI/CD 時保留 `.gitkeep`，嚴禁未授權新增 workflow 檔）
   - `docs/`
   - `frontend/`（含 `package.json`、`src/`、`public/`；純前端保留 `frontend/index.html`）
   - `backend/`（未啟用時保留 `.gitkeep`）
   - `infrastructure/`（未啟用時保留 `.gitkeep`）
   - `tests/e2e/`（未啟用時保留 `.gitkeep`）
4. **同步適用規則**：派工包同時須明載 `XK-DOC-0046`（僅標準 Merge Commit `--merge`，禁用 Squash Merge／Rebase）、`XK-DOC-0023` 資安方案 B（零憑證、零個資、零華威／遠雄資料），以及獨立 QA（GATE 2）驗收門檻。

---

## 二、 適用範圍與追蹤

- 適用專案：自 2026-12-11 起所有進行中及新建專案（包含 `XKS-2026-0001` 永盛精密 Stage 3C 補救與 `XKS-2026-0002` Little Me 後續 Stage 3）。
- 同步更新文件：`11_templates/codex-task.md`（`XK-DOC-0056` v1.5）、`20_memory/01_COMPANY/lessons-learned.md`（`LL-2026-002`）。

---

> **後續補充（2026-12-11）**：詳 [`DEC-2026-1211-04`](2026-12-11-developer-codex-direct-authority.md)（Codex 直連與拆卡發送權限專屬授權 DEVELOPER、GM 轉覆核）。

> **後續補充（2026-12-11 晚間，`DEC-2026-1211-06`／R4／R5）**：第 3 項「八項不可變首層目錄」改依 `XK-DOC-0048` v1.3 的**專案類型目錄適用表**：APP／SHOP 八項必備（其中 `.github/workflows/` 於骨架階段為選配，不擅自新增 workflow 檔、不為 CLI 補開 `workflow` scope）；LP／CORP／BRAND 不適用目錄可於 README 標 N/A；共用庫依 `XK-DOC-0071`；純文件倉不適用。必經 `DEVELOPER_AGENT` 交底之鐵律不變。
