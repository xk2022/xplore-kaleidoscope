---
kind: evidence
title: D1 公司狀態矛盾證據對照表（候選）
status: 候選（CANDIDATE／待董事長審閱合併；未生效）
version: "0.1-candidate"
created_at: "2026-12-18"
source: "董事長 D1-SUPPLEMENT-01 D1-Q07（2026-12-18 裁示）；營運任務候選 XKS-2026-0013（歷史別名 XKS-MVC-002，見 PR #129）"
base: "xk2022/xplore-kaleidoscope main@8c7cd12f8c7c85a056c7a9a344ba7924ede504db"
visibility: internal
---

# D1 公司狀態矛盾證據對照表（候選）

> **狀態：候選（CANDIDATE）**｜本檔與本 PR 內所有修正皆為候選，未經董事長審閱並由總經理依 XK-DOC-0046 §2.1 以標準雙親 Merge Commit 合併前**不生效**。
> **不做的事**：不修改任何 GitHub Issue（#95～#98 只附修正草稿）、不改寫歷史列、不補造商務證據、不寫入客戶合約金額或憑證（`XK-DOC-0023` 方案 B）。客戶商務金額只保存於董事長指定之受控 Google Drive。
> **證據查核時間**：2026-12-18 01:00–02:00（Asia/Taipei），唯讀；查核者：Grok Bot 工程文件執行員（本候選作者，**不是**獨立 Reviewer）。

## 修正原則（D1-Q07）

1. 已部署 ≠ 已交付／客戶已驗收。
2. API 健康 ≠ 完整 UAT 通過。
3. 管理回報 ≠ 正式收款憑證。
4. 候選治理 ≠ 正式生效。
5. 查無證據 ≠ 事件未發生（標 `UNVERIFIED`，不標「未發生」）。

證據衝突一律標 `EVIDENCE_CONFLICT`；保留原紀錄，以「候選註記／新增列」方式呈現，不刪改原文。

## 總覽

| # | 矛盾項目 | 判定 | 本 PR 候選修正位置 | 涉及董事長決策 |
| --- | --- | --- | --- | --- |
| C1 | Little Me 主狀態表 vs 實際 UAT／驗收證據 | `EVIDENCE_CONFLICT` | `PROJECT_MASTER_STATUS.md` §D1 候選註記 | 是 |
| C2 | Little Me Issue #95 vs 主狀態表／交付矩陣 | `EVIDENCE_CONFLICT` | 本檔 Issue 草稿（不改 Issue） | 否（原權責更新即可；本輪未授權 Issue 寫入） |
| C3 | 御品園 Issue #96 vs 主狀態表「客戶驗收中」 | `EVIDENCE_CONFLICT` | `PROJECT_MASTER_STATUS.md` §D1 候選註記；本檔 Issue 草稿 | 是 |
| C4 | `DOCUMENT_INDEX` 定價規範生效狀態 | `EVIDENCE_CONFLICT` | 本檔候選替換列（**未改 DOCUMENT_INDEX**：B-04 凍結） | 是（是否以 B-04 第 4 款例外套用） |
| C5 | 隆通預算暫停 vs `XKS-2026-0006.yaml`／Issue #97 | `EVIDENCE_CONFLICT` | `PROJECT_MASTER_STATUS.md` §D1 候選註記；本檔工單／Issue 草稿 | 是 |
| C6 | RMP `XKS-2026-0008` 工單 YAML 及索引缺口 | `RECORD_GAP`＋`EVIDENCE_CONFLICT`（Issue #98） | 本檔候選工單草稿（不建立正式 YAML） | 是（補建授權） |

---

## C1｜Little Me 主狀態表與實際 UAT 狀態

