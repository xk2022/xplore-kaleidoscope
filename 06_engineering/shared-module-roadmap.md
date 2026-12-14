---
id: XK-DOC-0069
kind: document
title: 共用模組 SM 任務卡
status: confirmed
version: "1.1"
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核；2026-12-11 索引與狀態整併"
decision:
  - XK-DEC-0008
related:
  - XK-DOC-0066
  - XK-DOC-0071
  - XK-DOC-0072
---

# SM 任務卡

本文件只記錄**任務、依賴與狀態**；規則見 [共用模組開發規範](shared-module-development-standard.md)（`XK-DOC-0071`），現況證據見 [Repository 盤點](shared-module-inventory.md)（`XK-DOC-0072`），總覽見 [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`）。

每項須依既有 PR 流程提交證據、測試及驗收；未核准不得購買資源或重構既有業務產品。

| ID | 範圍及交付物 | 依賴 | 驗收 | 狀態 |
| --- | --- | --- | --- | --- |
| SM-001 | 規範、決議及索引 | 無 | 公司 CI 通過及合併 | 已合併（PR #33）；編號整併見 `XK-DEC-0008` |
| SM-002 | 九庫盤點、來源及依賴矩陣 | 無 | 逐項證據與缺口確認 | 部分完成 |
| SM-003 | BASE 責任與 Maven 基礎 | 001,002 | 純 Java 與依賴測試 | 待啟動 |
| SM-004 | UPMS 模組化 | 003 | 契約、核心與隔離測試 | 待啟動 |
| SM-005 | BOM、套件發布 | 004 | 固定版本、免費額度及權限驗證 | 待啟動 |
| SM-006 | Starter、安全驗收 | 005 | 授權、遷移、整合測試 | 待啟動 |
| SM-007 | LeadFlow 整合 LF-003C | 006 | 回歸與獨立資料隔離 | 待啟動 |
| SM-008 | 前端共用套件 | 007 | API 相容及主題驗收 | 待啟動 |
| SM-009 | ADM 評估 | 002,003 | 責任與抽離方案 | 待啟動 |
| SM-010 | 既有產品漸進遷移 | 007 | 個案核准及回歸 | 待啟動 |
| SM-011 | TOM、FMS 評估 | 002 | 領域與重用證據 | 待啟動 |
| SM-012 | 集中身份及 SSO 評估 | 007 | 需求、安全與成本決議 | 待啟動 |

優先序：Little Me 與隆通貨運交付優先。

> 沿革：原編號 `XK-DOC-0069` 未撞號，沿用；2026-12-11 僅將狀態併入表格並補充文件分工連結。

---

## 三階段戰略整合路線（2026-12-14 V1.0 候選）

本節僅整合任務關係、驗收出口與工程停止點；不覆寫上方 SM-001～012 歷史狀態，不以文件保存或 PR 合併代表工程完成。公司戰略見 [主文件](../04_products/product-development-strategy.md)，架構、命名與遷移設計見 [DOC0074 第 11 章](shared-modules-product-plan.md#三階段戰略技術設計候選2026-12-14)，完整能力資料見 [Catalog](shared-capability-catalog.md)。

### 同一工作脈絡與候選來源

- 既有 `XKS-2026-0009`／`XK-SM-V2-MASTER` 關聯 L1 主追蹤 [Issue #99](https://github.com/xk2022/xplore-kaleidoscope/issues/99)，V2 Master＋Enterprise 候選為 [SSOT PR #103](https://github.com/xk2022/xplore-kaleidoscope/pull/103) 與 [brain PR #32](https://github.com/xk2022/company-brain-docs/pull/32)；不另建平行工程專案或重新配 SM 編號。
- 查核來源固定 SSOT Head `70b580090ef21a49b9b569c19afd51f67e3cc9a0`、brain Head `fd7ea86e02341647a01c6762d50e25440a2cedda`。V2 ADR0013 的管理來源確認與 `publication_status: candidate` 分開記錄。候選 Phase1／1A／1B 完成是前輪唯讀聲明，不是本輪重跑 Build、三案實證或安全簽核。
- 原 Master Q1=B 完整架構、Q2=A 八分支 Library 語意、Q3=A 庫內統一／跨庫獨立版本、Q4=B 三庫全面重構；Enterprise E-Q1=C 完整目錄、E-Q2=16 項優先評估均保留。Foundation Rename 是延續的命名遷移規劃，不增加新庫或新能力授權。
- 本次僅公司文件規劃、規範整合、必要唯讀查核與 B 級文件 PR；實際工程一律未執行。工單與新文件配號以本輪最新索引核對結果為準；不自行把 XKS 任務碼當成新取得的 XS 工單號。

### Stage 與既有 Phase／SM 對照

Stage 是公司資產成熟度；Phase 是 Master 工作包，SM 是既有任務卡，三者不得混作狀態。

| 戰略 Stage／工作包 | Master／SM 對應 | 必要出口 | 本次狀態與停止點 |
| --- | --- | --- | --- |
| 共通治理與文件整合 | Phase0／0A；SM-001；ADR0013 與本次戰略 ADR 候選 | main／AGENTS／索引／PR／生效查核、衝突矩陣、權威責任、兩庫候選、固定 Base／Head／Tree、隔離適用角色覆核與董事長核准 | 文件候選；不自行合併。正式 QA／Security 工具角色未決時標待覆核，子代理技術評閱不補認公司雙 PASS |
| Stage1：Foundation 重構前來源凍結 | Phase1；SM-002 | 三庫所有有效 ref／Tag／未合併 PR、Commit／Tree、能力保留矩陣、實際依賴／Migration／安全／法律 hold、回復基線 | 本次僅讀取既有證據；最新工程基線須開工前重查，main README-only 不代表無能力 |
| Stage1：Core 全面重整 | Phase2；SM-003／006 | 原 8 目標有有效內容、純 Java Contract、BOM 跨庫解耦、可選裝配、TLS／Security／PII／Audit／API 相容測試與乾淨 Consumer | NOT_RUN；治理生效、合法來源與工程令成立後才開工；未解成功碼／錯誤格式／分頁衝突不得強推產品 |
| Stage1：Identity 全面重整 | Phase3；SM-004／006 | core／starter／tenant 原 3 目標；保留未合併有效能力、單租戶預設、選配 FORCE RLS、Session／Credential／權限／Migration 回歸 | NOT_RUN；既有 HIGH、分發 hold 或 RLS 缺證不由重構解除；tenant 穩定標記待 RMP 實戰 |
| Stage1：Admin 全面重整 | Phase4；SM-008／009 | 原 9 npm 套件與隔離 playground；npm Workspaces 候選、真實 pack 乾淨消費、exports／型別／peer／樣式、server-safe／Next／Vite | NOT_RUN；不啟動條件式 B10 後端、不改產品 package manager；工具選型與舊 pnpm 差異待治理處理 |
| Stage1：Golden Path 整合 | Phase5；SM-003／004／006／008 合成驗收 | 登入／權限／CRUD／API／Migration、單租戶＋tenant 選配、安全及契約正反向、固定來源與產物 Hash | NOT_RUN；不改真實產品、不新庫；合成 Consumer 不替代 SM-007、RMP、產品 UAT 或發布 |
| Stage1：本機封裝與固定快照準備 | Phase6；SM-005 僅本機準備部分 | 本機 Maven／npm package、來源 SHA／Tree、Hash、Lock／SBOM、CHANGELOG、Migration Guide、相容矩陣、重建與回復證據 | NOT_RUN；Registry、正式 Tag、release 晉升、遠端套件發布與部署不在本次範圍 |
| Stage1：Foundation 全面命名遷移規劃 | 串接 Phase1～6；不新編 SM | 三庫 Repo／Maven／Java／npm 新舊映射、完整引用與整合影響、相容期、版本與回復清單、正式命名決策 | 已規劃候選；實際改名與改碼 NOT_RUN，另案精確授權後執行，保留原 ID／歷史／分支 |
| Stage2：完整目錄與優先實證 | Phase0B／1A／1B／7；SM-002／011 | 去重能力、16 優先項三案證據、第三方版本／授權／安全／分發與成本、Package→Artifact→Repository 生命週期 | Catalog 規劃；候選無等同工程授權；第三案規格或不同責任不補認三振 |
| Stage2：條件式共用能力抽離 | Phase4A；個別既有任務依核准延伸 | 三振、獨立封裝價值、責任、測試安全、維護與合法來源、工程授權全部成立 | NOT_RUN；不得以全量目錄或16優先自動新增 Artifact／Repo，不擴 DEC0012 例外與 ADMIN 上限 |
| Stage3：五大產業產品候選 | Phase7 長期規劃；SM-010／011 只作關聯 | 同業第三案門檻、可重複交付與升級回復、IP、實際客戶採用與維護／毛利量測、正式產品授權 | 已規劃候選；不建 `xk-product-*`、不以既有 App 自動變標準產品、不立即回填客戶 |
| 後續另案實戰／發布／平台 | SM-005 遠端發布、SM-007、SM-010、SM-012 | 首驗順序、RMP 實戰、SM-005 權限／額度／零成本、對應產品／Registry／release／部署明確核准 | 待決或未執行；集中入口／SSO／統一 SaaS 不在本次授權 |

原 SM-005→006→007→008 時序與 V2「治理後三庫本機重構先行」候選差異保留；V2 正式生效前不以新時序當現行規範。V2 若正式生效，合成本機工程不需先啟用 Registry，但 SM-005 遠端門檻、LeadFlow／RMP 真實首驗、SM-010 舊案觸發與個案核准、SM-012 SSO 另案仍保留。

### 下一階段最小啟動包與工程停止點

建議董事長先審閱本次文件候選，處理正式覆核角色／工具適用與候選依賴，再由有權人按標準 Merge Commit 合併並遠端讀回；AI 不合併公司 B 級 PR。兩庫有變更時，先確定 SSOT 主文件之正式版本與生效範圍，再使 brain 引用對齊；未合併引用標 candidate，不以兩庫互引補認生效。

未來每個三庫工程工作包的啟動資料至少有：實際目標庫／分支與工作範圍、最新固定 Base、來源 SHA／Tree、能力保留及相容矩陣、合法來源／IP、有效外部整合基線、適用安全 hold、測試命令／環境、輸出／回復與獨立覆核安排。八分支只表示 Library 成熟度與消費驗收，不是八套環境；一般 DEV 持續授權不含 release/dev 晉升、CI／部署或 Registry。未知整合、403、測試未跑及未解安全均如實記錄。

本次最小待管理確認包括：正式 QA／Security 的適用覆核角色；精確 Head 核准及兩候選關係；LeadFlow 與 RMP 首驗先後／並行；Foundation 全面命名的實際遷移授權與必要契約取捨。IP／來源複用、Artifact／Repo 抽離、產品立項、Registry／release／Tag／部署須於相應下一案提出，不在戰略文件一次包裹放行。DOC0075／0076 既有 P1～P5、C1～C6 管理來源已確認者不重問，與 V2 候選變更之衝突仍需精確範圍及生效證據。

每階段保存實際成果、未完成、失敗／有效重測、工作分支／Commit／Tree／PR、原始證據與回復方式；Base／Head／Tree 變動即重核受影響驗收。連續兩次因 L1 缺陷退回或 HIGH 以上之停損、客戶交付優先、法律／合約／發布 hold 保留。Little Me、御品園、隆通貨運及其他既有產品維持原交付排程，不為新版底座立即重構。新增現金支出 NT$0。
