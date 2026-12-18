---
id: XK-DOC-BOARD-001
kind: document
title: XK SYSTEM 專案主狀態表
status: 已生效
approved_on: "2026-12-13"
approval_evidence: "[PR #100 CHAIRMAN-APPROVED e1509aa](https://github.com/xk2022/xplore-kaleidoscope/pull/100#issuecomment-7673706636)"
topic_authority: true
authority_for: ["專案狀態（狀態資料）"]
version: "1.4"
source: "XK SYSTEM 總經理派工（董事長透過 Grok Bot 交辦之專案管理優化第 1 項）；XK 維運商務部（OPS_AGENT）2026-12-13 彙整"
related:
  - XK-DOC-0017
  - XK-DOC-0019
  - XK-DOC-0023
---

# XK SYSTEM 專案主狀態表（PROJECT_MASTER_STATUS）

> **狀態：已生效**｜核准日：2026-12-13｜證據：[PR #100 CHAIRMAN-APPROVED e1509aa](https://github.com/xk2022/xplore-kaleidoscope/pull/100#issuecomment-7673706636)｜分工：本表是各專案狀態的唯一狀態資料來源；[operating-status.md](../01_COMPANY/operating-status.md) 只放公司層級摘要。

## 公司AI治理修訂增量（2026-12-15）

| 任務 | 目前階段 | 執行模式與責任 | 下一步／待核事項 |
| --- | --- | --- | --- |
| [XKS-2026-0011／Issue110](https://github.com/xk2022/xplore-kaleidoscope/issues/110) | 總部治理EFFECTIVE；PR108歸檔階段完成 | DIRECT_AI依董事長精確核准執行；本人工具中立文件/差異安全覆核已留證 | [正式生效證據](../02_TASKS/evidence/XKS-2026-0011/publication-2026-12-15.json)；CB/PCS基線UNKNOWN，目標庫索引待保存，不再等待本輪T01～T03核准 |

本增量僅記錄本任務，保留以下既有專案與歷史狀態，不重新派工、不補認舊PASS。

> **狀態：已生效**｜董事長核准 [PR #100](https://github.com/xk2022/xplore-kaleidoscope/pull/100)（`CHAIRMAN-APPROVED e1509aa`），2026-12-13 22:04（台北）以標準雙親合併 commit `e6cf1ba` 合入 main 生效。
> **維護單位**：XK SYSTEM 總經理統籌；各主責部門於任務結案、PR 送審或階段交付前同步更新。
> **資料基準**：總部庫 `main@8659e4c` 與各專案倉遠端分支（2026-12-13 21:35 UTC+8 唯讀查核）；派工單所載狀態。v1.4 於 2026-12-16 依董事長確認之事實與各專案倉遠端分支（唯讀查核）更新 Little Me、御品園、隆通、扶青 RMP、FoodFlow 各列。
> **資安紅線（`XK-DOC-0023` 方案 B）**：本表零憑證、零金鑰、零連線字串、零報價底價、零姓名以外個資、零華威／遠雄資料。

## 一、進行中專案

| 專案代號與名稱 | 目前階段 | 主責部門／助理 | 現行分支／版本 | 下一步 | 是否待董事長拍板／核准 | 最後更新時間（UTC+8） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Little Me（`XKS-2026-0002`）／[#95](https://github.com/xk2022/xplore-kaleidoscope/issues/95) | 已部署 UAT；客戶驗收中（2026-12-16 已交付 01 使用手冊＋03 驗收簽核單） | 總經理統籌；XK 維運商務部負責 UAT 部署與環境維運 | `xk-app-littleme` `release/uat@87282a1` | 等待客戶驗收回覆（驗收期 14 天，逾期提醒後再給 7 天）；報價已定案：未稅 NT$303,000（含稅 NT$318,150） | 否：報價已於 2026-12-11 定案；後續正式上線仍須董事長核准 | 2026-12-16 |
| 御品園便當（`XKS-2026-0003`）／[#96](https://github.com/xk2022/xplore-kaleidoscope/issues/96) | 已部署 UAT；客戶驗收中（2026-12-16 已交付 01 使用手冊＋03 驗收簽核單） | 總經理統籌；XK 維運商務部負責 UAT 部署與環境維運 | `xk-app-yupinyuan-ordering` `release/uat@1e4b924` | 等待客戶驗收回覆（驗收期 14 天，逾期提醒後再給 7 天） | 否：後續正式上線仍須董事長核准 | 2026-12-16 |
| 隆通貨運（`XKS-2026-0006`）／[#97](https://github.com/xk2022/xplore-kaleidoscope/issues/97) | `UAT_PUSH_AUTHORIZED`：推往 UAT 環境中（2026-12-18 董事長命令解除 `BUDGET_HOLD`）；`release/uat` 仍停在 `8815751`，UAT 部署尚未完成 | XK 工程開發部；總經理統籌 | `xk-app-logistics` `release/dev@b40db53`（Spring Boot 4.2.0） | 依公司規定 1/10 簡易抽查 CI（略過 GitHub Actions 帳務阻擋）推進 `release/dev` → `release/uat` 並準備 UAT 環境；本案依 XKSYSTEM 工程流程執行，不計入 XKSYSTEM 營收，由廣海軟體公司技術長身分執行，以盡快交付 UAT 為目標；Draft PR #35／#37／#38／#39 已全數評估關閉清理（來源分支保留），目前零開啟舊 Draft PR；依 D1-Q06 不得對客承諾未經查證之 UAT／上線日期 | 否：推往 UAT 已由董事長 2026-12-18 命令授權；UAT 推進合併與正式上線仍依合併權及董事長核准 | 2026-12-18 |
| 扶青 RMP（`XKS-2026-0008`）／[#98](https://github.com/xk2022/xplore-kaleidoscope/issues/98) | **預算暫停**；暫停前為 Stage 4 開發中，`S4-03` 已進 `release/sit` | XK 工程開發部；XK 設計部（Figma）；總經理統籌 | `xk-app-rmp` `release/sit@2b80eb1` | 待董事長決定是否恢復預算後再推進 | 是：恢復與否待董事長決定 | 2026-12-16 |
| L1 公司共用底座／Shared Foundation V2（`XKS-2026-0009`）／[#99](https://github.com/xk2022/xplore-kaleidoscope/issues/99) | BC：B治理PR105候選；C已執行獨立雙覆核，戰略待發布 | 獨立QA／Security對原7beb Head均FAIL；作者補source與移除受限欄位，待新Head重測 | [PR104](https://github.com/xk2022/xplore-kaleidoscope/pull/104)保留正式Finding／新Head與動態重測；B105待覆核，不自解鎖 | 完成原角色重測、Owner資料事件評估／必要處置授權、平台證據及最終SHA核准；不啟工程 | 卡關：歷史資料殘留SEC104-001 OPEN、平台缺證及原工程hold；32非必要引用UNKNOWN | 2026-12-14（UTC；固定Hash與最新正式結果見Issue99／PR104） |

> **D1 候選註記（2026-12-18，CANDIDATE／未生效）**：上表 Little Me、御品園、隆通、扶青 RMP 四列經唯讀查核存在 `EVIDENCE_CONFLICT`，原列保留不改；候選修正見下方〈D1 狀態矛盾修正候選〉及[證據對照表](../02_TASKS/evidence/XKS-2026-0013/d1-status-contradiction-reconciliation-2026-12-18.md)。

## 二、規劃中／暫停中專案與自有資產（依總部庫 `main@8659e4c` 實存紀錄）

| 專案代號與名稱 | 目前階段 | 主責部門／助理 | 現行分支／版本 | 下一步 | 是否待董事長拍板／核准 | 最後更新時間（UTC+8） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FoodFlow（舊線工單 `XS-9`，御品園便當／FoodFlow） | **已封存**（董事長確認）；歷史舊工單歸檔，`FOR_REVIEW`（`APPROVAL_PENDING`）；董事長 2026-12-11 裁示「先不動作」。現行御品園便當 `XKS-2026-0003` 定為獨立客製案，不掛 FoodFlow 產品線 | 總經理（GM）／營運與專案管理部歸檔 | `xk-app-foodflow`（預設 `main`，2026-12-09 後未更新）；紀錄見 [`legacy/foodflow/XS-9`](../02_TASKS/legacy/foodflow/XS-9-foodflow-mvp-uat.md) | 無：已封存 | 否：已封存 | 2026-12-16 |
| LandFlow（`CM-009`，規則驅動 AI 網站引擎） | 自主產品、development；內部合成 PoC，無正式網址。`CM-009A` 初步盤點完成；`CM-009B`／`009C`／`009D` 狀態 pending；市場訪談 0／3 | 未於總部庫明載單一主責部門（文件為產品規劃紀錄） | `xk-landflow` `main@4cd3ff8`；LDF-001 已合併（PR #1），LDF-002/003 為 Draft PR #2 | 完成 `CM-009B` 市場驗證、`CM-009C` 成本模型與 `CM-009D` MVP 核准；內部 PoC 開工須公司 PR 合併及負責人明確確認 | 是：`CM-009D` MVP 與內部 PoC 先行須負責人核准 | 2026-12-13 21:35 |
| Showcase 作品展示（`XK-DOC-0051`／`XK-DOC-0052`） | 中央平台 `xk-website-showcase` 已發布 23 件展示作品（12 LP、4 BRAND、1 CORP、1 SHOP、5 APP）；AI 智慧應用區 0 件，顯示「展示案例籌備中」 | 未於總部庫明載單一主責部門 | `xk-website-showcase`（SHA-256 靜態快照發布）；索引見 [`08_projects/case-studies/landing-pages.md`](../../08_projects/case-studies/landing-pages.md) | 持續對照每項展示功能與實作版本，補齊 AI 智慧應用展示案例 | 否：總部庫未記載待拍板項 | 2026-12-13 21:35 |
| XK 公司官網（`XK-PRJ-0001`） | `xk-website` 已部署 `www.xplorekaleidoscope.com`（55 公開 URL）；目前維持 `noindex`，尚有 DC-007／R01 效能與讀屏缺口 | 未於總部庫明載單一主責部門 | `xk-website`（預設 `main`）；見 [`08_projects/official-website/overview.md`](../../08_projects/official-website/overview.md) | 關閉 Quotation TBT 效能缺口、補齊真人讀屏紀錄，完成公開索引與法律條款核准 | 是：公開索引與法律條款須核准 | 2026-12-13 21:35 |
| 青雲商店（`XKS-2026-0004`） | 已立案，立項評估檔與基礎方案報價草稿已備；報價草稿未核定 | 總經理（GM） | 總部庫 [`PROJ-2026-004-qingyun-packaging`](./PROJ-2026-004-qingyun-packaging/)；工單紀錄之立案 PR 狀態為送審中 | 2027/01/31 前內部備料 → 2027/02/20 後正式訪談與開工 | 是：立案 PR 與報價草稿待董事長核准 | 2026-12-13 21:35 |
| 太陽國際物流（`XKS-2026-0005`） | 立案文件已備，待董事長審閱；未對外聯繫、未報價、未部署 | 總經理（GM） | 總部庫 [`PROJ-2026-005-taiyang-logistics`](./PROJ-2026-005-taiyang-logistics/) | 2027/01/31 前僅內部備料 → 2027/02/20 後正式訪談與開工【待董事長核准後執行】 | 是：立案 PR 待董事長核准合併 | 2026-12-13 21:35 |
| 廣海軟體（`XKS-2026-0007`） | 官網委製線正式立案；立項評估檔與報價草稿已備；策略軌延後 | 總經理（GM） | 總部庫 [`XKS-2026-0007-guanghai-software`](./XKS-2026-0007-guanghai-software/) | 2027/01/31 前內部備料 → 2027/02/20 後官網正式訪談與策略軌洽談 | 是：立案 PR 與報價草稿待董事長核准 | 2026-12-13 21:35 |
| XK Order V1.1 商業產品化（`XKS-2026-0012`，暫編） | `COMMERCIAL_POLICY_APPROVED_PENDING_VALIDATION`；目標 `COMMERCIAL_PRODUCT_CANDIDATE_READY` | 總經理統籌 | 研究庫 [決策與價目表](https://github.com/xk2022/some-AI-talking-at-offline/blob/doc/xk-order-v1.1-20261216/20261216_XK-Order-V1.1/05_XK-ORDER-V1.1-DECISION-AND-PRICE-LIST.md)；任務頁 [`XK-ORDER-V1.1-commercialization`](./XK-ORDER-V1.1-commercialization/task-brief.md) | 盤點可重用能力、成本驗證、功能矩陣、法務稅務審閱、市場驗證，形成唯一價目表候選呈董事長 | 是：唯一正式價目表候選與發布須董事長核准 | 2026-12-16 |

> 已封存：永盛精密（`XKS-2026-0001`，合成測試案）——2026-12-12 董事長裁示封存，以後不再更新，不列入上表。
> 青雲、太陽、廣海三案之工單 YAML 最後更新為 2026-12-12，立案 PR 現行合併狀態未於本次逐一重查，以上僅轉載工單與專案資料夾之紀錄。

## 三、GitHub Issues 統一狀態標籤

| 標籤 | 顏色 | 用途 |
| :--- | :--- | :--- |
| `進行中` | `#1D76DB` | 專案或任務目前進行中 |
| `待董事長拍板` | `#FBCA04` | 需董事長核准、簽核或裁決 |
| `卡關` | `#D93F0B` | 遇到阻塞或待外部排除 |
| `已完成` | `#0E8A16` | 專案或階段已結案完成 |
| `專案主追蹤` | `#5319E7` | 專案主追蹤 Issue，對應本表 |

各活躍專案之主追蹤 Issue：Little Me [#95](https://github.com/xk2022/xplore-kaleidoscope/issues/95)、御品園便當 [#96](https://github.com/xk2022/xplore-kaleidoscope/issues/96)、隆通貨運 [#97](https://github.com/xk2022/xplore-kaleidoscope/issues/97)、扶青 RMP [#98](https://github.com/xk2022/xplore-kaleidoscope/issues/98)、L1 公司共用底座 [#99](https://github.com/xk2022/xplore-kaleidoscope/issues/99)。

## 四、強制更新規範

> **各部門於任務結案、PR 送審或階段交付前，須同步更新專案主狀態表與對應 GitHub Issue 狀態標籤，禁止僅留散落日誌。**

1. 更新本表時，須同步更新該列「最後更新時間（UTC+8）」與對應主追蹤 Issue 之狀態標籤（四選一為主狀態，可並存 `待董事長拍板`／`卡關`）。
2. 每日日誌（`20_memory/04_DAILY_LOG/`）僅作補充紀錄，不得取代本表與 Issue 狀態。
3. 本規範同步載於 [AGENTS.md](../../AGENTS.md) §2 與 [每日日誌撰寫原則](../04_DAILY_LOG/README.md)。

### 四之一、專案歷程記錄規範（方案 A）銜接（已生效，董事長 2026-12-13 核定）

依董事長 2026-12-13 核定之「專案歷程記錄規範」方案 A（[XK-DOC-0077](../../00_governance/project-lifecycle-record-standard.md)，已生效），與上列 §四 規範之銜接如下：

1. **已適用方案 A 之專案**：進行中紀錄（含 UAT 部署變更單、排查過程、迭代修訂）一律於專案 repo 作業；日常狀態變化更新該專案主追蹤 GitHub Issue 內文與狀態標籤。本表僅於總部庫 4 里程碑節點（① Stage 1 立項、② Stage 3 開倉搬遷、③ UAT 完整部署成功／驗收通過、④ 正式上線／結案）一次開 PR 登記。
2. **過渡狀態**：
   - 扶青 RMP（`XKS-2026-0008`）：剛進 Stage 3，**即刻適用**方案 A（實際搬移仍依既有授權與董事長核准辦理）。
   - 新案：即刻適用方案 A。
   - Little Me（`XKS-2026-0002`）、御品園便當（`XKS-2026-0003`）、隆通貨運（`XKS-2026-0006`）：進行中舊案，**待各自 UAT 完整部署成功後再一次收斂搬移**；在此之前維持 §四 現行做法。
3. **搬遷後薄指標**：總部庫 `20_memory/03_PROJECTS/<專案>/` 只保留 1 張極簡索引頁（專案代號、專案 repo 連結、搬遷日、里程碑狀態）；報價單與合約草稿仍留總部庫。

## 五、修訂紀錄

| 版本 | 時間（UTC+8） | 撰寫 | 內容 |
| :--- | :--- | :--- | :--- |
| v1.0 草稿 | 2026-12-13 21:35 | XK 維運商務部（OPS_AGENT） | 初版建立：進行中 5 案、規劃中／暫停 7 項、統一狀態標籤與強制更新規範 |
| v1.1 草稿 | 2026-12-13 22:15 | XK 維運商務部（OPS_AGENT） | 新增 §四之一：專案歷程記錄規範（方案 A）銜接與過渡狀態；各專案分支／版本事實未變動 |
| v1.4 | 2026-12-16 | 策衡 Marcus｜XK SYSTEM 總經理 | 標示已生效（PR #100）；更新 Little Me、御品園（已部署 UAT、客戶驗收中）、隆通與扶青 RMP（預算暫停）、FoodFlow（已封存） |

| v1.2 候選 | 2026-12-15（UTC+8） | 本次文件起草代理 | 以最新Base補合約體系0010及Issue107，保留104既有變更，待正式覆核與核准 |

## 合約與法律合規體系 V1.0（2026-12-15補充）

| 事項 | 階段與版本 | 主責與待辦 | 狀態 |
| --- | --- | --- | --- |
| [XKS-2026-0010／#107](https://github.com/xk2022/xplore-kaleidoscope/issues/107) | Master候選V1.1已歸檔main；LEG仍責任候選非正式配號 | DIRECT_AI候選歸檔完成；本輪scope本人review不代原正式QA/Security或律師 | [八檔歸檔證據](../02_TASKS/evidence/XKS-2026-0010/archive-2026-12-15.json)；法律及正式外用條件待完成，pending/candidate/不可對外使用 |

本補充不更新其他專案之既有契約、事件或工程狀態。SEC104-001維持Medium／OPEN；106原正式QA PASS／Security FAIL，例外不恢復。候選PR不得自動合main。

| v1.3 候選 | 2026-12-15（UTC+8） | 本次文件起草代理 | D01～D16商務政策整合與律師交接，正式覆核／法律審閱未完成 |

本輪D01～D16董事長商務政策已核准／法律審閱待完成；唯一正文v1.1及[律師交接章](../../11_templates/stage2-ops-mandatory-contract-template.md#lawyer-handoff)已準備，獨立匯出為固定版本審閱快照，不建平行Master。正式QA／Security待合規獨立Reviewer，個案實值待證、不可對外使用；沿用PR108及Issue107。

## D1 狀態矛盾修正候選（2026-12-18｜CANDIDATE，待董事長審閱合併）

> 來源：董事長 `D1-SUPPLEMENT-01` D1-Q07；營運任務候選 `XKS-2026-0013`（歷史別名 `XKS-MVC-002`）。本節為**候選並列**，不取代、不刪改 v1.4 原列；合併前不生效。證據與每項之原始紀錄、衝突原因、未確認事項見[證據對照表](../02_TASKS/evidence/XKS-2026-0013/d1-status-contradiction-reconciliation-2026-12-18.md)。修正原則：已部署≠已交付；API 健康≠UAT 通過；管理回報≠收款憑證；候選≠生效；查無證據≠未發生。

| 專案 | v1.4 原記載（保留） | D1 候選修正 | 證據（2026-12-18 唯讀） | 待董事長 |
| :--- | :--- | :--- | :--- | :--- |
| Little Me（`XKS-2026-0002`）／#95 | 已部署 UAT；客戶驗收中；報價已定案 | UAT 已部署（`release/uat@87282a1`）；客戶文件交付 `UNVERIFIED`；客戶驗收**未確認**；驗收起算日未確認，**不得宣告逾期**。內部定價已定案≠客戶同意價格；CM-001 ↔ XKS-2026-0002 `PROJECT_RELATIONSHIP_PENDING_VERIFICATION`（不合併） | `release/uat`=`87282a1daec7…`；`main` README 交付矩陣第 5／6 階段全 `?`；Git 內無送達證據；Issue #95 仍停 12-13 快照 | 是：受控 Drive 合約／收款／送達證據 |
| 御品園便當（`XKS-2026-0003`）／#96 | 已部署 UAT；客戶驗收中 | 後端 UAT 已部署（`release/uat@1e4b924`）；前後台與 API 配對未核對；隔離合成訂單 UAT `PLANNED`（待董事長 Access 登入）；店主邀測與客戶驗收**未授權、未開始** | Issue #96：「尚無人工 UAT／店主驗收證據，不能據此請店主驗收」；Q03／D1-Q03 授權邊界 | 是：若 01／03 已送達店主，裁示處理方式 |
| 隆通貨運（`XKS-2026-0006`）／#97 | 預算暫停 | 維持預算暫停；`XKS-2026-0006.yaml` 未載暫停且保留 12 月底排程基線、Issue #97 仍寫開發中＝`EVIDENCE_CONFLICT`；排程基線**不得作為對客承諾**；恢復待合約／訂金核對及最小恢復方案 | `release/dev`=`b40db535…`；Draft PR #35、#37、#38、#39；暫停裁示原文 HQ 庫內未見（`UNVERIFIED`） | 是：暫停裁示原文；是否恢復 |
| 扶青 RMP（`XKS-2026-0008`）／#98 | 預算暫停 | 維持預算暫停；**工單 YAML 從未建立**、02_TASKS 索引未列（`RECORD_GAP`）；Issue #98「無待拍板」與本表矛盾 | 全歷史無 `XKS-2026-0008.yaml`；`release/sit`=`2b80eb12…` | 是：補建工單授權；暫停裁示原文 |

| v1.5 候選 | 2026-12-18（UTC+8） | Grok Bot 工程文件執行員（D1-Q07） | 新增 D1 狀態矛盾修正候選並列節及證據對照表；v1.4 原列不刪改；未改 Issue、DOCUMENT_INDEX（B-04 凍結）及工單 YAML；待獨立覆核與董事長審閱 |