| 欄位 | 內容 |
| --- | --- |
| **原始紀錄** | `PROJECT_MASTER_STATUS.md` v1.4（`main@8c7cd12`，最後異動 `109acbe` 2026-12-16）一、進行中專案 Little Me 列：「已部署 UAT；客戶驗收中（2026-12-16 已交付 01 使用手冊＋03 驗收簽核單）」；版本 `xk-app-littleme` `release/uat@87282a1`；下一步「等待客戶驗收回覆（驗收期 14 天…）；報價已定案」；「否：報價已於 2026-12-11 定案」。`XKS-2026-0002.yaml` `status: QUOTE_SCHEDULE_APPROVED`（updated_at 2026-12-12）。 |
| **新取得證據** | ① `xk-app-littleme` `release/uat` = `87282a1daec713ef9904730d8578f0c82e6a614f`（2026-12-14 11:21 台北，Merge PR #68）——與主狀態表一致，**證明 UAT 分支版本**。② `xk-app-littleme` `dev` 已前進至 `c514dd12ebd0900f67a61257929bbd85ec206bfc`（2026-12-17，PR #70），UAT 未含 12-17 變更。③ `xk-app-littleme` `main` README（`2046ac0bfadb5c4d02d3ab2f0c1b8e62bbed86c6`）交付矩陣：OPS「客戶操作手冊」「驗收交接單」與「客戶 UAT 書面簽收」**全為 `?` 待查**。④ GitHub 內查無 01 使用手冊／03 驗收簽核單之**交付給客戶**的送達紀錄（依規範原件應存受控位置，非 Git）。⑤ HQ 庫查無 `CM-001` 任何紀錄；CM-001 ↔ XKS-2026-0002 關聯僅見董事長 D1-Q05 指令與第一階段盤點。⑥ 董事長 D1-Q02／D1-Q05：新立案內部定價不得視為客戶已同意價格，原方案 B 原建置費／訂金為待核對基線（金額不列，存受控 Drive）。 |
| **證據來源及時間** | GitHub API 唯讀（2026-12-18 01:xx 台北）；董事長第二階段 Q02、D1-Q05（2026-12-18）。 |
| **衝突原因** | 主狀態表把「UAT 已部署」與「已交付客戶文件」寫成「客戶驗收中」，但交付矩陣仍為 `?`，且無可讀送達證據（違反原則 1、5 的判定方式）；「報價已定案」只是內部定價定案，與原合約基線之客戶同意狀態未核對（原則 3）。 |
| **建議修正內容** | 於主狀態表新增 D1 候選註記（見本 PR `PROJECT_MASTER_STATUS.md` §D1）：階段改述為「UAT 已部署（`release/uat@87282a1`）；客戶文件交付 `UNVERIFIED`（待受控 Drive 送達證據）；客戶驗收 **未確認**；驗收起算日未確認，不得宣告逾期」；報價欄改述為「內部定價已定案（`XKS-2026-0002`）；客戶適用價格以原合約為準，`PROJECT_RELATIONSHIP_PENDING_VERIFICATION`」。 |
| **尚未確認事項** | 01／03 文件實際送達日期與管道；客戶是否回覆；驗收起算日；原合約版本與付款條件；訂金入帳憑證；CM-001 與 XKS-2026-0002 是否同一合約義務。 |
| **涉及董事長決策** | 是：補充受控 Drive 送達／合約／收款證據；確認 CM-001 關聯（D1-Q05 已裁示不合併）。 |
| **歷史紀錄保留方式** | 原 v1.4 列**不刪改**；以 §D1 候選註記並列，原列加「見 §D1」指標。 |

## C2｜Little Me Issue #95 與交付矩陣差異

| 欄位 | 內容 |
| --- | --- |
| **原始紀錄** | Issue #95（OPEN，標籤 進行中／專案主追蹤，最後更新 2026-12-13 22:04 台北，0 則留言）：「目前階段：免費雲 UAT 建置中」「現行分支／版本：`release/uat@7178d52`」「下一步：Neon `pg_stat_ssl` 放行修補 PR」「是否待董事長拍板：是——實際 UAT 部署【待董事長核准後執行】」。 |
| **新取得證據** | `release/uat` 已為 `87282a1`（2026-12-14）；主狀態表 v1.4 已寫「已部署 UAT」；`xk-app-littleme` `main` README 交付矩陣第 5、6 階段項目全 `?`。 |
| **證據來源及時間** | GitHub API 唯讀（2026-12-18）。 |
| **衝突原因** | Issue 停留在 12-13 快照，未依 PROJECT_MASTER_STATUS §四「強制更新規範」同步；主狀態表又領先於交付矩陣證據。三者互不一致。 |
| **建議修正內容** | 由原權責（總經理／OPS）依下方草稿更新 Issue #95 本文；**本 PR 不改 Issue**。 |
| **尚未確認事項** | 同 C1。 |
| **涉及董事長決策** | 否（屬原權責同步）；惟 Issue 寫入不在本輪 Grok 授權內，需原權責或董事長另行授權執行。 |
| **歷史紀錄保留方式** | 建議以 Issue 留言追加更新，不覆寫原本文；或保留原本文於「歷史快照（2026-12-13）」摺疊段。 |

