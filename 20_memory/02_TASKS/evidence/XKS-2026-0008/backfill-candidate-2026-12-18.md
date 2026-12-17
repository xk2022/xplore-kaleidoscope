# XKS-2026-0008（扶青 RMP）工單補建候選 — 執行前查核與證據（2026-12-18）

> 狀態：**CANDIDATE／未生效**｜授權：董事長 D1-SUPPLEMENT-02 D1-S02-Q06｜性質：既有專案治理紀錄修復，**不是新專案立項**
> 起草者：Grok Bot 工程文件執行員｜獨立覆核：**NOT_RUN**（起草者自我檢查不得冒充獨立覆核）
> 資安（XK-DOC-0023 方案 B）：零憑證、零 Token、零客戶合約金額、零銀行資料、零個資。
> 查核時間：2026-12-18 01:42–01:50（Asia/Taipei）｜查核基準：總部庫 `origin/main@8c7cd12f8c7c85a056c7a9a344ba7924ede504db`（tree `fd16b8de90c077d85dae2aee74287890638c4181`）

## 1. 執行前查核

| # | 查核項 | 結果 | 來源 |
| --- | --- | --- | --- |
| 1 | 0008 原始配號與歷史來源 | 董事長 2026-12-13 核准 RMP 正式立項（方案 A），總經理轉達；立項評估檔 §1 記載 0008 防撞檢查；§6 記載工單 YAML「未於本 PR 建立，建議由總經理於本 PR 合併後另行補建」 | `20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/project-initiation-assessment.md`；PR #85（MERGED，`688fe13`） |
| 2 | 現有專案資料夾 | `20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/` 存在，7 份 Stage 1–3 文件 | `main@8c7cd12` |
| 3 | 工單 YAML 是否存在 | `active/`、`blocked/`、`completed/`、`archived/` 皆無 `XKS-2026-0008.yaml`；Git 全歷史與 116 個遠端分支皆查無 | `git ls-tree` 全分支、`git log --all` |
| 4 | 任務檔結構 | `02_TASKS/` 目錄為 `active/`、`blocked/`、`completed/`、`archived/`、`evidence/`、`legacy/`；**無 `hold/` 目錄**，故補建檔置於原立項評估檔指定之 `active/`，以 `hold_flags` 表達暫停 | `20_memory/02_TASKS/README.md` |
| 5 | 既有 Issue #98 | OPEN；標題「[專案主追蹤] 扶青 RMP（XKS-2026-0008）」；標籤「進行中」「專案主追蹤」；最後更新 2026-12-13 22:05（台北）；內文「Stage 4 開發中」「是否待董事長拍板：否」 | GitHub API（唯讀） |
| 6 | 預算暫停裁示 | 主狀態表 v1.4（2026-12-16）：「預算暫停；暫停前為 Stage 4 開發中」；D1-SUPPLEMENT-02 §12 維持 RMP 工程預算暫停。**暫停裁示原文於總部庫 main 未見 → UNVERIFIED** | `PROJECT_MASTER_STATUS.md`；董事長指令 |
| 7 | 重複候選檢查 | PR #130 證據對照表 C6 內僅有「候選草稿（僅草稿，未建立）」文字區塊，未新增 YAML 檔；PR #129、#123 未涉 0008 工單；全部分支無同名檔 | Open PR #123／#129／#130 檔案清冊 |
| 8 | 撞號 | 0008 已由專案資料夾、Issue #98、主狀態表使用；本檔沿用，不新配號 | 同上 |

## 2. 交付線與歷史產品線（唯讀）

