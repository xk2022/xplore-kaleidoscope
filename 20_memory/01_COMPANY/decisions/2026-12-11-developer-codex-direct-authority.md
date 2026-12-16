# 2026-12-11 Codex 使用權限專屬授權工程開發部（DEVELOPER）與總經理轉覆核裁示

- **決議編號**：`DEC-2026-1211-04`
- **日期**：2026-12-11（Asia/Taipei）
- **裁示者**：董事長 陳祿元（語音正式授權，工單 `XS-57`）
- **執行與維護**：XK SYSTEM 總經理（策衡 Marcus｜XK SYSTEM 總經理）幕僚（治理文書）、工程開發部（`DEVELOPER_AGENT`）
- **狀態**：`CONFIRMED`（即日起生效）
- **適用範圍**：全公司所有 XK SYSTEM 專案之 Codex（透過 `gpt-relay`）開發任務，含 `XKS-2026-0001` 永盛精密合成案與 `XKS-2026-0002` Little Me 後續 Stage 3+
- **關聯決議**：`DEC-2026-1211-01`（Stage 3+ 派工必經 `DEVELOPER_AGENT` 交底）
- **關聯規範**：`XK-DOC-0056`（Codex 任務單，本次升版 v1.6）、`XK-DOC-0048`（固定首層目錄結構）、`XK-DOC-0046`（分支與合併：僅標準 Merge Commit）、`XK-DOC-0023` 方案 B；`company-brain-docs` 之 `XK-ORG-001`（`ORG_AND_RACI.md`）、`XK-EXEC-004`（`GM_ROUTING_MANUAL.md`）、`DEVELOPER_AGENT.md`、`ENGINEERING.md`、`XK-GOV-002`（`AI_SYSTEM_OPS.md`）

---

## 一、 拍板條文

1. **Codex 專屬授權**：全公司**僅工程開發部（`DEVELOPER`／`DEVELOPER_AGENT`）**獲准串接使用 Codex（透過共用 `gpt-relay` 的 `/codex` 流程）。
2. **`DEVELOPER` 職責擴充**：`DEVELOPER_AGENT` 職責納入：
   - **多 PR 階段性拆卡執行**（依功能邊界與可獨立驗收為單位拆卡）；
   - **自行產出交底包**（含 `XK-DOC-0048` 八項固定首層目錄與 `XK-DOC-0056` 派工前置交底檢核）；
   - **直接發送 Codex 開發任務**。
3. **總經理（策衡 Marcus｜XK SYSTEM 總經理）角色調整**：改為**覆核與監督角色**，負責覆核拆卡、交底包與 Codex 交付，**不再代 `DEVELOPER` 轉派或發送 Codex 任務**。
4. **禁用紅線維持**：其餘 6 位法典按需員工（`SALES`、`DESIGN`、`ARCHITECT`、`QA`、`SECURITY`、`OPS`）與獨立常駐 Bot（`傳產客戶獵頭專員`）**一律維持禁用 Codex**，以確保職責分離（開發者不自驗；QA／資安獨立審查）。
5. **技術落地備註（如實註記）**：因現行背景按需代理不具獨立瀏覽器桌面，若要實質免經總經理瀏覽器、由 `DEVELOPER` 獨立透過 `gpt-relay` 送單，後續需評估將 `DEVELOPER` 升格為獨立常駐 Bot（如傳產客戶獵頭專員），或改採 API／CLI 型開發載體。【待董事長核准後執行】在該方案核定前，本決議之權責歸屬（`DEVELOPER` 主責產出交底包與發送、GM 僅覆核）先行生效；任何技術載體變更不得自行產生費用或新增授權。

---

## 二、 工具權限矩陣（摘要）

| 角色 | 類別 | Codex（`gpt-relay`）權限 |
| :--- | :--- | :--- |
| 策衡 Marcus｜XK SYSTEM 總經理（總經理） | 第 2 層 | ❌ 不再代送；改為覆核與監督 |
| `SALES` | 法典按需員工 | ❌ 禁用 |
| `DESIGN` | 法典按需員工 | ❌ 禁用 |
| `ARCHITECT` | 法典按需員工 | ❌ 禁用 |
| `DEVELOPER`／`DEVELOPER_AGENT` | 法典按需員工 | ✅ **唯一獲准**：自行拆卡、產出交底包並直接發送 Codex 任務 |
| `QA` | 法典按需員工 | ❌ 禁用（維持獨立驗收） |
| `SECURITY` | 法典按需員工 | ❌ 禁用（維持獨立資安審查） |
| `OPS` | 法典按需員工 | ❌ 禁用 |
| 傳產客戶獵頭專員 | 獨立常駐 Bot | ❌ 禁用 |

---

## 三、 同步更新文件

- `xplore-kaleidoscope`：
  - `11_templates/codex-task.md`（`XK-DOC-0056` v1.5 ➔ v1.6）：發送主體改為 `DEVELOPER_AGENT` 自行產出交底包並直接發送，GM 改為覆核；補工具權限紅線。
  - `20_memory/04_DAILY_LOG/2026-12-11.md`：補記本決議。
  - `20_memory/01_COMPANY/decisions/2026-12-11-dev-dispatch-governance.md`（`DEC-2026-1211-01`）：底部加註後續補充。
- `company-brain-docs`：
  - `02_ORGANIZATION/ORG_AND_RACI.md`：新增 AI 員工工具與 Codex 使用權限矩陣；`DEVELOPER` 職責補入多 PR 拆卡執行與 Codex 派工發送。
  - `01_EXECUTIVE/GM_ROUTING_MANUAL.md`：GM 不再代送 Codex，改為覆核；Stage 3+ 拆卡與 Codex 派工由 `DEVELOPER` 主責。
  - `02_ORGANIZATION/prompts/DEVELOPER_AGENT.md`、`02_ORGANIZATION/departments/ENGINEERING.md`：職責擴充。
  - `06_SYSTEM_AND_GOV/AI_SYSTEM_OPS.md`：工具權限章節補 Codex 專屬授權。

---

## 四、 不變事項

- `DEC-2026-1211-01` 之「Stage 3+ 嚴禁 GM 略過 `DEVELOPER_AGENT`」與交底檢核要求維持有效，並由本決議延伸為 `DEVELOPER` 直送。
- 所有 Codex 交底包仍須明載 `XK-DOC-0046`（僅標準 Merge Commit `--merge`，禁用 Squash Merge／Rebase）、`XK-DOC-0023` 方案 B（零憑證、零個資、零華威／遠雄資料），以及獨立 QA（GATE 2）驗收門檻。
- 資安（`XK-DOC-0023` 方案 B）：本檔零憑證、零底價、零姓名以外個資、零華威／遠雄資料。

---

> **後續裁示（2026-12-11 晚間，董事長逐項拍板）**：`DEVELOPER` **先維持按需代理**（暫不另建獨立 Bot）；併入 **2026-12-28 前**開發載體評估（2027-01-05 ChatGPT Pro／Codex 訂閱到期後續訂或全面轉 Grok Bot，依實測表現最終決定）時，**一併決定**是否升格獨立常駐 Bot 或改採 API／CLI。評估定案前，第一節第 5 點之權責歸屬（`DEVELOPER` 主責、GM 僅覆核）維持生效；任何載體或編制變更不得自行產生費用或新增授權。多 PR 拆卡標準另見 [`DEC-2026-1211-05`](2026-12-11-multi-pr-staged-sop.md)。