**Issue #95 修正草稿（僅草稿）**

```markdown
### 狀態更新候選（2026-12-18，D1-Q07；待原權責確認後貼上）
- **目前階段**：UAT 已部署（`xk-app-littleme` `release/uat@87282a1`，2026-12-14）；客戶文件（01 使用手冊、03 驗收簽核單）交付 **UNVERIFIED**；客戶驗收 **未確認**。
- **交付矩陣**：README 第 5／6 階段仍為 `?`，待受控證據更新後由原權責改標。
- **商務**：內部定價已定案 ≠ 客戶同意；CM-001 ↔ XKS-2026-0002 為 PROJECT_RELATIONSHIP_PENDING_VERIFICATION（D1-Q05）。
- **不得**：宣告客戶逾期、重複請求訂金、以新內部價格取代原客戶價格。
- **是否待董事長拍板**：是——受控 Drive 合約／收款／送達證據補件。
> 2026-12-13 原本文保留為歷史快照。
```

## C3｜御品園 Issue #96 與主狀態表「客戶驗收中」

| 欄位 | 內容 |
| --- | --- |
| **原始紀錄** | 主狀態表 v1.4 御品園列：「已部署 UAT；客戶驗收中（2026-12-16 已交付 01 使用手冊＋03 驗收簽核單）」，`release/uat@1e4b924`，「等待客戶驗收回覆」。 |
| **新取得證據** | ① Issue #96（最後更新 2026-12-15 23:41 台北）：「免費雲 UAT 後端已部署；前台／店員後台入口及同一套隔離 UAT API 尚待核對。**尚無人工 UAT／店主驗收證據，不能據此請店主驗收**」，Render 收據「只證後端 UAT 部署，不證前後台配對、個別驗收或客戶簽收」。② `xk-app-yupinyuan-ordering` `release/uat` = `1e4b924c345d6de5fe7c9fded183efb682d4009e`（2026-12-14，PR #49）。③ 董事長第二階段 Q03／D1-Q03：本輪只授權**隔離合成訂單 UAT**，**不授權店主邀測或正式客戶驗收**；合成訂單測試截至本檔尚未執行（待董事長 Access 登入）。 |
| **證據來源及時間** | GitHub Issue／API 唯讀（2026-12-18）；董事長 Q03、D1-Q03。 |
| **衝突原因** | 主狀態表「客戶驗收中」與 Issue #96「不能請店主驗收」及本輪授權邊界直接衝突（原則 1、2）。 |
| **建議修正內容** | 主狀態表 §D1 候選註記：階段改述「後端 UAT 已部署（`release/uat@1e4b924`）；前後台與 API 配對未核對；隔離合成訂單 UAT **PLANNED／BLOCKED（待董事長 Access 登入）**；店主邀測與客戶驗收**未授權、未開始**」。Issue #96 本文已大致正確，只建議補一行（草稿如下）。 |
| **尚未確認事項** | 01／03 文件是否曾實際交付店主（若已交付，需確認與「不邀測」裁示之關係）；前台／後台實際網址與 API 配對；測試 DB 隔離。 |
| **涉及董事長決策** | 是：若 01／03 確已送達店主，需董事長裁示如何處理驗收期起算（本輪不得宣告任何期限）。 |
| **歷史紀錄保留方式** | 原 v1.4 列不刪改，以 §D1 並列。 |

**Issue #96 補充草稿（僅草稿）**

```markdown
### 狀態補充候選（2026-12-18，D1-Q07）
- 主狀態表 v1.4「客戶驗收中」與本 Issue 不一致，以本 Issue 為準；已提 doc PR 候選修正主狀態表。
- 董事長 Q03／D1-Q03：本輪僅授權隔離合成訂單 UAT（董事長完成 Cloudflare Access 登入後執行），**不邀請店主、不做正式客戶驗收**。
- 合成訂單 UAT：PLANNED（待登入）；結果與固定 SHA 待回填。
```