| 倉庫 | 角色 | 分支 → SHA（2026-12-18 唯讀） |
| --- | --- | --- |
| `xk2022/xk-app-rmp` | **正式交付線**（私有；預設分支 `dev`） | `main` `27baea631696fe580e7a0333cdb94bde93585fb7`；`dev` `6d180d5863cf3e444033531f19e4c8dcb57aeb47`；`release/dev` `63f0698b001ab23caf1705a86fb0a71f0a760a3c`；`sit` `ad85d7c181133ab86ddbb5cb662b17bd97358a1a`；`release/sit` `2b80eb123965d76ce582c09dd5314cfaf33e7cc0`；`uat`／`release/uat`／`release/prod` `648d1a26166dc976e1e57012cc1316116eebd6d7`（初始化提交） |
| `xk2022/xk-app-rotaract` | **歷史產品線**（扶青萬花筒 v2.0；私有；預設分支 `main`） | `main` `54b079aee0cefa3c64c5ac5e04e743d66dbefa6f`；`dev` `60acfccb9b7a890d8bca79be7425d27b98f440f0`；`release/sit` `9c2c40dadbedee9bd3a23f16e6d1639e65d73632` |

- `xk-app-rmp` `release/sit@2b80eb1` 與主狀態表 v1.4 記載一致；最後一次推送為 2026-12-16 `main` 文件合併（交付矩陣 v0.1）。PR #1～#5 皆已合併，無 Open PR。
- 兩倉 root commit 不同（`xk-app-rmp` `648d1a2`、`xk-app-rotaract` `f43777e`），無共同 Git 歷史；關聯僅為規格參考（`stage1-source-audit-summary.md`：「RMP 不沿用程式，重新對齊」）。
- 本輪未對兩倉做任何寫入。

## 3. 索引與 B-04 凍結

| 索引文件 | 是否受 B-04 凍結 | 0008 現況 | 本 PR 處置 |
| --- | --- | --- | --- |
| `00_governance/DOCUMENT_INDEX.md`（XK-DOC-0082） | **是**（`00_governance/` 屬 B-04 凍結範圍，2026-12-17～2026-12-31） | 未逐項列工單 | **不修改**；凍結期結束後依正式治理處理 |
| `20_memory/02_TASKS/README.md`（工單索引） | 否（`20_memory/` 不在 B-04 列舉範圍） | 未列 0008（亦未列 0005–0007、0012） | **不修改**：PR #129 已修改同一檔，避免並行 PR 撞行；PR #130 C6 亦建議於 #129 處理後由總經理一次補齊。索引補列候選見下 |
| `20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md` | 否 | 已列 RMP 預算暫停；PR #130 加候選註記 | **不修改**，避免與 PR #130 重複或衝突 |
| `AGENTS.md`、`06_engineering/`、`10_decisions/` | 是 | — | 不觸及 |

本 PR 變更僅新增 2 個檔案，0 修改、0 刪除；未觸及任何 B-04 凍結文件。

### 3.1 索引補列候選（僅候選；本 PR 不套用）

`20_memory/02_TASKS/README.md`「進行中工單（`active/`）」表補列（待 PR #129 處理後，由總經理與 0005–0007、0012 一併補齊）：

```markdown
| `XKS-2026-0008` | 扶青 RMP（`XKS-2026-0008-rotaract-rmp`，內部自研；BUDGET_HOLD／ENGINEERING_HOLD） | [active/XKS-2026-0008.yaml](./active/XKS-2026-0008.yaml) |
```

`00_governance/DOCUMENT_INDEX.md`：若凍結期結束後治理確認工單索引需登錄，僅登記「工單索引見 `20_memory/02_TASKS/README.md`」層級，不另列金額；**2026-12-31 前不處理**。

## 4. 作者自我檢查（非獨立覆核）

- PyYAML 6.0.5 解析：見 PR 說明。
- 機密掃描：Token、金鑰、連線字串、Email、電話、金額樣式：見 PR 說明。
- 未 Push `main`、未合併、未修改 Issue #98、未修改任何索引、未修改產品程式、未部署、未恢復工程或預算。
- 獨立覆核：**NOT_RUN**。

## 5. 待確認事項

1. RMP 預算暫停裁示原文與範圍。
2. 工單持有人（owner）是否維持總經理。
3. 索引補列時點（PR #129 處理後／凍結期後）。