## C4｜DOCUMENT_INDEX 定價規範生效狀態

| 欄位 | 內容 |
| --- | --- |
| **原始紀錄** | `00_governance/DOCUMENT_INDEX.md`（XK-DOC-0082 v1.0，已生效 2026-12-16）第 8 列「合約報價範本」：狀態「合約：待核准；報價、定價：待核准」，定價原則連結 `03_services/pricing.md`。 |
| **新取得證據** | ① `03_services/pricing.md`：`id: XK-DOC-0031`、`status: 已生效`、`approved_on: 2026-12-17`（`main` commit `d15362b`、PR #128 合併 `8c7cd12`）。② `03_services/price-list-v1.1.md`：`id: XK-DOC-0085`、`status: 已生效`、`approved_on: 2026-12-17`，註記「索引待凍結期後登錄（2027-01-01 後補）」；未列入 DOCUMENT_INDEX。③ `11_templates/proposal-and-quotation.md`（XK-DOC-0057）`status: 待核准`；`11_templates/stage2-ops-mandatory-contract-template.md` `status: 待核准`——此二項與索引一致。④ commit `5d03235`：「revert DOCUMENT_INDEX.md change (B-04 governance freeze)」。⑤ `06_engineering/xk-flow-streamline-plan-b.md` B-04：2026-12-17～31 凍結 `00_governance/` 等治理文件；例外為董事長另行裁示、資安必要修正、已登記之已知矛盾修正。 |
| **證據來源及時間** | `main@8c7cd12` 檔案與 Git 歷史（2026-12-18）。 |
| **衝突原因** | 定價規範與價目表已生效（12-17），但總索引仍寫「定價：待核准」且未登錄 XK-DOC-0085；係 B-04 凍結刻意延後登錄所致，非遺漏（原則 4 的反向：已生效但索引未同步）。 |
| **建議修正內容** | **本 PR 不修改 DOCUMENT_INDEX**（避免違反 B-04 凍結）。候選替換列如下，供董事長決定：(a) 依 B-04 第 4 款以「董事長另行裁示」例外於凍結期內套用；或 (b) 登記至凍結問題清單，2027-01-01 後依原計畫補登。 |
| **尚未確認事項** | D1-Q07 是否即構成 B-04 第 4 款「董事長另行裁示」之例外；XK-DOC-0085 索引位置。 |
| **涉及董事長決策** | 是：選 (a) 或 (b)。 |
| **歷史紀錄保留方式** | 套用時於 DOCUMENT_INDEX 修訂紀錄加列，不刪原文；原 12-16 狀態保留於 Git 歷史。 |

**DOCUMENT_INDEX 第 8 列候選替換文字（未套用）**

```markdown
| 8 | 合約報價範本 | 合約 [11_templates/stage2-ops-mandatory-contract-template.md](../11_templates/stage2-ops-mandatory-contract-template.md)；報價 [11_templates/proposal-and-quotation.md](../11_templates/proposal-and-quotation.md)；定價原則 [03_services/pricing.md](../03_services/pricing.md)（XK-DOC-0031）；價目表 [03_services/price-list-v1.1.md](../03_services/price-list-v1.1.md)（XK-DOC-0085） | 合約：待核准；報價範本：待核准；定價原則、價目表 V1.1：已生效（董事長 2026-12-17 核准，PR #128） | （原第 5 欄不變） |
```

## C5｜隆通預算暫停與專案工單狀態差異

| 欄位 | 內容 |
| --- | --- |
| **原始紀錄** | ① 主狀態表 v1.4 隆通列：「**預算暫停**；暫停前為 Stage 4 Phase 2 開發中」，`xk-app-logistics` `release/dev@b40db53`，「待董事長決定是否恢復預算」。② `XKS-2026-0006.yaml`（updated_at 2026-12-12 14:30）：`governance.status: INITIATED_ASSESSMENT_AND_DRAFTS_PR_OPEN`；`schedule_baseline`：合成 UAT 2026-12-28、UAT 簽收 2027-01-15、目標上線 2027-01-22、硬上限 2027-01-29；**全檔無「暫停」字樣**。③ Issue #97（最後更新 2026-12-13）：「Stage 4 Phase 2 開發中」「`release/dev@fd5f563`」「下一步 SEC-MED-1 修補 PR」。 |
| **新取得證據** | ① `xk-app-logistics` `release/dev` = `b40db5356e0edce97e2105efd6727dce0c9845fa`（2026-12-13 21:59 台北，PR #52，含 PR #51 SEC-MED-1）。② 4 個 Draft PR：#35（docs/lg-prd-002v-policy-baseline→dev）、#37（doc/infra-002-main-docs→main）、#38、#39（ci/* →ci/lg-sit-uat-validated-20261207）。③ 董事長第二階段 Q01 與 D1-Q06：本輪**不授權恢復預算或工程**，不得對客戶承諾 2026-12-31 UAT 或 2027-01-31 上線。④ 預算暫停之**正式裁示原文、範圍與生效條件**在 HQ 庫內只見主狀態表 v1.4 摘要，查無獨立決策紀錄（`UNVERIFIED`，不等於未裁示）。 |
| **證據來源及時間** | GitHub API／檔案唯讀（2026-12-18）；董事長 Q01、D1-Q06。 |
| **衝突原因** | 工單仍呈現進行中與 12 月底排程基線，Issue 仍寫開發中且版本落後；與主狀態表「預算暫停」矛盾。排程基線若被引用為對客承諾，將違反 D1-Q06。 |
| **建議修正內容** | 主狀態表 §D1 註記（見本 PR）；`XKS-2026-0006.yaml` 由原權責追加（不覆蓋）下列草稿區塊；Issue #97 依草稿更新。**本 PR 不改工單 YAML 與 Issue。** |
| **尚未確認事項** | 預算暫停的裁示日期、原文、範圍（工程／維運／官網線）與恢復條件；有效合約版本（2024-12-09 版）與 12 期 vs 50／30／20 付款條件差異；2026-12-09 補充協議是否仍為草稿；訂金入帳憑證。 |
| **涉及董事長決策** | 是：補充預算暫停正式裁示原文；是否恢復（待 LONGTONG_MINIMUM_RECOVERY_PROPOSAL）。 |
| **歷史紀錄保留方式** | `schedule_baseline` 原值不刪，追加 `budget_hold` 區塊並標「原基線暫停中、不得作對客承諾」。 |

**`XKS-2026-0006.yaml` 追加區塊草稿（僅草稿，未套用）**

```yaml
budget_hold:              # D1-Q07 候選追加，2026-12-18；不覆蓋既有欄位
  status: "BUDGET_PAUSED"
  source: "PROJECT_MASTER_STATUS v1.4（2026-12-16）摘要；正式裁示原文待董事長補件（UNVERIFIED）"
  scope: "待確認"
  resume_condition: "董事長依有效合約及訂金核對結果裁示（第二階段 Q01；D1-Q06 恢復方案待核）"
  schedule_baseline_note: "既有 schedule_baseline 暫停中，不得作為對客承諾"
  release_dev_sha: "b40db5356e0edce97e2105efd6727dce0c9845fa"
  draft_prs: [35, 37, 38, 39]
```

**Issue #97 修正草稿（僅草稿）**

```markdown
### 狀態更新候選（2026-12-18，D1-Q07）
- **目前階段**：預算暫停（主狀態表 v1.4）；暫停前為 Stage 4 Phase 2。
- **現行版本**：`release/dev@b40db53`（2026-12-13，含 SEC-MED-1 PR #51／#52）；Draft PR #35、#37、#38、#39 未合併。
- **下一步**：合約及訂金核對 → LONGTONG_MINIMUM_RECOVERY_PROPOSAL → 董事長決定是否恢復。
- **不得**：恢復工程／預算、對客承諾 12-31 UAT 或 01-31 上線。
> 2026-12-13 原本文保留為歷史快照。
```

## C6｜RMP `XKS-2026-0008` 工單及索引缺口

| 欄位 | 內容 |
| --- | --- |
| **原始紀錄** | ① 主狀態表 v1.4：扶青 RMP（`XKS-2026-0008`）／#98「**預算暫停**；暫停前為 Stage 4 開發中，`S4-03` 已進 `release/sit`」，`xk-app-rmp` `release/sit@2b80eb1`。② `20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/project-initiation-assessment.md`（status: draft）：「工單檔 `20_memory/02_TASKS/active/XKS-2026-0008.yaml` 依本次派工範圍**未於本 PR 建立**，建議由總經理於本 PR 合併後另行補建」。③ `XKS-2026-0009.yaml`／02_TASKS README：「RMP 既有 XKS0008 保留，不重用」。④ Issue #98（最後更新 2026-12-13）：「Stage 4 開發中」「是否待董事長拍板：否」。 |
| **新取得證據** | ① `active/`、`blocked/`、`completed/`、`archived/` 均**無** `XKS-2026-0008.yaml`；Git 全歷史亦從未建立。② `20_memory/02_TASKS/README.md` 索引**未列** 0008（亦未列 0005–0007、0012，屬同類索引缺口）。③ `xk-app-rmp` `release/sit` = `2b80eb123965d76ce582c09dd5314cfaf33e7cc0`（2026-12-13 21:05 台北）與主狀態表一致。 |
| **證據來源及時間** | `main@8c7cd12` 檔案、`git log --all`、GitHub API（2026-12-18）。 |
| **衝突原因** | 編號 0008 已被專案資料夾、Issue #98、主狀態表使用（不可重用），但缺正式工單 YAML 與索引列；Issue #98「無待拍板」與主狀態表「預算暫停、恢復待董事長決定」矛盾。 |
| **建議修正內容** | 下方候選工單草稿供總經理補建（**本 PR 不建立正式 YAML**，避免以 doc PR 直接新增正式任務狀態）；Issue #98 依草稿更新；02_TASKS README 索引補列 0005–0008、0012 建議於 PR #129（0013 候選）合併後由總經理一次補齊，避免並行 PR 撞行。 |
| **尚未確認事項** | RMP 預算暫停裁示原文與範圍；Stage 0／1 立案 PR 實際合併狀態；Figma 進度；工單 owner。 |
| **涉及董事長決策** | 是：是否授權補建 `XKS-2026-0008.yaml`（純文件）；預算暫停原文補件。 |
| **歷史紀錄保留方式** | 0008 編號與既有資料夾維持；補建 YAML 時 `created_at` 據實記補建日，另以 `original_assignment` 記原配號來源，不倒填。 |

**`XKS-2026-0008.yaml` 候選草稿（僅草稿，未建立）**

```yaml
task_id: "XKS-2026-0008"
project_id: "XKS-2026-0008-rotaract-rmp"
created_at: "<補建實際日期>"          # 據實記補建日，不倒填
original_assignment: "project-initiation-assessment.md（XKS-2026-0008 Stage 0／1，總經理 2026-12-13 交辦）"
synthetic_test_case: false
task:
  title: "扶青 RMP（Rotaract Management Platform）"
  status: "BUDGET_PAUSED"            # 依主狀態表 v1.4；裁示原文待補（UNVERIFIED）
  pre_pause_stage: "Stage 4；S4-03 已進 release/sit"
delivery:
  repo: "xk2022/xk-app-rmp"
  release_sit_sha: "2b80eb123965d76ce582c09dd5314cfaf33e7cc0"
issue_url: "https://github.com/xk2022/xplore-kaleidoscope/issues/98"
budget_and_cost:
  authorized_new_cash_twd: 0
restrictions:
  - "預算暫停期間不推進工程；恢復與否待董事長決定"
```

**Issue #98 修正草稿（僅草稿）**

```markdown
### 狀態更新候選（2026-12-18，D1-Q07）
- **目前階段**：預算暫停（主狀態表 v1.4）；暫停前 Stage 4，S4-03 已進 `release/sit@2b80eb1`。
- **是否待董事長拍板**：是——恢復預算與否；補建工單 `XKS-2026-0008.yaml` 授權。
> 2026-12-13 原本文保留為歷史快照。
```

---

## 本 PR 範圍與自我檢查（非獨立覆核）

- 變更：新增本檔；`PROJECT_MASTER_STATUS.md` 加 §D1 候選註記與 v1.5 候選修訂列（原 v1.4 各列不刪改）。
- 未修改：任何 Issue、`DOCUMENT_INDEX.md`（B-04 凍結）、工單 YAML、`main`。
- 無憑證、金鑰、連線字串、客戶合約金額、個資。
- 正式獨立覆核：**NOT_RUN**（須由未參與起草者以 `Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離` COMMENT 留證）。
