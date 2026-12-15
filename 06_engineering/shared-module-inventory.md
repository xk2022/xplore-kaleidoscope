---
id: XK-DOC-0072
kind: document
title: 共用模組 Repository 盤點
status: confirmed
version: "1.8"
publication_status: candidate_update
publication_approval_status: awaiting_final_head_approval
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核；2026-12-11 編號重編與整併（SM-002）；2026-12-15 XKS-2026-0009 D01～D04增量及穩定化固定工程證據，候選非最終Head合併核准；2026-12-15 董事長D05～D08收斂與持久化授權（非設定PASS／最終Head核准）；2026-12-15 四庫完整必要工程保存交辦（非安全基線補認／DEV或main核准）"
decision:
  - XK-DEC-0008
related:
  - XK-DOC-0066
  - XK-DOC-0071
  - XK-DOC-0069
---

# 共用模組 Repository 盤點

> **沿革**：原編號 `XK-DOC-0068` 與 [工程持久化與證據保存](engineering-persistence.md) 撞號，2026-12-11 重編為 `XK-DOC-0072`；內容不變，僅補充快照說明與連結。

本文件只記錄**現況證據**（SM-002）；底座定位與模組藍圖見 [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`），開發規則見 [共用模組開發規範](shared-module-development-standard.md)（`XK-DOC-0071`），進度見 [SM 任務卡](shared-module-roadmap.md)（`XK-DOC-0069`）。

**快照時間：2026-12-01**（SHA 為當時 main；之後異動須重新盤點，不得視為現況）。指定九庫皆有成功讀取紀錄。以下為 main 檔案樹級證據，不代表逐行審查或套件已發布。

| Repository | SHA 前八碼 | 現況 |
| --- | --- | --- |
| xplore-kaleidoscope | 01950fa5 | 公司規範 |
| xk-base | 50878ed0 | README，未見 Maven 工程 |
| xk-upms | 9a887951 | README，未見 Maven 工程 |
| xk-adm | abffd890 | README，未見 Maven 工程 |
| xk-app-logistics | 01fb1bae | UPMS SecurityConfiguration、V2 UPMS、V3 ADM migration |
| xk-app-rotaract | 4a771243 | SecurityConfig、AuthService、V3 scoped roles、V7 audit |
| xk-app-little-me | e1341ced | 產品 SecurityConfig |
| xk-app-leadflow | c673594d | main 未見 Maven 工程 |
| xk-delivery-longtong | 373b37c5 | main 未見 Maven 工程 |

三個共用庫授權已恢復；不得重建。Logistics 為抽離候選，Rotaract 為範圍授權參考；尚未確認程式碼相容性、授權、POM 依賴與安全行為。LeadFlow 未合併分支須另查。SM-002 深度盤點尚未結案；不得將檔案存在視為功能驗收。SM-003/004 前須補齊來源與依賴矩陣。

## Phase 0：規範衝突與生效證據（2026-12-14）

任務 `XKS-2026-0009`；本節是既有盤點文件的治理證據更新，不是另一套規範。工程 Phase1 尚未啟動，前述2026-12-01快照及DOC0074／0075來源均不得當最新工程事實。

- SSOT main `63c8584a6e0133a313a72ffe245a948fad693b01`／Tree `8d327b561c58bb87210d9d1f8fa956ee73987de4`；brain main `3aaa89181347a59e90df83c40074af53b1327930`／Tree `d687fac9b3dd083fdce524ab958453b0819f9028`。
- 兩庫讀取main、AGENTS（SSOT有；brain現行Tree無AGENTS，改讀ENGINEERING_STANDARDS／CHARTER／GM手冊）、正式索引及開啟中PR；API兩庫open PR均 `[]`（本次建PR前）。本機完整Git副本再驗來源一致，未以README計畫推認能力。
- 配號掃所有可達分支388個Commit、完整歷史差異、archive及正式索引。正式DEC最大0012；歷史0100／0101見 `d16745a` 的 `13_automation/tests/test_quality.py`，為測試樣本，且DEC0010／0011已註記；0013未被正式使用。XKS0008已由RMP使用，故新任務0009關聯既有Issue99，非另建重複專案。processed目錄僅.gitkeep，active／projects無本次V2重複任務；L1既有項目關聯保留。

### 逐條規範衝突矩陣

分類限：無衝突／本次管理決策已授權修訂／需額外管理決策／歷史文字未同步／證據不足。同一文件可因條款不同分列，不用單一狀態掩蓋差異。

| ID／精確位置（本次Base） | 舊規則或證據 | 分類 | 本次處理與停止界線 |
| --- | --- | --- | --- |
| DOC0040 §2表與業務錯誤碼區間；DEC0012 D3 | E04xx／E05xx／E1xxx與語意碼衝突 | 本次管理決策已授權修訂 | 在0040／0066原文提出語意碼候選，保留四欄位與成功0000、HTTP及deprecated大版本；本PR生效前不改工程，不補認DEC0012歷史Gate。 |
| DOC0045 §1／§4 | 產品部署架構／多租戶另核准 | 無衝突 | 補Library可嵌入範圍，tenant設計屬此次核准，產品實際採用仍另案；技術版本與TLS不降低。 |
| DOC0046 §1.4 共用庫 | 依核准需求裁減 | 本次管理決策已授權修訂 | Q2 A三庫完整八分支；Library成熟度非四套服務，禁develop，保留main純文件。 |
| DOC0046 §1／1.2／1.3／§2～4 | Merge、三級寫入、角色隔離、release-only、V9 L0～L4與Required Checks | 無衝突 | 全部保留；B級不自合，C級工程待治理生效；不改保護、Workflow或整合設定。 |
| DOC0048 §2.1／INFRA分支導航 | 共用庫工程結構按DOC0071 | 無衝突 | 補Library README實作／計畫／證據分欄；不強迫網站部署／空目錄。 |
| DOC0066 紅線2與§2；DEC0012 D1 | 第三案抽離／三核四擴充上限7 | 本次管理決策已授權修訂 | 只允三既有庫全面重整先行；L2及新業務三振不變；8／3／9為庫內套件，不是新增20個頂層模組。 |
| DOC0066 §1 UPMS／ADM | 認證中心與後續可拆微服務措辭 | 本次管理決策已授權修訂 | 可嵌入Library／Starter；SSO／獨立身分服務、ADM backend實作不在此次範圍。 |
| DOC0068 §二1～5 | GitHub持久化、WIP、必要證據、非通用雙備份 | 無衝突 | 逐Phase安全保存及讀回；保存與整合／發布分開，具體阻擋不擴為全停。 |
| DOC0069 SM005→006→007→008時序 | 原先產品整合／Registry依賴 | 本次管理決策已授權修訂 | 三庫本機工程可先行；SM005遠端發布、LeadFlow／RMP實戰、SM010／012另案保留；舊狀態不冒充新盤點。 |
| DOC0070 §1～3 | SSOT／brain分工與衝突優先 | 無衝突 | 正文只在SSOT；brain僅工程路由與引用。§2舊代表檔名非當前brainTree，修引用入口。 |
| DOC0071 §2～4 | 泛用工程模組、SemVer未定粒度、RC先LeadFlow | 本次管理決策已授權修訂 | 在原文件建V2工程規範、完整庫內清單、統一／獨立版本、能力保留及驗收；實戰順序另列不自選。 |
| DOC0072 2026-12-01快照 | 當時main無工程 | 無衝突 | 本輪只治理盤點，Phase1另查dev及所有有效候選，不以此宣稱三庫空白。 |
| DOC0074 §7.1與§7.2.1；DEC0008正文；DEC0012四 | 0071寫LeadFlow，0074表擬改RMP但明列未決 | 需額外管理決策 | 保留兩者首驗門檻，僅三庫先工程；董事長確認先後／並行前不得結案首驗；合成Consumer≠產品UAT。 |
| DOC0074 §7.2.3／DEC0012六 | 客戶通用碼複用合約尚待確認 | 證據不足 | 不移動產品碼；Phase1查三庫來源／LICENSE／分發，必要合約證據缺失阻擋受影響來源，不全面停其他獨立工程。 |
| DOC0074 §6／DOC0075 G0～G5 | 四倉／開倉、N-5零舊碼、RMP時序 | 本次管理決策已授權修訂 | 原文加本次適用界線；沿用既有三庫，保留有效能力，xk-ops-template與產品修改非此次範圍。 |
| DOC0074 §3.2／Step3、DOC0075目錄與出口 | pnpm＋Turborepo／原始碼exports與本次npm Workspaces／實際打包消費不同 | 本次管理決策已授權修訂 | DOC0071 §6採npm Workspaces，既有lock／腳本／exports依保留矩陣遷移，實際pack後乾淨消費端驗證；不改產品工具鏈。 |
| DOC0075 §4.1 vs DOC0040 | RMP RFC9457／Problem與通用四欄位 | 證據不足 | 通用四欄位不改；產品特定既有契約列Phase1能力／契約相容矩陣，禁止吞併或靜默刪除，必要重大變更另決策。 |
| DEC0012 D5 vs DOC0075 §9 A1 | app.tenant_id／app.current_tenant_id不同 | 證據不足 | 保留差異，Phase1依有效實作／契約固定與驗證遷移，不直接重新命名。FORCE RLS等隔離要求不降低。 |
| DEC0008／DEC0012 D4 | 不重構既有產品／舊案漸進回填 | 無衝突 | 此次三共用庫重整非產品全面回填；產品碼一律不動。 |
| DEC0012 D2與DOC0071 §3 | SHA快照→SM005＋RMP實戰＋Registry／release授權 | 無衝突 | 保留全部門檻；只本機封裝，不遠端package／Tag／release／部署。 |
| DEC0011 §三／DOC0045 §3 | PostgreSQL17、verify-full＋channelBinding、RSA/ECDSA；JDBC HIGH | 無衝突 | 工程須重驗實際版本及修補，舊案例外不轉授三庫，不以升版字樣解除。0011發布缺證見後表。 |
| DEC0007／README／工作索引V9候選文字 | 與PR43正式合併／讀回及AGENTS、0068相反 | 歷史文字未同步 | 依實證同步入口與publication欄位；保留原候選核准與Squash歷史，不追改歷史。 |
| DEC0009／決議索引 | candidate但PR52＋brain17已有核准／覆核／讀回 | 歷史文字未同步 | 依實證記合併，保留QA/Security非完全隔離原始限制，不追認額外Gate。 |
| DEC0012／0074／決議索引 | candidate但PR90已雙親合併 | 歷史文字未同步 | 登記真實合併與本輪讀回，不自填effective。 |
| DEC0012 PR90核准與QA／Security | 精確董事長Head核准存在，兩角色結果未查得 | 證據不足 | 不補認歷史Gate；本次新條文完整新QA／Security及董事長流程。 |
| brain ARCHITECT_AGENT §8／ARCHITECTURE部門工具限制 | 架構職務原不使用Codex | 本次管理決策已授權修訂 | 本次董事長明示架構及執行負責人之任務例外，非全公司工具權限變更。 |
| brain QA_AGENT §5／SECURITY_AGENT §8；DEC-2026-1211-04 §一4 | QA及Security禁用Codex，以維持角色分離 | 需額外管理決策 | 本次指定架構與執行負責人不自動擴為覆核工具豁免；獨立Codex子代理的技術評閱可保存，但正式雙PASS待董事長明示此案例外或另派授權角色。不得在未確認前合併。 |
| brain DEVELOPER_AGENT §4 vs SSOT0046 §2.1 | 仍說逐案董事長核准所有Merge | 歷史文字未同步 | 以SSOT一般DEV持續授權為準，本輪僅B級不影響；不趁本案全面改派工制度。 |

### 獨立查核實證摘要

#### 發布事實（原始獨立只讀查核）

查核者：`/root/publication_audit`（未撰寫治理候選）；查核日：2026-12-14 UTC。
固定現況：xk2022/xplore-kaleidoscope main `63c8584a6e0133a313a72ffe245a948fad693b01`，Tree `8d327b561c58bb87210d9d1f8fa956ee73987de4`；本輪遠端 PR open 清單 `[]`。此文件是查核工作紀錄，不是新正式規範、不追認歷史 Gate。

##### INFRA-002 V9

- [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43)：API `merged=true`，`merged_at=2026-12-08T06:42:39Z`，Taipei `2026-12-08T14:42:39+08:00`。
- approved candidate Head `2f37b55a99b8e44ba7fed95023170b76a64cc59d`；actual merge `c6663118ad290793cbd19b3cb00167610b852b21`；actual Git Tree `c68bd5ee9ff93af3de581ec16d0f1a65205ccc8b`；唯一 parent `e0c6c6fadedf897463291f8dc8cf82a515de15e1`，符合當時 Squash 方式。
- PR body 的「XK-INFRA-002-V9-PROD 正式發布驗收」記錄明確本輪核准、COMPLETED、19 份逐檔完整 UTF-8／blob／SHA256 讀回、獨立覆核、固定 Tree、原永久分支保留與補償控制。Git API actual merge Tree 與此紀錄一致。PR43 issue comments、reviews、inline comments 均空；不能把 body 外的獨立核准紀錄虛構出來。
- 現行 `10_decisions/2026-12-08-infra-002-v9.md:49`、AGENTS §3、DOC0068 均明記 V9 正式生效。該 ADR `:8` 仍 `publication_status: candidate`，`:14` 仍候選標題；`10_decisions/README.md:43,60,62-64` 仍說候選未生效，與真實合併、讀回紀錄及同檔發布結果矛盾。分類：**歷史文字未同步**；不可根據一個 stale 欄位否認已查得的實際合併，也不可把歷史候選過程抹掉。

##### V9 後續治理

| PR | merged_at UTC | actual merge SHA | actual Tree | 邊界 |
| --- | --- | --- | --- | --- |
| [#44](https://github.com/xk2022/xplore-kaleidoscope/pull/44) | 2026-12-08T07:33:55Z | `24e00d84372678f83a6c70a3e1c73d82dc3f4cd9` | `4cea55db5238da689d1fde4f6dc0d4e90c5ea394` | 程式整合改 Merge Commit；當時 doc/main 仍 Squash；actual commit 單親。 |
| [#50](https://github.com/xk2022/xplore-kaleidoscope/pull/50) | 2026-12-11T09:02:57Z | `14d5b9fd9eb9588f7f3ce287248eb2db4e2e0ad9` | `3764748490430014beaee3e7dd2b467406877891` | 所有分支含 doc/* 禁 Squash/Rebase；actual commit 雙親。 |
| [#52](https://github.com/xk2022/xplore-kaleidoscope/pull/52) | 2026-12-11T15:05:00Z | `80a68f60ecdb5c2a1a0ea249357c5e695458e8fb` | `3e064209ddea49fe1f86be257d145ecc5222f90f` | DEC0009／DOC0046v1.12 三級寫入、工作分支規則、單帳號覆核；actual雙親；不改 R8。 |

PR52 exact Head `e8c30bdd0c8042a0970998ffbd616f010698a9a2`，QA [comment-7623068113](https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7623068113)、Security [comment-7623069128](https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7623069128)、董事長 [comment-7624651963](https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7624651963) 均綁定此 Head。QA/Security 原文已揭露最新純文字 delta 與撰寫角色非完全隔離，應保留其限度。

DEC0009 另要求雙庫均合併讀回：[company-brain-docs PR17](https://github.com/xk2022/company-brain-docs/pull/17) `merged_at=2026-12-11T15:05:08Z`，Head `28ee09d1dcde7a3d981aab069b90cb310a5bd0a7`、merge `986cdeba5a1da4cbfff7ddeff8061928ca30cb15`；QA comment-7623070194、Security comment-7623071244、董事長 comment-7624654452 均精確此 Head。20_memory/01_COMPANY/decisions/2026-12-11-github-governance-r1-r10.md 的第五節記錄雙庫合併讀回及 EFFECTIVE。DEC0009 ADR:8、:16 與 index:45、:68 尚為 candidate，分類 **歷史文字未同步**。

##### DEC-0012 actual publication

- [PR #90](https://github.com/xk2022/xplore-kaleidoscope/pull/90)：API merged=true，closed；`merged_at=2026-12-13T03:32:13Z`（Taipei `2026-12-13T11:32:13+08:00`）。
- exact Head `6df458dc69855a3db5591b641efa6ed65a26a2fe`；base `e0f29611bcf9117f83d111182ff1f7af084d2122`；actual merge `f776049faab5b33529f6376b64af7802bbe0d1d5`；Tree `d235c9d37b608fc5158e7d27b14af8ef7f476333`；actual parents 正是 base＋head，標準雙父節點 Merge Commit。
- 董事長 [comment-7665203537](https://github.com/xk2022/xplore-kaleidoscope/pull/90#issuecomment-7665203537)：`CHAIRMAN-APPROVED 6df458dc69855a3db5591b641efa6ed65a26a2fe (2026-12-13, t633s2661)`。
- PR90 issue comments 僅此董事長留言；reviews `[]`；inline comments `[]`；PR body 與 ADR:20,129 要求獨立 QA／Security，但此次可見來源無兩者結果。分類 **證據不足**，不能把合併等同全部治理 Gate PASS。
- ADR:8 `publication_status: candidate`、:16 條件式未生效文字；0074:19 candidate；index:48 candidate。與已核准已合併事實的狀態文字未同步必須揭露；**本查核不自行把 publication_status 改為 effective，不補認缺少的獨立覆核或歷史讀回時刻**。
- 本輪只讀查核已從 exact approved Head、actual merge、現況 main 逐檔取得下列三檔完整內容與 blob，三者完全相等。這是 **2026-12-14 的新讀回事實**，不是歷史讀回證據。

| 路徑 | Head＝Merge＝現況 main blob |
| --- | --- |
| 10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md | `b942c92cc48bb467827d9c37d48eae0745907089` |
| 06_engineering/shared-modules-product-plan.md | `352082337019b201539ff78bf60d456bfec7228b` |
| 10_decisions/README.md | `4317684ea8aa95d25aaeee981f8b3211b90780ea` |

##### 新決議的關係與最小待核示

| 議題 | 精確舊條文 | 判定與處理 |
| --- | --- | --- |
| LeadFlow／RMP 首驗順序 | DEC0008:16 LeadFlow 首案；DOC0071:44 RC先LeadFlow；DEC0012:77明列尚待核示 | **需額外管理決策**。本次 B/A/A/B 允許三庫先工程重構與合成驗收，但未明言取消任何真實產品首驗，故保留兩者為另案 Gate，不自行選一個優先或標已完成。 |
| 三振法則 | DOC0066:28、DEC0012:83-93 | 本次 Q1/Q4 已授權三庫完整工程重整之時序修訂；L2、新業務／新增七模組外項目仍回原條件。不得將全面重構解讀為任意新增能力。 |
| 七模組上限 | DOC0066三核心＋四擴充；DEC0012:88 | **無衝突**：8 artifacts／3 artifacts／9 npm 套件位於三核心 Repo，不等於20個頂層共用模組。TOM/FMS 平級領域不納ADMIN上限（DOC0071:53）。 |
| Registry | DEC0012:50-53、:92 | **無衝突**：固定SHA整包快照；SM005＋RMP實戰＋董事長Registry/release授權全部成立才啟用。工程封裝與合成Consumer不能替代。 |
| 舊案回填 | DEC0012:64、:95-103 | **無衝突**：本次三庫重構不授權Little Me等產品改碼；舊案觸發條件、逐模組、個案核准保留。 |
| 八分支 | DOC0046:47,108共用庫依核准裁減 | **本次管理決策已授權修訂**：BASE/UPMS/ADM完整八分支；Library成熟度，不等於四套營運服務；不得建立develop。 |
| 版本 | DOC0071:44僅SemVer未定統一粒度 | **本次管理決策已授權修訂**：庫內統一、跨庫獨立；不授權遠端發布、Tag、release晉升。 |
| 早期底座API | DOC0040／0066數字錯誤碼 vs DEC0012語意碼 | 歷史條文未同步且 DEC0012整體治理缺證；可依本次Q1與明示語意碼條件提出原文修訂候選，正式合併生效前不執行工程。 |

##### 本輪執行限度

未修改任何遠端、產品、外部整合或治理規範。API metadata主分支 `protected=false`、required contexts/checks `[]` 為當下讀取事實，不能當作無外部整合或無其他Required Checks的證明。保護／補償與遠端保存的有效基線由主執行另查。

### 補充查核：DEC0011與治理庫遠端保存

#### DEC0011／遠端保存基線

查核者 `/root/publication_audit`；2026-12-14 UTC；全程只讀，未改設定、未觸發CI。GitHub plugin不能列 workflow collections，該項改用已授權 `gh api` GET；未讀取任何secret值。

##### DEC0011 真實合併與缺證

| 項目 | xplore-kaleidoscope PR72 | company-brain-docs PR30 |
| --- | --- | --- |
| PR URL | https://github.com/xk2022/xplore-kaleidoscope/pull/72 | https://github.com/xk2022/company-brain-docs/pull/30 |
| merged_at UTC | `2026-12-12T14:47:20Z` | `2026-12-12T14:47:17Z` |
| Taipei | `2026-12-12T22:47:20+08:00` | `2026-12-12T22:47:17+08:00` |
| approved candidate Head | `90095b5a73c4f2162ee0ffce13ab6dfdb0fc7f91` | `38167966fa2abe327e72a27ec54cfa7c070d44f9` |
| actual merge | `1054f2d5fa9908c6970defc0a7ca467c15554f65` | `3aaa89181347a59e90df83c40074af53b1327930` |
| actual Tree | `4e0b966e0b343692b96c9b413080107304095327` | `d687fac9b3dd083fdce524ab958453b0819f9028` |
| actual first parent | `99a11f13f2a80b669ae644e4b2dd4bc8664ede99` | `9c9235aeae78e29a7982a54099149026261099c1` |
| actual second parent | exact Head above | exact Head above |

兩個 actual merge message 均明記「CHAIRMAN-APPROVED：經董事長 2026-12-12 22:47 核准，由首席私人管家代為合併。」故可證明真實標準雙親合併及合併紀錄所載管理核准；兩 PR issue comments 與 reviews 均 `[]`，未找到符合 DOC0046 §1.3 的 exact `CHAIRMAN-APPROVED <full Head SHA>` 留言或獨立 QA／Security 結果。不能把 merge message 冒稱該格式留言或完整治理 Gate PASS。

DEC0011 ADR仍 `publication_status: candidate`（:8）、:16條件式未生效、:57「本PR僅開立不合併」；index仍候選，與已合併事實不一致；分類為**歷史文字未同步＋獨立覆核與歷史讀回證據不足**。本輪固定 Head／actual Merge／current main 的 ADR 完整內容SHA256相同 `58f06f30fda6e8b7f454f9d5b783cff24055d1eca8ae5e274903dd8238f3429f`，此為本輪讀回，不回填歷史完成時間。採用此安全基準不代表套用任何既有專案的風險接受單；其他repo需個別查適用性與修補狀態。

##### 當下遠端讀回

| 檢查 | xplore-kaleidoscope | company-brain-docs |
| --- | --- | --- |
| Repo ID / visibility | `1431260636` / private | `1489455680` / private |
| caller permission | admin=true / push=true | admin=true / push=true |
| main SHA | `63c8584a6e0133a313a72ffe245a948fad693b01` | `3aaa89181347a59e90df83c40074af53b1327930` |
| main Tree | `8d327b561c58bb87210d9d1f8fa956ee73987de4` | `d687fac9b3dd083fdce524ab958453b0819f9028` |
| allow_merge_commit | true | true |
| allow_squash_merge / allow_rebase_merge | false / false | false / false |
| delete_branch_on_merge / allow_auto_merge | false / false | false / false |
| branch main metadata | protected=false；required contexts/checks=[] | 同左 |
| GET branches/main/protection | 403 Resource not accessible by integration；UNKNOWN | 同左 |
| GET rulesets?includes_parents=true | 403 **Upgrade to GitHub Pro or make this repository public to enable this feature.** | 同左 |
| fixed main native check-runs | total_count=0 / [] | total_count=0 / [] |
| fixed main commit statuses | total_count=0 / []；aggregate state=pending | 同左 |
| current main .github/workflows tracked files | 0 | 0 |
| workflow registry | URL Audit ID `431213355` active，path `.github/workflows/url-audit.yml` | total_count=0 |
| workflow history latest run | `47244751329`，2026-12-04T01:35:30Z，pull_request，failure，docs/infra-001-ci-governance；非本任務 | total_count=0 |
| hooks list | 403 Resource not accessible by integration；UNKNOWN | 同左 |
| Actions permissions | 403 Resource not accessible by integration；UNKNOWN | 同左 |

上述 endpoints 為 `https://api.github.com/repos/xk2022/<repo>` 下對應唯讀路徑。Repo metadata中admin=true不代表整合token擁有administration讀取能力。rulesets原生升級訊息可支持免費私有庫方案限制，**不是保護已啟用，也不是補償已完成**。check-runs=[]、statuses=[]僅說該固定commit未產生實際檢查，不是CI_PASS，不代表未來PR沒有required check。

xplore URL Audit 的舊 workflow 在 `ab840735b4c74d367ccd1714cfbad025f8d10c22` 已刪檔，原 trigger `on: [push]`；目前main無該檔、候選若不帶回 `.github` 可確認無本樹原生workflow定義。registry `active` 必須原樣揭露，不得宣稱已停用。歷史其他工作分支仍可能帶workflow，不能推廣為全repo所有refs皆無觸發。

##### 可沿用與仍未知的外部安全基線

- xplore：PR42/43 body中已有管理者人工確認本公司純文件庫沒有本次遠端保存外部副作用、明確解除INTEGRATION_NOT_VERIFIED；V9 PR43明確沿用。範圍僅此公司庫、普通doc工作分支保存、未變且有效；原403仍UNKNOWN。若主執行確認本次refs／設定未變、無異常，可沿用，不需重複全查。
- brain：完整main及Git history未找到逐repo一次性人工無副作用基線；PR搜尋「基線」「Webhooks」零結果，「外部」僅找到資料禁止條文與權限規範，不是部署／Agent／DB／計費設定確認。workflow0、run0無法證明GitHub Apps、外部Preview／Agent／Autofix／DB integrations不存在。
- 因此brain **外部整合基線證據仍不足**。最小補救是管理者提供既有有效基線連結，或只確認此private純文件庫之本次doc/* push／PR不會啟動未授權部署、Agent修改、DB分支/Migration或費用；不要求給token、不需採購或改外部設定、不擴大停止其他安全獨立工作。若有此證據，保存至既有PR／工單即可。

本查核不對任何PR預填COMPENSATING_CONTROL_PASS；本次B級PR仍待獨立QA／Security、固定Base/Head/MergeTree、董事長精確SHA核准、合併後實際遠端讀回。

### 遠端保存基線判讀（Security獨立覆核）

上述brain基線UNKNOWN保留，不等於外部安全PASS。依DOC0046 §3.1，未知需登記與最小補證，但僅具體安全保存阻擋才停止受影響操作；目前未查得部署／計費或自動修改的實際觸發證據。本次僅不含Workflow的doc工作分支保存與純文件PR，可依既有授權進行；若出現實際副作用立即停止受影響操作，不改整合設定。此判讀不代替合併前Required Checks／保護或有限有效補償與董事長核准。

### Phase 0／0A 實際評分與能力保留狀態

以下為未參與撰寫的獨立技術QA評閱依DOC0071 §9所評「設計規範候選完備度」，不是三庫實際架構已完成分數。正式QA／Security角色工具政策仍待確認，故此評分的正式簽認狀態為PENDING，不能標Gate PASS。工程尚未開始，不填造能力盤點、Build或包體證據。

| 類別 | 滿分 | 設計規範候選實評 | 實際證據與缺口 |
| --- | ---: | ---: | --- |
| Repo結構 | 10 | 7.5 | DOC0071 §1、3、4～6：盤點欄位已定但逐庫未執行2.5；封裝結構設計5 |
| 架構與依賴 | 15 | 10 | §1、4～6：無逐庫實際依賴圖2.5、具體API/SPI待凍結2.5；tenant／host邊界規則5 |
| 契約與相容性 | 15 | 10 | §4四欄位語意碼5；ABI／exports相容設計2.5；能力／Migration矩陣待實建2.5 |
| 程式品質 | 15 | 7.5 | §3～7：L0、單元／契約、整合失敗重測均為驗收設計，各2.5，未實跑工程 |
| 資訊安全 | 15 | 12.5 | §3～7：實際三庫風險待盤2.5；Auth／Session／TLS規則5；RLS／PII／audit規則5 |
| 套件工程化 | 10 | 10 | §4～8：封裝工程契約5；乾淨消費／Lock／SBOM契約5；僅評設計非產物通過 |
| Git與發布治理 | 10 | 7.5 | §2、10與ADR0013：八分支／三級寫入／固定候選／獨立覆核要求5；實際Checks／有效保護未具備2.5 |
| 文件與維護性 | 5 | 3.75 | §8、10：工程Changelog／Migration／矩陣尚待產出1.25；責任／阻擋／回復／索引2.5 |
| 跨庫整合 | 5 | 3.75 | §7機讀矩陣字段2.5；全模式Consumer方案尚非逐案目錄1.25 |
| 合計 | 100 | 72.5 | 獨立技術評閱；正式角色簽認PENDING，不表示工程完成、DEV整合或L3／L4 |

三庫實際架構設計分數：NOT_ASSESSED／null（逐庫依賴圖、凍結介面、保留矩陣未完成）；工程成熟度：NOT_ASSESSED／null；發布準備度：BLOCKED／null（尚無實際產物、Consumer／實戰與授權證據）。72.5只評本輪規範候選完備度，不抵銷任何安全、隔離、契約或必要證據門檻。

能力保留矩陣當前僅定義欄位，實際能力逐項資料全部NOT_RUN，依Phase1查證後填寫；未把Identity等目標或README計畫預填實作。既有三庫有效分支、候選與資料Migration尚未工程盤點，無淘汰授權。本輪僅文件檢查與敏感差異掃描；工程測試／Build／SCA／封裝／Consumer／產品UAT均NOT_RUN或本純文件階段NOT_APPLICABLE，不記CI_PASS、L3_PASS、L4_PASS。

## Enterprise Extension最新查核與唯讀Phase1（2026-12-14）

本輪接續同一XKS-2026-0009、ADR0013、SSOT PR103與brain PR32，不配新號、不建立平行任務。原Phase0及72.5技術評分是原Master凍結Head560b6b73的歷史紀錄，不沿用為本輪新Head覆核。最新main、AGENTS、正式索引及open PR已重讀：SSOT main仍63c8584a6e0133a313a72ffe245a948fad693b01／Tree8d327b561c58bb87210d9d1f8fa956ee73987de4；brain main仍3aaa89181347a59e90df83c40074af53b1327930／Treed687fac9b3dd083fdce524ab958453b0819f9028；open只本次原PR103／32，均merged=false、merged_at=null，未有新增董事長核准或正式QA／Security結果。完整Git更新後390個可達Commit（含原候選2筆）；正式索引仍到0012，0013為本任務已配候選，故沿用。

PR43仍merged=true、2026-12-08T06:42:39Z、c6663118ad290793cbd19b3cb00167610b852b21；PR52仍merged=true、2026-12-11T15:05:00Z、80a68f60ecdb5c2a1a0ea249357c5e695458e8fb；PR90仍merged=true、2026-12-13T03:32:13Z、f776049faab5b33529f6376b64af7802bbe0d1d5／Treed235c9d37b608fc5158e7d27b14af8ef7f476333，核准comment7665203537綁6df458dc69855a3db5591b641efa6ed65a26a2fe，reviews仍空。既有publication_status與歷史QA／Security缺證判定不變，不補認。DOC0040／0045／0046／0048／0066／0068／0069／0070／0071／0072／0074及DEC0008／0009／0011／0012基線未變，沿原逐條矩陣並補以下新差異。

### 擴充逐條衝突矩陣

| 條款／實證 | 分類 | 精確處理 |
| --- | --- | --- |
| 原Master治理後才Phase1 vs 最新交辦允許1／1A／1B必要唯讀 | 本次管理決策已授權修訂 | 只解開唯讀基線與技評時序；工程改碼、Build／新依賴採用、2～6實作仍待治理正式合併讀回 |
| DEC0012 D1首批8／3／9例外 vs 完整Catalog／16優先 | 無衝突 | 完整規劃不擴三振例外，原清單維持；eligible與工程授權分欄，未合格不建空模組 |
| DOC0066核心3＋擴充4上限 vs A-H完整候選 | 無衝突 | Catalog不是新增頂層模組；新Repo或責任擴張列APPROVAL_REQUIRED，Notify／OSS／Report／Import／Workflow不得擅塞BASE |
| 同義重疊及跨前後端能力 | 本次管理決策已授權修訂 | DOC0080唯一能力資料與具名輸入映射，DOC0066／0071不複製資料；SFC內部鍵非新正式文件號 |
| BASE新Contract SUCCESS／十欄Problem／page0size20 vs DOC0040及legacy | 證據不足 | 重大API／ABI／wire相容未成立，不因Contract65測試舊報告自動PASS；正式變更／adapter需逐案例及管理決策 |
| ADM四欄validator只接0000或E四碼 vs 語意錯誤碼目標 | 歷史文字未同步 | 真實程式未遷移，不以string型別假稱相容；本輪只記差異，不改產品或共用程式 |
| BASEBOM以project.version管理UPMS3座標 vs 跨庫獨立版本 | 本次管理決策已授權修訂 | 架構候選改為明確獨立版本相容管理；工程未改，不宣稱耦合已解除 |
| UPMS dev文件樹 vs 3777a09有效未合併候選 | 無衝突 | 固定候選／PoC／archive保留；不只看dev或把未合併視作無效，Group／Department僅規劃不擅新增 |
| 三庫缺5個永久分支、舊Squash／四分支／NO_REMOTE文字 | 歷史文字未同步 | 保留歷史；本輪不建／改工程分支，正式治理後另依八分支與標準Merge對齊 |
| BASE42.7.10受管JDBC官方OSV HIGH、UPMS shaded SCRAM HIGH | 證據不足 | 讀回公告及版本適用性與未解析實際Consumer分開；保留阻擋、不因42.7.15 direct空結果或重構解除 |
| 來源LICENSE／NOTICE與分發hold | 證據不足 | 唯讀需求證據不授權複製客戶碼；重寫亦不自動證明IP或解除第三方義務，受影響抽離／分發需合法證據 |
| Boot4.2.0官方可取得但乾淨Build未跑 | 證據不足 | 版本存在、支援、維護、license、transitive、SCA、BOM及Build分欄；NOT_RUN不得改成PASS |
| 原100分與新候選未實作 | 無衝突 | 原權重與硬Gate保留；候選不自動扣工程分，正式工程範圍不得漏驗；設計／工程／發布／覆蓋率獨立計算 |
| QA／Security Codex工具禁令及LeadFlow／RMP順序 | 需額外管理決策 | 本次未新增工具例外或取消任一真實首驗；技術評閱不能冒充正式雙PASS |

### 唯讀盤點執行界線

三庫與三個產品只做GET／Git object、規格／程式／測試證據、lock／XML靜態讀取；沒改工程檔、遠端refs／設定／Migration，沒安裝依賴、Build／測試、Workflow／部署／Registry／新Tag。Git fsck、雜湊與欄位檢查屬資料完整性，不是新工程驗收。必要證據摘要及全Ref SHA／Tree、能力保留列以本文件下方永久保存；原機器工作清冊hash用於追溯，不把工作區當唯一交付或宣稱原歷史產物仍可取回。

### XK-BASE固定基線與能力保留

#### XK-BASE 唯讀工程基線原始證據

觀測：2026-12-14T14:26:02.787445+00:00。本報僅供整合既有 DOC-0072／工單，不構成平行正式規範。Repository `xk2022/xk-base`，ID `1478104529`，private、default branch main。

本輪僅執行 GitHub GET、完整 clone 及本機 Git object／XML 靜態讀取。未執行 Maven、npm、JUnit、SCA／秘密掃描或 Repo 腳本；未下載依賴、改工程檔／分支／設定、Push、建立 Tag、啟用 Registry、發版或部署。所有測試／建置／安全結果均為既存固定來源證據的讀取，不是本輪重跑。新增現金支出 NT$0。

##### 固定來源與拓撲

- main：`0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092`；Tree `066d731d51b3da66b23a3a080d71c50103090cc1`。只有 README.md、AGENTS.md，無執行碼。
- dev：`fae0903732a39b7275b1ad4b39cea6380ac732aa`；Tree `c610ac442bd86af1993129a26ac56dfd69f985c6`；PR #8 實際合併提交，與 W1-A Head `a6fdc32b3be2210f127f7f11a9e401b23d60be2b` Tree 相同。
- 有效舊工程快照：現有 annotated Tag `archive/legacy-dev-2026-12-13`，Tag object `fec7b69014f64c1cc020ec04bf0e4907c0d37511`，解參照 `a4942a25de418eab2689efae58026302089deac2`，Tree `d9b24e8b22ecb50a717be78045a189d4c3d6a077`；此次未新建或移動 Tag。
- 永久分支僅 main／dev／release/dev；sit、uat、release/sit、release/uat、release/prod 尚不存在。另保留 13 個工作分支。八分支治理尚未工程對齊，勿標完成。
- 全 8 筆 PR 均 closed 且有 merged_at，無 open PR。歷史 PR #1～5 為當時 Squash，不能追溯改寫；#6～8 為兩親 Merge Commit。
- PR #6 依其歷史治理依據清掉舊 dev 234 淨刪路徑，舊工程沒有失去 Git 物件與保留枝，但不在現行 dev。全面能力盤點必須同看舊快照與新 dev，不能將現行 README 當完整能力。

| Ref | Commit SHA | Git Tree | 與 dev／PR 關係 |
| --- | --- | --- | --- |
| `origin/chore/remove-legacy-dev-tree` | `64bf2dcbd4c85f0f66f590be062d1c400084534a` | `25619abe209c9b55da971da0b0ddb6e3462eeb79` | dev祖先；PR #6已merged |
| `origin/dev` | `fae0903732a39b7275b1ad4b39cea6380ac732aa` | `c610ac442bd86af1993129a26ac56dfd69f985c6` | dev祖先 |
| `origin/doc/SM-INFRA-002-base-branch-version` | `51eef23a151680a0633e7749f2d470f7fe13943e` | `b34b645a4d8d6494a7be98ebe7cb4bbc4ee3eee1` | 非dev祖先；不可據此判無效（歷史Squash需內容比對） |
| `origin/doc/SM-INFRA-002-dev-initialization` | `00c9b4c3c552c1dc22e4ea5f7c151cc61c59e231` | `dd71f337adb81379c49d05a36fca7a65f48f68ba` | 非dev祖先；不可據此判無效（歷史Squash需內容比對） |
| `origin/doc/xk-base-readme-v2` | `0b8d7897be21133c377322e121095802c6df3f17` | `6ce27bc448cf7c0b5b0c84454a37f84271241204` | dev祖先 |
| `origin/feat/SM-003-BASE-source-preservation` | `d390d233474c438bd20d1d919adc2f6dcc1e8074` | `ebb80b5800cbdddc688994d363fb88ccc16a936c` | 非dev祖先；不可據此判無效（歷史Squash需內容比對） |
| `origin/feat/SM-005A-base-dev-integration` | `31f4efabd25ceff67abe6043a2dd34faf1e33dbb` | `2531145ac3835f5c4e051de4915d14265e547dc1` | 非dev祖先；不可據此判無效（歷史Squash需內容比對）；PR #1已merged |
| `origin/feat/XK-BASE-OPT-002-boundary-validation` | `0758bcc7059609cc8731522a317459d99fa46793` | `b1706bfd19b2ba287573903fc3e05f93e9c69ad1` | 非dev祖先；不可據此判無效（歷史Squash需內容比對）；PR #3已merged |
| `origin/feat/XK-BASE-OPT-003-contract-compatibility` | `8c10169c347c3fd81fc5b8f4e62f8607a31b16d9` | `87dfe90537b36f78c716168c58d16ef33b964246` | 非dev祖先；不可據此判無效（歷史Squash需內容比對）；PR #4已merged |
| `origin/feat/XK-BASE-OPT-004-engineering-quality` | `3ba2923b561361a4458b13a086977b658f679746` | `863fcd3c3c222552d5ce2d6bc96787fce67bd416` | 非dev祖先；不可據此判無效（歷史Squash需內容比對）；PR #5已merged |
| `origin/feat/xk-base-g0-adr-skeleton` | `f86bc3de5e6b8eae11f47ece9452c71d7bda0eba` | `27947a383036a8b0d880823fad0e951eacef339f` | dev祖先；PR #7已merged |
| `origin/feat/xk-base-w1-a-bom-contract` | `a6fdc32b3be2210f127f7f11a9e401b23d60be2b` | `c610ac442bd86af1993129a26ac56dfd69f985c6` | dev祖先；PR #8已merged |
| `origin/fix/SM-004A-base-validation` | `b5681ba51c5afe1694bb27fbd273256af89311c8` | `b5d8da627f7259cc0a3ee680da13170efdcf60db` | 非dev祖先；不可據此判無效（歷史Squash需內容比對） |
| `origin/fix/SM-005C-base-binary-sca` | `5908901616b39f9e41bb5c8085d147a1a776ade1` | `7912ea432f29b658d8ce1a5f631cfc45e8eba6f2` | 非dev祖先；不可據此判無效（歷史Squash需內容比對）；PR #2已merged |
| `origin/main` | `0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092` | `066d731d51b3da66b23a3a080d71c50103090cc1` | dev祖先 |
| `origin/release/dev` | `0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092` | `066d731d51b3da66b23a3a080d71c50103090cc1` | dev祖先 |

各 Ref 可讀回 Commit URL、完整 Java／測試路徑與靜態 POM 模型見原始工作清冊（本節已保存必要完整Ref與能力證據）。不存在新的 open／未合併待核准 PR；保留 source-preservation、validation、OPT 等舊分支仍有不可丟棄的有效實作／證據。其工作 Head 未必是 dev 祖先，是歷史 Squash 的結果，不能誤稱從未整合。

##### 實作與依賴

新 dev 共有 70 個追蹤檔、19 個 production Java 路徑（其中六個功能模組僅 package-info）。`backend/pom.xml` 為 com.xk:xk-base-parent:0.1.0-SNAPSHOT，八個 modules 為 BOM、Contract、Web、Persistence、Datasource-TLS、Security、PII、Audit。

- **已具實碼**：Contract 的成功信封、分頁／游標、ProblemBody、13 個 BaseErrorCode、ErrorCodeProvider／Registry ServiceLoader、ApiException／FieldError／ContractChecks；BOM 的版本治理 POM。
- **尚為骨架**：Web、Persistence、Datasource-TLS、Security、PII、Audit 各只有 package-info 與 SmokeTest；不得將 Java package metadata、POM 或煙霧通過當功能實作完成。
- **靜態依賴**：parent Java21、Boot4.2.0、pgJDBC42.7.10；BOM import JUnit5.14.5、Jackson3.1.8、Testcontainers2.0.5、Boot4.2.0，管理 ArchUnit1.4.1、Bucket4j8.23.0、Caffeine3.3.1、BC1.87。Contract 的 JUnit5.14.5／Jackson3.1.8 僅test scope。其他模組POM實際依賴完整列於 JSON。無本輪解析、下載或漏洞查詢，不把版本宣告當實際 runtime GAV 或安全修補。
- **跨庫版本差異**：BOM 同以 `${project.version}` 管 BASE8與UPMS3座標，現況仍隱含跨庫同號；V2跨庫獨立版本需明確相容版本管理，不能只改文字聲稱完成。
- **舊工程**：`com.xk:xk-base:0.0.0-SNAPSHOT` 單一 JAR、Boot4.2.0 parent。MVC／Validation／configuration-processor optional，Security僅test。存在 Maven Wrapper、Enforcer、Spotless、可選Web auto-configuration、JAR Consumer及ADM/UPMS合成驗證工具與封存證據。其 main production17個Java路徑在 JSON 全列。
- **Migration／資料庫**：未在新 dev 或舊 BASE production 找到真實 SQL Migration、DB TLS／RLS執行實作；新 dev README 的 W1-C／PG17／TLS1.3 規格屬計畫，不能當 DB 實測。

##### 必須保留的能力與相容差異

| 能力 | 實證及處理 |
| --- | --- |
| Response envelope and semantic errors | **IMPLEMENTED_DIFFERENT_CONTRACTS**。Legacy success0000/four-field errors/String timestamp and constructors versus dev SUCCESS/ten-field Problem/OffsetDateTime, changed parameter order. Major source/binary/wire compatibility not established. 建議處理：MIGRATE_WITH_EXPLICIT_COMPATIBILITY; no deletion authorized。[實證1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/ApiResponse.java) · [實證2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ApiResponse.java) · [實證3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ProblemBody.java) · [實證4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/BaseErrorCode.java) |
| Pagination/sort/cursor | **IMPLEMENTED_DIFFERENT_CONTRACTS**。Old page1/pageSize15/sort/order/offset/isDescending versus dev page0/size20 and different response names; no migration adapters verified. 建議處理：MIGRATE_AND_PRESERVE_LEGACY_SORT_AND_DEFAULTS_OR_EXPLICIT_APPROVAL。[實證1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/PageQuery.java) · [實證2](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/PageResult.java) · [實證3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/PageQuery.java) · [實證4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/CursorResult.java) |
| Dictionary DTOs | **LEGACY_IMPLEMENTED_NEW_DEV_ABSENT**。DTO/consumer tests are not a formal Dictionary service/provider or approved unknown-type policy. 建議處理：RETAIN_AND_MIGRATE_CONTRACTS; formal provider remains CONTRACT_PENDING。[實證1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/dictionary/CodeLabel.java) · [實證2](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/dictionary/DictionaryBatchRequest.java) · [實證3](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/dictionary/DictionaryBatchResponse.java) · [實證4](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/dictionary/DictionaryOption.java) |
| Optional Web auto-configuration/error handlers/method override | **LEGACY_IMPLEMENTED_NEW_DEV_PACKAGE_METADATA_ONLY**。New Web POM/smoke is not HTTP implementation. Preserve name-based conditions, bean backoff, null data retention, missing-cookie400 mapping, default-off override and host Security401/403 responsibility. 建議處理：MIGRATE_VALIDATED_BEHAVIOR_AND_TESTS_TO_WEB; do not blindly copy unapproved rights。[實證1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/web/config/XkBaseWebAutoConfiguration.java) · [實證2](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/web/GlobalApiExceptionHandler.java) · [實證3](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/web/override/MethodOverrideFilter.java) · [實證4](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/test/java/com/xk/base/web/OptionalIntegrationConditionsTest.java) · [實證5](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/test/java/com/xk/base/web/AutoConfigurationBackoffTest.java) · [實證6](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-web/src/main/java/com/xk/base/web/package-info.java) |
| ErrorCode ServiceLoader SPI | **DEV_IMPLEMENTED**。13 base codes and duplicate/conflicting HTTP checks are code evidence; not all consumer adoption or backward compatibility. 建議處理：RETAIN_WITH_CONTRACT_COMPATIBILITY_REVIEW。[實證1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ErrorCodeProvider.java) · [實證2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ErrorCodeRegistry.java) · [實證3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ApiException.java) |
| TestSupport / contract assertions | **LIMITED_IMPLEMENTED_CLASSIFIER_AND_TEST_TOOLING; NOT_A_SEPARATE_TEST_SUPPORT_ARTIFACT**。ResponseContract tests classifier exists; W1-F consumer replay explicitly not run. Legacy candidate runner/archiving/security test tools exist but were removed from dev and preserved in archive. No new xk-base-test-support module or three-project evidence. 建議處理：RETAIN_REAL_ASSERTIONS_AND_RAW_FAILURE_EVIDENCE; decide packaging from actual need。[實證1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/pom.xml) · [實證2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/test/java/com/xk/base/contract/ResponseContract.java) · [實證3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/tests/contract/README.md) · [實證4](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/test/consumer/src/test/java/com/xk/consumer/JarConsumerIntegrationTest.java) · [實證5](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/scripts/run-candidate-gate.py) · [實證6](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/scripts/package-evidence.py) |
| Idempotency | **ERROR_CODES_ONLY_NO_EXECUTION_IMPLEMENTATION_FOUND**。IDEMPOTENCY_IN_PROGRESS and IDEMPOTENCY_KEY_MISMATCH enum entries do not implement key storage, duplicate request exclusion, result replay, TTL or transaction guarantees. No Idempotency production class/path found across all16 remote branch production trees or archived legacy. 建議處理：DO_NOT_INVENT_MODULE_OR_EXISTING_BUSINESS_CAPABILITY。[實證1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/BaseErrorCode.java) · [實證2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/test/java/com/xk/base/contract/ContractTypesTest.java) |
| Observability | **TRACE_ID_VALUE_MODEL_ONLY_NO_RUNTIME_TRACING_OR_METRICS_IMPLEMENTATION_FOUND**。traceId field and documented X-Trace-Id do not prove a runtime filter, propagation, MDC, metrics or tracing exporter. Legacy safe logging exists, not a full observability framework. No concrete Observability production class/path found. 建議處理：PRESERVE_TRACE_CONTRACT_AND_SAFE_LOGGING; no unconfirmed module。[實證1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ProblemBody.java) · [實證2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/docs/contracts/problem.md) · [實證3](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/web/GlobalApiExceptionHandler.java) |
| Persistence / datasource-TLS / Security / PII / Audit | **DEV_SIX_FUNCTION_MODULES_METADATA_AND_SMOKE_ONLY_INCLUDING_WEB**。No actual DB/TLS/JDBC connection, RLS, credential/security, PII encryption, append-only audit implementation established by these package-info files; source rights/extraction require separate scoped evidence. 建議處理：KEEP_GAPS_EXPLICIT; no stable or functional PASS and no empty-module completion claim。[實證1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-persistence/src/main/java/com/xk/base/persistence/package-info.java) · [實證2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-datasource-tls/src/main/java/com/xk/base/datasource/tls/package-info.java) · [實證3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-security/src/main/java/com/xk/base/security/package-info.java) · [實證4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-pii/src/main/java/com/xk/base/pii/package-info.java) · [實證5](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-audit/src/main/java/com/xk/base/audit/package-info.java) |
| BOM and per-repo versioning | **DEV_IMPLEMENTED_VERSION_DECLARATIONS**。BASE artifacts use0.1.0-SNAPSHOT; three UPMS managed coordinates also use project.version. Managed versions do not create dependency edges, but currently assume identical cross-repo version. No new dependency resolution or immutable release proven. 建議處理：RETAIN_BOM; replace_cross_repo_project_version_coupling_when_engineering_authorized。[實證1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/pom.xml) · [實證2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-bom/pom.xml) |
| Legal and distribution evidence | **LEGACY_POLICY_AND_PARTIAL_SUPPLY_CHAIN_EVIDENCE_PRESERVED_NEW_DEV_LICENSE_ABSENT**。LicenseRef-XK-Proprietary permits authorized own code internal research only, external distribution approvalfalse; current dev has no LICENSE/NOTICE or POM license metadata. Recreating code does not prove IP title or close third-party duties. 建議處理：RETAIN_PENDING_REVIEW_AND_ATTRIBUTION_EVIDENCE; do not grant license。[實證1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/LICENSE) · [實證2](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/NOTICE) · [實證3](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/docs/license-policy.json) · [實證4](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/docs/distribution-review.md) · [實證5](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/docs/evidence/sm005c/physical-inventory.json) |

以上「建議處理」是後續矩陣輸入，沒有執行移植／替換，也不授權淘汰。不得將名稱出現視為已實作，也沒有查證任何新增能力的三個真實產品重複需求。

###### 明確契約破壞風險

- 舊 [ApiResponse](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/ApiResponse.java) 為 `(String code, String message, T data, String timestamp)`，成功 `0000`，失敗也走四欄；新 [ApiResponse](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ApiResponse.java) 為 `(String code, String message, OffsetDateTime timestamp, T data)` 且只接受 `SUCCESS`。建構子順序、型別、工廠方法及wire語意皆有差異。
- 新 [ProblemBody](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ProblemBody.java)／[ResponseContract](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/test/java/com/xk/base/contract/ResponseContract.java) 強制十欄 `application/problem+json`；不能用新測試通過證明原四欄失敗契約相容。
- 舊 [PageQuery](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/PageQuery.java) 是page1、pageSize15、sort/order與offset；新 [PageQuery](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/PageQuery.java) 是page0、size20。PageResult欄位亦由total/pageSize/hasNext等轉為totalElements/size等。需逐項保留／相容適配或獨立變更核准。
- 錯誤碼由舊數字碼遷移至正式生效語意碼本身有管理依據；此依據不會自動核准成功碼、分頁、失敗信封及ABI的其他破壞。

##### 既存驗證證據（本輪只讀，不重跑）

| 固定證據 | 歷史結果與適用限制 |
| --- | --- |
| [W1-A GATE1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/docs/evidence/xk-base-w1-a-bom-contract-gate1.md)／[65案例摘要](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/docs/evidence/w1-a-verify.txt) | 受測Commit `6e059ebf355b499fb92b5302532d73b938d28b8f`／Tree `e47b2345429f4710b0cb5234c136642e0a1833f0`；報告65案例：8煙霧、2BOM、27型別、21合成JSON、7架構，0fail/error/skip；jdeps主JAR僅java.base、Gitleaks0。是該候選歷史本機結果，非本輪執行；六功能模組未實作、實際消費回放未執行。 |
| [舊Phase4獨立覆核](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/docs/evidence/phase4/independent-review.json)／[archive manifest](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/docs/evidence/phase4/archive-manifest.json) | 綁受測 `8a8d6fb6b1873ed2b5ea205748ec1fb665dff7be`／Tree `c48e2d0efd2ea4d1666deea7b1073b2c79328f1c`，舊產物 SHA256 `84c4b65f59aa176e91ce551721e01dcaf003be7a9c3093c9076aae2f4e6667a1`。報告108BASE／4JAR／11ADM／165UPMS與限定ABI、兩次受控環境建置。保存原失敗及重試，但不是新V2、全產品UAT、跨平台或新dev相容通過。 |
| [舊安全／品質限制](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/docs/evidence/phase4/independent-review.json) | 87 resolved OSV finding0不等於完整供應鏈通過；實體88JAR／vendor檢查exit3仍SCAN_PARTIAL，LICENSE_REVIEW_PENDING，正式Dictionary CONTRACT_PENDING；Line／Branch／Mutation NOT_MEASURED。舊65/100採不同權重，只保留歷史，V2三維度本輪NOT_ASSESSED／null。 |

##### 安全、授權、覆核與外部設定

- repo settings GET：allow_merge_commit=true、allow_squash_merge=false、allow_rebase_merge=false、delete_branch_on_merge=false，與新合併策略一致。main/dev branch metadata protected=false。
- main/dev protection GET均403 Resource not accessible by integration；rulesets GET403提示GitHub Pro或public限制。不能把這些回應當沒有Required Checks、已核准補償控制或全安全PASS。dev status0、check-runs0僅證明當前未回傳原生執行結果，不證明無其他強制條件。
- Actions runs total_count=0；CI NOT_RUN。新dev只有.github/workflows/.gitkeep，main沒有Workflow；舊快照的ci.yml是歷史檔。沒有修改或觸發Workflow。
- PR #6/#7/#8 實際已merged，但遠端 issue comments=[]、native reviews=[]，PR body仍有「待QA／Security覆核／核准」文字。未找到這些候選精確Head的Reviewer PASS或CHAIRMAN-APPROVED留言，須記EVIDENCE_INSUFFICIENT；不能把merged事實補認所有獨立覆核或核准成立。舊PR1～5 body與固定證據中的歷史Agent覆核則維持其當時限定範圍。
- main AGENTS仍寫V7／PENDING_ON_NEXT_AI_SESSION；新dev AGENTS稱對齊COMPLETED但禁止搬入舊SM程式片段，與本次保留有效能力決策須作正式適用範圍釐清。其限制不可用來刪棄歷史有效能力，也不能由本報自行解除。
- [舊LICENSE](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/LICENSE)／[授權邊界](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/docs/license-policy.json)僅公司實際擁有或獲授權原碼的受控內部研發；外部分發、客戶交付、部署未核准，法律／第三方義務保留。新dev無LICENSE／NOTICE與等效POM授權欄位，不能假設重建即取得權利或解除分發hold。
- Webhook、GitHub Apps、自動Review／Agent／Autofix、外部部署、DB Preview／Migration、計費與超額控制未由本輪可得證據建立完整有效基線，維持INTEGRATION_NOT_VERIFIED；未探讀憑證值、未改外部設定。

##### 最小後續依賴及回復

1. 治理候選完成正式核准、合併、遠端讀回與生效確認後，才執行工程修改。
2. 固定新dev與舊tag雙基線，補能力／測試逐ID保留及wire/API/ABI相容決策；先修正文義衝突，再依授權重構。
3. 新模組的完整Build／Consumer／安全、TLS／Migration等適用驗證仍NOT_RUN，不能從本盤點取得工程PASS或穩定標記。
4. 若需要回復，保存新舊固定來源，後續以獨立受審revert／遷移PR處理；本輪未回滾，禁止reset、Force Push、刪枝或移動Tag。
5. 法律／分發、Required Checks／有效補償、獨立覆核缺證及Registry／RMP實戰門檻分項保留；只對具體相依工作構成阻擋，不擴大停止安全獨立盤點。

資料檔：`/workspace/base-baseline.json`（結構、全Ref、POM、能力矩陣、證據、阻擋）；`/workspace/base-baseline-api.json`（本輪只讀GitHub來源回應，含PR原文）。研發工時本報未作可信逐秒計時，記NOT_MEASURED，不套用舊估算；成本新增現金NT$0。


原始機器工作清冊SHA-256：`3bc2b66a50ce2f409cb5aa5af34aca4ee7bebcf830c21bb32be8fa7d24139a52`；該清冊是本輪讀取輸入，不是已執行Build或新增工程產物。所有必要Ref／能力／未執行／阻擋已摘要在本節，不能把清冊檔名當已授權分發或測試PASS。

### XK-UPMS固定基線與能力保留

#### XK-UPMS Phase 1 只讀工程基線

- 模式：只讀盤點；本輪未執行 build／install／test／Migration／SCA，未改任何遠端 ref、設定、PR、Tag。新增現金 NT$0。
- 查核日：2026-12-14 UTC；repo `xk2022/xk-upms` ID `1478104996`，private、default main，具 admin/push 讀回；all-state PR API回傳 `[]`，不是未合併成果不存在。
- 工作副本 `/workspace/engineering-baselines/xk-upms`；機器清冊 本節UPMS固定來源／能力保留證據（原機器工作清冊hash另列） 含全部refs、完整SHA/Tree、能力保留及逐檔blob/SHA256、135個歷史依賴身份、已保存原始測試證據與限制。

##### 核心結論

**dev 是文件／規劃，不是有效工程來源。** `dev@87ecc19…` 只有 README、AGENTS、`doc/XK-UPMS Architecture Planning — Phase 1.md`；main/release/dev也只含文件。有效原始碼在永久未整合工作分支：`e02ff…`（原始正式來源保存）→ `91dcb…`（SM004安全／封裝修正）→ `b907…`（官方修補查核）→ `3777a09…`（workflow語法修正）。後三者相同runtime原始碼，3777對b907的backend差異為0。

可作後續能力盤點的最新完整工程候選為 [3777a09afcfc3256813506c8b8aaa09b006eef86](https://github.com/xk2022/xk-upms/commit/3777a09afcfc3256813506c8b8aaa09b006eef86)，Tree `30e9398474281a0a14d9e00d64d2fc62edc7a795`。這是**尚未整合、不能證明管理正式驗收通過**的候選；SM004摘要明載 `PENDING_MANAGEMENT_ACCEPTANCE`、`FUNCTIONAL_LOCAL_PASS_BLOCKED_SECURITY`。不得把重構理解為從空白dev刪除或忽略此分支的已實作能力。

另有 PoC `e8e3…`，不是上述正式工程線祖先，依賴非官方 `com.xk.poc:postgresql-scram:42.7.15-xk-poc.1`。必須保留來源／patch／授權紀錄作隔離參考，**不得合併或代替正式JDBC解除HIGH**。

##### 全部遠端refs固定快照

| branch/tag | Commit SHA | Git Tree | main Java / test Java |
| --- | --- | --- | --- |
| `ci/SM-005E-upms-workflow-validation` | `3777a09afcfc3256813506c8b8aaa09b006eef86` | `30e9398474281a0a14d9e00d64d2fc62edc7a795` | 27 / 10 |
| `dev` | `87ecc19f200ea1bde366edf3680e0dd42cd63e8a` | `262c8e13173595348a108b1c1d05e32ebbcd8222` | 0 / 0 |
| `doc/SM-005E-upms-official-check` | `b90701649fe022bdf73e9a4e9098e5b994a112e9` | `05c65733c1692684bab2b64db4ffba565fa06fe6` | 27 / 10 |
| `doc/SM-INFRA-002-dev-initialization` | `2b5120c71610afb7a5dde55cb111d20c32eaf316` | `f123206a74cbab5b63a05c582bfcb5702c973d4a` | 0 / 0 |
| `doc/SM-INFRA-002-upms-branch-version` | `5210eae80a56a71b53ff2094ea3dc51cb9947f75` | `73fc59d77cc560dce8f97097b92ad7783b54595a` | 0 / 0 |
| `feat/SM-003-UPMS-scram-poc-preservation` | `e8e3d30c24e85296fff146192670d27eab9831ea` | `ecee935996733ae6c97a08628ff5d017d4eeb89c` | 27 / 10 |
| `feat/SM-003-UPMS-source-preservation` | `e02ff197c28cfc0c674e345f8b36ede862114750` | `673e06439e8b3a8cdfe113368caa1af650af6176` | 27 / 10 |
| `fix/SM-004C-upms-security` | `91dcb1a8a94c92a36320443705f6ab337af3a128` | `0f6e5ec3354ddd165e21d483d56cb5b8d67f4d9e` | 27 / 10 |
| `main` | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `6429702e1da9557f670d8b7e36691c5bd0dd9c88` | 0 / 0 |
| `release/dev` | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `6429702e1da9557f670d8b7e36691c5bd0dd9c88` | 0 / 0 |
| `tag: archive/legacy-dev-2026-12-13` | `87ecc19f200ea1bde366edf3680e0dd42cd63e8a` | `262c8e13173595348a108b1c1d05e32ebbcd8222` | 0 / 0 |

僅一個註記archive tag：`archive/legacy-dev-2026-12-13`，tag object `78442b593fecdf9b0c087afb7f5bdf82b6c5e12c`，peeled commit等於dev。無正式版本tag。現況缺 `sit`、`uat`、`release/sit`、`release/uat`、`release/prod`；本輪未建分支。branch metadata均protected=false。不要為補八分支直接推共享分支或把程式併main。

##### 實際工程、契約與依賴

最新工程候選為**單一 backend Maven可執行Spring Boot專案**，GAV `com.xk:xk-upms:0.0.0-SNAPSHOT`；不是已完成core/starter/tenant三artifact。27份main Java、10份test Java（含support），1份不可變Flyway V1，15張業務表。沒有frontend或npm套件，TypeScript在 `tests/contract` 使用固定ADM外部harness。`UpmsApplication`／Controller／JPA／JdbcTemplate／Security直接組裝，後續嵌入式Library需拆分並保留現有行為。

- POM明確：Java21、Boot4.2.0、pgJDBC42.7.15、bcprov-jdk18on1.87、固定 `com.xk:xk-base:0.0.0-SNAPSHOT`；Maven wrapper3.9.11、wrapper3.3.4。
- 歷史resolved/實體augmented身份135個（不含app root），包含 Spring7.1.0、Spring Security7.2.0、Hibernate7.4.15.Final、Flyway12.11.0、JDBC42.7.15、shaded SCRAM client/common3.2；不是本輪解析結果。
- BASE產物綁定為source `594adfc9265717c16900eb9c19ca12b38d9ec62b`／Tree `90c4a9f3cce6ec9404b9dee8aee79e1058c02d9c`，JAR `6a662afc02eab988eb050e9d5b24e9022b91451ec1c6b1144a28737ee18920f6`；保留source/POM/JAR綁定，不把同GAV snapshot當唯一可重建鎖定。
- 現行API `/api/v1`、four-field envelope、成功碼`0000`、數字錯誤碼`E0400…E1000`、PageResult七欄、CurrentUser九欄（含tenant/membership/organization），詳固定 [api-and-consumers.md](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/docs/api-and-consumers.md)。改語意碼需遷移／相容性證據，不能視為零破壞。
- V1 SHA256 `d494264bf36c554344d2e36edb3fda89ec73741c2dc868d14ac1704a26828a40`；已套用，不得回改。產品應統籌遷移順序；回復不能靠刪稽核／降級migration。本輪未驗升級／回復。

##### 能力保留矩陣（提案，尚未工程變更）

| 能力 | 實際狀態 | 保留／遷移處理 | 固定程式證據 |
| --- | --- | --- | --- |
| Identity | IMPLEMENTED_SHARED_DOMAIN | MIGRATE_PRESERVE：Authenticated Principal/live Session/User/Membership/Tenant authority; not a dedicated Identity entity. | [IdentityAccessService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java)；[BearerAuthenticationFilter.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/BearerAuthenticationFilter.java) |
| User | IMPLEMENTED | MIGRATE_PRESERVE：User entity/repository/CRUD, activation, protected owner and no self escalation. | [UserEntity.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/entity/UserEntity.java)；[ManagementService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java) |
| Role | IMPLEMENTED | MIGRATE_PRESERVE：Tenant-scoped role CRUD, protected TENANT_OWNER, role assignments and last-owner concurrency. | [ManagementService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[ManagementConcurrencyTest.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/test/java/com/xk/upms/domain/identity/service/ManagementConcurrencyTest.java) |
| Permission | IMPLEMENTED | MIGRATE_PRESERVE：23 allowlisted permission codes, live permission resolution, grant subset checks. | [PermissionCatalog.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/PermissionCatalog.java)；[IdentityAccessService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java) |
| Session | IMPLEMENTED | MIGRATE_PRESERVE：Authentication_sessions, rotating refresh-token family, replay revoke, idle/absolute expiry and explicit revocation. | [AuthService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/AuthService.java)；[AuthenticationController.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/controller/AuthenticationController.java) |
| Credential | IMPLEMENTED_EMBEDDED | MIGRATE_PRESERVE：Argon2id password_hash plus refresh/StepUp hashes; not a standalone Credential domain/table. | [RuntimeConfig.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/RuntimeConfig.java)；[AuthService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/AuthService.java) |
| Group | PLAN_ONLY | PRESERVE_PLANNING_NO_NEW_FEATURE：Listed only in dev README roadmap; no Group class/API/table found in official source, PoC or reachable source-path history. | [README.md](https://github.com/xk2022/xk-upms/blob/87ecc19f200ea1bde366edf3680e0dd42cd63e8a/README.md) |
| Department | PLAN_ONLY | PRESERVE_PLANNING_NO_NEW_FEATURE：Listed only in dev README roadmap; no Department class/API/table found; Organization must not be silently renamed Department. | [README.md](https://github.com/xk2022/xk-upms/blob/87ecc19f200ea1bde366edf3680e0dd42cd63e8a/README.md) |
| Organization | IMPLEMENTED | MIGRATE_PRESERVE：Tenant-scoped parent hierarchy and membership organization association, composite FK isolation. | [ManagementService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[V1__create_identity_foundation.sql](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql) |
| Tenant | IMPLEMENTED_APPLICATION_ISOLATION_NO_RLS | MIGRATE_TO_OPTIONAL_TENANT_REQUIRES_DESIGN_AND_TEST：Existing code always tenant-scoped with memberships/composite FK/live authorization; no ENABLE/FORCE ROW LEVEL SECURITY or SET LOCAL implementation; cannot label stable V2 tenant. | [V1__create_identity_foundation.sql](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql)；[IdentityAccessService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java) |
| Membership | IMPLEMENTED | MIGRATE_PRESERVE：User↔Tenant membership, authorization_version, organization and roles; preserve even if not separately listed by new target modules. | [ManagementService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[V1__create_identity_foundation.sql](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql) |
| SecuritySupportingCapabilities | IMPLEMENTED | MIGRATE_PRESERVE：DB-persistent account/source throttling, trusted-proxy parsing, CSRF Secure HttpOnly refresh cookie, StepUp single-use grants, append-only transaction-bound audit, controlled offline bootstrap, production TLS fail closed. | [LoginThrottleService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/LoginThrottleService.java)；[TrustedSourceResolver.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/TrustedSourceResolver.java) |

Group／Department只在dev README路線圖，非既有已實作功能；保留設計資料，不補造能力、不擅自新增。Tenant目前是應用查詢／交易與複合FK隔離，V1與runtime source無ENABLE/FORCE RLS或SET LOCAL；V2預設單租戶＋選配tenant需另外設計與完整隔離測試，不得拿既有跨Tenant測試冒稱RLS17項通過。需保留Membership、Owner保護、撤銷、節流、StepUp及append-only audit等未列於新artifact名稱但實際有效的行為。

##### 歷史驗收證據與本輪NOT_RUN

[SM004 final-summary](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/docs/evidence/sm004/final-summary.json)及其 `validation-evidence.tar.gz` 實際存在；本輪只讀archive 1527個members，18份JUnit suite XML分別屬online-verify-02與offline-verify-01，各9 suites共165 cases，fail/error/skipped皆0。兩輪同165案例，不是330。更早160／164案例歷史仍保留。

SM004另記錄46個packaged smoke斷言、89個OpenAPI靜態檢查、5個unique live-JS cases（每輪15子測試）、61個scanner合成回歸。這些是**歷史、指定來源、指定隔離環境**結果，不能累加成新的產品案例數或宣稱本輪PASS／真實產品UAT。本輪未重建Jar、未驗目前環境能重現、未做新SBOM／安全掃描；只讀驗證原始XML與既有摘要。

##### 安全、法律與發布阻擋

1. **BLOCKED_SECURITY保持**：既有官方JDBC42.7.15實體內含SCRAM client/common3.2，GHSA-p9jg-fcr6-3mhf／CVE-2026-53712，HIGH、兩元件同一漏洞。2026-12-14 fresh GET再次確認[官方latest](https://github.com/pgjdbc/pgjdbc/releases/latest)仍REL42.7.15；[tag source:138](https://github.com/pgjdbc/pgjdbc/blob/REL42.7.15/pgjdbc/build.gradle.kts#L138)仍shaded3.2；[advisory](https://github.com/advisories/GHSA-p9jg-fcr6-3mhf)仍HIGH、未withdrawn、<=3.2、fixed3.3。這是當前metadata/source查證，非新binary/SCA結果，也非可達性豁免。
2. 正常TLS、既有42.7.14→15更新、BASE／UPMS重構、PoC使用3.4，均不自動解除官方候選HIGH。其他專案SCA風險接受單不自動適用本庫。原失敗／無效修補／scanner metadata失敗必須保留。
3. LICENSE只允許已授權XK內研；`LICENSE_REVIEW_PENDING`、external redistribution `NOT_GRANTED`。SM004精確metadata normalization／derived SBOM通過不等於法律分發核准。第三方wrapper、PoC patch原LICENSE/NOTICE不可刪改。
4. 正式MFA、NAT／正式proxy、正式環境、備份還原、管理驗收尚待；StepUp是密碼再驗證不是MFA。Dictionary Provider與完整GUI auth UX仍CONTRACT_PENDING／未完成；不得虛構API。
5. 不授權集中SSO、獨立身分服務、微服務部署、registry、remote package/tag/release、產品改碼。

##### Git保存與外部整合基線

GitHub當下merge_commit=true，squash/rebase=false，delete_branch_on_merge=false。rulesets API為403「Upgrade to GitHub Pro or make public」方案限制原生證據，不是已完成保護／補償。workflow registry有active ID443563563；唯一既有run [47729959663](https://github.com/xk2022/xk-upms/actions/runs/47729959663) 為2026-12-07 doc push語法失敗，不能標CI_PASS。最新3777 YAML僅release/dev、release/prod非Draft同庫PR，要求外部fixed fixture fail-closed；尚未對齊完整四個release白名單，原始失敗留存。main/dev沒有workflow檔，不能據此說全repo完全停用Actions。

hooks GET仍403 UNKNOWN；安裝Apps、外部deploy/Agent/Autofix、DB分支/Migration/Preview、計費與超額控制未由本輪證實。原preservation records明言hooks/deployments UNVERIFIED，不補認安全基線PASS。純讀盤點可繼續；後續push/PR需依DOC0046/0068確認此repo有效一次性管理基線或最小補證，不擅改外部整合。

##### 恢復方案與下一步

保留上表所有遠端refs與fixed trees；重構前以最新版正式工程來源建立新的受控工作分支並逐項遷移，不覆寫原分支、不force push、不刪archive tag。保留dev規劃文件、正式工程來源線、隔離PoC及歷史FAIL。恢復採新的審查修正／revert或重新引用固定已驗收source/artifact；不是reset共享歷史。本輪未執行復原演練，必要DB回復仍待驗。

下一階段依賴：治理正式合併並讀回／適用決策確認、UPMS有效來源選定、數字碼相容遷移、單租戶與選配tenant拆分、RLS與完整隔離、BASE API/SPI與固定產物、外部保存基線、HIGH與法律阻擋處理。上述未完成不阻止保存安全WIP，但不允許標穩定／正式發布。


原始機器工作清冊SHA-256：`fa45799570fe2c6413f83d7ed22a2db5098a3ec9269da8cb7d6b18588cad17a3`；該清冊是本輪讀取輸入，不是已執行Build或新增工程產物。所有必要Ref／能力／未執行／阻擋已摘要在本節，不能把清冊檔名當已授權分發或測試PASS。

### XK-ADM固定基線與能力保留

#### XK-ADM Phase 1 唯讀工程基線

查核時間：2026-12-14T14:26:47.028705+00:00。本次只做固定來源、文件、Git object、既有證據讀回與清單整理；未安裝依賴、未執行測試／Build／Audit／封裝、未修改工程、未變更分支／設定／外部整合，新增現金支出 NT$0。這不是工程重構或治理生效聲明。

##### 固定來源與 Repository

Repository [xk2022/xk-adm](https://github.com/xk2022/xk-adm)，ID 1478105432，Private，預設 main。

| 基線 | Commit SHA | Git Tree | 實際內容 |
| --- | --- | --- | --- |
| main／release/dev | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b0526cf7f0bf1100b39c1399e9529` | 僅 README.md／AGENTS.md 兩檔，無工程 |
| dev | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `45239c22f47b72acd2e58743f83047f75ada7689` | 175檔，React前端工程、測試與既有證據 |
| SM-005D auth candidate | `a50cf5de963149e2dea90ef3d46baaffd532b1b3` | `45239c22f47b72acd2e58743f83047f75ada7689` | Tree與dev完全相同，非dev祖先是歷史Squash所致 |
| archive tag object | `96df9ae01e318d32e0553c4ebb11110e5d62342f` | target `45239c22f47b72acd2e58743f83047f75ada7689` | annotated archive/legacy-dev-2026-12-13 指向同一dev；非正式版本Tag |

[固定工程樹](https://github.com/xk2022/xk-adm/tree/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded)；[固定AGENTS](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/AGENTS.md)。本次clone先遇sandbox proxy連線失敗，再以已授權網路成功取得完整Git history；`git fsck --full --strict` exit0，工作副本維持main且clean。未checkout其他分支，以git show／ls-tree／diff讀取遠端tracking refs。

##### 分支、Tag、PR與未整合成果

共9個遠端分支；永久分支實存只有main、dev、release/dev，未見sit、uat、release/sit、release/uat、release/prod，亦無develop系列。所有API分支列表protected=false。所有分支與Tag固定如下；不得刪除來源分支或從舊文件分支整支覆蓋dev。

| Ref | Commit | Tree | 保存判讀 |
| --- | --- | --- | --- |
| `dev` | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `45239c22f47b72acd2e58743f83047f75ada7689` | Tree等同dev |
| `doc/SM-INFRA-002-adm-branch-version` | `505b3fcd6d97825d70b35bc917c97eb795ab08f1` | `c769c20a7c3635208637f688baacd2f617ed9821` | 僅治理文字候選 |
| `doc/SM-INFRA-002-dev-initialization` | `efd345893b58c228e7d4f2902d50ed4f72f4ba51` | `7cb59e06363364b64eaf5997fa850cfcf17b2945` | 僅治理文字候選 |
| `feat/SM-003-ADM-source-preservation` | `92b92c8319f886b38b4b169f863b7139910bc4d9` | `81c85de7aa7d9d8929dd47c6f0a6e4238936b6e9` | 保留歷史來源與原始證據 |
| `feat/SM-004B-adm-integration` | `d4dc4d06e4922621331d846cbab0d244cb43a0cc` | `454c3945bace6422562538e58f570cb5cdcd9778` | 保留歷史來源與原始證據 |
| `feat/SM-005B-adm-dev-integration` | `eed88fb33a0e92db1ecd68ecf173df6ed27b0593` | `95fb7ad02195caeb41c56e73e42c13437ed6971c` | 保留歷史來源與原始證據 |
| `feat/SM-005D-adm-auth-dictionary` | `a50cf5de963149e2dea90ef3d46baaffd532b1b3` | `45239c22f47b72acd2e58743f83047f75ada7689` | Tree等同dev |
| `main` | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b0526cf7f0bf1100b39c1399e9529` | 純文件錨點 |
| `release/dev` | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b0526cf7f0bf1100b39c1399e9529` | 純文件錨點 |
| `tag:archive/legacy-dev-2026-12-13` | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `45239c22f47b72acd2e58743f83047f75ada7689` | Tree等同dev |

所有既有來源枝的前端路徑集合均包含於dev，沒有發現「舊枝有而dev完全無相同路徑」的前端檔案；這只是路徑集合檢查，不宣稱所有舊行為相容。SM-003→SM-004→SM-005B→SM-005D版本差異與原始測試/失敗仍須保留；歷史Squash使來源枝非dev祖先，不可據此誤判未整合或直接重新合併。SM-005D整棵Tree與dev完全相等，可直接證明該候選已保留於dev。

兩個PR均closed且有merged_at，沒有開啟中的PR：

| PR | 固定Base | 固定Head | 實際合併Commit／時間UTC | 結果Tree |
| --- | --- | --- | --- | --- |
| [#2](https://github.com/xk2022/xk-adm/pull/2) | `cb64824ada05e182a7c61060745cf337fd1d1b68` | `a50cf5de963149e2dea90ef3d46baaffd532b1b3` | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded`／2026-12-07T06:12:25Z | `45239c22f47b72acd2e58743f83047f75ada7689` |
| [#1](https://github.com/xk2022/xk-adm/pull/1) | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `eed88fb33a0e92db1ecd68ecf173df6ed27b0593` | `cb64824ada05e182a7c61060745cf337fd1d1b68`／2026-12-07T01:42:31Z | `95fb7ad02195caeb41c56e73e42c13437ed6971c` |

PR #2有綁定a50cf5d的COMMENTED獨立技術審查（review6216443262），不是另一GitHub身分的APPROVED。本次不重審舊合併授權；舊PR明載條件式Squash並保留來源，實際dev提交為單親。未來依最新SSOT採標準Merge Commit，不能沿用舊Squash文字。dev README仍聲稱SM-005D「尚未合併」，與PR #2及Tree一致性不符，列歷史文字未同步。

##### 實際套件與版本

單一 `frontend/package.json`，`@xk-system/admin-starter@0.0.0`、`private:true`、ESM；Node engine24.x、.nvmrc24。本機只讀版本命令得到Nodev24.22.3、npm11.19.1；repository採npm lockfile v3，無pnpm-lock／packageManager／npm workspaces。pnpm可執行檔存在於環境，但本次未執行，也不是本庫選定工具。

| 直接依賴 | package宣告 | lock實際版本 |
| --- | --- | --- |
| `react` | `^19.2.0` | `19.3.1` |
| `react-dom` | `^19.2.0` | `19.3.1` |
| `lucide-react` | `^0.577.0` | `0.577.0` |
| `@axe-core/playwright` | `^4.11.0` | `4.14.1` |
| `@eslint/js` | `^9.39.0` | `9.39.5` |
| `@playwright/test` | `^1.58.0` | `1.65.2` |
| `@tailwindcss/vite` | `^4.2.0` | `4.3.5` |
| `@testing-library/jest-dom` | `^6.9.0` | `6.9.1` |
| `@testing-library/react` | `^16.3.0` | `16.3.3` |
| `@testing-library/user-event` | `^14.6.0` | `14.6.14` |
| `@types/node` | `^24.0.0` | `24.19.4` |
| `@types/react` | `^19.2.0` | `19.3.3` |
| `@types/react-dom` | `^19.2.0` | `19.3.0` |
| `@vitejs/plugin-react` | `^5.1.0` | `5.2.0` |
| `eslint` | `^9.39.0` | `9.39.5` |
| `eslint-plugin-react-hooks` | `^7.0.0` | `7.1.1` |
| `eslint-plugin-react-refresh` | `^0.4.26` | `0.4.26` |
| `globals` | `^17.0.0` | `17.15.0` |
| `jsdom` | `^28.0.0` | `28.1.0` |
| `prettier` | `^3.8.0` | `3.10.2` |
| `tailwindcss` | `^4.2.0` | `4.3.5` |
| `typescript` | `~5.9.3` | `5.9.3` |
| `typescript-eslint` | `^8.56.0` | `8.74.0` |
| `vite` | `^7.3.0` | `7.3.8` |
| `vitest` | `^4.0.0` | `4.1.12` |

[package.json](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/package.json) SHA-256 `021db8383956a145ea23930dda1a924d9cceee41e477c7cccd865a112b663546`；[package-lock](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/package-lock.json) SHA-256 `0e8aaa48f839b628554f32a34c2b49eddf221049d0824080a49912566d84cc46`。React／react-dom仍列一般dependencies而非peerDependencies；未見內部@xk套件相依。Vite建置為應用，沒有library build、exports／types／files、宣告輸出（tsconfig noEmit=true）或本機npm pack/乾淨消費端驗收。本庫無backend、Migration、Maven工程；DB執行責任N/A，不能據此宣稱資料庫或跨租戶測試通過。

##### 既有能力保留矩陣

以下以程式檔查證，未以README規劃推定實作。

| 能力 | 實際狀態與證據 | 遷移／保留建議 | 限制 |
| --- | --- | --- | --- |
| API與HTTP契約 | `IMPLEMENTED_LEGACY_CONTRACT`：四欄回應、runtime validator、分頁、型別守衛、GET/POST/PUT/DELETE、Abort及安全錯誤訊息；[api.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/types/api.ts)、[http-client.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/lib/http-client.ts) | 移至api-client；保留嚴格驗證，另設語意錯誤碼相容遷移 | 只接受0000/E數字碼與+08:00 timestamp，拒絕語意錯誤碼；存在import.meta.env耦合 |
| 登入與Session | `IMPLEMENTED_WITH_HOLDS`：Login/CurrentUser/記憶體Bearer/HttpOnlyRefresh/CSRF/401一次重試/403權限重載/登出確認/跨分頁WebLocks；[auth-session.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/auth-session.ts)、[AuthProvider.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/AuthProvider.tsx)、[LoginPage.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/LoginPage.tsx) | 移至auth-session；保留因果順序、撤權、租戶一致性與瀏覽器安全限制 | 預設未啟用；依賴既有UPMS API；Secure Context WebLocks不支援時拒絕；非SSO服務 |
| RBAC | `IMPLEMENTED_UI_ONLY`：hasPermission/Any/All、未載入與未知權限預設拒絕、精確p_action_resource比對；[PermissionProvider.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/PermissionProvider.tsx)、[PermissionGuard.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/PermissionGuard.tsx)、[use-permission.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/use-permission.ts) | 移至rbac；保留後端權威及撤權時受保護內容移除 | 前端Guard不替代後端授權；語意與UPMS契約需相容驗證 |
| CRUD框架 | `IMPLEMENTED_COMPONENT_AND_NARROW_USER_ADAPTER`：查詢/分頁/排序/載入/空/錯誤/重試/權限按鈕；Users查詢建立名稱更新與密碼Step-up軟停用；[StandardCrudPage.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/crud/StandardCrudPage.tsx)、[auth-session.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/auth-session.ts)、[UserManagementPage.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/UserManagementPage.tsx) | 保留泛型介面與回呼，按ui/admin-shell/api adapter責任遷移 | 匯出/刪除等通用按鈕不代表後端API存在；Users無啟用、硬刪除或匯出API |
| Layout與導覽 | `IMPLEMENTED_COMPONENT_STATIC_NAV`：可收合sidebar、行動drawer、focus trap/Escape、breadcrumb/header actions/navItems注入；[AdminLayout.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/layout/AdminLayout.tsx)、[IdentityConsole.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/IdentityConsole.tsx) | 遷移admin-shell/ui；品牌與宿主導覽以可配置介面處理 | 沒有router套件、動態選單API、menu管理CRUD或後端menu服務 |
| Dictionary | `IMPLEMENTED_CACHE_ADAPTER_CONTRACT_PENDING`：批次字典Adapter、30分鐘TTL、併發合併、失效重載、依User/Tenant/Membership/Org/Permissions隔離；[DictionaryProvider.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/DictionaryProvider.tsx)、[dictionary-cache.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/dictionary-cache.ts)、[dictionary-adapter.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/dictionary-adapter.ts)、[IdentityConsole.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/IdentityConsole.tsx) | 保留正式可替換契約及快取；不憑空補後端API | 舊預設POST dictionaries/batch adapter存在；IdentityConsole明確注入pendingAdapter，正式service未確認 |
| 設計tokens與基礎UI | `IMPLEMENTED_APPLICATION_CSS`：集中theme色彩與字體、btn/field/card等共用類；[index.css](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/styles/index.css)、[StandardCrudPage.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/crud/StandardCrudPage.tsx) | 遷移design-tokens/ui並允許宿主品牌配置 | 非獨立design-tokens包；元件及App仍含XK品牌字樣，需分類可配置 |
| DEV展示 | `IMPLEMENTED_DEV_ONLY`：合成商品記憶體CRUD/CSV/角色與狀態展示、DEV條件式動態載入；[DevelopmentDemo.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/DevelopmentDemo.tsx)、[demo-data.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/demo-data.ts)、[App.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/app/App.tsx) | 遷移隔離playground與fixtures，保留Production排除測試 | 展示功能不能視為產品實作或產品UAT |
| i18n | `NOT_IMPLEMENTED`：未見i18n資源/包/locale provider；未見實作檔 | 規劃集中既有中文文案與翻譯API；不得宣稱已多語 | 需明確i18n最小契約與驗收，沒有現成實作 |
| Menu管理 | `NOT_IMPLEMENTED_BEYOND_STATIC_NAV`：僅NavigationItem[]與手機menu按鈕；未見實作檔 | 規劃可選宿主導覽契約；不授權自建menu後端 | dynamic menu、menu CRUD、權限樹服務未實作 |
| Job／排程管理 | `NOT_IMPLEMENTED`：字典TTL scheduler僅為快取timer，非Job引擎；未見實作檔 | 只列未來能力選項，另案確認需求及授權 | 沒有Job backend/frontend console，不能列保留已實作能力 |

特別是字典：cache、Provider、可替換adapter確有實作，但IdentityConsole預設pendingDictionary明確拒絕；不能把舊adapter呼叫路徑視為已存在官方service。使用者管理真實adapter僅使用既有Users query/create/name-update及Step-up soft-disable；generic CRUD匯出按鈕與DEV CSV不代表正式匯出API。

##### 前端能力選項目錄（規劃，非新增授權）

- **tsconfig**：現有frontend/tsconfig.json；共享編譯設定；現有noEmit不輸出型別。
- **eslint-config**：現有frontend/eslint.config.js與prettier設定；共享lint設定；與runtime包分離。
- **design-tokens**：現有styles/index.css；從應用CSS抽離且允許宿主品牌。
- **api-client**：現有types/api.ts與http-client.ts；API型別/驗證/transport；須分server-safe與Vite/browser耦合。
- **auth-session**：現有AuthSession/AuthProvider/LoginPage；Browser-only生命週期，UI可組合。
- **rbac**：現有PermissionProvider/Guard/hook；UI授權消費；後端權威。
- **ui**：現有CRUD/基礎樣式/表單/對話框組合；React peerDependencies與可存取性。
- **admin-shell**：現有AdminLayout/IdentityConsole組合；宿主注入路由/導覽/品牌；非動態menu服務。
- **i18n**：未實作；語言資源/provider待明確設計。
- **playground**：現有DevelopmentDemo可遷移；隔離DEV驗收應用，非對外部署。
- **dictionary契約與快取**：現有features/dictionary；保留能力；歸屬api-client/ui或未來獨立包需設計確認，未授權新增第十包。
- **menu／job／系統參數／通知／檔案／設定／audit UI**：本盤點未證實實作；只列規劃選項；不得新增未確認業務或假造API。

上述歸屬僅供V2設計對照，不宣稱已建立目標artifact，不授權新增第十個套件或額外業務。server-safe候選為純API型別／驗證／transport核心，現有http-client依import.meta.env，須拆除Vite耦合後再驗證；AuthSession／React hooks／Layout依賴DOM/WebLocks，屬browser-only。中文文案目前散在元件，i18n能力尚未實作。

##### 本次驗證與歷史證據區分

本次僅執行Git完整性／Tree與檔案集合比較、runtime版本讀取、保存的JSON與gzip結果解讀、雜湊核對。SM-005D受測輸入manifest38項逐blob SHA-256均與當前dev一致；這證明來源連續性，不是本次重新測試或漏洞資料庫仍無命中。

| 項目 | 保存的歷史證據 | 本次狀態 |
| --- | --- | --- |
| typecheck／lint／2種Production build | SM-005D commands及acceptance記exit0 | NOT_RUN；只讀回 |
| Vitest | raw JSON98 total／98pass／0fail | NOT_RUN；不加計原74或覆核重跑24 |
| Browser | raw3（1隔離leaf-pin TLS＋2真HTTPS/PG GUI）＋原8；0unexpected／skip／flaky | NOT_RUN；只讀回，合成隔離環境不等於產品UAT |
| 原契約元件 | 保存3case＋strict typecheck | NOT_RUN |
| npm audit | 歷史0公告命中，範圍npm registry依賴 | NOT_RUN；不是新SCA、完整OSV或平台稽核 |
| SBOM | SM-004保存CycloneDX1.5、295 installed components | 未重建；版本/供應鏈狀態未重新確認 |
| npm pack／乾淨消費端／exports | 未找到有效套件驗收 | NOT_RUN／缺口 |
| 遠端CI | 本次Actions runs API total_count=0 | 不得稱CI_PASS |

固定證據：[acceptance](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/acceptance.json)、[unit raw](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/unit-results.json.gz)、[GUI raw](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/real-gui-results.json.gz)、[既有browser raw](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/existing-e2e-results.json.gz)、[受測輸入](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/tested-inputs.json)、[歷史獨立覆核](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/independent-review.json)。歷史報告中的工作區路徑不保證舊artifact bytes仍存在；本輪沒有重建dist或重算歷史產物digest。

##### 安全、法律、分發、治理阻擋

- **CONTRACT／BLOCKED_FOR_STABLE_DICTIONARY_AND_UNDEFINED_APIS**：正式Dictionary/其他業務CRUD/API缺值；不要將Adapter與DEV展示當已實作後端。
- **CONTRACT_COMPATIBILITY／MIGRATION_REQUIRED**：existing isApiResponse regex and HTTP success code are legacy0000/Edddd; semantic errors currently rejected。
- **SECURITY／UPMS_REVALIDATION_REQUIRED**：歷史UPMS pgJDBC HIGH與MFA/NAT gates保留；ADM npm audit歷史0命中不解除，也非本次新掃描。
- **LEGAL_DISTRIBUTION／LICENSE_REVIEW_PENDING**：root LICENSE與package license未配置；private保存不等於對外分發授權。
- **PACKAGING／NOT_READY**：單一Vite應用；缺workspaces/packages/playground/exports/types/peerDependencies/npm-pack clean-consumer證據。
- **GIT_GOVERNANCE／OLD_TEXT_UNSYNCHRONIZED**：main只有README/AGENTS，AGENTS V7 pending；dev歷史四分支/Squash/NO_REMOTE文字與最新SSOT不同，舊紀錄保留但不可再執行。
- **PLATFORM／INTEGRATION_NOT_VERIFIED**：main/dev protected=false；rulesets403方案限制，protection403 integration權限；外部hooks/apps/deployment/billing完整現行管理確認缺，不能推定全部停用。
- **RELEASE／NOT_AUTHORIZED_NOT_READY**：無正式release/tag/package/deploy；archive tag只是歷史基線，非正式版本。

遠端設定已讀回 `allow_merge_commit=true`、Squash/Rebase=false、自動刪枝false、auto-merge=false。main／dev保護資訊protected=false；main protection API403 Resource not accessible by integration，rulesets403要求Pro或public。沒有改設定／升級／改公開。工作流原始碼僅非draft PR base=release/dev或release/prod，不含push/dispatch/schedule；現行main沒有workflow。Connector拒絕workflows collection與tags collection（400），因此workflow enabled狀態未補認；Tag以clone的Git refs核對。歷史hooks/deployments403仍為UNVERIFIED，未取得涵蓋Apps、Review Agent、DB Preview、計費的完整現行管理證據。

##### 保存與恢復、下一步

本輪沒有工程改動，不存在需要回復的工程提交。固定dev、所有來源枝及archive tag均保留；未來重構先建立逐能力相容與淘汰證據，失敗用經覆核revert PR回復固定Tree，禁止reset／force／刪歷史。不同來源Commit但相同Tree必須分別記錄；不要將歷史Squash產生的非祖先狀態當成程式遺失。

工程重構仍依治理正式合併與讀回、生效條件及本輪授權邊界決定啟動。現有已核准內容不等於已穩定套件；不得標記100分、release-ready、正式UAT或發布完成。本盤點不自評工程成熟度，也不是獨立QA/資安PASS。現金支出0；本輪精確人時與Token計費未提供遙測，標未留存，不借用歷史10–14小時估算充當本輪工時。

機器可讀細項：`adm-baseline.json`；API讀回摘要：`adm-remote-evidence.json`。檔案僅在本機形成，須由主責按既有治理路徑安全Commit／Push並讀回，才能稱遠端交付。


原始機器工作清冊SHA-256：`55a65848ced1f54297a5f5c17a4b62b23f174d3360f37e05521b2687baec9203`；該清冊是本輪讀取輸入，不是已執行Build或新增工程產物。所有必要Ref／能力／未執行／阻擋已摘要在本節，不能把清冊檔名當已授權分發或測試PASS。

### Phase1A：16項優先能力三案實證

#### Phase1A｜16項優先能力唯讀實證矩陣

此為交付給主代理整合既有DOC0072／0074的原始評估，不是平行規範。只讀三個獨立真實產品；沒有Build、安裝依賴、測試執行、分支修改、部署或產品檔案變更。每個NOT_FOUND僅限列明固定快照與搜尋邊界，非宣稱全公司不存在。

##### 固定來源

| 專案 | ref | Commit SHA | Git Tree |
| --- | --- | --- | --- |
| xk-app-littleme | release/uat | `87282a1daec713ef9904730d8578f0c82e6a614f` | `5e041e914fc6fabdd7941527e5c1d7993c425f8d` |
| xk-app-yupinyuan-ordering | release/uat | `1e4b924c345d6de5fe7c9fded183efb682d4009e` | `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793` |
| xk-app-rmp | dev | `6d180d5863cf3e444033531f19e4c8dcb57aeb47` | `2141dcccb352cbcc0527d1bcae67bda2165334b4` |

三案root未找到LICENSE/COPYING；唯讀需求盤點授權不等於複製、分發或客戶智慧財產再利用授權。RMP規格front matter仍draft（待QA/Security複驗），即使內文說D項核定，也不能自行補認整份正式發布／第三案工程驗收。

##### 摘要

| # | 能力 | 分類 | 三振狀態 | 候選責任 |
| --- | --- | --- | --- | --- |
| PRIORITY-01 | Test Support | APPROVAL_REQUIRED | 2個同型Spring/PG fixture實作＋RMP不同型Consumer契約助手；共用責任仍待切片對照 | 既有各模組test source／test classifier候選，非自動新增artifact |
| PRIORITY-02 | Idempotency | APPROVAL_REQUIRED | 2個實作＋1個實質規格（RMP draft/待複驗）；不宣稱正式三振已完成 | 既有BASE persistence/web內部能力候選；獨立artifact未核准 |
| PRIORITY-03 | Observability | DESIGN_ONLY | 2個健康端點實作＋RMP指標/trace規格，完整可觀測契約未有3案 | 既有health／logging／audit整合候選；不新增外部collector或artifact |
| PRIORITY-04 | HTTP Integration | DESIGN_ONLY | 兩案frontend fetch＋RMP外部驗證供應商規格，未證3個同型backend整合需求 | 既有ADM api-client與產品adapter；BASE對外HTTP包裝需另核准 |
| PRIORITY-05 | Cache | DESIGN_ONLY | 未有3個相同責任cache需求；no-store、瀏覽器session、限流map不當通用Cache | 既有ADM字典cache／產品auth快取；新BASE cache包裝待證據 |
| PRIORITY-06 | Validation | REJECTED_DUPLICATE | LM/YPY具DTO constraint；RMP有IP/TLS/JSON契約驗證，責任不同 | 已有web／Contract與產品DTO；用Jakarta Validation/JDK，不新增Validation模組 |
| PRIORITY-07 | Crypto | REJECTED_DUPLICATE | 2個JCA PII實作＋RMP AES/HMAC規格；不擴DEC0012 PII/Security例外 | 原核准xk-base-pii／xk-base-security或UPMS安全邊界 |
| PRIORITY-08 | Import | DESIGN_ONLY | 三案均未找到通用資料匯入pipeline；Java import語句不算需求 | 候選獨立通用業務責任；不得塞BASE或先建Repo |
| PRIORITY-09 | Notify | DESIGN_ONLY | YPY1個實作＋RMP Email需求1案；LM toast非server通知不計第三案 | DOC0066既有xk-notify藍圖；新庫/責任擴張需管理決策 |
| PRIORITY-10 | Workflow | REJECTED_DUPLICATE | 3案存在領域狀態機需求，但不等於3案同一通用工作流引擎需求 | 目前為各產品State Machine；通用引擎/新責任設計另案 |
| PRIORITY-11 | Scheduler | APPROVAL_REQUIRED | 2個排程實作＋RMP實質逾期/清除spec，第三規格正式驗收未確認 | 既有產品Spring Scheduling；共同lease/checkpoint必要性待證 |
| PRIORITY-12 | Report | DESIGN_ONLY | LM儀表板＋YPY營運報表2案，RMP名冊/隱私export責任不同 | 既有產品Read Model／Report；新共用責任/Repo管理決策 |
| PRIORITY-13 | OSS | DESIGN_ONLY | LM1個R2實作＋RMP私有物件規格1案；YPY上傳需求未找到 | DOC0066 xk-oss候選；產品MediaStorage不得直接擴BASE |
| PRIORITY-14 | Time | REJECTED_DUPLICATE | LM/YPY Clock實作＋RMPtimestamp/租戶時區spec；無獨立Time框架價值證據 | 直接Java Time／Clock；既有contract timestamp/產品時區政策 |
| PRIORITY-15 | Lock | REJECTED_DUPLICATE | LM/YPY悲觀鎖＋RMPFOR UPDATE/SKIP LOCKEDspec，無自建鎖框架理由 | 直接PostgreSQL/JPA鎖與既有persistence；不取代完整性約束 |
| PRIORITY-16 | Event | DESIGN_ONLY | YPY1個ApplicationEvent實作；LM只跨模組規約；RMP event是活動領域不計事件bus | 先評Spring Events／既有通知機制；不預設broker |

本輪沒有一項新獨立artifact被標為已授權；沒有任何項目在缺第三案正式證據／封裝價值／法律來源證據時標EXTRACTION_ELIGIBLE。REJECTED_DUPLICATE是拒絕重疊的新模組，不是刪除既有有效能力。EXISTING_CAPABILITY／REFACTOR_EXISTING的共享實作最終需結合三共用庫baseline，不把產品內建程式冒稱共用庫已有。

##### PRIORITY-01｜Test Support — APPROVAL_REQUIRED

- 共用責任：重用合成資料建置、契約斷言、DB隔離與測試資源生命週期；只抽產品無關輔助。
- 業務差異／非責任：LM商城帳號/訂單fixture、YPY餐飲API fixture、RMP純JSON/TLS consumer斷言的生命週期不同，不能把三種輔助直接當同一testkit。
- 三振狀態：2個同型Spring/PG fixture實作＋RMP不同型Consumer契約助手；共用責任仍待切片對照
- 候選落點：既有各模組test source／test classifier候選，非自動新增artifact；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：使用者資料零混入、並行fixture隔離、清潔資料庫與可重現時鐘；需分清test-only與runtime依賴。
- 預期效益：減少重複測試啟動與契約斷言；預期工時節省尚未量測。
- 判定：存在三案測試需求，但尚未證明同一獨立封裝責任/版本邊界；先設計及評估既有test分類器，不擴DEC0012例外。

**xk-app-littleme｜IMPLEMENTATION**：Spring Security＋真實PG合成帳號fixture；現成程式存在，但本輪未重跑。
規格／程式：[backend/src/test/java/com/xk/littleme/auth/AuthTestSupport.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/auth/AuthTestSupport.java)；[backend/src/test/java/com/xk/littleme/persistence/PostgresIntegrationTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/persistence/PostgresIntegrationTest.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/auth/AdminAuthIntegrationTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/auth/AdminAuthIntegrationTest.java)；[docs/evidence/pr3-gate1.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/evidence/pr3-gate1.md)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：多個fixture仍只算一個餐飲專案。
規格／程式：[backend/app/src/test/java/com/xk/yupinyuan/support/OrderApiTestSupport.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/support/OrderApiTestSupport.java)；[backend/app/src/test/java/com/xk/yupinyuan/support/AdminApiTestSupport.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/support/AdminApiTestSupport.java)；[backend/app/src/test/java/com/xk/yupinyuan/persistence/PostgresIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/persistence/PostgresIntegrationTest.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java)；[docs/evidence/pr4b-gate1.md](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/docs/evidence/pr4b-gate1.md)。本次測試執行：NOT_RUN。

**xk-app-rmp｜IMPLEMENTATION**：現有consumer斷言，不是已完成共用runtime library或通用Spring/PG fixture。
規格／程式：[backend/src/test/java/com/xk/rmp/contract/ResponseContract.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContract.java)；[backend/src/test/java/com/xk/rmp/contract/DbTlsContractTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/DbTlsContractTest.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java)；[docs/evidence/S4-01.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/evidence/S4-01.md)。本次測試執行：NOT_RUN。

##### PRIORITY-02｜Idempotency — APPROVAL_REQUIRED

- 共用責任：請求識別、payload指紋、相同請求回放、異內容重用拒絕、並行唯一效果與失敗重試邊界。
- 業務差異／非責任：LM body key/拆單和庫存預留；YPY header key/HMAC及餐飲quota；RMP tenant/principal scoped UUID與JSON回放設計。
- 三振狀態：2個實作＋1個實質規格（RMP draft/待複驗）；不宣稱正式三振已完成
- 候選落點：既有BASE persistence/web內部能力候選；獨立artifact未核准；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：重複／同鍵並行／不同payload／交易回滾後重試／TTL／敏感回應儲存測試；不可將訂單規則移BASE。
- 預期效益：降低三案重複鍵管理與競態修補成本，未量測ROI。
- 判定：有高價值可抽離候選，但第三案規格狀態與責任/契約尚未凍結，且EXTRACTION_ELIGIBLE本來也不等於工程授權。

**xk-app-littleme｜IMPLEMENTATION**：測試檔有idempotentRetry與並行不超賣；不是本輪執行PASS。
規格／程式：[backend/src/main/java/com/xk/littleme/order/service/CheckoutService.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/service/CheckoutService.java)；[backend/src/main/java/com/xk/littleme/order/domain/CheckoutGroup.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/domain/CheckoutGroup.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/order/CheckoutOrderApiTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/order/CheckoutOrderApiTest.java)；[docs/evidence/pr4b-gate1.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/evidence/pr4b-gate1.md)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：測試含同key重播與8個並行請求恰一筆；測試案例數不計專案數。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/order/service/PublicOrderService.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/service/PublicOrderService.java)；[backend/app/src/main/java/com/xk/yupinyuan/common/domain/RequestFingerprint.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/common/domain/RequestFingerprint.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/groupbuy/GroupOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/groupbuy/GroupOrderIntegrationTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：§3.3 idempotency_keys、§3.6／3.7規格與錯誤碼實在；實際執行管線未實作。規格D項載核定但文件仍draft/待複驗，不自行補認第三案完整核准。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)；[backend/src/main/java/com/xk/rmp/shared/RmpErrorCode.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/main/java/com/xk/rmp/shared/RmpErrorCode.java)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-03｜Observability — DESIGN_ONLY

- 共用責任：健康、無敏感資料的結構化診斷、metrics／trace上下文，安全地支援故障定位。
- 業務差異／非責任：LM/YPY自訂health不是Actuator/Micrometer；RMP規格寫Micrometer/traceId/告警仍未實作，不把audit等同telemetry。
- 三振狀態：2個健康端點實作＋RMP指標/trace規格，完整可觀測契約未有3案
- 候選落點：既有health／logging／audit整合候選；不新增外部collector或artifact；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：敏感token/PII redaction、metric label cardinality、權限暴露、停用外送、health可用性測試。
- 預期效益：統一診斷欄位與指標契約；尚未證明平台維運收益。
- 判定：完整觀測封裝尚無三案實質同型需求與實作證據；先設計，不能因已有health就新增Observability artifact。

**xk-app-littleme｜PARTIAL_IMPLEMENTATION**：自訂健康及遮罩可見；POM未宣告Actuator，未見完整metrics/traces管線。
規格／程式：[backend/src/main/java/com/xk/littleme/HealthController.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/HealthController.java)；[backend/src/main/java/com/xk/littleme/common/logging/PiiMasking.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/common/logging/PiiMasking.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/HealthControllerTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/HealthControllerTest.java)；[backend/src/test/java/com/xk/littleme/common/logging/PiiMaskingTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/common/logging/PiiMaskingTest.java)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜PARTIAL_IMPLEMENTATION**：健康端點存在，未見Micrometer/OTel整合；API回應不等同metrics。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/health/HealthController.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/health/HealthController.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/health/HealthControllerTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/health/HealthControllerTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：§7.2要求內網health、Micrometer、traceId與拒絕事件告警；本輪來源未有對應實作。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-04｜HTTP Integration — DESIGN_ONLY

- 共用責任：可替換transport、timeout、錯誤/契約適配、可取消請求與受控retry。
- 業務差異／非責任：LM/YPY管理前端對自家API，LM R2走S3 SDK；RMP Turnstile/SMTP不是相同fetch包裝責任。
- 三振狀態：兩案frontend fetch＋RMP外部驗證供應商規格，未證3個同型backend整合需求
- 候選落點：既有ADM api-client與產品adapter；BASE對外HTTP包裝需另核准；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：非冪等操作不可盲目retry；SSRF/目的host白名單、敏感header遮罩、連線/讀取timeout、取消與錯誤映射。
- 預期效益：前端共同契約可落原api-client；後端不重包官方RestClient無依據。
- 判定：前端責任歸已核准api-client；新的server整合能力只有設計評估授權。

**xk-app-littleme｜IMPLEMENTATION**：前端fetch與S3 SDK adapter存在，不能互當三個HTTP消費者。
規格／程式：[frontend/admin/src/lib/api/client.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/api/client.ts)；[backend/src/main/java/com/xk/littleme/media/R2Storage.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/media/R2Storage.java)
既有測試／歷史紀錄：[frontend/admin/src/lib/api/client.test.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/api/client.test.ts)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：現有自家API fetch adapter，不是通用server HTTP整合。
規格／程式：[frontend/admin/src/api.ts](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/frontend/admin/src/api.ts)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：D-22 Turnstile及D-14 SMTP具需求規格；backend RestClient adapter未見。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-05｜Cache — DESIGN_ONLY

- 共用責任：明確TTL/失效、鍵命名與租戶分區、容量上限，權限/交易來源仍由權威DB判定。
- 業務差異／非責任：LM/YPY API no-store與session儲存非共享Cache；RMP Caffeine是即時撤銷策略，需安全失效保障。
- 三振狀態：未有3個相同責任cache需求；no-store、瀏覽器session、限流map不當通用Cache
- 候選落點：既有ADM字典cache／產品auth快取；新BASE cache包裝待證據；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：不以cache作權限唯一來源，tenant隔離、stale資料、同時失效、容量與故障回退測試。
- 預期效益：符合需求時可直接Spring Cache/Caffeine，無需先自建wrapper。
- 判定：目前證據不構成三振；保留DESIGN_ONLY，不預設Redis或新artifact。

**xk-app-littleme｜NO_GENERAL_IMPLEMENTATION_FOUND**：掃描@Cache/Caffeine未命中；session存取不算通用cache實作。
規格／程式：[frontend/admin/src/lib/api/client.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/api/client.ts)；[frontend/admin/src/lib/auth/session.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/auth/session.ts)
既有測試／歷史紀錄：[frontend/admin/src/lib/auth/session.test.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/auth/session.test.ts)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜NO_GENERAL_IMPLEMENTATION_FOUND**：cache:no-store明確要求不快取；未找到Spring Cache/Caffeine runtime實作。
規格／程式：[frontend/admin/src/api.ts](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/frontend/admin/src/api.ts)；[backend/app/src/main/java/com/xk/yupinyuan/security/SecurityConfig.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/security/SecurityConfig.java)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：§1.1/1.3 Caffeine撤銷快取與後續多實例方案；POM/main source未落實。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-06｜Validation — REJECTED_DUPLICATE

- 共用責任：型別/格式/容量檢核、錯誤欄位映射及產品無關constraints。
- 業務差異／非責任：產品規則（配額、訂單狀態）不屬通用Validation；RMP strictIP與TLS failclosed不等於DTO annotation需求。
- 三振狀態：LM/YPY具DTO constraint；RMP有IP/TLS/JSON契約驗證，責任不同
- 候選落點：已有web／Contract與產品DTO；用Jakarta Validation/JDK，不新增Validation模組；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：保留既有錯誤碼/欄位名、locale、限制邊界及無敏感訊息；禁止把業務規則搬底座。
- 預期效益：直接沿用官方validation能力與既有web邊界，減少重複框架。
- 判定：拒絕重疊的獨立Validation artifact；既有能力可於原web/contract/security責任內重構，新增約束仍需需求。

**xk-app-littleme｜IMPLEMENTATION**：Jakarta約束和全局異常映射已存在。
規格／程式：[backend/src/main/java/com/xk/littleme/upms/dto/AdminAuthDtos.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/upms/dto/AdminAuthDtos.java)；[backend/src/main/java/com/xk/littleme/common/api/GlobalApiExceptionHandler.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/common/api/GlobalApiExceptionHandler.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/auth/AdminAuthIntegrationTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/auth/AdminAuthIntegrationTest.java)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：Jakarta約束已存在，產品規則留service。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/order/dto/OrderDtos.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/dto/OrderDtos.java)；[backend/app/src/main/java/com/xk/yupinyuan/common/api/GlobalApiExceptionHandler.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/common/api/GlobalApiExceptionHandler.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜IMPLEMENTATION**：已有strict解析/TLS/JSON consumer驗證，不能宣稱完整Jakarta DTO Validation已落地。
規格／程式：[backend/src/main/java/com/xk/rmp/security/IpLiteral.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/main/java/com/xk/rmp/security/IpLiteral.java)；[backend/src/main/java/com/xk/rmp/database/DatabaseTls.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/main/java/com/xk/rmp/database/DatabaseTls.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/rmp/security/IpLiteralTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/security/IpLiteralTest.java)；[backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java)。本次測試執行：NOT_RUN。

##### PRIORITY-07｜Crypto — REJECTED_DUPLICATE

- 共用責任：使用JCA與Spring Security既有演算法的鑰匙管理、PII保護及安全hash適配，不自創演算法。
- 業務差異／非責任：LM/YPY AES-GCM+HMAC盲索引schema不同；RMP加密個資/OTP/spec多租戶與輪替策略不同。
- 三振狀態：2個JCA PII實作＋RMP AES/HMAC規格；不擴DEC0012 PII/Security例外
- 候選落點：原核准xk-base-pii／xk-base-security或UPMS安全邊界；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：AEAD隨機nonce、防重用、鑰匙輪替/分離、錯鍵拒絕、metadata版本及遮罩；不自授KMS/外部服務。
- 預期效益：整合現有PII修補，避免另維護重複Crypto框架。
- 判定：拒絕新增與PII/Security重疊的Crypto模組；既有核准安全能力重構另按Master授權，不因此新增能力。

**xk-app-littleme｜IMPLEMENTATION**：JDK Cipher/Mac等已有實作；不複製實值或客戶程式。
規格／程式：[backend/src/main/java/com/xk/littleme/security/pii/PiiCipher.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/security/pii/PiiCipher.java)；[backend/src/main/java/com/xk/littleme/security/TokenHashing.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/security/TokenHashing.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/security/pii/PiiCipherTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/security/pii/PiiCipherTest.java)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：JDK-only AES/HMAC既有；module新建無必要。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/common/pii/PiiProtector.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/common/pii/PiiProtector.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/common/pii/PiiProtectorTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/common/pii/PiiProtectorTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：D-24及§3.3/5.3規格有PII與OTP加密hash需求，無新Crypto執行碼。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-08｜Import — DESIGN_ONLY

- 共用責任：檔案解析、容量/格式、逐列錯誤報告、staging與交易提交邊界。
- 業務差異／非責任：fixture seed不等於資料匯入服務；不同產品映射與法規留產品。
- 三振狀態：三案均未找到通用資料匯入pipeline；Java import語句不算需求
- 候選落點：候選獨立通用業務責任；不得塞BASE或先建Repo；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：惡意公式/zipbomb/內容型別、row容量、取消重試、部分失敗與transaction測試。
- 預期效益：將來有至少3案實證才評估POI/CSV與可抽責任，現在避免空殼。
- 判定：僅規劃；無新artifact/Repo/依賴工程授權。

**xk-app-littleme｜NOT_FOUND**：已掃runtime/test路徑與規格，未見通用Excel/CSV import pipeline；合成seed不算。
規格／程式：[docs/prd-draft.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/prd-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜NOT_FOUND**：CSV export是輸出，不得當Import；Java import語句全部排除。
規格／程式：[docs/prd-draft.md](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/docs/prd-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

**xk-app-rmp｜NOT_FOUND**：名冊export與GDPR export不是Import；未找到明確通用匯入驗收。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-09｜Notify — DESIGN_ONLY

- 共用責任：通道Provider、狀態/重試、敏感內容最小化與訊息去重，不持有客戶通知流程。
- 業務差異／非責任：YPY log-only provider記錄餐飲狀態，RMP交易Email/OTP有防郵件濫用要求；LM前端toast不是第三server需求。
- 三振狀態：YPY1個實作＋RMP Email需求1案；LM toast非server通知不計第三案
- 候選落點：DOC0066既有xk-notify藍圖；新庫/責任擴張需管理決策；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：重放/去重、retry/backoff、deadletter、寄送授權、節流與不洩個資/OTP；不實際寄信。
- 預期效益：統一provider介面有可能，但第三需求與供應商依賴尚未足夠。
- 判定：不滿三案同需求，不新建xk-notify或塞BASE；只補完整候選與管理決策。

**xk-app-littleme｜NOT_FOUND**：只找到畫面通知；沒有共同server通知通道證據。
規格／程式：[frontend/storefront/src/components/ui/toast.tsx](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/storefront/src/components/ui/toast.tsx)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：log-only記錄/事件接收存在，不宣稱Email/LINE已上線。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationProvider.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationProvider.java)；[backend/app/src/main/java/com/xk/yupinyuan/notify/service/LogOnlyNotificationProvider.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/notify/service/LogOnlyNotificationProvider.java)；[backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationRecorder.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationRecorder.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/notify/NotificationIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/notify/NotificationIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/notify/service/NotificationRecorderTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/notify/service/NotificationRecorderTest.java)；[docs/evidence/pr4c-gate1.md](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/docs/evidence/pr4c-gate1.md)。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：§3.7/5.3及D-14 Email/OTP通知需求；無實際sender可驗。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-10｜Workflow — REJECTED_DUPLICATE

- 共用責任：狀態轉移驗證/條件式更新/可審計歷程屬可評共通機制，客戶流程留產品。
- 業務差異／非責任：LM出貨退款訂單；YPY團訂/廚房；RMP報名/隱私冷靜期，不能硬編碼為一個workflow。
- 三振狀態：3案存在領域狀態機需求，但不等於3案同一通用工作流引擎需求
- 候選落點：目前為各產品State Machine；通用引擎/新責任設計另案；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：非法轉移、並行、回補/補償、版本遷移與授權邊界測試；不引外部付費引擎。
- 預期效益：直接保留簡單產品狀態機，只有同型跨案機制價值才抽離。
- 判定：拒絕把三種業務流程包成新增Workflow模組；保留候選機制及必要另案責任核准。

**xk-app-littleme｜DOMAIN_IMPLEMENTATION**：訂單業務狀態機，非通用workflow engine。
規格／程式：[backend/src/main/java/com/xk/littleme/order/service/OrderLifecycleService.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/service/OrderLifecycleService.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/order/OrderCancellationApiTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/order/OrderCancellationApiTest.java)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜DOMAIN_IMPLEMENTATION**：餐飲/團訂流程不同且多個子模組只算同案。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/order/service/OrderLifecycle.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/service/OrderLifecycle.java)；[backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/GroupOrderLifecycle.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/GroupOrderLifecycle.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/order/OrderStateMachineTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/OrderStateMachineTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜DOMAIN_SPEC_ONLY**：§2.4/2.5/5.3活動/報名/隱私流程為spec，非共用workflow實作。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-11｜Scheduler — APPROVAL_REQUIRED

- 共用責任：受控排程、時區/重複執行、租約與失敗重試等技術機制；不搬入產品週期規則。
- 業務差異／非責任：LM每10分鐘訂單釋放/媒體清掃；YPY每分鐘團訂quota釋放；RMP逐租戶候補/資料刪除冷靜期。
- 三振狀態：2個排程實作＋RMP實質逾期/清除spec，第三規格正式驗收未確認
- 候選落點：既有產品Spring Scheduling；共同lease/checkpoint必要性待證；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：重複/重啟/併行、DST/租戶時區、lease到期、故障重試及交易/可觀測性；不因排程成功宣稱exactly-once。
- 預期效益：可先使用官方Spring Scheduling，待分散式需求才評Quartz，不新增服務。
- 判定：三案職能相似仍須固定共同責任/第三案正式需求與獨立封裝價值；新增排程封裝尚未授權。

**xk-app-littleme｜IMPLEMENTATION**：@Scheduled已存在；未查得獨立MediaSweepJob重複啟動驗收，此缺口保留。
規格／程式：[backend/src/main/java/com/xk/littleme/order/service/OverdueOrderReleaseJob.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/service/OverdueOrderReleaseJob.java)；[backend/src/main/java/com/xk/littleme/catalog/service/MediaSweepJob.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/catalog/service/MediaSweepJob.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/order/OrderCancellationApiTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/order/OrderCancellationApiTest.java)；[docs/evidence/pr4c-gate1.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/evidence/pr4c-gate1.md)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：已有重跑/保留釋放相關測試程式；本輪未跑。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/GroupHoldReleaseScheduler.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/GroupHoldReleaseScheduler.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/groupbuy/GroupHoldReleaseIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/groupbuy/GroupHoldReleaseIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/groupbuy/service/GroupHoldReleaseUnitTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/groupbuy/service/GroupHoldReleaseUnitTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：§5.3冷靜期、§6每分鐘SKIP LOCKED釋放需求；未見@Scheduled runtime。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-12｜Report — DESIGN_ONLY

- 共用責任：授權後read model、分頁/格式輸出、可追溯查詢與資料範圍，不含營運計算規則。
- 業務差異／非責任：LM庫存/訂單摘要；YPY餐飲營運彙總/CSV；RMP有名冊/個資export不等於相同營運報表。
- 三振狀態：LM儀表板＋YPY營運報表2案，RMP名冊/隱私export責任不同
- 候選落點：既有產品Read Model／Report；新共用責任/Repo管理決策；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：讀取授權/tenant scope、公式注入、容量/超時、snapshot一致性及下載憑證保護。
- 預期效益：共用輸出安全可候選重用，但不能將產品查詢塞BASE。
- 判定：通用Report尚不具三案相同責任；不新建Repo或擴BASE責任。

**xk-app-littleme｜DOMAIN_IMPLEMENTATION**：實作摘要查詢；未證通用Report framework。
規格／程式：[backend/src/main/java/com/xk/littleme/adminsupport/service/DashboardSummaryService.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/adminsupport/service/DashboardSummaryService.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/adminsupport/DashboardSummaryServiceTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/adminsupport/DashboardSummaryServiceTest.java)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜DOMAIN_IMPLEMENTATION**：報表/CSV已有，但計算口徑屬餐飲。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportService.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportService.java)；[backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportCsvService.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportCsvService.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/report/AdminReportIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/report/AdminReportIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/report/service/ReportCsvServiceTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/report/service/ReportCsvServiceTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜DIFFERENT_SPEC_ONLY**：§3.6/4.7及5.3名冊與個資匯出具有不同授權/隱私生命週期。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-13｜OSS — DESIGN_ONLY

- 共用責任：可替換storage adapter、租戶/權限驗證、檔案限制/metadata與生命週期；不含商品/個資業務流程。
- 業務差異／非責任：LM公共商品圖R2與RMP私有個資檔/單次token隔離不同；不能共享公開URL政策。
- 三振狀態：LM1個R2實作＋RMP私有物件規格1案；YPY上傳需求未找到
- 候選落點：DOC0066 xk-oss候選；產品MediaStorage不得直接擴BASE；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：路徑穿越/鍵命名、MIME/容量/內容驗證、私有授權/tenant隔離、簽章/單次token、安全刪除與供應鏈。
- 預期效益：只在通用adapter/測試有證據時抽，直接用JDK NIO/S3 SDK可降低維護。
- 判定：不滿3獨立案，且與ADMIN七模組/既有OSS藍圖責任相關，僅規劃及管理決策。

**xk-app-littleme｜IMPLEMENTATION**：有R2 adapter與測試，外部整合/雲端實測未於本輪執行。
規格／程式：[backend/src/main/java/com/xk/littleme/media/MediaStorage.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/media/MediaStorage.java)；[backend/src/main/java/com/xk/littleme/media/R2Storage.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/media/R2Storage.java)；[backend/src/main/java/com/xk/littleme/media/MediaService.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/media/MediaService.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/media/ProductMediaTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/media/ProductMediaTest.java)；[docs/r2-image-upload-spec.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/r2-image-upload-spec.md)；[docs/evidence/r2-storage-key-and-sbom-gate1.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/evidence/r2-storage-key-and-sbom-gate1.md)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜NOT_FOUND**：本固定snapshot未見upload runtime／OSS adapter，菜單圖片需求不是已實作storage抽象。
規格／程式：[docs/architecture-and-db-spec.md](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/docs/architecture-and-db-spec.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：D-25/§5.3私有加密檔與72小時保留spec；storage runtime未見。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-14｜Time — REJECTED_DUPLICATE

- 共用責任：可測Clock注入、ISO時間序列化及時區邊界，不包產品營業/年度規則。
- 業務差異／非責任：LM限流/訂單時限；YPY營業/保留；RMP7/1年度/租戶時區，政策差異不應變共用業務。
- 三振狀態：LM/YPY Clock實作＋RMPtimestamp/租戶時區spec；無獨立Time框架價值證據
- 候選落點：直接Java Time／Clock；既有contract timestamp/產品時區政策；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：UTC/offset/DST/邊界instant、測試fixedClock、相容timestamp契約；不可系統預設時區隱式決策。
- 預期效益：用JDK官方API與依賴注入，避免重造日期框架。
- 判定：拒絕重複獨立Time模組；必要純Java helper先評估原Contract內部。

**xk-app-littleme｜IMPLEMENTATION**：Clock注入與測試已有。
規格／程式：[backend/src/main/java/com/xk/littleme/security/throttle/InMemoryLoginAttemptLimiter.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/security/throttle/InMemoryLoginAttemptLimiter.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/security/throttle/InMemoryLoginAttemptLimiterTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/security/throttle/InMemoryLoginAttemptLimiterTest.java)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：Clock/ZoneId產品用途存在。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/PublicGroupOrderService.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/PublicGroupOrderService.java)；[backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportPeriod.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportPeriod.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/report/service/ReportPeriodTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/report/service/ReportPeriodTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_AND_CONTRACT**：目前只有OffsetDateTime契約檢查與時區spec，未有runtime Clock策略。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)；[backend/src/test/java/com/xk/rmp/contract/ResponseContract.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContract.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java)。本次測試執行：NOT_RUN。

##### PRIORITY-15｜Lock — REJECTED_DUPLICATE

- 共用責任：把交易/鎖定/逾時/樂觀版本與完整性約束配合；不承諾分散式鎖或exactly-once。
- 業務差異／非責任：LM庫存/退款、YPY餐飲quota，RMP活動容量/租戶隔離；鎖粒度/排序屬各產品交易。
- 三振狀態：LM/YPY悲觀鎖＋RMPFOR UPDATE/SKIP LOCKEDspec，無自建鎖框架理由
- 候選落點：直接PostgreSQL/JPA鎖與既有persistence；不取代完整性約束；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：並行死鎖/timeout、最後資源、重試、rollback、DB CHECK/unique、RLS與連線回收；鎖不能代替約束。
- 預期效益：沿用DB原生與JPA，少一套鎖框架維運/依賴。
- 判定：以原生能力為優先，拒絕未證明獨立價值的Lock artifact；新共用鎖API另需相容及授權。

**xk-app-littleme｜IMPLEMENTATION**：PESSIMISTIC_WRITE與並行/約束測試存在。
規格／程式：[backend/src/main/java/com/xk/littleme/order/repository/OrderRepository.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/repository/OrderRepository.java)；[backend/src/main/java/com/xk/littleme/catalog/repository/ProductRepository.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/catalog/repository/ProductRepository.java)
既有測試／歷史紀錄：[backend/src/test/java/com/xk/littleme/order/CheckoutOrderApiTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/order/CheckoutOrderApiTest.java)；[backend/src/test/java/com/xk/littleme/persistence/SchemaConstraintTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/persistence/SchemaConstraintTest.java)。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：實際JPA鎖與quota concurrency測試，不算多個專案。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/quota/repository/DailyQuotaRepository.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/quota/repository/DailyQuotaRepository.java)；[backend/app/src/main/java/com/xk/yupinyuan/order/repository/CustomerOrderRepository.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/repository/CustomerOrderRepository.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/quota/QuotaConcurrencyIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/quota/QuotaConcurrencyIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜SPEC_ONLY**：§2.3/3.3/6鎖/容量CHECK有明確設計，runtime lock/容量驗收未落實。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### PRIORITY-16｜Event — DESIGN_ONLY

- 共用責任：明確交易前後發送、同步/非同步交付、重複/失敗語意與payload版本，不將領域名稱當事件基建。
- 業務差異／非責任：YPY通知記錄與訂單交易結合；LM規約並無runtime發佈；RMP活動/付款歷程不是泛用event bus。
- 三振狀態：YPY1個ApplicationEvent實作；LM只跨模組規約；RMP event是活動領域不計事件bus
- 候選落點：先評Spring Events／既有通知機制；不預設broker；工程授權=NOT_GRANTED_FOR_NEW_CAPABILITY_OR_ARTIFACT。
- 安全／測試／相容門檻：commit/rollback/consumer failure、重複交付/順序、Outbox/Inbox必要性、敏感payload與schema相容；不宣稱exactly-once。
- 預期效益：有第三案實質需求才評Spring Events/Modulith，不建立Kafka/RabbitMQ等外部服務。
- 判定：僅1案事件技術實作，不把同名活動領域/多個listener湊三振；保留DESIGN_ONLY。

**xk-app-littleme｜RULE_ONLY**：規約允ApplicationEvent；掃描main Java publishEvent/@EventListener未命中。
規格／程式：[AGENTS.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/AGENTS.md)；[docs/architecture-and-db-spec.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/architecture-and-db-spec.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

**xk-app-yupinyuan-ordering｜IMPLEMENTATION**：Spring publisher/listener可見；註解含outbox字樣不等於可靠outbox dispatcher已完成。
規格／程式：[backend/app/src/main/java/com/xk/yupinyuan/common/event/NotificationRequestedEvent.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/common/event/NotificationRequestedEvent.java)；[backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationRecorder.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationRecorder.java)；[backend/app/src/main/java/com/xk/yupinyuan/order/service/OrderLifecycle.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/service/OrderLifecycle.java)
既有測試／歷史紀錄：[backend/app/src/test/java/com/xk/yupinyuan/notify/NotificationIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/notify/NotificationIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/notify/service/NotificationRecorderTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/notify/service/NotificationRecorderTest.java)。本次測試執行：NOT_RUN。

**xk-app-rmp｜NOT_FOUND_FOR_INFRASTRUCTURE**：event/registration/payment_events是業務活動與狀態紀錄；未找到ApplicationEvent publisher/listener或通用Event能力。
規格／程式：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)
既有測試／歷史紀錄：NOT_FOUND／僅規格尚未有對應測試。本次測試執行：NOT_RUN。

##### 實際搜尋與限制

對三快照的Java／TS／TSX／SQL／XML／YAML做path inventory與16類關鍵字命中盤點；實際pattern、所有命中路徑、每案檔數及負向結果保存在priority-evidence.json的scans。檔名/關鍵字只是發現線索，分類已另讀實際責任與規格；Java import、業務event名稱、cache:no-store、同案多子模組都未被算為三案證據。

本次未驗歷史測試log原始產物完整性、不宣稱歷史PASS可套現在；所有現有test/log以固定SHA連結供後續審查。產品repo source／migration／branches／remote settings均未修改。

##### 已存在契約差異

RMP [backend/src/test/java/com/xk/rmp/contract/ResponseContract.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContract.java)實際斷言成功碼SUCCESS、page/size/totalElements/totalPages及Problem欄位，與Master DOC0040候選0000/pageSize不同。不得以新通用契約覆蓋或刪除有效consumer test；須列入三庫相容/保留矩陣，產品本輪不改碼。


原始機器工作清冊SHA-256：`b8792daa654b4e50327014295e1e73d455a9a2edc209a714ca3bccf7d49aa319`。本文件保存必要固定來源、逐項結論與限制；清冊hash不是新Build／測試或完整SCA證據。

### Phase1B：第三方依賴選型與官方讀回

#### Phase 1B 第三方依賴選型與治理實證（唯讀）

工單 `XKS-2026-0009`；觀察時間 `2026-12-14T14:31:07.435124+00:00`。本文件是供既有DOC0074／0072整合的查核工作資料，不是新增正式規範，也不新增artifact、package、Repo或第三方依賴授權。

##### 查核範圍與來源

Read-only Git object and POM/package/lock parsing; official Central/npm metadata/POM/docs GET; five OSV exact-package queries. No install, Maven/npm build, containers, remote workflow, repo edits, purchase or service activation.

- BASE dev `fae0903732a39b7275b1ad4b39cea6380ac732aa`／Tree `c610ac442bd86af1993129a26ac56dfd69f985c6`：backend/pom.xml、backend/xk-bom/pom.xml。
- UPMS有效fix候選 `91dcb1a8a94c92a36320443705f6ab337af3a128`／Tree `0f6e5ec3354ddd165e21d483d56cb5b8d67f4d9e`：backend/pom.xml；dev純文件不代表有效工程不存在。
- ADM dev `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded`／Tree `45239c22f47b72acd2e58743f83047f75ada7689`：frontend/package.json與package-lock.json（369鎖定套件條目；沒有workspaces/peerDependencies）。

所有候選的乾淨Build、實際effective POM／完整dependency tree、全傳遞SCA／SBOM均 **NOT_RUN**。官方POM存在、metadata200或直接OSV回空，均不等於可建置、BOM相容或安全PASS。先JDK，再Spring官方、PostgreSQL原生、已核准依賴；新增第三方必有實際理由與退出方案。

##### 重要發現

- **DEP-F01／HIGH**：org.postgresql:postgresql42.7.10 exact OSV returns GHSA-98qh-xjc8-98pq/CVE-2026-42198 HIGH fixed42.7.11 and GHSA-j92g-9f8w-j867/CVE-2026-54291 HIGH fixed42.7.12。處理：Retain applicable security/release hold; no engineering edit under readonly scope; audit actual driver artifacts including shaded SCRAM before any解除。
- **DEP-F02／COMPATIBILITY_REVIEW**：BASE explicitly JUnit5.14.5 vs Boot4.2 BOM6.1.3; property/managed only not proof dependency resolution。處理：preserve tests, execute clean convergence/consumer tests only in authorized engineering phase。
- **DEP-F03／GOVERNANCE_CONFLICT**：BASE BOM manages UPMS artifact versions as ${project.version}, conflicting with cross-repo independent versions。處理：future explicit compatibility-version mapping; no reverse dependency from BASE to UPMS; no automatic coordinated version bump。
- **DEP-F04／MAINTENANCE**：ADM lock eslint9.39.5 official npm metadata deprecated: This version is no longer supported。處理：controlled upgrade assessment and regression; no automatic dependency update。
- **DEP-F05／LEGAL_REVIEW**：JUnit EPL-2.0; axe MPL-2.0; ArchUnit POM Apache+BSD; source/third-party notices and test bundle distribution need individual review。處理：no blanket all-MIT/Apache or test-scope exemption; licenses do not release existing proprietary/customer distribution hold。
- **DEP-F06／EVIDENCE_LIMIT**：Boot4.2.0 Central and official requirements verified; OSS support-end company assertion not independently confirmed due403. PostgreSQL17.12/EOL2029-11-08 verified。處理：do not amend support policy dates as verified without official schedule evidence; no downgrade assumption。
- **DEP-F07／EVIDENCE_LIMIT**：WireMock metadata release is beta; Jakarta Validation release is milestone. Separate stable3.13.2/managed3.1.1 exactPOMs verified。處理：metadata release/latest not default production adoption; full graph/build/advisories await selected candidate。
- **DEP-F08／EVIDENCE_LIMIT**：pgJDBC42.7.15 direct OSV query empty, but old DEC0011 shaded SCRAM HIGH/security exception not covered or released。處理：keep original hold and analyze actual shaded JAR/SBOM with exact advisory and fixed source evidence。

##### 依賴候選矩陣

成本 L／M／H 為維護相對負擔估計，非實測工時或採購預算。既有宣告不等於本輪重新核准；DESIGN_ONLY／APPROVAL_REQUIRED不准直接實作。每列皆未執行乾淨Build／完整SCA。

| ID／技術 | 實際目標宣告 | 優先方案與理由 | 替代／移除方案 | 授權與傳遞依賴 | 安全／測試／相容門檻 | 工程狀態／成本 |
| --- | --- | --- | --- | --- | --- | --- |
| DEP-001 Java JDK / Time / Clock / NIO / JCA | BASE maven.compiler.release=21；UPMS java.version=21 | JDK優先；Clock注入、NIO本機檔案、JCA標準provider；減少依賴，Time可測試、Crypto不自創算法 | 既有已核准JDK分發；不用新包重複包裝無價值工具；退出：公開API用JDK型別，移除無價值adapter；金鑰遷移不可直接改算法 | API內建不代表二進位分發同一授權；選定JDK vendor及GPL+Classpath/商用條款須另核；無新增Maven依賴；provider及native影響依實際JDK | Clock時區/DST；NIO路徑/符號連結/容量；Crypto金鑰生命週期與已准演算法；vendor安全修補 | EXISTING_DECLARATION_REVERIFY／L |
| DEP-002 Spring Boot / Spring Framework | BASE property4.2.0；UPMS parent4.2.0 | 沿現行標準，Central實際4.2.0與官方系統要求可讀；依既有生態組裝，不另添平行框架 | JDK可滿足者先JDK；選定Boot管理值；退出：依公開SPI/auto-config邊界移除特定starter，不反向侵入Contract | Boot/Framework POM Apache-2.0；保留LICENSE/NOTICE；Boot BOM管理不等於全依賴已載入；dependency:tree/SBOM待執行 | Java21在官方>=17至27範圍；Framework7.1.0；乾淨解析/完整Build未跑；公司OSS EOL2027/12/31本輪403未證實 | EXISTING_DECLARATION_REVERIFY／M |
| DEP-003 PostgreSQL server / pgJDBC | BASE BOM42.7.10；UPMS42.7.15；公司PG17.x | 保留PG17與verify-full/channelBinding=require，精確修補依SCA/公告驗收；既有資料庫原生約束、鎖、RLS優先 | 不預設新資料庫/Redis；不因換版宣稱舊HIGH解除；退出：新增Migration/受控驅動替換、TLS正反例、回滾支援版本，不刪舊證據 | pgJDBC42.7.15 POM BSD-2-Clause；server分發條款需按官方/映像清單；應查內嵌SCRAM與實際JAR，直接座標查詢不能涵蓋shaded libs | 42.7.10 OSV兩HIGH；42.7.15直查0僅部分結果；舊CVE-2026-53712仍按原hold查證；PG17.12 EOL2029-11-08官方確認 | EXISTING_DECLARATION_REVERIFY／H |
| DEP-004 JUnit | BASE test依賴/BOM5.14.5 | Test Support先沿實際測試；Boot4.2 BOM預設6.1.3；現有測試保留，不為測試支援新增空artifact | test classifier/test fixtures/現有test source；不另建平行runner；退出：測試adapter/fixture不把JUnit runtime公開進Contract API | 5.14.5與6.1.3 POM EPL-2.0；test scope不自動免分發/修改義務；JUnit Platform/Jupiter版本對齊；Surefire provider與混用引擎需解析 | 5與Boot6預設不同，必須完整舊測試及consumer fixtures重測；不可單看metadata200 | EXISTING_DECLARATION_REVERIFY／M |
| DEP-005 Testcontainers | BASE BOM2.0.5（管理非使用證明） | PostgreSQL實例整合測試候選，2.0.5 Central存在且Boot同版；驗證真實PG/TLS/RLS/Migration，而非僅mock | 既有授權隔離PG fixture；禁止藉此開雲資源；退出：隔離test scope，替換fixture provider/實體PG，不侵入正式artifact | POM MIT；容器映像及Docker服務另有授權/費用限制；Docker client/native transports/映像digest與授權須列SBOM | 需可用隔離容器runtime、PG17固定映像、無特權洩漏、測試帳號非owner；本輪未啟動容器 | EXISTING_BOM_ONLY_REVERIFY／M |
| DEP-006 ArchUnit | BASE若干test依賴1.4.1 | 沿現有1.4.1；官方metadata已有1.5.1但未授權升版；實際驗證純JavaContract、單向依賴及無循環 | 先現有測試/Java編譯邊界，不另造框架；退出：集中架構測試規則與test scope，可更換scanner | POM同時列Apache-2.0與BSD（ASM），不得只填Apache；內含ASM/Guava等以解析SBOM及NOTICE為準 | Java21 bytecode支援、規則反例失敗、測試來源收集正確 | EXISTING_DECLARATION_REVERIFY／L |
| DEP-007 WireMock | 三庫主要POM/package未見直接宣告 | HTTP Integration測試候選；穩定3.13.2 POM200，metadata release4.0.0-beta.44不得自選；可重現timeout/429/5xx/非冪等重試與stub契約 | JDK HttpServer/既有mock fixture先評；非必需不加；退出：test-only transport SPI，必要時改JDK fixture | POM Apache-2.0；HTTP server傳遞依賴需review；Jetty/JSONPath等完整圖未解析；不可只看本體license | Port隔離、stub與live證據區分、壓力/時序可重現；版本與Boot衝突先驗 | DESIGN_ONLY／M |
| DEP-008 Actuator / Micrometer | UPMS主POM未直接宣告Actuator；BASE非選用證明 | Spring官方可選觀測，Boot管理Micrometer1.18.0；Observability先整合既有安全邊界，非為觀測啟動新服務 | 應用結構化metrics/log；不用新外部collector也可驗；退出：對外SPI不綁特定registry，移除exporter不影響核心行為 | Boot/Micrometer Apache-2.0；metric registry/transport exporter選用需縮限，不能全部帶入 | 僅公開health按正式規範；遮罩Token/PII、低cardinality、效能、預設不啟export | DESIGN_ONLY／M |
| DEP-009 OpenTelemetry | 未見直接採用 | Boot管理1.68.0已GET POM200；metadata1.69.0不是自動升版；必要跨邊界trace，與Micrometer整合避免雙重instrumentation | 先Micrometer Observation/trace context或本機記錄；退出：bridge SPI，可關特定exporter但不降安全稽核要求 | POM Apache-2.0；agent/sdk/exporter各自SBOM；OTLP client/gRPC/agent可能大增依賴，未選exporter不加入 | 敏感資料、baggage、重複span、sample成本、exporter失效與no-network消費測試 | DESIGN_ONLY／H |
| DEP-010 Spring RestClient / HTTP Interface | UPMS已有Spring webmvc生態，非client能力完成 | Framework7.1.0官方REST clients；JDK HttpClient先評；HTTP契約/timeout/錯誤映射，避免新HTTP框架重複 | JDK HttpClient；不用多套Feign/OkHttp/Apache client無理由並存；退出：transport SPI與宿主注入，移除adapter不改通用契約 | Framework Apache-2.0；實際底層HTTP引擎另列license；可選client engine不自動全載入；TLS/redirect/proxy設計需固定 | 非冪等操作不無條件retry；冪等鍵/重試budget/SSRF目的地/credentials邊界 | DESIGN_ONLY／M |
| DEP-011 Spring Cache / Caffeine | BASE BOM Caffeine3.3.1，未見cache實作證據 | 先Spring Cache契約/本機Caffeine（Boot同版）；降低重複查詢但不作授權/交易唯一真相 | 產品局部cache/無cache；不預設Redis服務；退出：cache可回源關閉，無cache回歸必須通過 | Caffeine POM Apache-2.0；checker annotations等實依賴圖未解；只管理版本非必載 | 租戶key隔離、失效、TTL、併發stampede、容量/記憶體、權限變更即時生效 | EXISTING_BOM_ONLY_REVERIFY／M |
| DEP-012 Jakarta Validation / Spring Validation | UPMS starter-validation既有宣告 | 沿Boot管理jakarta.validation-api3.1.1，精確POM200；4.0.0-M1不可自選；DTO校驗重用，但資料庫約束仍必要 | 純Java基本不變量/產品驗證器；不將客戶規則放BASE；退出：產品注入validator或adapter，通用Contract避免annotation provider耦合 | API POM Apache-2.0；Hibernate Validator實作授權另查；EL/provider等依賴未完整解析；Contract純Java不得引入Spring | 既有錯誤四欄位/欄位明細/語意碼、群組校驗、locale/效能與邊界值 | EXISTING_DECLARATION_REVERIFY／M |
| DEP-013 JCA / Spring Security Crypto / BouncyCastle | UPMS bcprov-jdk18on1.87；BASE BOM1.87 | 先JCA/既有Spring Security，不自創演算法；BC僅已有必要算法時；避免與Security/PII重複，保留密碼雜湊既有相容 | JDK provider及Spring PasswordEncoder，BC不是新共用Crypto artifact理由；退出：SPI固定業務中立型別，格式版號/舊密文重讀期/輪換與移除計畫 | BC POM未列license，官方licence頁200（自訂MIT類條款，需全文法律review）；Security Apache-2.0；provider、bcrypt/argon2等實際算法與native依賴應固定，不能直接座標0當全安全 | 密碼遷移/金鑰輪換/nonce/AEAD/常數時間與禁用算法；PGTLS獨立驗收 | EXISTING_DECLARATION_REVERIFY／H |
| DEP-014 Apache POI | 未見直接宣告 | Import/Excel候選；官方Central6.0.1存在，非採用核准；有實證Excel需求才評估，格式解析不放客戶業務轉換 | CSV/既有產品上傳/有限模板；不預設全Office支援；退出：Import SPI只暴露中立資料列/錯誤，不外洩POI型別 | POM Apache-2.0；XMLBeans/Commons/壓縮/XML實作授權與NOTICE逐一審；zip/xml/codec解析鏈成本高，完整圖/SBOM待跑 | zip bomb/XXE/公式/容量/巨量檔、錯誤回報、交易分批與rollback、固定版本安全公告 | DESIGN_ONLY／H |
| DEP-015 Apache Commons CSV | 未見直接宣告 | CSV Import/Export候選；Central1.14.1 POM200；避免不正確手切quoted CSV，但無需求不加 | 產品既有parser/有限輸入；輸出streaming可先JDK；退出：中立row reader/writer SPI，格式遷移有golden fixtures | child未列license；commons-parent88 POM已GET（需繼承判定），Apache條款頁200；Commons IO/Codec等實際鏈待解析 | BOM/encoding/escape、CSV公式注入、容量、列號錯誤與授權範圍 | DESIGN_ONLY／M |
| DEP-016 Apache PDFBox | 未見直接宣告 | Report/PDF/Document候選；Central3.0.8 POM200；無需付費引擎的PDF基本工作，並非報表設計器授權 | 瀏覽器print/CSS、產品既有PDF流程；退出：Report SPI不暴露PDFBox型別，保留可重建模板與字型授權 | child未列license；PDFBox parent3.0.8已GET，法律分發需核字型/圖片及NOTICE；fontbox/pdfbox-io等及字型權利完整鏈待檢 | 巨大/損毀PDF、嵌入檔/腳本、不可信模板、tenant範圍、內容遮罩、容量 | DESIGN_ONLY／H |
| DEP-017 Spring Mail | 未見直接宣告 | Notify需求成立才選Spring Mail；不是開SMTP服務核准；沿官方整合且需明確重試/去重與隱私 | 產品現有provider或log-only測試；不預設第三方寄送付費；退出：Provider SPI可替換/停用，保留未送/失敗ledger與回復 | Spring Apache-2.0；Jakarta Mail/Angus實際版本/授權未固定需review；mail provider、activation及TLS鏈待解析 | 收件範圍/退訂/憑證隔離、重複寄送、timeout/重試、模板注入；測試不能真寄客戶 | DESIGN_ONLY／H |
| DEP-018 Spring Scheduling / Quartz | 未見直接Quartz宣告 | 先Spring Scheduling/受控手動task；有持久lease需求才Quartz2.5.2（Boot同版）；滿足排程非單純加scheduler artifact | PostgreSQL task/lease設計；不用Redis或新排程服務預設；退出：Task/Clock SPI與資料版本；移除Quartz需遷移job store、不可漏執行 | Quartz POM Apache-2.0；Scheduler官方功能隨Framework Apache-2.0；Quartz JDBCJobStore/DB driver、threadpool及序列化風險需圖查 | 時區/DST、並行重複、失敗重試、lease到期、checkpoint、transaction、停機恢復 | DESIGN_ONLY／H |
| DEP-019 Java NIO / S3-compatible SDK | 未見S3 SDK直接宣告 | 先NIO隔離本機；確需OSS遠端才評AWS SDK v2 S3（metadata2.60.4存在非選定）；不把OSS全責任塞BASE；新Repo/責任擴張另決策 | 產品既有存放provider與明確本機fixture；不開bucket/遠端服務；退出：Storage SPI、不公開供應商型別，manifest/雜湊可匯出與資料遷移計畫 | S3 child未列license；services parent已GET，完整license繼承/NOTICE/服務條款未完成；AWS auth/http/netty/crt等可選鏈須最小化，不能為SDK帶多HTTP框架 | 檔案type/大小/內容檢查、存取授權、tenant隔離、path traversal、URL簽章期限、容量/費用 | DESIGN_ONLY／H |
| DEP-020 PostgreSQL / JPA Lock | UPMS starter-data-jpa既有宣告 | 原生唯一鍵/約束、交易與行鎖優先，Lock不取代完整性約束；跨執行緒/節點競爭需明確一致性與逾時 | 產品內DB鎖/optimistic version；無證據不加分散鎖庫；退出：中立lock/transaction SPI，移除app鎖仍以DB約束維持正確 | JPA API/provider及PG driver授權須由實際解析清單審；Hibernate/transactions/driver完整依賴待解，不加Redis鎖server | 死鎖/重入/失效/rollback/連線池/timeout；多租戶不越權；衝突轉語意碼 | EXISTING_DECLARATION_REVERIFY／H |
| DEP-021 Spring Events / Spring Modulith | 未見Modulith直接宣告 | 先Spring Events；Modulith metadata2.2.0 POM200，但官方compat表本輪未列4.2，不能推定匹配；Event明確交易前後與同步/異步交付，僅需時才選publication registry | 產品局部event/outbox/inbox；不預設Kafka/RabbitMQ；退出：Event SPI與schema版本；移除registry先drain/migrate，保留重送冪等 | Modulith POM Apache-2.0；新增持久event modules各自傳遞鏈待驗；可選event registry/DB/scheduling依賴與BOM匹配未乾淨Build | 交易rollback、after-commit失敗、重送/去重/順序/死信、outbox原子性及敏感負載 | DESIGN_ONLY／H |
| DEP-022 Retry / Resilience / State Machine / Workflow | 未見由本輪確認的獨立框架採用 | 先已核准Spring/JDK/PG能力；新增框架待三案證據及工程授權；防重複框架，業務state/compensation留產品 | 既有產品流程、明確有限狀態/重試策略；不採付費引擎；退出：策略/SPI中立，產品可移除，不輸出新框架型別 | 未選定新框架，license/support/advisory UNKNOWN，不填Apache統一通過；尚無座標無法宣稱完整傳遞圖；禁止預建空模組 | Retry非冪等禁止無條件；Workflow不硬編客戶規則；Transaction/Compensation分明 | DESIGN_ONLY／H |
| DEP-023 RAG / Search / Geo / Billing / Taiwan integrations | 依既有公司待驗技術基準，未在三庫主要POM確認新採用 | 能力目錄設計；依需求選現有PG/JDK/官方能力，不預設外部服務；能力清單不等於dependency/artifact/Repo核准 | PG原生搜尋/現有產品provider；無證據不採新RAG/geo/billing SDK；退出：Provider adapter與資料可匯出，退出服務/移除依賴路線先設計 | 未選定座標或服務，license/分發/資料出境/費用UNKNOWN；須逐SDK列graph/遠端資料流，不能以空矩陣冒稱PASS | 個資/tenant授權、計費/稅務/在地化版本、資料範圍與回滾 | DESIGN_ONLY／H |
| DEP-024 React / React DOM / TypeScript / Vite | ADM lock React/DOM19.3.1、TS5.9.3、Vite7.3.8，package仍private單體且無workspaces | 沿已驗證鎖檔基線，再候選分成9packages；React等宿主依賴peer化需受控遷移；保留既有UI/Session/CRUD；不是直接把app全部打包為library | 既有app消費Fixture與本機pack；不預設pnpm/Turborepo；退出：public peer及宿主注入；保留lock/舊consumer regression，不自動全庫升版 | React/DOM/Vite MIT、TS Apache-2.0；保留第三方notice；369 lock entries非全部runtime；peer/optional/native套件拆scope後重算SBOM | server-safe/browser-only、exports/型別、單React、Vite7/8實際消費、Node24乾淨安裝，均本輪NOT_RUN | EXISTING_DECLARATION_REVERIFY／M |
| DEP-025 Vitest / Playwright / Testing Library / axe / ESLint | ADM鎖Vitest4.1.12、Playwright1.65.2、ESLint9.39.5、axe4.14.1 | 保留有效測試；ESLint官方deprecated需升版評估但不擅改；Test Utils優先既有測試封裝，無新artifact/package核准 | JDK後端既有test fixtures；前端沿原runner不重複；退出：test-only工具隔離，規則遷移golden fixtures；保留原失敗/有效重測 | Vitest/TestingLibrary/ESLint MIT；Playwright Apache-2.0；axe MPL-2.0（官方metadata確認）；browser/native/optional工具依賴及測試用license仍須SBOM/分發判定 | ESLint9.39.5不再支援；Node24 engines/peer需乾淨Build；測試fixture與真實UAT分開 | EXISTING_DECLARATION_REVERIFY／M |
| DEP-026 Redis / Kafka / RabbitMQ / Elasticsearch / paid workflow engines | 未以本輪授權採用 | 不作預設依賴或外部服務；僅有需求/成本/安全及新授權才再評；避免新維運/計費/分散式一致性負擔 | PG原生、JDK、Spring現有能力與局部provider；退出：未採用保持零遷移；若未來核准先定退出/資料匯出方案 | 未選型不填license已通過；各服務/客戶端/託管條款須各查；無授權不拉傳遞依賴；避免不必要framework重複 | 不得啟服務、改整合、採購；必要三振證據/運維成本/回復設計 | APPROVAL_REQUIRED／H |

##### 官方來源與精確版本（2026-12-14讀回）

官方可變metadata／網頁均留SHA-256；下列精確POM URL固定版本。來源完整Hash、HTTP狀態、BOM管理值與25個npm直接版本均在dependency-assessment.json，不用浮動latest推認採用。

| 技術鍵 | 精確POM／官方頁 | 查核結果 |
| --- | --- | --- |
| boot | https://repo.maven.apache.org/maven2/org/springframework/boot/spring-boot-dependencies/4.2.0/spring-boot-dependencies-4.2.0.pom | 200；4.2.0；SHA256 804e5814943891a723f74537ac9b5d5ce710ccce7a76dc643b231a1e4c62fd91 |
| junit | https://repo.maven.apache.org/maven2/org/junit/junit-bom/5.14.5/junit-bom-5.14.5.pom | 200；5.14.5；SHA256 9b23bf6b08a974ee294ffa6b47f9acc66c8676d1265e6c46039958894c2038c1 |
| testcontainers | https://repo.maven.apache.org/maven2/org/testcontainers/testcontainers-bom/2.0.5/testcontainers-bom-2.0.5.pom | 200；2.0.5；SHA256 bbba1376021fbf4e14663a61f10cd1aff14a5d74fb55f1a14be6fd6de83d7eef |
| archunit | https://repo.maven.apache.org/maven2/com/tngtech/archunit/archunit/1.4.1/archunit-1.4.1.pom | 200；1.4.1；SHA256 3c4304859697fa04a0ae7bd0af855e5e23c8daa26f622cbc3eabaa3b56f82834 |
| wiremock | https://repo.maven.apache.org/maven2/org/wiremock/wiremock/4.0.0-beta.44/wiremock-4.0.0-beta.44.pom | 200；4.0.0-beta.44；SHA256 eec02290c3235a620ae1312ad3a066880ed618537175e82bef82e2cd69c5afe6 |
| micrometer | https://repo.maven.apache.org/maven2/io/micrometer/micrometer-core/1.18.0/micrometer-core-1.18.0.pom | 200；1.18.0；SHA256 65ac1214eba3f94f8ecb3648818d0451c5352ac21387b0e0859338e56cbd1084 |
| otel | https://repo.maven.apache.org/maven2/io/opentelemetry/opentelemetry-bom/1.69.0/opentelemetry-bom-1.69.0.pom | 200；1.69.0；SHA256 ff7aec18d2d859d2a8ee8dd8dc3ae8321840aa5e89f9e5c9d58616d54fe8a98f |
| caffeine | https://repo.maven.apache.org/maven2/com/github/ben-manes/caffeine/caffeine/3.3.1/caffeine-3.3.1.pom | 200；3.3.1；SHA256 b511f0cbd2971826561342268f25f7a68b7899a3a77202a36c998e55e166d3e7 |
| validation | https://repo.maven.apache.org/maven2/jakarta/validation/jakarta.validation-api/4.0.0-M1/jakarta.validation-api-4.0.0-M1.pom | 200；4.0.0-M1；SHA256 026e0fcca2463cb44958161b5fa4b818ae05124154d455b95551ccea5ed45d52 |
| poi | https://repo.maven.apache.org/maven2/org/apache/poi/poi-ooxml/6.0.1/poi-ooxml-6.0.1.pom | 200；6.0.1；SHA256 0e247133bbdeea4956ece53337e0a4558d73b841e04821ef26d1647ad795de8d |
| csv | https://repo.maven.apache.org/maven2/org/apache/commons/commons-csv/1.14.1/commons-csv-1.14.1.pom | 200；1.14.1；SHA256 95df735302c0ab92cec05a2b51e2270758e15f0a64186de65662eb148ebd97fd |
| pdfbox | https://repo.maven.apache.org/maven2/org/apache/pdfbox/pdfbox/3.0.8/pdfbox-3.0.8.pom | 200；3.0.8；SHA256 1acfce718edc900dff75b17afd44272b022a4f0e914adbe76531df56862403dd |
| quartz | https://repo.maven.apache.org/maven2/org/quartz-scheduler/quartz/2.5.2/quartz-2.5.2.pom | 200；2.5.2；SHA256 79a1a0edd3792158668e3ba3cb9fc89655340e703253444a297d9321ef08aa14 |
| s3 | https://repo.maven.apache.org/maven2/software/amazon/awssdk/s3/2.60.4/s3-2.60.4.pom | 200；2.60.4；SHA256 7a94f0ae36c31e359bfa09649c20635aba40eb67641a39170a271cee3df06ef0 |
| modulith | https://repo.maven.apache.org/maven2/org/springframework/modulith/spring-modulith-bom/2.2.0/spring-modulith-bom-2.2.0.pom | 200；2.2.0；SHA256 09d8412d32bb3ac115110db7b6b771d79a1b39b9c14c3a03fb65dc144cf31052 |
| pg | https://repo.maven.apache.org/maven2/org/postgresql/postgresql/42.7.15/postgresql-42.7.15.pom | 200；42.7.15；SHA256 51824eaf893473e6f28997874c816ebd7701b5affb156b33e98d9a8d1da0eabd |
| jackson | https://repo.maven.apache.org/maven2/tools/jackson/jackson-bom/3.1.8/jackson-bom-3.1.8.pom | 200；3.1.8；SHA256 7d30fd957d415689e8684c887a742d11236d5166813ac87302dffa4787ea81c8 |
| bc | https://repo.maven.apache.org/maven2/org/bouncycastle/bcprov-jdk18on/1.87/bcprov-jdk18on-1.87.pom | 200；1.87；SHA256 5f47acac9808ce09227323c51fb0d2301b1a985bfb8fb8eefdfd3c0dd9825a0c |
| bucket4j | https://repo.maven.apache.org/maven2/com/bucket4j/bucket4j_jdk17-core/8.23.0/bucket4j_jdk17-core-8.23.0.pom | 200；8.23.0；SHA256 af6f9ae6ce4ddcd55c5d86498a78b77f697ae0d89607bd68eee451bf57c2163a |
| springframework | https://repo.maven.apache.org/maven2/org/springframework/spring-framework-bom/7.1.0/spring-framework-bom-7.1.0.pom | 200；7.1.0；SHA256 8f2a2c585e72bf2c8ed4c6609c3e4022f5e88428345e3ba71abc0819db4256db |
| security | https://repo.maven.apache.org/maven2/org/springframework/security/spring-security-bom/7.2.0/spring-security-bom-7.2.0.pom | 200；7.2.0；SHA256 0599e0ef2a74b4c81289722766dd1c40cc99eeb3b0cba8e24d2a13a67087b9c5 |
| boot-system | https://docs.spring.io/spring-boot/system-requirements.html | 200；；SHA256 7f9bf806c2bb67448eae5cb021d7b5aa142fd5c1e5e77544c07ea13a42ea9c5b |
| boot-support | https://spring.io/projects/spring-boot#support | UNKNOWN／HTTP Error 403: Forbidden |
| postgresql-support | https://www.postgresql.org/support/versioning/ | 200；；SHA256 c21f014c207f84a65390f484ebdd728b084b647a6228221f313ab6346c11bbc5 |
| jdk21 | https://openjdk.org/projects/jdk/21/ | UNKNOWN／HTTP Error 403: Forbidden |
| modulith-compat | https://docs.spring.io/spring-modulith/reference/appendix.html | 200；；SHA256 c6e248a4bee5818a9b4f1e24d353b6419299f1d7114d9f8cb565d2fb20a598a9 |
| boot-observability | https://docs.spring.io/spring-boot/reference/actuator/observability.html | 200；；SHA256 14afc1ac581c877cb88593367c487b157ce7117ef980a544c8f6b408286fa8c5 |
| spring-http | https://docs.spring.io/spring-framework/reference/integration/rest-clients.html | 200；；SHA256 c942d47c6ebd0cee3f08c568e6a7e12f5e9ba05d7371db2271375bc28f69e598 |
| spring-scheduling | https://docs.spring.io/spring-framework/reference/integration/scheduling.html | 200；；SHA256 50cb89172e56f6596b2ce2174026f0ff8f1bf13369e785448b68a3f66d495b69 |
| spring-events | https://docs.spring.io/spring-framework/reference/core/beans/context-introduction.html | 200；；SHA256 2d27d10ab8492fb3965a990c66835575c4fdf031c6726f70e283c0a22efe56f5 |
| bc-license | https://www.bouncycastle.org/licence.html | 200；；SHA256 2831d401b398e73b37c336336cc798b50263cb4855026d5cda6c4d6ad8117927 |
| poi-security | https://poi.apache.org/security.html | 200；；SHA256 cd7d6312fe08dd3e47470f17814a78dc73a0630f8d6e1c1153e235572982fcd2 |
| pdfbox-security | https://pdfbox.apache.org/security.html | 200；；SHA256 b6146fdfec48ba41bdfa3cd07e486bec7ad4509b8b35e01318d3494924ce7a64 |
| pg-security | https://jdbc.postgresql.org/security/ | 200；；SHA256 103578414959d575c40d7f0bccf4738d91bd03c66597e2d42d31f4fd1771eee0 |
| commons-csv-license | https://www.apache.org/licenses/LICENSE-2.0 | 200；；SHA256 cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30 |
| s3-parent | https://repo.maven.apache.org/maven2/software/amazon/awssdk/services/2.60.4/services-2.60.4.pom | 200；；SHA256 6212f99dbcbf597950f32df784915d7e3c1ed07a078524233797559d531ed626 |
| pdfbox-parent | https://repo.maven.apache.org/maven2/org/apache/pdfbox/pdfbox-parent/3.0.8/pdfbox-parent-3.0.8.pom | 200；；SHA256 f031373f03c0f92fb4e49210645cd53e40e9579219655363ce19644ff779283e |
| csv-parent | https://repo.maven.apache.org/maven2/org/apache/commons/commons-parent/88/commons-parent-88.pom | 200；；SHA256 8bf726150d1d6a43ba0aa92060e552933caf2873aa193952d9d496470fa9fbd8 |

###### Boot4.2 BOM關鍵管理值

`Framework7.1.0／Security7.2.0／JUnit Jupiter6.1.3／Jackson3.1.8／Testcontainers2.0.5／Caffeine3.3.1／JakartaValidation3.1.1／Micrometer1.18.0／OTel1.68.0／pgJDBC42.7.14／Quartz2.5.2`。BASE對JUnit及pgJDBC有顯式不同值。BOM管理值不代表實際artifact已載入。

###### ADM實際鎖定版本

| direct package | package.json範圍 | lock精確值 | 官方license／deprecated |
| --- | --- | --- | --- |
| react | ^19.2.0 | 19.3.1 | MIT／未標deprecated（非EOL確認） |
| react-dom | ^19.2.0 | 19.3.1 | MIT／未標deprecated（非EOL確認） |
| lucide-react | ^0.577.0 | 0.577.0 | ISC／未標deprecated（非EOL確認） |
| @axe-core/playwright | ^4.11.0 | 4.14.1 | MPL-2.0／未標deprecated（非EOL確認） |
| @eslint/js | ^9.39.0 | 9.39.5 | MIT／未標deprecated（非EOL確認） |
| @playwright/test | ^1.58.0 | 1.65.2 | Apache-2.0／未標deprecated（非EOL確認） |
| @tailwindcss/vite | ^4.2.0 | 4.3.5 | MIT／未標deprecated（非EOL確認） |
| @testing-library/jest-dom | ^6.9.0 | 6.9.1 | MIT／未標deprecated（非EOL確認） |
| @testing-library/react | ^16.3.0 | 16.3.3 | MIT／未標deprecated（非EOL確認） |
| @testing-library/user-event | ^14.6.0 | 14.6.14 | MIT／未標deprecated（非EOL確認） |
| @types/node | ^24.0.0 | 24.19.4 | MIT／未標deprecated（非EOL確認） |
| @types/react | ^19.2.0 | 19.3.3 | MIT／未標deprecated（非EOL確認） |
| @types/react-dom | ^19.2.0 | 19.3.0 | MIT／未標deprecated（非EOL確認） |
| @vitejs/plugin-react | ^5.1.0 | 5.2.0 | MIT／未標deprecated（非EOL確認） |
| eslint | ^9.39.0 | 9.39.5 | MIT／This version is no longer supported. Please see https://eslint.org/version-support for other options. |
| eslint-plugin-react-hooks | ^7.0.0 | 7.1.1 | MIT／未標deprecated（非EOL確認） |
| eslint-plugin-react-refresh | ^0.4.26 | 0.4.26 | MIT／未標deprecated（非EOL確認） |
| globals | ^17.0.0 | 17.15.0 | MIT／未標deprecated（非EOL確認） |
| jsdom | ^28.0.0 | 28.1.0 | MIT／未標deprecated（非EOL確認） |
| prettier | ^3.8.0 | 3.10.2 | MIT／未標deprecated（非EOL確認） |
| tailwindcss | ^4.2.0 | 4.3.5 | MIT／未標deprecated（非EOL確認） |
| typescript | ~5.9.3 | 5.9.3 | Apache-2.0／未標deprecated（非EOL確認） |
| typescript-eslint | ^8.56.0 | 8.74.0 | MIT／未標deprecated（非EOL確認） |
| vite | ^7.3.0 | 7.3.8 | MIT／未標deprecated（非EOL確認） |
| vitest | ^4.0.0 | 4.1.12 | MIT／未標deprecated（非EOL確認） |

25個直接鎖定套件的官方registry精確版本皆200，dist.integrity均與lock相同；未下載或執行tarball，未遍查369個傳遞套件，不能補成完整供應鏈PASS。React與ReactDOM目前屬app dependencies；轉Library時需合理peerDependencies及單React乾淨消費驗證。

##### 安全查詢限度與既有阻擋

唯讀OSV POST /v1/query查詢5個精確座標（不是寫入或掃描執行）：pgJDBC42.7.10返回兩個HIGH；42.7.15、BC1.87、Bucket4j8.23.0、Jackson-databind3.1.8返回空列表。只涵蓋該座標在該資料庫當下的direct匹配，**不覆蓋JAR內嵌／shade後程式、全傳遞依賴、執行時可達性或舊例外條件**；不得據此解除DEC0011 JDBC HIGH、安全／法律／分發／發布hold。

採用任何新依賴前仍須：選定精確版本及授權範圍→官方維護/支援→license與NOTICE/分發→完整傳遞圖與SBOM→當時安全公告→BOM/peer收斂與乾淨Build→原有與新增Consumer/安全測試→明確工程授權。尚未符合者保留DESIGN_ONLY／APPROVAL_REQUIRED。

本輪沒有工程程式變更、依賴新增或安裝、Build、外部服務、Registry、Tag、release、採購或部署；新增現金NT$0，Token與總工時帳務UNKNOWN。


原始機器工作清冊SHA-256：`bf699cb6cd4e7aeacf0bed1a8c0916fdafed1fe5106a809633a22368bb37828f`。本文件保存必要固定來源、逐項結論與限制；清冊hash不是新Build／測試或完整SCA證據。

### 本輪評估口徑補充

三案實證中的REJECTED_DUPLICATE針對「再新增一個獨立框架／artifact」的提案，不是刪除Validation／Crypto／Time／Lock或產品Workflow責任。通用Workflow引擎仍DESIGN_ONLY，產品狀態機不被搬入UPMS／BASE。EXISTING_CAPABILITY／REFACTOR_EXISTING需以三共用庫固定程式補證；有產品內建不等於已有共享實作。Idempotency兩案實碼＋第三案draft規格已如實記錄，是有價值候選，但未自行裁定完整三振或工程授權成立。

本輪工程成熟度／發布準備仍不評虛構分數；只讀盤點不等於工程驗收。Catalog欄位完整率與能力實作覆蓋率在DOC0080依明確分母分列，設計文件技術檢閱需綁本輪新Head；原72.5不自動沿用。所有新依賴clean Build、全傳遞SCA、安全／授權完整閉環與Consumer結果均NOT_RUN／UNKNOWN，不因metadata或單一OSV查詢空結果改PASS。

---

<a id="三階段戰略查核與規範衝突矩陣2026-12-14"></a>

## 三階段戰略查核與規範衝突矩陣（2026-12-14）

本節為本次候選之唯讀事實與衝突登記，不自行變更原規範效力。公司方向、技術設計、能力與工程路線分別依 DOC0078／0074／0080／0069；本節不維護第二份規則。查核時間以 2026-12-14 UTC 表示。

### 固定查核來源與範圍

- SSOT main：`d29780231e9a497edd69f0d1bc73e33a69ed84bc`，Tree `248bdf29d73420d91c006745cc94e3d6c817eee6`；與本次指定備案 Commit 相同，原備案全文已讀且不修改。
- brain main：`3aaa89181347a59e90df83c40074af53b1327930`，Tree `d687fac9b3dd083fdce524ab958453b0819f9028`。
- 主庫讀 README、AGENTS、治理格式／分級、各產品／工程／決議／工作索引，DOC0040／0045／0046／0048／0049／0066／0068／0069／0070／0071／0072／0074／0075／0076／0077、DEC0008／0009／0011／0012、INFRA001／002；相關商業模式、定價、IP／合約母版、產品與 RMP 規劃。
- brain 讀 README、四份 CHARTER、GM 指引、組織／角色／部門、商業／合約／財務、工程／品質及相關 skill；全樹未列 AGENTS，依實際 README 路由，不猜路徑。CTO／產品經理無獨立正式編制，需求與架構依既有 SALES／GM／ARCHITECT 分工。
- V2 Master／Enterprise／Golden Path 另完整讀 PR #103 固定來源，不能只讀 main：Head `70b580090ef21a49b9b569c19afd51f67e3cc9a0`、Tree `6d45975f25bd50ee263400480c0904a368eec416`；brain #32 Head `fd7ea86e02341647a01c6762d50e25440a2cedda`、Tree `3b327f091e43ef622b1381d6bd085871cf0c80e3`。兩者 `merged_at=null`，既有 138 canonical／148 個具名輸入映射／48 三案紀錄及第三方候選是來源證據，本輪未重測 runtime。
- 本地 Git HTTPS clone 因 proxy 連線失敗；關閉該 proxy 的一次唯讀檢查亦無 DNS。改用已連接 GitHub API 取得固定 SHA 文字快照，不偽裝成完整 clone／歷史原件。本機 Git snapshot 只作 diff 檢查，不作公司來源 SHA；遠端正式保存使用 GitHub Git tree／commit／ref API，等價受控 branch push，不上傳本機 snapshot commit。

### 實際合併及正式生效條件查核

下列皆為 GitHub 真實 `merged_at`，不是候選文件日期；Tree 是 Merge Commit 的樹。V8／V9 歷史合併方式不追溯改寫，全公司現行標準 Merge Commit 要求保留。

| PR／範圍 | merged_at UTC | Merge SHA | Tree／效力差異 |
| --- | --- | --- | --- |
| [#36 INFRA-001](https://github.com/xk2022/xplore-kaleidoscope/pull/36) | 2026-12-04T08:15:08Z | `3bd01dbe6eece83321ac53e6b1187dd9e6b3ad71` | `b73c23bd6875df4e52b166b7378e0cda694eff38`；三項各降80%是目標，非本輪成果 |
| [#42 V8](https://github.com/xk2022/xplore-kaleidoscope/pull/42) | 2026-12-07T17:03:42Z | `e0c6c6fadedf897463291f8dc8cf82a515de15e1` | `5950b051263876b6ddcbe8276f629d59e967af2d`；安全保存與DEV持續授權，Release各自核准 |
| [#43 V9](https://github.com/xk2022/xplore-kaleidoscope/pull/43) | 2026-12-08T06:42:39Z | `c6663118ad290793cbd19b3cb00167610b852b21` | `c68bd5ee9ff93af3de581ec16d0f1a65205ccc8b`；工具無關L3，AGENTS已記正式生效，舊索引candidate文字漂移 |
| [#33 共用模組](https://github.com/xk2022/xplore-kaleidoscope/pull/33) | 2026-12-11T08:52:28Z | `57da2ae568e1a4aaaadf9e2cdf10323c8606f521` | `98407ff619e20b5d7dfcbc09f6f40a2b9b3497fa`；DEC0008治理範圍，不是套件發布 |
| [#50 禁Squash/Rebase](https://github.com/xk2022/xplore-kaleidoscope/pull/50) | 2026-12-11T09:02:57Z | `14d5b9fd9eb9588f7f3ce287248eb2db4e2e0ad9` | `3764748490430014beaee3e7dd2b467406877891` |
| [#52 DEC0009](https://github.com/xk2022/xplore-kaleidoscope/pull/52) | 2026-12-11T15:05:00Z | `80a68f60ecdb5c2a1a0ea249357c5e695458e8fb` | `3e064209ddea49fe1f86be257d145ecc5222f90f`；有QA/Security與精確Head核准，舊索引仍稱candidate |
| [#53 SB4.2](https://github.com/xk2022/xplore-kaleidoscope/pull/53) | 2026-12-11T16:09:26Z | `71f417829b800dd86e4f7063f4ab2de7d4a58a5a` | `b49cf3f7563ea73e438626572d7c2e63f9166381`；採公司技術基準，不把文件列的外部版本／CVE視為本輪官方驗證 |
| [#72 DEC0011](https://github.com/xk2022/xplore-kaleidoscope/pull/72) | 2026-12-12T14:47:20Z | `1054f2d5fa9908c6970defc0a7ca467c15554f65` | `4e0b966e0b343692b96c9b413080107304095327`；已合併；本輪未取得完整精確Head核准／獨立覆核證據，不補認治理PASS |
| [#90 DEC0012](https://github.com/xk2022/xplore-kaleidoscope/pull/90) | 2026-12-13T03:32:13Z | `f776049faab5b33529f6376b64af7802bbe0d1d5` | `d235c9d37b608fc5158e7d27b14af8ef7f476333`；有核准 `6df458dc69855a3db5591b641efa6ed65a26a2fe`，未見完整QA/Security，publication candidate文字保留缺證 |
| [#94 DOC0075](https://github.com/xk2022/xplore-kaleidoscope/pull/94) | 2026-12-13T11:40:12Z | `8659e4c8d648f47eb0a028bb90b59ef67c89a36a` | `8a6a6070a90f695400388601475f5352e4a027fd`；已合併藍圖與實際工程分開 |
| [#101 DOC0076](https://github.com/xk2022/xplore-kaleidoscope/pull/101) | 2026-12-13T14:12:19Z | `9f69d3043b10c2b6b8f324b98d60b5ef7a62f624` | `10cfcbaa9eccf3ee1404c7af69de99b0fa4534b5`；既有開倉回執不因本輪禁止新庫而改寫 |
| [#102 DOC0077](https://github.com/xk2022/xplore-kaleidoscope/pull/102) | 2026-12-13T14:18:39Z | `66486f1ffdff140e97d9d7d5ed4a0035adc83466` | `e8d2394630d917e8a4a1558891bd24cb3f7ce3cb`；原歷程治理範圍保留 |

### 逐項衝突矩陣與本輪處置

「保留」代表不擅自解封；候選項待正式覆核與核准，不直接修改產品或原法律權利。

| # | 現行／已保存依據 | 候選／差異 | 本輪結論、責任與停止點 |
| --- | --- | --- | --- |
| C01 | DOC0066／0071 三振法則 | 全Catalog可能被誤讀全部抽離 | 全面規劃不等於抽離；逐項三案＋工程令；Catalog不授權 |
| C02 | ADMIN 核心3＋擴充4＝7 | 六Foundation與多Capability | 分類／庫內Artifact不增頂層名額；TOM/FMS平級例外不廣推 |
| C03 | DEC0012首批8／3／9與Ops Template | Enterprise／Storefront／Integration／Testing | 不擴例外；Tenant新能力首建選配與兩案同構時序分列 |
| C04 | DOC0049 §12沿用xk-模組；網站五前綴 | Foundation／Module／Product新分類 | 新舊映射僅候選；corp／brand／shop／文件等合法類別保留，不改名或改正則 |
| C05 | DOC0074／0075 L0～L3架構 | 本次目標L0～L4；品質也有L0～L4 | 採A0～A4及明確對照，不改品質命名、不全庫替換 |
| C06 | Foundation/Core技術責任 | Commerce／CRM／產業功能 | A2/A3承接，客戶特例留A4，不進Core |
| C07 | 單租戶優先、產品獨立部署 | Tenant／SSO／SaaS | Tenant僅選配且須實證；中央入口與統一SaaS另案，不共DB |
| C08 | 八分支與四release | Library八分支可能被當部署環境 | 保留Library成熟度／消費驗收語意，沒有8套環境或自動release權 |
| C09 | DOC0075/0076舊跨庫版本描述 | V2庫內統一、跨庫獨立 | 管理方向保留，候選未生效前不改工程；BOM不以project.version綁UPMS |
| C10 | SemVer／不可變產物 | 全面座標／Package改名 | 評估破壞版本及相容／遷移；不覆寫舊產物、不建Tag或發布 |
| C11 | SM005＋RMP實戰＋董事長Registry/release核准 | Golden Path先行 | 合成驗收不替代Registry／真實首驗門檻；未核准用固定SHA快照 |
| C12 | DEC0008 LeadFlow首驗 | DEC0012 RMP為L1首驗 | 兩決策均保留，先後或並行待最小核示；本輪不改派 |
| C13 | main DOC0040/0066數字碼與四欄位；實際產品語意碼 | BASE SUCCESS/Problem十欄、DEC0012語意碼 | 四欄位結構與語意註冊需正式相容取捨；不以候選取代現約API |
| C14 | 產品1-based page/pageSize/total | BASE0-based page/size/totalElements | 列契約阻擋；先固定Consumer基線，不自行裁決或改前後端 |
| C15 | UPMS有效來源在未合併分支；Tenant無FORCE RLS來源判讀 | 新Foundation Identity穩定宣稱 | 未合併來源與17項驗證未通過，不宣稱穩定或全面採用 |
| C16 | ADM現有整包與API數字碼 | 9套可安裝前端SDK | 9套是目標不是已封裝；須真tarball／exports／peer與Consumer驗收 |
| C17 | DOC0075/0076原抽取／新寫策略 | V2保留既有效能力＋全面重構 | 保留能力矩陣，合法來源與相容取捨先行；不可為新命名刪除有效能力 |
| C18 | xk-pay既有金流物流庫存退款範圍 | Commerce／Payment／Notify等新分類 | Catalog作責任映射，未核准拆責前不建兩套相同功能 |
| C19 | Retail庫存／出貨 | Restaurant每日配額／製作取餐 | Product各自狀態機，不強行合併通用Order流程 |
| C20 | V9已實際merge、README／索引仍稱候選 | 工具無關品質驗收 | 以真merge／AGENTS為當前查核入口；歷史文字及AQG/403保留，不補CI/L3/L4 PASS |
| C21 | DOC0046／0068 B級PR＋分級持久化 | 長期戰略易被誤讀工程概括授權 | 只文件候選；標準Merge Commit、獨立覆核及董事長精確SHA，AI不合併 |
| C22 | 舊DOC0069 Registry先於Starter／前端 | V2三庫本機重構與Golden Path先行 | 候選時序分列；V2治理未生效不跳原門檻，新能力另授權 |
| C23 | QA/SECURITY禁Codex（brain現行） | 本次隔離子代理可做技術評閱 | 不冒正式角色雙PASS；待適用覆核／工具決策，不自行改制度 |
| C24 | 來源／分發合法性、pgJDBC HIGH及既有安全／合約hold | 全面改名與新能力規劃 | hold保留；目錄、技術評閱、DEV保存或文件merge均不解除 |
| C25 | 既有客戶交付及IP | 標準產品授權／原始碼買斷 | 不立即重構、不改現約／費率／收款；共用與客戶／第三方／資料權利分列 |
| C26 | 主庫SSOT與brain派工角色 | 另寫完整戰略或新增CTO/PM | 主庫正文唯一；brain僅引用，原角色權責／工具不變 |
| C27 | PR103 DOC0074 §8是原候選Catalog | 新DOC0080能力目錄 | Q3已核准，本PR104已完成DOC0074正文遷出、ADR0013及主庫路由改DOC0080；原103／brain32未改、固定Head保留歷史；後續不得未重審雙份合併，不改原Master管理決策 |
| C28 | 主庫既有人工外部基線 | brain UNKNOWN、管理API不可讀 | 主庫可依有效未變基線安全保存；brain不套用主庫結論、不推送；最小patch附後 |
| C29 | brain BIZ001 Angular及75%敘述 | 工程正式選型及財務僅觀察 | 新引用只路由權威，保留差異待原責任人處理；不宣稱毛利已達標 |
| C30 | brain公司名稱／索引及DOC0070版本路徑漂移 | 本次XK SYSTEM與最新真實樹 | 不改法定名稱或猜補版本；以固定SHA與真路徑查核，不以索引缺漏當文件不存在 |

### 外部整合安全基線與實際觀察

依 DOC0046 §3.1，主庫 PR #42／#43 已有管理者人工確認純文件庫本次遠端操作副作用及解除 INTEGRATION_NOT_VERIFIED 的紀錄；本輪僅文件、未改設定／權限／整合，沿用其有效範圍，不把人工確認寫成 API PASS。適用 ref／事件為主庫一般 doc/* 保存與文件 PR，不含 release、CI/CD、部署、新服務、Registry 或計費動作。若異常觸發或設定／權限改變即停止沿用並重驗受影響項目。

本輪 API 有限觀察：兩庫 main/protection 為403；rulesets為403方案／權限限制；hooks／workflows集合／actions permissions 被connector URL白名單400限制，不能推定不存在。主庫舊workflow `431116732` state=deleted，最新可見run是舊failure；brain actions/runs count=0不證明無外部整合。平台實際Required Checks、保護／有限補償及發布門檻待合併前管理證據，未知不當PASS。

brain PR #32 原外部基線 UNKNOWN，本次未取得完整管理確認，不嘗試推送／PR以測試有無副作用，不更改任何外部整合設定。最小補救：管理者提供 Repository ID／可見性、責任人、時間與證據、doc/* Push／PR事件適用範圍、Actions／Hooks／Apps／部署／Agent／自動DB／計費及超額控制、失效與重驗條件；不得包含Secrets值。已完成最小引用候選，待基線成立後才受控保存腦庫B級分支與PR；不影響主庫安全候選保存。

### company-brain-docs 對齊結果與可持久引用候選

已確認既有 GM、ARCHITECT、DEVELOPER、SALES／OPS、QA／SECURITY 路由；未新增 CTO／PM 編制或平行制度。唯一必要修改目標為既有 `04_BUSINESS/BUSINESS_AND_CATALOG.md`（歷史ID與無YAML依其DOCUMENT_GOVERNANCE保留）。現有README已路由此檔，不需新建戰略正文。依賴順序為主庫候選確定／覆核／核准生效，再將brain引用對齊正式版本；候選期必須標pending並指向精確Head。

以下為**尚未套用至brain的最小引用內容**，僅為安全替代保存的待辦patch正文；不構成腦庫已異動或已保存PR。取得有效基線後應把下文追加至既有目錄並改成主庫已核准固定版本連結；不另外複製戰略正文。

```markdown

## 四、 技術資產與產業產品化戰略引用入口（V1.0 候選）

本節為引用索引候選，未經本庫 B 級文件 PR 獨立覆核、董事長核准、標準 Merge Commit 合併與遠端讀回前，不構成新制度。公司戰略正文以 `xk2022/xplore-kaleidoscope` 為唯一權威來源，本庫不複製主企劃、能力目錄、產品路線或技術設計全文。

候選查閱以本次公司文件 PR 所列固定 Head SHA 與 Tree 為準；合併後依下列路徑查閱 `main`，並核對狀態、正式生效條件及後續 ADR。`pending` 或仍待合併的內容只能作規劃參考，不取代現行規範。

| 查閱目的 | 唯一正文位置（`xplore-kaleidoscope`） | 使用方式 |
| --- | --- | --- |
| 公司三階段戰略、投資優先序、商業模式與 KPI | `04_products/product-development-strategy.md` | GM 進行經營排序與董事長決策呈報時引用；標準產品候選不視為開發、報價或採購授權。 |
| 五大產業產品線與客製化邊界 | `04_products/industry-product-roadmap.md` | 沿用既有 SALES／GM 需求與規格凍結流程；不新增平行產品制度。 |
| Foundation、Repository／Artifact 邊界與命名遷移 | `06_engineering/shared-modules-product-plan.md`（XK-DOC-0074） | 依既有 ARCHITECT、DEVELOPER 分工查閱；實際工程須有獨立工單與適用授權。 |
| 共用能力、重用證據與成熟度 | `06_engineering/shared-capability-catalog.md` | 只作能力候選與證據索引，不因列入目錄就建立 Artifact 或 Repository。 |
| V2.0 Master、Enterprise Capability Extension、Golden Path 與停止點 | `06_engineering/shared-module-roadmap.md`（XK-DOC-0069） | 工程規則仍依既有 `ENGINEERING_STANDARDS.md` 指向之公司 confirmed 規範；既有阻擋與客戶交付順序保留。 |
| 管理決策、候選與生效查核 | [公司決議索引](https://github.com/xk2022/xplore-kaleidoscope/blob/main/10_decisions/README.md) | 核對實際合併 PR、merged_at、Commit 與生效條件，不僅憑 `status: confirmed` 字樣判斷。 |

角色與審查沿用 [ORG_AND_RACI](../02_ORGANIZATION/ORG_AND_RACI.md)、[GM 派工路由](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) 及 [品質關卡](../05_DELIVERY_AND_QUALITY/QUALITY_GATES.md)。本次任務中的 CTO、首席架構師或產品策略顧問稱呼，僅表達本次規劃視角，不建立新員工編制或權限；正式組織中未列獨立 CTO／產品經理角色。B 級文件仍依既有隔離覆核與董事長核准流程；技術評閱不得冒稱正式 QA／Security Gate 通過。

財務與合約仍依 [報價與毛利指引](PRICING_AND_PROFITABILITY.md)、[合約與維運](CONTRACT_AND_SUPPORT.md) 及其所引公司正式規範。戰略中的授權、維運、模組、SaaS 與原始碼買斷僅為收入模式規劃，不自行更改現行報價、請款、保固、智慧財產權或既有合約；不得將主觀重用率、預估工時或毛利觀察線寫成實際營運成果。
```

## 本次配號與文件驗收範圍

新 DOC0078／0079／0080 與 DEC0014 均為pending候選。配號查核固定兩庫main與全部open Head，373個去重Markdown blob首35行（含55個archive檔），373成功／0失敗／目標號0命中；現行DOC最大0077、main DEC0012、open候選DEC0013。原PR103 DOC0072 L44／L223及ADR0013 L88已有388／390可達Commit全歷史／archive配號陳述；本輪API compare確認main只多原備案一筆，brain未變。沿用該歷史來源基線並補查新增差異，未聲稱本輪重跑全Git歷史。

歷史已刪DOC號的原逐Commit命令／清冊未在本輪取得，原歷史證據明列DEC最大但無歷史DOC逐列清冊；此限制保留待正式覆核。歷史DEC0100／0101為原決議已明示測試樣本，不當正式配號。未掃首35行後引用／非Markdown歷史測試樣本作新的正式ID；合併前若有新文件或Head變更須重查受影響配號。

文件驗收限本次新增／追加：metadata與候選狀態、變更內部連結／錨點、術語責任與來源、原備案內容不變、Catalog能力ID／alias與16項／48來源紀錄保存、無程式／workflow／產品／資料庫變動、秘密與未授權資料檢查、git diff --check。既有歷史壞連結／未生效敘述不批次改寫，實際造成授權或責任疑義者已列上方矩陣。產品Build／Consumer／安全實測／L3／L4／CI/CD均NOT_RUN；文件檢查不冒稱產品驗收通過。

正式QA／Security尚待適用隔離角色；Codex隔離技術評閱只作文件改善證據，不冒用正式角色或自審PASS。固定Base／Head／Tree與實際驗收結果由本案PR持久記錄；候選合併樹僅在main未變且無其他候選合入時等於本案Head Tree，Base或Head改變即失效重驗。主庫保存完成不代表腦庫PR已成立；腦庫仍待外部整合基線。


---

<a id="publication-acceptance-2026-12-14"></a>

## 三階段戰略V1.0：正式文件發布前驗收 Master（2026-12-14）

本章為既有XKS-2026-0009／Issue99的本輪發布前驗收，沿PR104，不另立治理制度、工單或產品範圍。前述PR103與前輪104的「本輪／候選／已讀／未跑」均保留其原時間與固定來源，不當成此次重測。最新有效狀態依本章、同PR最終固定Head讀回與適用覆核；歷史失敗與缺證不改寫。

### 管理決策已落文，發布核准分離

2026-12-14戰略Q1=A三階段、Q2=A六Foundation長期／現三庫／改名另案、Q3=A 139項唯一Catalog、Q4=A協調104／103／32已依董事長本輪直接指令落入DOC0078、DOC0080、DOC0074、ADR0013／0014及同工單。這不是舊V2 Master B/A/A/B或Enterprise E-Q1 C的改寫，也不是最終Head的合併授權。publication仍candidate；沒有本輪CHAIRMAN-APPROVED，沒有main合併。

### 正式QA／Security狀態與最小補救

**正式QA：待適用獨立角色覆核。正式Security：待適用獨立角色覆核。** 原#103／32的FAIL／WAITING_TOOL_ROLE_DECISION、前輪#104的NOT_FORMAL_GATE評論均保留，不能轉成此新Head的正式PASS。現行brain固定main的QA_AGENT §5／SECURITY_AGENT §8與QA_SECURITY部門明文禁Codex；本輪Q1～Q4只核戰略／協調，未提供工具角色例外。Codex隔離子代理只可產技術查核支援，不冒公司正式QA／Security，也不由起草者填PASS或偽造原生Checks。

最小補救為GM依既有分工另派符合現行工具政策、與起草者隔離且能讀固定候選的QA與Security；或由董事長另給本工單精確且限縮的角色工具例外後重新派審。不得新帳號、Token、App或付費服務。適用角色取得後依DOC0046 §1.3在PR固定首行COMMENT：`Reviewer: QA｜完整Head SHA｜PASS/FAIL｜GATE2 隔離`及SECURITY對應格式，附真實範圍／正常異常證據／缺失限制。Head變更重核，不以舊評論代替。

### 三個候選協調結果與順序

以下附錄記錄開始時重新讀回的完整來源Base／Head／Tree、12／24／1檔範圍與逐責任協調。實際建議為：**PR104吸收103有效主庫內容後，作一個SSOT整合發布入口**；103不須先合併，也不能在104後原樣合入。其原Head／分支／PR／評論／失敗保留，本輪不改其他候選分支、不關閉或刪除PR。若日後另有有效差異，由負責人按當時main逐項重核並另行決定。

brain32只有ENGINEERING_STANDARDS的SSOT引用，沒有本戰略所必須的新角色、權限或獨占規範。本主庫已包含完整戰略、工程規則與證據，且沿用brain現行角色，不依賴其新候選才能生效，因此其純引用更新為獨立待辦。**這不豁免brain現行工具政策、正式覆核或任何實際必要依賴。** 如覆核發現實際依賴，阻擋相應發布而非用非必要標籤掩蓋。

brain安全基線本輪仍UNKNOWN／BLOCKED；未發現新的有效管理基線，403、0run／workflow、未找到或缺權限均不代表無整合。本輪未推送brain、未修改其PR／設定或新增權限。最小引用patch在前節安全保留，待有效基線、主庫正式版本與適用授權再由腦庫B級流程對齊。主庫沿PR42／43有效未變人工基線，不能延用到brain。

### 139項Catalog責任遷移驗收

- 唯一正文為DOC0080；原SFC0001～0138完整保留，CRM為SFC0139，不重用ID。原148是具名inputCoverage mapping，原aliases陣列有23個非空字串，不將兩者混稱148aliases。
- DOC0074原§8全量表／canonical JSON移出，保留§0～7、附錄、§9架構／§10估算與風險／§11命名設計等獨立規範。原完整JSON仍可在PR103固定Commit歷史讀取，不刪Git物件；新資料只在Catalog維護。
- DOC0066／0071／0074、ADR0013、工程／工作索引及既有工單已改Catalog路由，其他文件只留必要規範摘要與證據。DOC0072的16×3案48紀錄與26組第三方技評是獨立實證，不是另一份139清單。
- 每卡責任／非責任、Foundation／Module／Product邏輯歸屬、重用來源／缺口、三振、第三方、成熟度／生命週期、工程授權、抽離、測試安全、維護與退場逐項查核；既有證據URL與原低信心維護假設保留，實際工時／效益未量測者不補數值。
- 本輪採共通欄位＋卡片的語義責任遷移，不聲稱可機器逆向還原原JSON逐byte或所有欄位的原序列化型態；Catalog驗收範圍與機器核對結果另附PR。規劃完備不等於抽離資格，16優先項未新增抽離或工程授權。

### 原30項衝突逐項重核

| 原項 | 本輪重核結論／處置 | 仍保留門檻 |
| --- | --- | --- |
| C01 三振 | 完整目錄非工單，Package→Artifact→Repository沿既有門檻 | 三個獨立同需求或有效限定例外＋工程授權 |
| C02 ADMIN七模組 | 六Foundation分類與139能力不擴核心3＋4；TOM/FMS平級例外不廣推 | 頂層責任變更另核 |
| C03 DEC0012例外 | 原8／3／9／Ops Template、同構時序與Tenant首建選配保留 | 清單外及L2同業三案不豁免 |
| C04 命名 | 三庫目標名與全面Maven／Java／npm映射仍計畫；既有合法corp/brand/shop等保留 | 改名另案，不改庫／正則／實作 |
| C05 架構品質層 | A0～A4配套與舊L0～L3／品質L0～L4對照保留 | 不以架構層代品質PASS |
| C06 Core責任 | Commerce／CRM等留Module／Product，App保留客戶特例 | 禁止業務大雜燴或反向依賴 |
| C07 單租戶 | 單租戶與客戶獨立部署優先；Tenant選配 | SSO／統一SaaS另案、資料隔離不降 |
| C08 八分支 | Library成熟度／消費語意，不代表八環境 | release／CI/CD分權 |
| C09 版本 | 庫內統一、跨庫獨立，BOM版本矩陣 | project.version耦合問題未工程修正 |
| C10 SemVer | 改座標／Package破壞性與相容設計保留 | 已發布產物不可變、未建Tag |
| C11 Registry | GoldenPath只合成驗收；無Registry啟用 | SM005＋RMP實戰＋董事長Registry／release授權 |
| C12 首驗順序 | LeadFlow／RMP先後或並行未由四題決策裁定 | 真實首驗門檻不刪，啟動前最小核示 |
| C13 錯誤契約 | 103語意碼治理候選吸收；0000成功與四欄基線保留 | SUCCESS／Problem十欄差異未解，不改產品 |
| C14 分頁 | 1-based page/pageSize與0-based page/size差異保留 | 契約取捨與Consumer驗證未執行 |
| C15 Identity來源 | 未合併有效來源、Tenant未FORCE RLS不當穩定 | 17項RLS與來源權利／安全實證 |
| C16 Admin封裝 | 既有整包與9套目標保留 | 真包安裝／exports／peer／相容未跑 |
| C17 能力保留 | 103能力保留／來源矩陣已匯入 | 不刪有效碼、不代合法來源核准 |
| C18 xk-pay責任 | Payment／Commerce映射非取消舊藍圖 | 未授權新建重複能力 |
| C19 產業差異 | Retail庫存出貨／Restaurant配額製作分責 | 不強制同狀態機 |
| C20 V9效力 | 真merge事實與舊candidate文字分列 | 原AQG／403／失敗不補CI或L3/L4 |
| C21 分級持久化 | 沿104 B級、Conventional、受控保存 | 精確Head雙覆核／董事長核准，AI不合main |
| C22 工程時序 | 同文整合103 Master與SM對照 | 本輪禁工程，治理後仍需下一啟動卡 |
| C23 正式角色 | 最新main仍禁QA／Security用Codex | 待適用角色或精確例外，非子技評PASS |
| C24 hold | HIGH、合法來源／分發、契約／發布hold完整保留 | 文檔發布不解除產品或工程hold |
| C25 商務IP | 公司／第三方／客戶碼／資料分責及收費候選保留 | 不改現約、報價、收款與交付排序 |
| C26 兩庫責任 | 主庫正文唯一，brain只引用 | 不新增組織角色／工具權限 |
| C27 Catalog | Q3已核准；本104整合正文與路由已完成遷出 | 原103/32不改，未來不得重複原樣合入 |
| C28 外部基線 | 主庫沿有效人工證據；brain未知仍獨立待辦 | 實際Checks／保護或有限補償待核 |
| C29 brain棧／毛利 | 既有差異不由本輪擅改；新引用路由權威 | 不把75%／估工視實績 |
| C30 名稱／索引 | 以實際固定樹路由，未猜法定名或版本 | 既有差異由原責任人處理 |

新增協調差異：C31「148映射／aliases混稱」已精確更正；C32「原候選兩治理庫一律耦合」已依Q4與實際純引用責任去耦，必要角色政策保留；C33「前次主狀態表N/A」已更正為更新既有L1／Issue99列；C34「管理已核准／publication candidate」分欄已落文。上述為文件矛盾處理，不解除任何必要驗收。

### QA二十項驗收交接表（技術檢查不等於正式QA）

| 項 | 實際文件驗收內容與證據位置 |
| --- | --- |
| 1 董事長決策 | DOC0078／ADR0014／0013／工單四題A/A/A/A分組落文，非SHA核准 |
| 2 三階段 | 主戰略與工程Stage／Phase／SM對照，範圍未增加 |
| 3 六Foundation | DOC0074§11與DOC0078一致，現三庫 |
| 4 五產業 | DOC0079五線及標準／選配／App特例，不新Repo |
| 5 139完整唯一 | Catalog唯一ID／映射／必要欄位與來源核對紀錄附PR |
| 6 權威 | DOC0074全量資料移出，DOC0066／0071／ADR0013路由同步 |
| 7 歷史 | 原備案blob不變；103固定來源／原失敗及管理決策保留 |
| 8 原30衝突 | 本章逐項重核並標仍有門檻 |
| 9 新衝突 | C31～C34登記處理，非新增制度 |
| 10 ADR | 沿0013及0014，不新配號；正式索引引用一致 |
| 11 metadata | 對受影響文件驗YAML／ID／kind／版本與candidate；歷史status不當發布 |
| 12 連結錨點 | 全部受影響相對連結／錨點重跑，不沿用前輪51數字 |
| 13 跨庫 | 固定來源URL／PR32單檔責任、主庫全部正文可讀；brain最小patch未套用 |
| 14 Master／GoldenPath | 同Master8／3／9＋原Phase／SM停止點與下節啟動卡 |
| 15 工程界線 | 本輪只文件，Phase2～6／產品／改名／Registry等NOT_RUN |
| 16 商業IP | DOC0078／0079保留現約／第三方／公司共用資產／客戶資料界線 |
| 17 KPI | 目標／假設／UNKNOWN與實際成果分列，維護工時是假設 |
| 18 diff | 對實際main參考快照執行git diff --check，結果附最終PR |
| 19 固定Hash | 本輪來源Hash見協調附錄；最終Base／Head／Tree／平台候選樹由PR最終驗收留言固定 |
| 20 全文讀回 | 所有變更檔固定最終Head逐檔全文讀回＋Git blob核算；不只檔樹查詢 |

正式適用角色尚未取得，上表為覆核交接與實際技術證據索引，不預填正式PASS。Security另以相同固定候選審本章及全部差異：敏感資料／銀行帳號／未授權個資、認證授權與資料隔離不降、既有hold／外部UNKNOWN／Registry及CI權限不擴、第三方候選不當已驗收、SaaS不當共享資料、IP／現約／費用不改、文件安全不當runtime PASS。掃描與架構技評不能替代產品SAST／SCA或執行期驗證。

### 發布前最終結論、讀回與下一階段

本次可完成文件整合、技術驗收及遠端安全保存，**仍不具正式合併條件**：正式QA／Security適用角色與最終Head核准未成立；平台實際Required Checks與保護／有效有限補償依DOC0046合併前查核，未知不預填。三PR保留open，不自行寫CHAIRMAN-APPROVED、不合main；A/A/A/A不能當精確版本核准。

最終發布前報告由本章＋同PR固定Head驗收留言構成。留言須列最終完整Base／Head／Tree、實際候選Merge Commit及Tree／雙parent、各檔遠端全文讀回結果、diff／連結／metadata／安全檢查、隔離技評與正式待覆核連結、來源整合清單。Hash不可嵌入其自指文件後再宣稱仍屬同Tree；依DOC0068保存在PR／Issue99及同工單索引。候選再次改變，舊覆核失效並重核受影響範圍。

未來在全部合併前條件成立且董事長另核最終Head後，由有權人標準Merge Commit合入104；立即讀回main Merge SHA／Tree，確認樹與核准候選一致、雙parent為當時Base／Head且原103來源可追溯，記真merged_at與時區，核對未新增非文件／workflow／產品變動。任一不符停止後續動作，保留失敗並依B級新PR處理，不force／reset／刪歷史。之後才按已授權範圍做brain引用，另核其基線／Head／覆核／合併與讀回；原103／32是否關閉由管理另決。

下一階段GoldenPath工程啟動卡候選在DOC0069，本次只製作卡片，不啟動。現有客戶交付排序、單租戶／隔離、三振／七模組／DEC0012例外、Registry及真實首驗、所有安全／來源／法律／合約／發布hold維持。工程、改名、新庫、DB、套件／Tag／release、CI/CD、部署、採購、合約異動全部未執行，新增現金NT$0。


### 候選協調來源查核附錄（本輪開始時固定來源，非最終Hash）

# 候選協調與正式覆核適用性查核（2026-12-14 UTC）

本紀錄由未修改候選正文／遠端的唯讀查核代理產生，屬總經理協調支援，不是正式 QA 或 Security Gate。本輪使用 GitHub connector 重新取得三個 PR、全部評論／review timeline、所有 changed filenames、Head Git Commit、兩庫 main、Issue99及其評論；原失敗與歷史缺證未改寫。精確原始回應保存在本地 `acceptance/sources/`，必要結論應由根代理隨本輪候選持久化。

## 1. 重新讀回的固定遠端基線

| 候選 | Repository／URL | 實際 Base SHA | 實際 Head SHA | Head Tree | 狀態／merged_at |
| --- | --- | --- | --- | --- | --- |
| #104 三階段戰略 | `xk2022/xplore-kaleidoscope`；https://github.com/xk2022/xplore-kaleidoscope/pull/104 | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `b223bd5bcbf17f2e49a2b629a5f9844d1342c9df` | `19c30d9dab690a065bcb8decbbacff9a2f64f2f9` | open／Draft；merged=false／null |
| #103 V2 Master＋Enterprise | `xk2022/xplore-kaleidoscope`；https://github.com/xk2022/xplore-kaleidoscope/pull/103 | `63c8584a6e0133a313a72ffe245a948fad693b01` | `70b580090ef21a49b9b569c19afd51f67e3cc9a0` | `6d45975f25bd50ee263400480c0904a368eec416` | open／非Draft；merged=false／null |
| #32 brain 必要工程引用 | `xk2022/company-brain-docs`；https://github.com/xk2022/company-brain-docs/pull/32 | `3aaa89181347a59e90df83c40074af53b1327930` | `fd7ea86e02341647a01c6762d50e25440a2cedda` | `3b327f091e43ef622b1381d6bd085871cf0c80e3` | open／非Draft；merged=false／null |

兩庫 main 均與前次報告相同：

- 三PR Base Tree（重新讀回commit／main）：#104 `248bdf29d73420d91c006745cc94e3d6c817eee6`；#103 `8d327b561c58bb87210d9d1f8fa956ee73987de4`；brain #32 `d687fac9b3dd083fdce524ab958453b0819f9028`。#103回應Base仍為63c8584，不能拿其原候選合併樹冒充最新main d297802之整合驗收。

- SSOT main：`d29780231e9a497edd69f0d1bc73e33a69ed84bc`／Tree `248bdf29d73420d91c006745cc94e3d6c817eee6`。
- brain main：`3aaa89181347a59e90df83c40074af53b1327930`／Tree `d687fac9b3dd083fdce524ab958453b0819f9028`。
- 查核時 SSOT 只開啟 #104、#103，brain 只開啟 #32，無其他 open PR 相依候選遺漏。
- Issue99：https://github.com/xk2022/xplore-kaleidoscope/issues/99 ，仍 open，標籤 `待董事長拍板`／`專案主追蹤`；既有工單 `XKS-2026-0009`，沒有新專案或平行任務。最新既有評論為前輪 #104 同步 `7703702533`，本輪 A/A/A/A 尚待根代理正式落文與同步，不應冒稱遠端已有精確 Head 核准。

## 2. 文件異動範圍、責任與有效成果

### PR #104（12 檔；4 新增／8 修訂）

主要責任為公司主戰略、產業路線、Foundation 命名／A 分層設計、單一 Catalog、工程路線關係、30項衝突及 ADR0014。新增 DOC0078、DOC0079、DOC0080及 DEC0014；修訂根 README、產品／工程 README、DOC0072／0069／0074、工作索引與決議索引。

有效成果包括完整原始備案保留、139項能力、原138 ID／148映射及48三案來源、六Foundation／五產業線／Maven-Java-npm映射、A0～A4與品質層區分、KPI與IP邊界，以及已逐blob讀回之固定候選。兩份評論均明示 NOT_FORMAL_GATE，僅是歷史隔離技術評閱：

- 一致性／Catalog：https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7703714310
- 安全／治理：https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7703720297

正文／metadata在舊候選仍把戰略與Catalog責任遷出列待董事長確認；本輪Q1～Q4已提供管理確認，需改為「管理已確認、publication仍candidate，精確Head／正式覆核／合併未核准」，保留原確認過程歷史而不重複要求同一A/A/A/A。

### PR #103（24 檔）

主要責任為原 V2 Master／Enterprise工程治理候選、三庫唯讀實證、第三方依賴技評、最終架構與工時風險。完整 changed paths：

`00_governance/repository-authority-split.md`；`06_engineering/README.md`；`api-and-data.md`；`architecture.md`；`development-workflow.md`；`shared-module-development-standard.md`；`shared-module-inventory.md`；`shared-module-roadmap.md`；`shared-modules-product-plan.md`；`shared-modules.md`；`website-project-readme-template.md`；`xk-l1-foundation-module-blueprint.md`；`09_knowledge/work-index.md`；`10_decisions/2026-11-30-shared-modules.md`；`2026-12-08-infra-002-v9.md`；`README.md`；`XK-DEC-0012-shared-modules-l1-extraction-and-productization.md`；`XK-DEC-0013-shared-modules-v2.md`；`20_memory/01_COMPANY/operating-status.md`；`20_memory/02_TASKS/README.md`；`active/XKS-2026-0009.yaml`；`20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md`；`20_memory/04_DAILY_LOG/2026-12-14.md`；根 `README.md`。（工程目錄中簡寫檔名均屬 `06_engineering/`；決議簡寫均屬 `10_decisions/`。）

有效成果需保留：原Q1 B／Q2 A／Q3 A／Q4 B及E-Q1 C／16優先的來源；原8／3／9封裝目標；完整八分支Library、庫內統一／跨庫獨立、能力保留與合法來源／回復矩陣；三庫有效非dev候選來源；16×3的48實證格；26組第三方及25個ADM直接鎖定版本技評；DOC0071工程規則；DOC0074 §9架構候選及§10估算／風險；歷史失敗／未執行／安全與法律hold。

其最新正式格式評論雖首行含QA／SECURITY與FAIL，但正文已限定Codex技術評閱，正式Gate仍FAIL／WAITING_TOOL_ROLE_DECISION，不是適用角色的公司正式PASS。最新#103交付評論 `7702871339` 再次明示：checks0／statuses0不能推認無Required Checks、工程NOT_RUN、兩庫main未變，未有精確Head董事長合併核准。

### brain PR #32（1 檔）

只改 `05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md`（13增1刪）作V2 Master／Enterprise／必要唯讀階段及SSOT路由，不複製Catalog或工程正文，不改角色工具規則，不改認證／授權或外部設定。有效成果是「引用而非雙份正文」及所有原工程／安全／Registry／產品首驗停止點。新戰略路由及Catalog獨立文件仍須待之後對齊，不能把未存在的最新引用說成已套用。

## 3. 跨候選協調矩陣

| 責任／交疊 | 具體重複或衝突 | 有效內容保留方式／本輪建議 | 必要相依與管理事項 |
| --- | --- | --- | --- |
| Catalog canonical資料 | #103 DOC0074 §8內138能力與JSON；#104 DOC0080有138原能力＋CRM139 | 依本輪Q3，由DOC0080唯一管理139能力；原ID／alias／來源與有效欄位／生命週期完整保留；DOC0074只留治理摘要與連結。原固定Head仍是歷史原件，不刪 | 可在#104內完成遷移並吸收#103有效內容，不須先將#103原樣合併造成雙Catalog |
| Catalog權威路由 | #103 DOC0066／DOC0071／ADR0013／主索引及brain#32仍說唯一資料在DOC0074 | #104可編輯版本同步改指DOC0080；不能只移除§8而留ADR唯一權威衝突；不刪獨立工程規則 | brain引用可另待基線；主庫可完成自身權威與角色路由，舊未合併#32作歷史候選，不將其文字當現行規範 |
| V2 Master工程規則 | #104僅摘要／固定來源；#103 DOC0071及DOC0046/0048/0066等有實質原文修訂 | 將#103有效原文候選與規則吸收進#104同責任文件，保留原Q1～Q4與E-Q分組，補本輪Q1～Q4戰略管理來源。避免只留下指向永未生效候選的依賴 | 未完成吸收前，若要正式採V2新規則，#103內容是實質依賴；完成吸收後，#103本PR本身不是必先合併依賴 |
| DOC0074架構與成本 | #103§9三庫架構／§10估算；#104§11六底座／命名／Golden Path；主庫原§0～7 | 保留所有獨立責任章節及來源；移走能力全文與JSON後，§8可改成Catalog路由／責任遷移紀錄，§9／10／11保留並調整權威 | 估算不得改成實際人時或交期；原77.5分等只保留歷史技評，不能用作新Head正式Gate |
| DOC0072實證與矩陣 | #103含Phase0／三庫基線／Phase1A／1B；#104含30項戰略衝突、merge查核、brain patch | 合併有獨立證據責任的區段，保留歷史時間／來源、原48格／26組及所有hold；30項逐項重核，新增差異另登記 | 不能把固定來源的metadata可讀或OSV空結果轉成全依賴安全PASS，保留未Build／未Runtime驗證 |
| DOC0069工程路線 | #103以V2治理後先行三庫本機工程；#104與SM順序及三Stage對照 | 同文整合，用Stage／Phase／SM不同概念；保留首驗／Registry／舊案門檻 | 本輪只文件，舊「生效後立即工程」須明示仍需適用下一工程啟動卡及本次禁令，不把A/A/A/A當新開工令 |
| API錯誤契約 | #103 DOC0040改語意錯誤碼但保留0000成功／四欄；現有BASE SUCCESS／Problem十欄／分頁差異 | 保留既有管理來源與新B級候選相容條件，不能默認已工程相容；實際改碼與契約採用仍另案 | 語意碼方向不能等於解除舊成功碼／分頁／資料鍵重大差異；不在本輪自行決定產品改約 |
| V9／DEC0012效力 | #103同步V9為effective；DEC0012保持candidate與歷史Gate缺證；#104也有查核矩陣 | V9已真實合併的事實可同步；DEC0012的真合併／管理確認／覆核缺證三者分開，不追認缺失 | #52可見正式固定Head核准與雙覆核，#90僅精確核准留言；不能因main文字或mergeclean補認全部正式條件 |
| memory／工單／主狀態 | #103已存Master YAML／index／進度／daily候選；#104只有Issue99評論同步，未帶進工單 | 沿XKS-2026-0009合併既有有效記錄，加本輪管理決策與結果；不新建平行工單。保留客戶狀態，不將內部Master變成新客戶專案 | 舊候選工單中「samePR103／32」與發布路由應標本輪協調替代入口104，不改歷史已發生事實 |
| brain生效依賴 | #103 ADR0013 effective_when及#32 body說「兩治理庫PR」；主庫DOC0070規定SSOT正式規範優先 | 這是未生效候選的耦合，不是已生效跨庫強制條件。依本輪Q4與PhaseG可在#104吸收版ADR／路線明定SSOT文件發布條件與brain引用後續待辦分開 | 前提是主庫不依brain新規範或角色擴權：本案未改角色／工具、不新增執行權；因此brain未更新不是主庫戰略正式生效的必要技術或法律依賴 |

## 4. 建議整合與正式合併順序

**建議一個SSOT整合入口：沿PR #104現有分支吸收#103有效獨立規範／證據／工程規劃，將Catalog唯一正文完成遷移，將本輪A/A/A/A作管理來源落文。** 不改#103或#32分支，不關閉／刪除／合併它們，不改寫Git歷史。保留舊固定Head、評論及失敗；若使用額外parent保留候選來源可達性，應在新Head／合併結果報告明列，但此處不執行Git動作。

1. #104整合完成後，重新驗收全部受影響正文／索引／工單／遠端全文，確認沒有遺失原#103獨立規範責任。
2. 取得合規隔離QA／Security，實際Required Checks及保護或有效有限補償、董事長精確Head核准；只有有權人在另行核准後以標準Merge Commit合併#104。本輪AI仍不合併。
3. **#103不列必先合併，也不建議在#104後原樣合併。** 一旦其有效內容已吸收，原PR只留歷史與後續差異協調；未吸收差異再由負責人判定處理，是否關閉或後續整合由有權人另決，不由本輪代理操作。
4. **#32為獨立引用對齊待辦**：基線與適用覆核成立、主庫版本固定後，再另行核定其更新／分支範圍、重新綁Head、核准及讀回；本輪不推送腦庫，亦不擅改其現候選分支。不能要求三PR全部原樣合併才讓主庫戰略生效。

本建議不是#104已達合併條件；目前三PR均沒有最新Head正式雙PASS與董事長精確Head合併核准。

## 5. brain外部整合基線與角色工具阻擋

### 基線結果：仍為 UNKNOWN／BLOCKED

已讀brain main及PR32所有評論／原文；未發現新增且有效的管理者外部整合基線。PR32最新評論 `7702828813`、`7702875676` 仍明列UNKNOWN／INTEGRATION_NOT_VERIFIED。沒有新的管理者確認責任人、Repository ID／可見性、doc/* Push/PR範圍、Actions／Apps／Hooks／部署／Agent／DB／計費與超額控制及失效條件。403、0workflow/run或未找到設定都不能改寫為無整合或PASS。

SSOT PR42／43之人工基線只適用SSOT未變設定／權限且無異常的文件保存；本輪重新讀兩PR正文均仍有該陳述，但**不適用brain**。此查核未觸發Push／PR／外部設定或新增權限。

brain引用待辦可安全由主庫保存最小patch；若主庫整合版不依賴brain新規範／角色擴權，此阻擋只阻brain更新，不阻主庫戰略正文的獨立發布。正式角色仍依brain現行main授權，不能藉「brain待辦非必要」繞過QA／Security工具限制。

### 正式覆核角色結果：無本案工具例外，待適用角色

本輪固定brain main `3aaa89181347a59e90df83c40074af53b1327930`全文讀回：

- [QA_AGENT §5](https://github.com/xk2022/company-brain-docs/blob/3aaa89181347a59e90df83c40074af53b1327930/02_ORGANIZATION/prompts/QA_AGENT.md)：明文「本角色禁用 Codex（DEC-2026-1211-04）」。Blob `07840efc008d0324acc73c5323cef787a9975c6a`。
- [SECURITY_AGENT §8](https://github.com/xk2022/company-brain-docs/blob/3aaa89181347a59e90df83c40074af53b1327930/02_ORGANIZATION/prompts/SECURITY_AGENT.md)：明文「本角色禁用 Codex（DEC-2026-1211-04）」。Blob `9c7a8ec60e14452fe0a3257511414a17394fd4d9`。
- ORG_AND_RACI §3／GM_ROUTING §3：DEVELOPER／DEVELOPER_AGENT唯一可用Codex，其他六角色禁用。
- QA_SECURITY部門正文明載本部一律不得用Codex，B級doc PR亦適用獨立覆核；不得審自己參與設計模組。
- DOCUMENT_GOVERNANCE記固定首行COMMENT及董事長精確Head核准，Head變動重審，不以GitHub Approved取代。

本次董事長Q1～Q4核准的是戰略／六底座／139能力Catalog／候選協調，未明示正式QA／Security之Codex工具例外。使用者明確要求符合公司規範的適用角色，亦明定無法取得時標待覆核；因此不能把新Codex子代理標成正式QA／Security PASS，也不宜由起草者自己填正式Reviewer首行來偽裝獨立角色。隔離技評可支援文件改善，標 NOT_FORMAL_GATE。

最小補救：由GM指派現行允許工具且未參與起草的QA與Security，對本輪最終Base／Head／Tree及全文證據重核，分別留下適用首行與實際檢查／缺失／限制；或由董事長另行明示僅限此任務之獨立工具例外，再取得新Head覆核。不得新增帳號／Token／App或付費服務以取得PASS，不回填歷史PASS，不把A/A/A/A當精確SHA合併授權。

## 6. 重新核對的正式生效證據

本輪重新讀回PR36／42／43／52／90，與前輪相同：

| 正式來源 | 真實merged_at UTC | Merge SHA | 核准／效力限制 |
| --- | --- | --- | --- |
| PR36 INFRA001 | 2026-12-04T08:15:08Z | `3bd01dbe6eece83321ac53e6b1187dd9e6b3ad71` | 80%為治理目標，不是本輪營運成果 |
| PR42 V8 | 2026-12-07T17:03:42Z | `e0c6c6fadedf897463291f8dc8cf82a515de15e1` | 持久化／DEV持續授權，Release各自核准；人工外部基線僅SSOT |
| PR43 V9 | 2026-12-08T06:42:39Z | `c6663118ad290793cbd19b3cb00167610b852b21` | AGENTS已記正式生效，舊candidate敘述為漂移；不追溯改寫歷史Squash／失敗 |
| PR52 DEC0009 | 2026-12-11T15:05:00Z | `80a68f60ecdb5c2a1a0ea249357c5e695458e8fb` | 本輪再讀評論：QA `7623068113`、SECURITY `7623069128`，精確Head `e8c30bdd0c8042a0970998ffbd616f010698a9a2`核准 `7624651963` |
| PR90 DEC0012 | 2026-12-13T03:32:13Z | `f776049faab5b33529f6376b64af7802bbe0d1d5` | 本輪評論只見精確Head `6df458dc69855a3db5591b641efa6ed65a26a2fe`核准 `7665203537`；無QA／Security新證據，不補認完整歷史Gate |

main內status／publication_status不可單獨代表正式生效。PR103／104／32沒有真merged_at，既有相關技評和clean只證其聲明範圍，不證正式公司Gate或精確Head核准。所有安全、法律、合約、來源分發、Registry、Golden Path真實首驗及產品發布hold繼續保留。

## 7. 本查核限制

未重新執行產品runtime／Build／SCA／Consumer、未查產品資料庫、未修改外部設定；未重新逐Commit重掃已刪歷史DOC配號。對API400／403、未知Required Checks／保護或有限補償維持舊缺證，沒有以空清單作PASS。此報告只供本輪候選整合與發布前報告引用，不產生任何工程或main合併授權。
# PR #103／#104 規範與工程路線整合建議（起草支援，非正式覆核）

本文件為本輪協調起草支援，未修改遠端、未修改現有候選正文、未產生正式 QA／Security PASS。已讀主庫 AGENTS、DOC0046／0048／0049／0066／0068／0070／0071與DEC0008／0009／0012，並讀PR103全部24檔差異、ADR0013與roadmap全文／DOC0071完整工程治理。來源以本輪GitHub重新讀回的 `/workspace/acceptance/sources/ssot-main`、`pr103` 與現104候選對照；以下不把工作區snapshot當遠端Commit。

## 固定來源與整合方式

- main：`d29780231e9a497edd69f0d1bc73e33a69ed84bc`，Tree `248bdf29d73420d91c006745cc94e3d6c817eee6`。
- PR103：[xplore-kaleidoscope#103](https://github.com/xk2022/xplore-kaleidoscope/pull/103)，Base `63c8584a6e0133a313a72ffe245a948fad693b01`，Head `70b580090ef21a49b9b569c19afd51f67e3cc9a0`，Tree `6d45975f25bd50ee263400480c0904a368eec416`。open／未合併，24檔；比main少的唯一備案仍須保留，不以103整棵樹覆蓋main。
- PR104：[xplore-kaleidoscope#104](https://github.com/xk2022/xplore-kaleidoscope/pull/104)，Base main如上，Head `b223bd5bcbf17f2e49a2b629a5f9844d1342c9df`，Tree `19c30d9dab690a065bcb8decbbacff9a2f64f2f9`。open／Draft，12檔；新增4、修訂8。
- brain32：[company-brain-docs#32](https://github.com/xk2022/company-brain-docs/pull/32)，Base `3aaa89181347a59e90df83c40074af53b1327930`，Head `fd7ea86e02341647a01c6762d50e25440a2cedda`，Tree `3b327f091e43ef622b1381d6bd085871cf0c80e3`。其外部基線／實際必要依賴另由協調查核角色確認，不在本稿補PASS。

建議把103有效主庫規範、獨立工程設計及完整唯讀證據吸入104候選，保留104戰略／產業／Catalog／ADR0014與命名架構章，依董事長Q3將逐能力正文全部集中DOC0080。以main逐檔合成，不用任一候選整庫覆蓋另一棵樹；29個唯一檔案的聯集是可能範圍（103的24＋104的12−共同7），不是預設全部必要或要求文件數量達標。原103／32保留open／原分支／全部歷史，不重寫、不關閉、不自行合併。

在完整規範／證據都納入104並通過新Head適用覆核後，103可視為已保存來源而不構成必先合併的依賴，**104是本輪唯一主庫候選交付入口**。舊103不得之後原樣合併，否則會帶回Catalog0074與舊路由；未來是否處理其狀態由有權人決定，本輪不做。brain若只是引用，無新增獨占規範，可獨立待辦；若存在真正必要跨庫依賴，必須明列，不因希望發布就繞過。

## 全24檔逐項保留／整合矩陣

「吸入」僅指本輪104文件候選，不代表新規範生效、工程開工或原覆核有效。原正文／失敗／舊候選狀態以固定來源保留。路徑均相對主庫根目錄。

| # | PR103檔案 | 獨立責任／有效成果 | 與main／104差異及整合方式 |
| --- | --- | --- | --- |
| N01 | `00_governance/repository-authority-split.md`（DOC0070） | 更新brain實際目錄及工程SSOT指標，保留公司權威分工 | main列舊不存在代表路徑；104只在矩陣記缺口。吸入實際路徑修正，將「本次僅後者補引用」改為前輪候選提案／本輪brain未寫入的精確表述；不改分權、工具或新制度。 |
| N02 | `06_engineering/README.md` | 同Master、規範／實證／任務單一責任路由 | 與104新增戰略入口互補；合併兩節並將Catalog唯一路由改DOC0080，DOC0074仍技術設計，DOC0071工程規則，DOC0072原實證；不要留下同責任重複入口。 |
| N03 | `06_engineering/api-and-data.md`（DOC0040） | 四欄位與成功碼0000不變、語意錯誤碼、deprecated／禁重用／逐碼相容 | 104只列數字碼／Problem／SUCCESS衝突未修原文。可吸入候選原文修訂，保持publication candidate；本次戰略A/A/A/A不算API相容裁決，仍保留未解重大契約與產品既有外部行為，不重寫客戶API。 |
| N04 | `06_engineering/architecture.md`（DOC0045） | Library／Starter、選配tenant與FORCE RLS、無集中SSO／服務 | 與104A0～A4／六Foundation互補。吸入103補充，另路由104技術設計，不複製六底座或Catalog。tenant穩定／實際採用仍需實證及授權。 |
| N05 | `06_engineering/development-workflow.md`（DOC0046） | 三核心庫完整八分支Library專屬語意與main純文件、release分權 | main按需裁減；104僅引用候選方向。吸入103 §1/1.4及末段Library補充，不改§1.1十三補償、§1.2三級寫入、§1.3角色格式、V9品質或持久化。metadata candidate只適用本次Library增補，不重新凍結已生效V9／DEC0009。 |
| N06 | `06_engineering/shared-module-development-standard.md`（DOC0071） | 完整V2工程結構、8／3／9、能力保留、封裝／Consumer、版本、測試安全、品質評分與Enterprise依賴／條件抽離 | **必吸入完整獨立規範**，不能用104架構追加章或Catalog替代。其§12唯一Catalog從DOC0074改DOC0080；Q1 B等標前輪V2管理決策，本輪A/A/A/A分列；本輪僅文件驗收，所有工程NOT_RUN。原庫內groupId／scope維持既有工程目標；104全面命名座標仍候選另案，不能偷換工程清單。 |
| N07 | `06_engineering/shared-module-inventory.md`（DOC0072） | Phase0生效／缺證、全refs能力保留、16×3=48來源、26依賴組與25 ADM直接依賴、官方metadata與Build NOT_RUN | **必吸入完整只讀實證與失敗限制**，與10412筆merge／30衝突／腦庫patch合併；來源時間與本輪文件讀回分開。原能力目錄本體不在此，來源索引指DOC0080；若候選描述稱Catalog0074是唯一權威須修正當前路由，原固定來源不改。 |
| N08 | `06_engineering/shared-module-roadmap.md`（DOC0069） | 原SM-001～012歷史、V2／Enterprise Phase出口、核准與NOT_RUN停止點 | 已提供`integrated-roadmap.md`：保留原SM表，前輪兩輪狀態以固定Head歷史摘要保存，再以104 Stage／Phase／SM單一最新表統一；Catalog0080、104交付入口、brain非必要引用待辦，正式覆核／SHA核准仍待辦。 |
| N09 | `06_engineering/shared-modules-product-plan.md`（DOC0074） | 原DEC0012分析、V2Master治理／三庫工程／GoldenPath、Enterprise架構與估工風險 | 由Catalog遷出代理產出整合稿；移除只有逐能力資料／JSON／完整alias清單的重複正文，改DOC0080連結；保留獨立規範／取捨／工程路線與原估算限制，追加104 §11六底座／A分類／全面改名映射。不得把139目錄搬走時刪除治理條文。 |
| N10 | `06_engineering/shared-modules.md`（DOC0066） | 頂層三底座與ADMIN7、語意碼Library定位、三振限縮及Registry門檻 | **吸入有條件**：將原紅線2「本次全面工程重整例外」精確寫為原首批8／3／9及明確既有能力工程化，不延伸DEC0012三振破例；Q3不核准139全部抽離。§5唯一Catalog改DOC0080，四擴充藍圖規則保留不重列139能力。 |
| N11 | `06_engineering/website-project-readme-template.md`（DOC0048） | Library README區分目標／既有／實測，套件／來源／版本／成熟度索引 | 吸入103末段，保留網站範本與類型適用，main純文件與無空模組。與104命名規劃只連結，不改五合法網站分類或強制改現Repo名。 |
| N12 | `06_engineering/xk-l1-foundation-module-blueprint.md`（DOC0075） | RMP舊來源藍圖、四倉歷史與零舊碼不擴至三庫、Problem／租戶鍵差異 | 吸入103前言的限縮與契約差異三段；**不刪正文規格**，不把主庫status=draft自動轉confirmed。已存在的四倉／產品來源是過去事實，不當本輪新庫授權。 |
| N13 | `09_knowledge/work-index.md`（DOC0060） | V9真生效當前路由、V2 Master／工程規範／證據索引 | 合併104新戰略表及103有效路由；舊歷史候選文字保留有明確歷史標籤；Catalog0074§8改DOC0080，不留下兩份權威。 |
| N14 | `10_decisions/2026-11-30-shared-modules.md`（DEC0008） | 原沿用三庫Library／產品隔離／LeadFlow首驗及V2後續候選界線 | 吸入103追加節；保留原核准正文，不標整份superseded；Library新路線仍candidate，LeadFlow／RMP未決不取消真實首驗。 |
| N15 | `10_decisions/2026-12-08-infra-002-v9.md`（DEC0007） | PR43真merged_at／SHA／Tree與V9已生效metadata同步 | 可吸入103真實發布狀態同步，先核對本輪遠端證據。保留原候選／歷史Squash／AQG失敗；此變更只是修正已證明事實，不將本輪文件Gate當V9產品驗收。 |
| N16 | `10_decisions/README.md`（DOC0012） | V9／DEC0009實際合併路由、DEC0012缺證、DEC0013登記 | 合併103索引更新與104DEC0014索引。V9 effective與0012 publication candidate／QA Security缺證分開，不以status confirmed或main存在補認。0013只工程Master、0014戰略決策，各自責任不撞號。 |
| N17 | `10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md` | 原5/5、首批8／3／9／template、單租戶／RLS／首驗／Registry／舊案停損 | 吸入103後續候選連結說明，不重寫原5/5、歷史缺證或擴破例。新已核准139Catalog只資產目錄；不為整合把本決議整份改effective。 |
| N18 | `10_decisions/XK-DEC-0013-shared-modules-v2.md` | 已核准前輪V2 B/A/A/B與Enterprise E-Q1 C／16優先，獨立治理與工程停止點 | 已提供`integrated-adr0013.md`完整改稿：保留原管理來源與規則，新增本輪戰略A/A/A/A分欄、單一Catalog0080、104整合入口／腦庫必要依賴判斷，不借管理核准寫精確SHA核准。 |
| N19 | `20_memory/01_COMPANY/operating-status.md` | 前輪工程／文件狀態、獨立技評非正式、成本未知與安全法律hold | 保留原來源歷史並追加本輪發布前驗收狀態；原72.5只屬舊Head技評、230～436工時只估算，不能當本輪得分或實績。當前Catalog／PR路由改0080／104，舊來源表述標前輪。 |
| N20 | `20_memory/02_TASKS/README.md` | XKS0009關聯既有L1 Issue99，避開RMP0008 | 吸入索引但更新當前送審入口104與Phase A～J、前輪readonly記錄分層；不另造XS／新工單體系。原「Phase1～6未執行」只保留為前輪首輪，不和後續readonly已完成混寫。 |
| N21 | `20_memory/02_TASKS/active/XKS-2026-0009.yaml` | 同Master既有正式任務、管理來源、原必要驗收／hold／成本與Extension紀錄 | 吸入這份既有工單（不是新立案），更新source/currentState／decisions／samePR為本輪104呈核；原103／32作source保持。Catalog0080與Q1～4A落文；assignment reviewer寫待適用隔離角色，不以「分離Codex子代理」自動滿足現行QA/Security工具政策。精確Hash宜由最終PR／Issue索引，不用內文自指當前Commit。 |
| N22 | `20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md` | **main已存在L1／Issue99列**；103只更新此列，不新建專案 | 本輪應更新既有L1列為104正式文件發布前驗收／管理內容已核准／正式角色與精確SHA待辦；其他客戶列保持main，不搬入過時客戶工程狀態。前次104PR稱N/A無須更新主狀態表不精確，需更正送審記錄，不新增平行專案。 |
| N23 | `20_memory/04_DAILY_LOG/2026-12-14.md` | 原V2／Enterprise輪次、原時間觀察點與UNKNOWN成本、風險及失敗 | 吸入歷史原件並追加本輪凍結紀錄，標不替代Issue99／主狀態表／工單。原claims 388commit只作既有來源，不宣稱本輪重跑；139Catalog當前路由0080，保留原固定Head。 |
| N24 | `README.md`（DOC0001） | V9真生效導航與同Master候選入口 | 合併103有效導航與104三階段入口，不重複戰略正文；前輪V9候選段標歷史，當前權威路由指實際生效證據；Catalog0080／工程0071／設計0074／路線0069各唯一責任。 |

DOC0049／DOC0068／AGENTS不在103的24檔異動中。本輪查核其規則有效，若無實際矛盾不因整合額外改制度：合法網站五分類與非網站分類保留，全面命名只遷移規劃；安全保存與正式發布分別判定，不把brain UNKNOWN推為不存在，也不把主庫人工基線套brain。

## 必須一次處理的跨檔一致性

1. **Catalog唯一責任**：DOC0066 §5、DOC0071 §12、DOC0069、DOC0074 §8、ADR0013 Phase0B／末段、README／工程README／工作索引／工單／營運狀態中的當前路由統一DOC0080。歷史不可改寫的固定Head／日誌聲明可保留，但必須清楚標歷史，不做第二個可編輯目錄。原完整能力清單／逐項JSON應只保留一份；技術標準的8／3／9工程目標、16優先驗收責任與原四擴充藍圖是獨立規範，不當139目錄重複而刪除。
2. **本輪管理決策與狀態**：A/A/A/A是戰略內容／協調授權；V2 B/A/A/B及Enterprise E-Q1 C是原不同議題；不互相覆寫。戰略內容已核准、規範發布candidate、正式角色待覆核、精確Head未核准、工程NOT_RUN五層分開。不重問已核准戰略／六底座／139唯一Catalog。
3. **工程範圍**：長期六Foundation不等於六庫、五產業不等於五產品庫；現階段三庫、現名保留。庫內統一／跨庫獨立版本、Package→Artifact→Repository、三振／ADMIN7／DEC0012限縮例外、Registry三前置、GoldenPath與RMP／LeadFlow真實首驗保留。原「治理後立即工程」只作前輪未來方向，受本輪文件限定約束，不開工。
4. **必要依賴**：當103主庫獨立規範／完整來源都吸入104後，103不必先合；其後不能原樣合以免恢復舊目錄。brain32唯一內容是SSOT引用／同Master指標、沒有獨占規範，故主庫內容可獨立成立；若查核發現真必要跨庫規則則仍阻擋相應生效。未知基線持續BLOCKED，只延後brain寫入。
5. **正式角色**：DOC0046 §1.3格式仍有效，brain／DEC2026-1211-04禁Codex仍未有明示本輪例外。技評隔離不等於適用正式角色；不可自行寫QA／Security PASS、偽造原生Checks或CHAIRMAN-APPROVED。最小補救為另派既有授權且與起草隔離之角色，或董事長明示精確本案工具例外；本輪可完成其餘安全文件保存。
6. **主追蹤同步**：沿用XKS0009與Issue99，更新既有L1主狀態表列而非判N/A；既有客戶交付排程／產品狀態原樣保留。所有歷史缺證與未解hold繼續存在，文件發布不等產品發布。

## 本稿產物與限制

- `integrated-adr0013.md`：完整原ADR＋本輪管理與協調邊界，所有Catalog唯一責任改DOC0080，原工程停止點保留。
- `integrated-roadmap.md`：原SM歷史＋前輪Source狀態摘要＋104 Stage／Phase／SM單一最新表；不另立Master。
- 本稿沒有自行變更當前104或103正文／分支，沒有遠端留言或設定變更。正式最終Base／Head／Tree、遠端全文讀回、QA／Security狀態與所有實際缺失，須由根代理在新固定候選產生後核對並持久記錄；本稿不是正式覆核。
# 能力權威責任遷出與DOC0074整合結果（本地起草支援）

本工作僅產生本地draft，不寫遠端、不改現有候選正文、其他代理文件或原PR103／32分支。不是正式QA／Security覆核，不產生公司Gate PASS。

## 來源與輸出

- 原PR103 Head `70b580090ef21a49b9b569c19afd51f67e3cc9a0` DOC0074全檔結構（含§8原JSON）與目前PR104前輪Head `b223bd5bcbf17f2e49a2b629a5f9844d1342c9df` DOC0074 §11及DOC0080。
- `/workspace/acceptance/drafts/integrated-product-plan.md`：87,522 bytes。以原PR103全部有效內容為基底，§8全量資料遷出；§0～7正文及§9～10已Python切段比對exact-preserved；追加104 §11並更新過時暫態敘述。原完整JSON無任何副本留此技術設計文件。
- `/workspace/acceptance/drafts/integrated-capability-catalog.md`：440,014 bytes。現139卡的相同唯一權威；Q3=A管理狀態落文、pending/publication candidate保留，第三方證據改指本候選DOC0072 Phase1B與原固定Head歷史。原138卡另逐值補回歷史canonical key／分類／具名輸入category映射、四擴充藍圖責任及maintenanceCost band／月工時假設；全部標低信心歷史假設非本輪新估算／實績／預算／工程或支出授權，CRM無原資料不虛構數字。
- `drafts/product-plan-migration-map.md`：遷出／保留段落與獨立責任清單。
- `drafts/catalog-fixes.md`、`drafts/build_integrated_catalog.py`：修補說明與只輸出draft的可重跑腳本。
- `catalog-field-audit.md`、`catalog-field-audit-raw.json`：與起草隔離的唯讀子代理逐項比對及精確限制；本報告不冒正式QA。

## 逐項資料完整性

對PR104原前輪Catalog與PR103 canonical，獨立比對確認：

| 項目 | 實際結果 |
| --- | --- |
| ID | 139個heading、139唯一，原138全保留＋CRM SFC0139 |
| 名稱映射 | 原138name與148筆帶category的具名inputCoverage在正確卡片；原aliases陣列共23字串，全部保留；148不等於148alias字串 |
| 逐卡必要標量 | 4,449個指定責任／非責任／落點／相依／技術選項／三振／生命週期／測試安全／效益／證據標量逐項文字比對，missing=0 |
| 證據 | 原全部能力資料163個不同HTTPS證據URL保留；125條reuseEvidence的URL／狀態／限制，43組sharedImplementationEvidence的125 URL出現及限制完整 |
| 16優先 | 16項完整，48個三案project／SHA／Tree／state／note、77路徑URL＋45測試URL出現完整；不能把48格當48項通過，16項均可抽離false |
| 維護假設補核 | 新draft138筆band及原上下界逐卡比對全部相符；0失敗，CRM無原值不補造 |
| 原資料鍵補核 | 138個key、148筆帶category具名輸入映射、4個priorBlueprintResponsibility原值已加入唯一卡片，0缺失 |

共同fieldDefaults的工程／來源權利／隔離／相容／維護／退場語義由DOC0080 §2繼承，逐卡特有要求仍在各卡。**這是Markdown語義遷移，不是原JSON schema機器可逆或全部leaf逐位lossless**；原classificationScope、placement notes/status、sourceType/kind、原權限枚舉、歷史planningSources與資料統計等仍可原固定JSON溯源，限制詳獨立欄位報告。未把未驗證依賴或實碼存在補成正式PASS，也未擴大既有工程授權。

## 本輪管理狀態與必要後續

Q1=A三階段、Q2=A長期六Foundation現階段三庫改名另案、Q3=A139能力唯一Catalog、Q4=A協調三候選，均在DOC0074 draft明列已確認。Q1～Q4不是最終Head SHA合併核准；原B/A/A/B Master與Enterprise E-Q1=C管理來源保留。最終文件仍須適用獨立角色正式QA/Security、董事長精確Head核准、標準Merge與讀回；本輪不合併任何main。

root整合時須同步：ADR0013／DOC0071／DOC0069／DOC0072／索引中所有當前Catalog權威引用；原固定Head內歷史文句不改。Catalog本地Phase1B連結依root實際已匯入DOC0072完整來源後才生效。PR103／32不需因本draft被自行關閉、改分支或強制全合併。腦庫UNKNOWN基線不以主庫結論代替，是否為主庫正式生效必要依賴由實際文件責任判定。

Golden Path、首案RMP／LeadFlow、三振、ADMIN七模組、DEC0012例外、版本、Registry／release、單租戶／選配tenant、產品資料隔離、既有合法來源／pgJDBC／產品發布hold均保留，沒執行任何工程／Build／Consumer／安全實測／部署。新增現金支出NT$0。

### 本輪實際文件驗收取樣結果（最終Hash仍以PR讀回留言綁定）

整合來源聯集為29檔（28 Markdown＋同一工單YAML），不是以數量作成功指標。`python3 /workspace/acceptance/verify.py`本輪已實際執行：25個front matter／同工單YAML解析、88個新增相對連結與錨點、139唯一能力ID、DOC0074無原Catalog實體資料區／逐卡清單、非L1客戶狀態表列不變；缺失0、指定秘密樣式命中0。`python3 /workspace/acceptance/catalog_compare_readonly.py`重跑原138能力與現139卡的4,449指定必要標量、23 aliases／148具名映射與48三案紀錄，missing=0；維護假設與資料鍵等補核依上方遷移報告，不能擴寫成原JSON全部leaf機器可逆等值。

`git diff --cached --check`使用從GitHub固定main全文重建的受影響檔案快照，首次因匯入來源檔末多餘空行exit2；只修檔尾換行後有效重跑exit0，原失敗不抹除。Catalog重複偵測第一次把說明文字中的標記名稱當成實體資料區，核對原markup後限定偵測真正BEGIN註解及逐卡清單，未修改規範以迎合檢查，重跑0缺失。來源根樹含未下載檔，以固定完整遠端樹核對其目標存在；已下載目標另驗錨點。歷史未變連結、產品runtime及第三方最新可用性不在此文件檢查通過範圍。

上述為真實技術檢查，不是正式QA／Security或產品測試PASS。安全語義／隔離／權限與未授權資料另由與起草隔離的技術評閱對最終固定版本檢視；公司正式角色仍待適用人員。修訂後的最終全文及Tree、PR Diff、平台候選Merge樹須再次從遠端讀回；若內容有後續改動，依受影響範圍重核並重綁，不沿用前輪12blob／51link結果。

### 隔離技術覆核缺失與修正連續紀錄

對整合初版Head `f9697e161b5619b953cceca0b080065e83a69d30` 的隔離一致性技評發現下列獨立條文／路由精確性問題；原29檔遠端全文與初版技術證據保留，不宣稱初版已正式QA通過。修正後須重新固定Head／Tree並重核受影響範圍，正式角色仍待辦。

| 技評缺失 | 相應衝突／實際修正 | 未放寬範圍 |
| --- | --- | --- |
| F01 決議索引當前DEC0013列仍寫雙庫一律生效 | C32：該列改主庫整合候選適用雙覆核／最終Head核准／標準Merge讀回，brain純引用另待基線 | 現行角色政策、真實必要依賴仍阻擋 |
| F02 DOC0071兩處「本次本機封裝／完成發布準備」易誤讀本輪工程 | C22：文件起首明列本輪只文件；兩處改前輪工程設計／未來另核，本輪Build／封裝NOT_RUN；治理生效後仍需工程啟動授權 | Registry／Tag／release／CI/CD／部署不授權 |
| F03 原DOC0071禁複製已發布套件限制在來源103遺漏 | 新發現之獨立規範遺漏已補回DOC0071§1及§2.3；正式發布物採固定版本依賴，禁止複製私改 | DEC0012未啟Registry的合法固定整包SHA快照過渡仍保留，不擴成禁止全部快照 |
| F04 DOC0070對brain修改口吻不區分歷史候選 | C28：改為前輪PR32只提引用候選，本輪未推送brain、基線UNKNOWN，patch另待 | 不改兩庫權責、角色或外部設定 |
| F05 工單索引仍只列首輪Phase1～6未跑 | C33：標前輪首輪快照，區分後續只讀1／1A／1B與現104發布前驗收；工程2～6仍NOT_RUN | 不把只讀來源當工程通過、不新增工單 |

上述為與起草者隔離的技術缺失回饋及原作者修正，不是正式QA／Security簽認；本章不填Reviewer角色PASS。最終受影響重核、遠端全文與固定Hash由PR驗收留言持久化。

---

<a id="final-review-2026-12-14"></a>

## FINAL-REVIEW｜正式覆核與發布呈核（2026-12-14，本輪狀態）

結論：**BLOCKED — 正式隔離覆核載體未具備。** 本輪AB／A／A管理決策已落文；Codex限縮例外已授權，但真正執行環境／角色隔離前提未證明，因此未啟用例外、未執行正式QA或Security，不產生正式Reviewer PASS／FAIL或原生Checks。本章與同PR最終固定Hash留言合為本輪呈核報告，不以候選文案、舊技評或管理內容核准冒充正式覆核。

### 1. 開始時重新確認之固定來源

| 來源 | Base／Head／Tree與實際狀態 |
| --- | --- |
| 主庫main | `d29780231e9a497edd69f0d1bc73e33a69ed84bc`／Tree `248bdf29d73420d91c006745cc94e3d6c817eee6` |
| PR104 | Base同main；Head `2c9d0211379acb1006605ef3f5dddad0e0a26c2b`／Tree `fe80a6338bf7179eae8ef27862d17c1006bc5e1d`；Draft/open、merged=false |
| PR103 | Base `63c8584a6e0133a313a72ffe245a948fad693b01`；Head `70b580090ef21a49b9b569c19afd51f67e3cc9a0`／Tree `6d45975f25bd50ee263400480c0904a368eec416`；open、未合併 |
| brain32 | Base／brain main `3aaa89181347a59e90df83c40074af53b1327930`；Head `fd7ea86e02341647a01c6762d50e25440a2cedda`／Tree `3b327f091e43ef622b1381d6bd085871cf0c80e3`；open、未合併 |
| Issue99 | open、卡關／專案主追蹤；既有XKS-2026-0009，未建立平行工單 |

本輪重新讀PR Diff／29 changed files、5則評論及0個原生review、Issue、最新main AGENTS／DOC0046／0068、INFRA001／002及最新固定brain角色／工具規範；29份開始時候選全文重新讀回，Git blob與既有2c9manifest一致。27份patch可讀、2大檔patch由GitHub省略，以固定全文補足；不把省略當已審patch。此為來源查核支援，不是正式QA／Security重新判定。前次88link／139ID／五項修正及兩份NOT_FORMAL_GATE記錄只留歷史，舊Head不套新Head。

### 2. 本輪AB／A／A與例外執行結果

管理原文及限制在ADR0014 FINAL-REVIEW節，原A/A/A/A、V2 B/A/A/B與Enterprise分組不改。FR-Q1已核准「先現行合規角色，不能執行才限縮Codex例外」；FR-Q2的103後續關閉須等104正式發布與完整性驗收後另行處理，本輪不關不合；FR-Q3依實際純引用責任判定32獨立待辦。

**優先現行角色的派工結果**：公司仍有GM／QA／Security制度，不能寫成公司沒有合規角色。但本session可呼叫工具沒有非Codex角色執行通道，也沒有可呼叫的遠端task建立／派發介面；沒有實際成功派審、獨立run ID或合規覆核者交件。這是目前可用執行載體限制，不是撤銷公司角色。既有非Codex合規角色若可在其獨立載體完成，優先採用，不需啟用Codex例外。

**條件式Codex例外結果**：授權存在，隔離前提未滿足，`exception_activated=false`。不能由原起草代理改名、把共享workspace子代理當正式QA／Security、或以提示詞唯讀代替環境隔離。即使改用Codex，也只可用於本工單PR104固定Head及必要重測之文件QA／文件架構Security；不得延至其他工單、產品runtime、安全發布、工程、CI/CD或部署。正式覆核結束或撤銷時失效，不自動續期，不改永久工具政策。

### 3. 角色、載體與隔離證據

| 欄位 | 實際記錄 |
| --- | --- |
| 協調職責 | 依本輪GM優先派工流程做準備／能力核實；沒有聲稱已透過外部GM系統成功派發 |
| 起草／修訂代理 | `/root`；原三階段與整合候選之起草協調者，本輪不得自審 |
| 載體可行性支援 | `/root/final_isolation_feasibility`，fresh context；只查能力／最小true探測，不是正式Reviewer |
| 來源／相依支援 | `/root/final_dependency_audit`及其唯讀角色規範子查核；只查固定來源，不是正式Reviewer |
| 實際環境 | 單一Cloud environment `ccarenv_b64_Y2NhcmVudl83MTEwNTIxOTRkNzg4MTkxOWYzYWRjNTU5ZDA1ZDMyNw`；collaboration代理明確共用directory／filesystem |
| 正式QA代理／run | 未成功建立；無合格獨立環境或run ID，正式結果NOT_RUN／BLOCKED |
| 正式Security代理／run | 未成功建立；無合格獨立環境或run ID，正式結果NOT_RUN／BLOCKED |
| 固定受測版本 | 正式受測Head尚未成立；開始時來源2c9及本輪保存後新Hash由PR最終留言記錄，均不稱正式已測 |
| 權限限制 | 不新增Token／App／帳號／服務／權限，不改外部設定，不呼叫新增遠端任務、部署或工程；現有角色工具政策僅有本輪條件式例外 |

本輪使用者額外要求「真正隔離的執行環境及角色」，不等於修改公司永久規則。相同Cloud下另一路徑、副本、worktree、agent名字或fresh prompt不能單獨證明該額外條件；本章只判斷當前可證能力，不主張任何平台永遠不能隔離。

### 4. Finding與未結案清單

| ID | 文件／受影響規範 | 實際證據 | 嚴重程度／分類 | 是否阻擋 | 最小補救與重測結果 |
| --- | --- | --- | --- | --- | --- |
| FR-EXEC-001 | 本輪PhaseA/B/H；DOC0046§1.3／QA、Security角色隔離 | 共用workspace；無create_remote_task/list_environments工具；Docker socket拒絕；unshare uid_map唯讀；bwrap namespace失敗；Codex最小sandbox未初始化 | 程序性發布前置阻擋，非產品漏洞；正式漏洞分級不適用，不冒正式QA／Security定級 | 是，阻正式雙覆核與發布呈核就緒 | 使用已授權且可證獨立runner或現行合規人員載體；需獨立環境／代理／run、唯讀固定snapshot、工具權限及負向寫入測試。所測替代載體仍未成功，OPEN／BLOCKED，沒有假重測PASS |
| FR-GOV-002 | DOC0046實際Required Checks／平台保護或有效補償 | main/protection仍403 integration不可讀；rulesets403方案限制，空checks不是無Required Checks；未取得本輪有效有限補償閉環 | 治理證據缺口，沿用原阻擋；非產品漏洞分級 | 是，正式合併前必補 | 管理者提供實際強制檢查及有效保護／有限補償之必要證據；未補認PASS |
| FR-BRAIN-003 | DOC0070及本輪PhaseG／brain32 | 32純引用單檔，外部安全基線仍UNKNOWN | 獨立引用待辦，非主庫必要前置；不等於其安全已通過 | 不阻主庫正文自身生效，但阻brain更新 | 有效基線／主庫正式版本／適用覆核與精確核准後另案；本輪不推送、不改UNKNOWN |

以上由協調者登記執行前置問題，不是正式Reviewer產生之產品Finding；不自訂公司嚴重程度枚舉。前輪五項正文技評缺失維持原修正／重核紀錄；因本輪新Head尚無正式受測，不用其閉環替代此次正式判定。沒有為取得PASS降低標準。

### 5. 正式QA二十項交接與未執行範圍

| QA項 | 本輪來源／交接責任 | 正式獨立判定 |
| --- | --- | --- |
| 1 原A/A/A/A | DOC0078／ADR0014及原管理來源 | NOT_RUN，待合格隔離載體 |
| 2 本輪AB/A/A | ADR0014追加、同工單與本章限縮邊界 | 同上，不能因落文當已覆核 |
| 3 三階段 | Foundation→Module→Product，未重規劃 | 同上 |
| 4 六底座／三庫 | DOC0074§11、DOC0078，後三底座不立即建庫 | 同上 |
| 5 五產業 | DOC0079 Retail／Restaurant／Logistics／Sales／Membership | 同上 |
| 6 全面命名 | Repository／Maven／Java／npm映射只遷移規劃 | 同上 |
| 7 139能力 | DOC0080資料未擴充，唯一ID／原映射／證據 | 同上；歷史計數只作來源 |
| 8 Catalog權威 | 0074全量資料移出，0080唯一正文／其他引用 | 同上 |
| 9 103有效成果 | 下附原24檔→104來源責任對照 | 同上；來源查核非正式QA |
| 10 衝突矩陣 | 原30項＋後續C31～34／F01～05保留 | 同上 |
| 11 文件責任索引 | 0066／0071／0072／0074／0080／主戰略／產業／路線分工 | 同上 |
| 12 ADR配號狀態 | 沿0013／0014，不新增號，管理確認與publication分開 | 同上 |
| 13 正式／候選 | main候選文字不因存在而自動生效 | 同上 |
| 14 歷史缺證 | 原備案／失敗／核准缺口／hold留存 | 同上 |
| 15 29檔範圍 | 無新策略／Capability或工程；本輪只必要文件修訂 | 同上 |
| 16 連結錨點 | 對最新候選重跑技術檢查，前88為歷史來源 | 同上，不補正式PASS |
| 17 Master／GoldenPath | 同Master、原8/3/9及啟動卡不啟工程 | 同上 |
| 18 KPI／商務IP | 目標／假設／實績分離，現約不改 | 同上 |
| 19 diff-check | 協調者可執行文件差異檢查；結果由PR固定留言記錄 | 同上，命令成功不替代角色覆核 |
| 20 固定Hash／讀回 | 本輪最終Base／Head／Tree／候選合併樹及全文讀回由PR保存 | 同上，不以舊Hash評語套用 |

### 6. 正式Security十五項交接與未執行範圍

正式Security未執行；以下全部待合格隔離角色對最終Head判定，不以協調者或舊技評勾PASS：①憑證／Token／金鑰／未授權資料；②認證授權不降；③租戶／客戶隔離不降；④產品安全hold不解；⑤第三方候選不當已驗收；⑥Registry未啟；⑦外部整合／CI權限不擴；⑧SSO／共享資料不擅授權；⑨合約IP不改；⑩無新增付費採購；⑪外部UNKNOWN保留；⑫三振／ADMIN七模組；⑬DEC0012例外限縮；⑭全面改名另案；⑮文件Security結果不得延成產品runtime PASS。本輪沒有正式Security PASS或產品資安結論。

### 7. 發布呈核結果與停止點

本輪不回報READY_FOR_CHAIRMAN_APPROVAL，不提供可當即放行的SHA核准文字，因正式隔離覆核及必要治理證據未完成。待可證獨立載體後，由實際QA／Security分別提交固定格式與實際代理／工具例外／隔離／Finding／重測；原起草者不代發冒名Reviewer COMMENT，不偽造Approved／Checks／Statuses。Head改變需重核最新版本。

最終Repository／PR／Branch、完整Base／Head／Tree、適用候選Merge Tree、29檔遠端全文及技術檢查由本輪PR最終留言固定；管理AB/A/A落文不是該SHA合併核准。Issue99與既有工單／L1主狀態列同步卡關，禁止新增平行任務。103保留open，僅待104正式發布與完整性驗收後另案處理；32獨立引用待辦，UNKNOWN不變且不推腦庫。

正式發布後計畫仍為：所有前置成立且董事長另核精確Head後，僅有權人標準Merge；立即讀回main Merge SHA／Tree／雙parent／來源可達性／真merged_at，對核定候選；不符立即停止、留證並另B級PR回復，不force/reset/刪歷史。無資料庫或部署變更需要回復。GoldenPath工程啟動卡仍為候選且未啟動；所有工程／產品／改名／新庫／DB／Registry／套件／Tag／release／CI/CD／部署／採購／合約與其他hold保持未執行／未解除，新增現金NT$0。


### 隔離載體可行性證據附錄（非正式覆核）

# XKS-2026-0009 / PR104：隔離覆核載體可行性檢查

狀態：**BLOCKED（目前沒有可驗證、可啟動的合格隔離載體）**

檢查時間：2026-12-14 16:09:21 UTC。執行者：`/root/final_isolation_feasibility`，僅負責載體可行性檢查，**不是正式 QA 或 Security 覆核者**。本文件不是 QA/Security PASS、豁免核准或覆核執行紀錄。

## 判定範圍

本次依委派指令，僅檢查目前可呼叫工具、CLI 說明、非秘密 runtime/mount/namespace 中繼資料，以及以 `/bin/true` 進行的短暫 sandbox 啟動探測。未執行工程或正式覆核，未讀取 credential/token 值、環境變數值、登入狀態或診斷日誌，未新增 token、App、服務、Repo 或遠端 task，未變更安全設定或要求提權。

必要條件為：獨立新代理、與原起草者真正隔離的執行環境/角色、強制唯讀且固定的 snapshot、獨立 run ID，以及能證明上述條件的可保存證據。工具存在或文件列出選項，均不等同此條件已可執行或已成立。

本次使用的說明來源：

- [cloud-environment-runtime SKILL.md](skill://plugin_connector_1p_c5b7d5df5d7081918f2c4be5a633ed5d/cloud-environment-runtime/SKILL.md)：要求核實選定機器與目前狀態。
- [create-codex-task SKILL.md](skill://plugin_connector_1p_9c7811ec68508191b6cd3047f18e1ba7/create-codex-task/SKILL.md)：記載遠端 task 的 `list_environments` / `create_remote_task` 與 `sandbox: read-only` 工作流程；本次檢查發現這些所需工具實際未暴露，未建立 task。

## 已取得的實際證據

| 檢查 | 實際觀察 | 可支持的結論與限制 |
| --- | --- | --- |
| collaboration 執行模型 | 本次 developer 指令明載：「All agents share the same directory」、「edits made by one agent are immediately visible to all other agents」。 | 同一 collaboration tree 的 agent 名稱/角色/ID 不提供獨立 filesystem；本子代理不可被當作合格正式覆核者。 |
| 已連接 Cloud runtime | `environment_status({})` 回報 `provider=cloud`、`observed_phase=running`、`connectivity=connected`、`observations_current=true`、`spec_revision=1`。environment ID：`ccarenv_b64_Y2NhcmVudl83MTEwNTIxOTRkNzg4MTkxOWYzYWRjNTU5ZDA1ZDMyNw`。 | 核實目前機器可用；沒有第二個環境、獨立覆核角色或新 task run 的證據。此 environment ID 不是獨立 QA/Security run ID。 |
| 實際可呼叫 Codex Tasks 工具 | `ALL_TOOLS` 僅含 `mcp__codex_apps__codex_tasks_create_attachment`、`...list_attachments`、`...remove_attachment`。全表按名稱查詢 `create_remote_task`、`list_environments`、`start_task_turn`、`read_task`、`list_tasks`、`create_task`、`delegate` 的結果為空。 | attachment 工具只做顯示/連結，無法建立獨立代理或環境。Skill 中提及的方法目前不能據此假設可呼叫。 |
| Cloud Environment 工具 | 可用工具為狀態、診斷讀取與 `request_changes`；後者修改本 task instance 的設定。 | 沒有暴露「配置/建立第二個隔離實例＋提交唯讀 task」的工具。本次未呼叫變更或診斷日誌工具。 |
| Codex CLI | `/opt/codex/bin/codex`；`codex --version` 為 `codex-cli 0.172.0-alpha.2`。`codex exec --help` 列出 `--sandbox read-only`、`--ephemeral`、`--json`、`--no-daemon`（全域）等。 | CLI 存在；未啟動新模型代理，未驗證其憑證或模型連線。CLI 的 shell sandbox 選項本身不能證明整個代理、MCP/connector 或外部工具皆被唯讀限制，也不是與起草者分離的 runtime 證明。 |
| Codex Cloud CLI | `codex cloud exec --help` 列出 `--env <ENV_ID>`、`--branch <BRANCH>`、`--attempts <ATTEMPTS>`。 | 說明顯示有遠端提交入口；未列出可用環境、未驗證權限、未提交 task。該 help 沒有宣告固定 commit 的 immutable snapshot、強制 read-only、禁外部寫入或隔離證據回傳介面；不能依 `--branch` 推定固定 snapshot。 |
| 本機可執行檔 | 有 `bwrap`、`unshare`、`nsenter`、`docker`、`runc`、`ctr`、`containerd`、`chroot`、`systemd-run`、`setpriv`；沒有 `podman`、`nerdctl`、`firejail`。 | 僅是已安裝證據；沒有憑此宣告其可用或不可用。未啟動 container/service、未安裝套件。 |
| 目前 process 權限 | UID/EUID/GID 為 1000；supplementary groups 為空；`CapEff=0`、`CapBnd=0`、`NoNewPrivs=1`、`Seccomp=2`。 | 目前 process 受到既有外層限制；未變更或繞過這些限制。 |
| 目前 mounts | `/` 為 `ro,nosuid,nodev`；`/workspace` 與 `/tmp` 為 `rw,nosuid,nodev`。`/workspace/.git`、`.agents`、`.codex`、`.aws` 為唯讀子掛載。 | 目前工作區整體仍可寫；特定隱藏目錄唯讀並不使覆核內容 snapshot 不可變。共用 workspace 的另一路徑/副本/worktree 不自動構成強制唯讀隔離。 |
| Docker 唯讀連線探測 | `docker version --format '{{json .}}'`：client 29.9.2；Server 為 null，exit 1，`permission denied while trying to connect to the docker API at unix:///var/run/docker.sock`。socket 路徑存在。 | 目前呼叫無法存取 daemon；沒有成功建立 container 的證據。不從 permission denied 推論整個平台永遠不能提供 container。 |
| unshare 最小探測 | `unshare --user --map-root-user --mount --pid --fork /bin/true`：exit 1，`cannot open /proc/self/uid_map: Read-only file system`。 | 所測 user/mount/PID namespace 啟動方式不可用；沒有修改 uid map 或系統設定。 |
| bubblewrap 完整 namespace 探測 | `bwrap --unshare-all --ro-bind / / --proc /proc --dev /dev --tmpfs /tmp --clearenv /bin/true`：exit 1，`loopback: Failed to create NETLINK_ROUTE socket: Operation not permitted`。 | 此啟動方式未成功；沒有可保存的子 namespace/唯讀掛載執行證據。 |
| bubblewrap 不分離 network 的對照探測 | `bwrap --unshare-user --unshare-pid --unshare-ipc --unshare-uts --ro-bind / / --proc /proc --dev /dev --tmpfs /tmp --clearenv /bin/true`：exit 1，`setting up uid map: Read-only file system`。 | 去除 network namespace 並未讓所測 namespace 路徑成功；未將缺少 network 隔離的方式視為合格替代。 |
| Codex 自帶 sandbox 探測 | `codex sandbox -- /bin/true`：exit 1，`error building bubblewrap command: app-server socket directory must be a user-owned directory with mode 0700`。 | 原設定下最小 sandbox 未初始化；沒有修正權限、重配 socket 或推論修復後必定符合條件。 |

可追溯 tool output chunk：CLI version `ffa790`；exec help `344877`；cloud help `60eb03`；cloud exec help `8d1ea5`；Docker `e482ce`；process/namespace `cf2fb5`；mount/socket metadata `8159a8`；unshare `6a74cf`；bwrap 全隔離 `04a1e1`；bwrap 對照 `687fba`；Codex sandbox `69b8da`。這些是可行性檢查的工具輸出標記，**不是正式覆核 run ID 或獨立 runner attestation**。

## 條件差距

| 必要條件 | 本次狀態 |
| --- | --- |
| 與起草者分離的新代理角色 | 沒有正式建立；本 collaboration 子代理明確共享工作區。 |
| 真正隔離的執行環境 | 未找到可呼叫的遠端建立介面；本機所測 namespace/container 入口失敗或未驗證。 |
| 固定 snapshot 且系統強制唯讀 | 未建立；目前 `/workspace` 可寫。固定 SHA/manifest 可標識內容，但不能單獨強制不可修改或防止與起草者共享。 |
| 全代理唯讀及無遠端寫入能力 | 未驗證；CLI `read-only` help 只宣告 model-generated shell commands 的 sandbox 政策，無法據此證明其餘工具受同樣限制。 |
| 獨立 run ID 與隔離證據 | 未產生；新名稱、UUID、thread ID 或本報告的時間戳不能替代隔離執行證據。 |

## 推薦的後續載體

本輪應維持 **BLOCKED**，將此可行性結果交回主代理；不得以共享 workspace 的角色改名或額外子代理執行紀錄填補正式 QA/Security 欄位。

若後續已有符合授權的獨立 runner/遠端 Codex task 能力，啟動前須核實以下可執行條件；本次沒有建立或要求新增任何基礎設施：

1. 獨立環境 ID/runtime ID、獨立新代理與新 run ID，可與原起草執行環境對照；不沿用起草者的會話與可寫共享 filesystem。
2. 由不可變的 commit/tree 與檔案 SHA-256 manifest 指定唯一輸入 snapshot；以唯讀 mount/等效系統機制強制輸入不可寫，輸出寫入獨立位置。保留 mount/namespace 或平台等效證明與唯讀負向測試結果。
3. 覆核角色只授予所需讀取能力；不繼承可寫 GitHub/MCP/connector、deploy 或帳號管理工具。以可驗證的 runner policy/permissions 證明，不能只靠 prompt。
4. 保存執行時間、代理/環境/角色識別、精確 base/head、manifest、sandbox policy、工具清單與結果來源。QA 與 Security 的角色與執行隔離須各自符合使用者條件。

若現有正式平台無法提供以上證據，應交由既有獨立人員/系統完成覆核，或回報尚未具備條件。**本文件不認定任何未驗證平台必定有或沒有上述能力。**

### FINAL-REVIEW來源對照附錄（固定2c9來源支援，非正式覆核）

# PR104 固定來源與依賴唯讀查核

查核時間：2026-12-14 16:13:42 UTC。查核角色：與本輪起草分離的 Codex 來源／依賴支援，**NOT_FORMAL_QA_SECURITY_GATE**。未修改候選正文、遠端、PR 狀態或分支；未合併／關閉任何 PR。本報告只約束下列固定來源，不套用共享工作區其後新增的 FINAL-REVIEW 草稿。

**結論：#103 的有效獨立規則、Master 設計與固定來源實證已被 #104 承接，未找到必須先合 #103 的剩餘獨占正文。可在報告描述為 `SUPERSEDED_CANDIDATE_PENDING_PUBLICATION`，只代表「候選內容已被吸收、等待104正式發布」，不是 GitHub 狀態機、正式 superseded 生效、關閉指令或正式 PASS。brain #32 為非必要的引用／路由待辦，外部基線仍 UNKNOWN／BLOCKED。**

## 1. 重新取得的固定 GitHub 來源

全部透過本輪 GitHub connector GET 重新取得，不以舊報告敘述取代讀回。PR metadata、完整 changed filenames、合併討論時間線、reviews、review threads 皆已取得。

| 來源 | Base／Tree | Head／Tree | 實際狀態 |
| --- | --- | --- | --- |
| [SSOT PR104](https://github.com/xk2022/xplore-kaleidoscope/pull/104) | `d29780231e9a497edd69f0d1bc73e33a69ed84bc`／`248bdf29d73420d91c006745cc94e3d6c817eee6` | `2c9d0211379acb1006605ef3f5dddad0e0a26c2b`／`fe80a6338bf7179eae8ef27862d17c1006bc5e1d` | open、draft=true、merged=false、merged_at=null；29檔 |
| [SSOT PR103](https://github.com/xk2022/xplore-kaleidoscope/pull/103) | `63c8584a6e0133a313a72ffe245a948fad693b01`／`8d327b561c58bb87210d9d1f8fa956ee73987de4` | `70b580090ef21a49b9b569c19afd51f67e3cc9a0`／`6d45975f25bd50ee263400480c0904a368eec416` | open、merged=false、merged_at=null；24檔 |
| [brain PR32](https://github.com/xk2022/company-brain-docs/pull/32) | `3aaa89181347a59e90df83c40074af53b1327930`／`d687fac9b3dd083fdce524ab958453b0819f9028` | `fd7ea86e02341647a01c6762d50e25440a2cedda`／`3b327f091e43ef622b1381d6bd085871cf0c80e3` | open、merged=false、merged_at=null；只1檔 |
| [SSOT 最新 main](https://github.com/xk2022/xplore-kaleidoscope/commit/d29780231e9a497edd69f0d1bc73e33a69ed84bc) | 同104 Base | `d29780231e9a497edd69f0d1bc73e33a69ed84bc`／`248bdf29d73420d91c006745cc94e3d6c817eee6` | 結束前再讀仍相同 |
| [brain 最新 main](https://github.com/xk2022/company-brain-docs/commit/3aaa89181347a59e90df83c40074af53b1327930) | 同32 Base | `3aaa89181347a59e90df83c40074af53b1327930`／`d687fac9b3dd083fdce524ab958453b0819f9028` | 本輪取得正式角色規範的基準 |

PR104 候選 merge `dd2545ece96d8ab669b7dab1b45e6650c095fc58` 之 Tree 等於 Head Tree，parents 精確為104 Base／Head；它是 GitHub 測試合併，不是 main 實際合併。Head parent 為 `f9697e161b5619b953cceca0b080065e83a69d30`，該整合提交的兩 parent 精確為前輪104 `b223bd5bcbf17f2e49a2b629a5f9844d1342c9df` 與103 `70b580090ef21a49b9b569c19afd51f67e3cc9a0`。因此103來源歷史在104保持可達；可達性不能單獨取代內容完整性驗證。

**全文與 byte 身分**：104全部29檔＋103全部24檔＋32唯一1檔＋SSOT正式規範6檔＋brain正式規範10檔，共70檔，均已 connector 固定 ref 全文取回，另存唯讀證據副本；70/70 重新計算 Git blob 與 connector SHA 相同。完整路徑、固定 ref、blob、canonical URL 見 `file-readback.json`（本地重現資料；來源與必要結果已隨報告保存），逐檔結果見 `exact-identity.json`（本地重現資料；來源與必要結果已隨報告保存）。早先 acceptance 來源副本有39檔各多一個結尾 newline，本報告不拿它們當 byte 原件；本輪副本已保留實際遠端內容，未動舊來源。

## 2. #103 有效成果對應 #104

此處「有效」指有獨立規範／來源價值的候選內容，不將103未合併候選稱為已正式生效。

以下8檔原103全文在104 **Git blob完全相同**：

- `06_engineering/api-and-data.md`
- `06_engineering/architecture.md`
- `06_engineering/development-workflow.md`
- `06_engineering/website-project-readme-template.md`
- `06_engineering/xk-l1-foundation-module-blueprint.md`
- `10_decisions/2026-11-30-shared-modules.md`
- `10_decisions/2026-12-08-infra-002-v9.md`
- `10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md`

其餘16檔逐一比較，對應如下。所有路徑皆相對各固定Head；完整逐檔增刪數見 `migration-file-summary.json`（本地重現資料；來源與必要結果已隨報告保存）。

| #103原檔 | #104承接與判讀 |
| --- | --- |
| `00_governance/repository-authority-split.md` | 原權責分工保留；末行明分brain32前輪候選、本輪未推送及UNKNOWN，未創新角色 |
| `06_engineering/README.md` | 原工程路由保留；唯一Catalog改0080，增加104戰略入口與正式待覆核 |
| `06_engineering/shared-module-development-standard.md` | 原完整工程規則保留，含八分支、8/3/9、版本／相容／封裝／Consumer／三振與Registry門檻；修正本輪未開工，恢復禁止複製已發布套件且保留DEC0012整包固定SHA快照例外，唯一Catalog改0080 |
| `06_engineering/shared-module-inventory.md` | 原1166行來源實證保留，僅原234及1166行把當前資料權威改0080；其餘原文逐行相同，再追加三階段及發布前驗收 |
| `06_engineering/shared-module-roadmap.md` | 原SM歷史與有效工程順序／停止點在整合Stage／Phase／SM表保留；先前不同輪次狀態改明示固定103歷史，不當本輪重測 |
| `06_engineering/shared-modules-product-plan.md` | §0～7及附錄A/B逐位相同；§9～10完整原文同樣保留，其後只加分隔線／§11錨點；§8全量資料遷0080，新增§11戰略／命名設計 |
| `06_engineering/shared-modules.md` | 只把原97行Catalog路由改0080；頂層責任／三振／ADMIN七模組與四擴充規則未刪 |
| `09_knowledge/work-index.md` | 原有效導航保留；Catalog路由0080及新增104候選索引，歷史與當前分開 |
| `10_decisions/README.md` | 原決議保留；0013當前發布條件改主庫完整候選並依真必要依賴判斷，非雙庫機械綁定 |
| `10_decisions/XK-DEC-0013-shared-modules-v2.md` | 原V2 B/A/A/B、Enterprise C／16優先及獨立停止點保留；新增本輪A/A/A/A分組，唯一Catalog0080，104單一整合入口，未自行解安全／法律／Registry hold |
| `20_memory/01_COMPANY/operating-status.md` | 原前輪全文保留，追加本輪發布前驗收狀態 |
| `20_memory/02_TASKS/README.md` | 原工單不重建；修正不同輪次來源狀態及104呈核路由 |
| `20_memory/02_TASKS/active/XKS-2026-0009.yaml` | 原工單／管理決策／hold保留；覆核者改適用隔離角色、Catalog0080、追加本輪管理與發布狀態 |
| `20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md` | 僅原L1／Issue99列更新，原客戶列保留；104待正式覆核而非工程完成 |
| `20_memory/04_DAILY_LOG/2026-12-14.md` | 原歷史全文保留，追加本輪文件驗收；不當主狀態替代品 |
| `README.md` | 原全文保留，追加各唯一責任導航及104候選入口 |

來源原全文、每一條重大安全／契約／法律缺失、三庫固定來源、16×3實證、26組第三方候選／25個npm direct鎖版均仍由104 DOC0072原來源前綴承接。此結論不重測其產品runtime、實際第三方案需求、乾淨Build、傳遞SCA或法律權利。

## 3. Catalog遷出完整性及未遷移事項

原103為 **138能力**；新增CRM SFC-0139後，104的 **139項唯一Catalog** 是DOC0080。原DOC0074 §8全量表／canonical JSON已移出，當前§8改權威遷移說明，沒有第二份JSON或可編輯全量表。DOC0066 §5、0071 §12、0074 §8、ADR0013、工程／工作索引與同工單當前路由已改0080。原固定Head內歷史文句維持歷史來源，不改寫。

以本輪重新下載的固定103 JSON獨立解析並對104逐卡比較：

- 138原ID全保留；139卡、原ID無缺失。
- 148具名輸入映射、23 alias字串均出現在相應原ID卡；不把映射數當獨立能力數。
- 4,449個指定必要標量逐值核對，missing=0，範圍含名稱、責任／非責任、落點、相依字串、第三方候選、三振狀態、安全／測試／相容要求、生命週期、原證據與限制。
- 原125 reuseEvidence紀錄、16項×3產品48來源cell、全部163個不同GitHub URL均有承接，無失落URL。
- DOC0074 §0～7／附錄及§9～10原獨立規則完整保留；DOC0072原證據只改兩個Catalog路由，不因遷資料而丟失實證。
- 原JSON加結尾newline SHA256重新計算為 `8ad58e640cfd2a6acdfd3801ae5e003d07e7b936a54ead8a99845c3c0dd1e411`，與103公開聲明一致。

實際腳本與結果：`check-migration.py`（本地重現資料；來源與必要結果已隨報告保存）、`migration-check-result.json`（本地重現資料；來源與必要結果已隨報告保存）。這是來源語義／保留核對，沒有對139項能力實作、Build或安全給PASS。

**沒有遷成新可編輯資料格式的內容**：原JSON schema、JSON-pointer defaults／規格化格式、部分分類scope／placement notes／sourceType與kind等原始機器欄位、原permission枚舉與歷史規劃統計不主張全部leaf逐byte可逆。原資料仍在103固定DOC0074 §8可讀；新卡及共同門檻承接必要語義。來源歷史原評論、原失敗、舊Head技評、原72.5／77.5評分及不同輪次狀態亦不被改成新Head正式PASS。原歷史維護band／區間、key／分類映射已補在0080各卡，非本輪實際人時或預算。

這些保留在固定來源的機器格式／歷史原件不是本次唯一Catalog管理責任的缺口；若日後需要原JSON schema機器匯出，必須明確另驗，不宣稱目前Markdown是無損JSON替身。

## 4. #103處理結論

可使用報告描述 **SUPERSEDED_CANDIDATE_PENDING_PUBLICATION**，因為原24檔每檔已對應、必要獨立正文及證據承接，來源歷史可達，唯一Catalog路由已完成。它不能表示104已發布、103已正式關閉或103原Gate已被追認。

剩餘事項不是「103必須先合併」：104的正式適用雙覆核、最終Head核准、平台必要證據及實際標準Merge／遠端讀回仍未成立。104正式發布後，應重新核對main精確Merge／Tree及103來源完整性，再由有權人另決103關閉／差異處理。本輪保持103 open，不原樣再合，避免恢復舊Catalog權威與過時候選耦合條件。

## 5. brain #32是否必要依賴

已全文讀32唯一異動 `05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md`（blob `7860af2734a61d1e357328b92de8253d57295934`）及main原檔（blob `dabbf9d4006a85c821fe766fa96365b9073f0ef1`）。

其§一明說本頁僅指標、不自訂工程鐵律；32新增0040／0066／0071／0074／DEC0012／0013／0068連結，以及同Master的候選派工路由。Library分支、成熟度、版本、能力保留、三振／封裝及停止點均回指SSOT，沒有在32新增主庫欠缺的獨占規範、權利、技術契約或QA／Security工具授權。原main本已要求以SSOT confirmed為準。

32第27行與103原effective_when曾寫「兩治理庫」；兩者都是未生效候選。本輪104 ADR0013第10、32～34行及0074 effective_when已逐項改判真正必要依賴，而非用候選互引創造必合條件。32末段仍指DOC0074為Catalog路由，正式更新時須改0080並固定已發布版本，不能原樣當最新正式路由。

因此32的引用／導航更新可以獨立追蹤，**不是104內容發布的必要前置**。正式角色仍依brain現行main，不因32非必要就繞過正式角色政策或本輪額外隔離條件。未找到實際必要跨庫規則被刪除；未來若發現真必要權利／規範依賴，仍阻擋相應生效。

brain外部基線保留 **UNKNOWN／INTEGRATION_NOT_VERIFIED／BLOCKED**。本輪兩庫main protection endpoint均403「Resource not accessible by integration」，rulesets均403方案限制；branch摘要protected=false不能證明所有有效保護／Required Checks／外部整合不存在，也不能預填COMPENSATING_CONTROL_PASS。沒有從零run、未找到或缺權限推出PASS。本輪未推送brain、未改設定／權限，不能移植SSOT人工基線給brain。

## 6. 正式規範與本輪額外隔離條件

**公司既有正式規範**（全部固定brain main `3aaa89181347a59e90df83c40074af53b1327930`）：

- `00_CHARTER/AUTHORITY_AND_APPROVAL.md:15`：GM既有AI員工調度自主權；`01_EXECUTIVE/GM_ROUTING_MANUAL.md:44,56,57`沿既有角色派工。制度上可直接派合規非Codex QA／SECURITY，無需新增角色。
- `02_ORGANIZATION/ORG_AND_RACI.md:61～68`：QA可用檔案系統／Shell／測試工具，Security可用檔案系統／Shell／資安工具；一般政策Codex只允DEVELOPER。
- `02_ORGANIZATION/prompts/QA_AGENT.md:11～15`、`SECURITY_AGENT.md:14,16,19`、`departments/QA_SECURITY.md:15,16,29`：作者／設計者不得自審，無硬證據不得PASS，B級doc PR同樣要作者隔離，明文禁Codex。
- `05_DELIVERY_AND_QUALITY/QUALITY_GATES.md:27～30`：GATE2只傳凍結規格、產出與實際測試日誌，不傳開發者辯解。
- SSOT正式main `06_engineering/development-workflow.md:86,97～100`：固定完整新Head COMMENT、PASS/FAIL與GATE2隔離；Head變動即失效；董事長精確Head核准、標準Merge且AI不合B級。§3.1的UNKNOWN維持及§4純文件適用範圍繼續有效。

**本輪使用者額外明文條件／授權**：依root轉達的本輪AB/A/A，先用現行合規角色；無可執行載體時允此工單Codex文件QA／Security限縮例外。Phase B同時要求「覆核須使用與原起草者真正隔離的執行環境及角色」；工具／環境不能提供真正隔離時維持BLOCKED、不得模擬獨立覆核。此為本輪條件，不解讀為公司永久禁止所有共享filesystem。

本支援代理與原代理仍用共享workspace且為Codex；本session可用工具未見可呼叫的既有非Codex QA／Security派審執行connector，亦無本固定Head的合規派審、真正隔離載體及實際正式覆核證據。不能因另建同型子代理、改角色名稱或此報告完成就啟用正式例外。這是**本session未能證明可執行通道**，不是宣稱公司沒有合規角色。公司制度允許的GM既有派工可行性與目前工具實際可派遣能力要分開記載。

## 7. 討論／覆核與Issue來源

重新讀到104共5則、103共6則、32共6則時間線項；三PR的原生reviews皆空、review threads皆空。單帳號COMMENT制度本來可成立正式覆核，所以「reviews空」本身不是缺陷；本案實際COMMENT也沒有新Head適用正式雙PASS或精確Head董事長核准。

- 104舊Head技評：`7703714310`、`7703720297`；綁 `b223bd5...`，不套新Head。
- 104新Head技評：[7705071381](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7705071381)、[7705075835](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7705075835)，皆明示NOT_FORMAL_GATE。
- 104最終報告：[7705133913](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7705133913)，BLOCKED_FORMAL_REVIEW，未冒正式PASS。
- 103最新QA／Security：[7702815253](https://github.com/xk2022/xplore-kaleidoscope/pull/103#issuecomment-7702815253)、[7702819598](https://github.com/xk2022/xplore-kaleidoscope/pull/103#issuecomment-7702819598)，完整Head `70b580...`均正式FAIL／WAITING_TOOL_ROLE_DECISION；讀回 `7702871339`保留。
- 32最新QA／Security：[7702824158](https://github.com/xk2022/company-brain-docs/pull/32#issuecomment-7702824158)、[7702828813](https://github.com/xk2022/company-brain-docs/pull/32#issuecomment-7702828813)，完整Head `fd7ea...`均正式FAIL；讀回 `7702875676`仍UNKNOWN。
- [Issue99](https://github.com/xk2022/xplore-kaleidoscope/issues/99) open，標籤卡關／專案主追蹤。正文仍為原103/32凍結描述；最新[7705085894](https://github.com/xk2022/xplore-kaleidoscope/issues/99#issuecomment-7705085894)明確以104精確Head及Tree補充當前139／0080狀態，糾正早先Master主狀態N/A，沒有假稱工程完成。前則 `7703702533`保留為歷史。

原始讀回詳 `dependency-sources/pr104*.json`、`pr103*.json`、`pr32*.json`、`issue99*.json`；每則完整body／URL及reviews／threads空集都有保存，不只摘要。

## 8. 實際缺口與限制

本次固定來源／遷移核對**未新增發現需要補正文的必要成果遺漏或真必要依賴缺口**。目前正式發布仍待：

1. 本輪明文要求的真正隔離執行載體、適用QA／Security角色與實際正式覆核；限縮工具例外授權不自動證明隔離成立。
2. 最終完整Head董事長核准、實際Required Checks及保護／有效有限補償證據、由有權人標準Merge與main遠端讀回。未合併不填正式生效。
3. brain自己的外部基線及更新後Head覆核維持獨立待辦；不以純引用身份補PASS，也不機械阻擋已無實際必要依賴的主庫正文。

產品工程、合法複用／分發、既有HIGH、Build／傳遞SCA、RMP／LeadFlow真實首驗、Registry／release／部署等原hold未被此來源查核解除。未重新驗全部163 URL的實際產品程式或runtime；本輪驗的是固定來源承接與責任分工。後續Base／Head改變時，本報告不可直接當新候選正式驗收。


<a id="bc-document-review-2026-12-14"></a>
## BC｜文件覆核載體治理與 PR104 限期控制（2026-12-14）

本節為最新管理指令的執行紀錄；前述 FINAL-REVIEW／探測失敗／NOT_RUN 均按其時間與當時條件保留，不能直接當成永久公司條文。董事長直接核准 B 長期治理優化與 C 本案限期文件覆核控制，來源為[管理指令轉錄](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7706240387)。轉錄者是執行者，並非董事長帳號簽署、正式 Reviewer 結果或最終 Head SHA 合併核准。

### 最小規範衝突與適用矩陣

| 項目 | 正式來源與原文依據 | 精準適用及本次處置 |
| --- | --- | --- |
| 獨立角色／非自審 | DOC0046 §1.3：「覆核角色與撰寫角色隔離、非自審」；brain QA_AGENT §紅線1：「不得覆核自己撰寫的 PR」；SECURITY_AGENT §紅線3：「不得審查自己參與設計之系統模組」 | 不可豁免。原起草者 `/root` 不作正式 Reviewer；QA／Security 各由未參與起草的新角色獨立判定。 |
| 上下文與任務隔離 | brain QUALITY_GATES §三：「凍結版 PRD 規格」「實際產出」「編譯測試日誌」，「不傳遞開發者的主觀辯解」 | 新任務不繼承起草對話；只傳凍結要求、實際固定來源、實測證據。不以起草者判定代替覆核。 |
| 可變受測工作區 | 本輪 BC Phase B／F：受測候選唯讀、不共用可變受測工作區、有可辨識獨立執行紀錄 | 只從 GitHub 完整 Commit SHA 讀取不可變 blob；覆核不得讀寫本地候選或修改受測檔。共享唯讀來源不等於共享可變候選。獨立對話本身不足以證明獨立。 |
| Docker／namespace／獨立 OS | 現行 DOC0046 §1.3、QA_AGENT／SECURITY_AGENT、QUALITY_GATES 無「所有純文件必須獨立 OS」條款；brain AI_SYSTEM_OPS §三要求「開發與測試指令僅限在隔離之本地或測試沙盒環境執行」 | 前輪額外執行環境條件與失敗探測是歷史事實，不擴張為純文件永久規範。本輪 C 允許符合條件的獨立 AI 任務／對話；不重新探測舊 Docker／namespace／sandbox，不執行產品開發／測試指令。 |
| Codex 禁限 | brain QA_AGENT §紅線5、SECURITY_AGENT §紅線8：「本角色禁用 Codex」；AI_SYSTEM_OPS §三僅 DEVELOPER 可用 | 永久政策不變；本案以董事長 AB 與本輪 BC／C 的直接、特定、限期工具例外為依據，不以尚未合併的長期 B 候選解禁。 |
| 管理裁示與候選效力 | brain CORPORATE_CHARTER：董事長為唯一最高決策者、具制度修改核准權；AUTHORITY_AND_APPROVAL：董事長保留干預權、規範「未合併前不得作為正式規則執行」 | C 是董事長直接限案執行授權，非 AI 草稿創設規則；B 仍另案候選，須依當時有效規範覆核／精確 Head 核准／合併／讀回才生效。C 不適用 B 治理 PR 本身，B 不驗收自身。 |
| 固定來源與正式輸出 | DOC0046 §1.3：完整 Head 首行 COMMENT、Head 改變失效；DOC0068：必要紀錄持久化 | 每位覆核者自行讀回 Base／Head／Tree、記實際代理識別、來源 blob／方法／Finding／範圍，自己提交正式 QA 或 SECURITY COMMENT。起草者不冒名代發、不偽造 Checks／Approved。 |
| 平台控制與正式發布 | DOC0046 §1.1 十三項、§1.3 精確 Head 董事長核准、§4.1 V9 L3／L4 | 全部保留。C 不是平台保護補償，不填 COMPENSATING_CONTROL_PASS；保護403／rulesets403／Required Checks 未知不能寫 PASS。文件雙覆核不等於產品 Security、CI、UAT／PROD或正式發布。 |

上述正式來源固定於 SSOT main `d29780231e9a497edd69f0d1bc73e33a69ed84bc`，brain main `3aaa89181347a59e90df83c40074af53b1327930`；DOC0046 路徑 `06_engineering/development-workflow.md`，brain 角色位於 `02_ORGANIZATION/prompts/`，其餘 Charter／QUALITY_GATES／AI_SYSTEM_OPS 依現行 brain 索引。此矩陣只判讀覆核載體，不修改組織權責、產品安全或既有工程授權。

### C｜本案例外登記與停止條件

| 欄位 | 登記內容 |
| --- | --- |
| 適用唯一範圍 | `xk2022/xplore-kaleidoscope`／PR104／XKS-2026-0009；最新固定 Head 及必要重測之純文件 QA、文件與架構 Security，無產品執行期驗收。 |
| 有效授權 | 本輪董事長 BC／C 直接指令，沿用已核 AB 工具例外；管理原文由執行者轉錄於上方連結，不是 pending B 條文、不等於最終 SHA 核准。 |
| 確切期限 | `2026-12-14T16:30:15Z` 起至 `2026-12-21T16:30:15Z` 止；以本輪首個 UTC 取樣作授權登記起點，不冒稱董事長訊息精確發出時間。七日、不自動續期。 |
| 責任人 | 本工單協調執行者 `/root` 管控範圍、來源與期限，沿既有 GM 派工職權；實際 QA／Security 各自負責獨立判定、Finding、正式留言及重測。 |
| 先行載體查核 | 公司規範已有 QA／Security 人員／角色；本 session 未暴露可派遣既有非 Codex 人員／遠端 runner 的執行工具。Codex Tasks 只有附件能力，不能虛構遠端 task。沿前次證據，不重探同一 Docker／namespace／sandbox。 |
| 本次載體 | 擬派兩個全新 `fork_turns=none` AI 任務，分別 QA、SECURITY；沒有參與本候選起草／修訂。只用 GitHub connector 讀固定完整 SHA；不得用 shell／filesystem／本地候選，不修改任何候選。實際任務識別、起訖、讀取與獨立判斷／留言連結由 PR104 保存。 |
| 透明限制 | collaboration 具有共享 filesystem 及可呼叫工具能力；未宣稱不同 OS、物理切除寫權或不存在寫入工具。隔離證據須顯示實際只讀 GitHub 不可變來源、無共享可變受測工作區、無起草對話繼承、各自獨立結論。任何一項不成立，不得 PASS。 |
| 結果形成 | 受測 Base／Head／Head Tree／候選 Merge Tree 以安全 Commit／Push 後遠端讀回的完整值固定於 PR104，避免自我引用 Commit。QA／Security 在該 Head 上各自出具範圍、方法、逐項結果、Finding／重測與適用限制；凍結本節時正式結果仍 NOT_RUN，不預填 PASS。 |
| 撤銷／失效 | 覆核完成、董事長撤銷、到期、超範圍、來源／角色／上下文隔離失效或共用可變受測 workspace，立即停止本例外；不自動展延。Head 改變先固定新來源再重審，舊留言失效；Base／Tree／規範改變重核受影響範圍及授權。 |
| 不適用 | 長期 B 治理 PR、其他工單／產品、程式／DB／外部整合實作、CI/CD、Registry、套件、Tag、release、部署、UAT／PROD、採購、合約、永久工具政策。 |

### B｜獨立長期治理候選與腦庫引用

長期修訂優先以另一 `doc/XKS-2026-0009-*` B 級 PR 更新 DOC0046 §1.3、AGENTS 最小索引、ADR 及決議索引，維持同一 Issue99／工單，不將戰略正文或139項 Catalog 混入治理規則。§1.1 十三項逐字保留、V9 L3／L4不降低，不建立額外 Gate／狀態機。B 自身須依當時有效正式規範或另有明確適用例外完成獨立覆核；本案 C 不覆蓋 B。候選尚未生效，不用來解鎖104或驗收自身。腦庫角色最小引用稿保留待辦，不遠端寫入；32仍非主庫必要引用依賴、外部 UNKNOWN，103仍待104正式發布與遠端成果完整性確認後另處理，不關不合。

### 本輪驗收、Finding 與交接

- 正式 QA 獨立核對：A/A/A/A及AB/A/A/BC、三階段、六底座／三庫、五產品線、命名遷移、Catalog139唯一與責任、103保留、原30衝突及後續修訂、metadata／索引／連結、ADR狀態、歷史、V2 Master／Golden Path、KPI／IP、固定來源、遠端全文與差異空白。
- 正式 Security 獨立核對：敏感資料、認證／授權／租戶隔離、既有產品hold、第三方候選、Registry／CI/CD／外部整合、SSO／資料共享、合約／IP／付費、UNKNOWN、三振／ADMIN七模組／DEC0012限界、改名另案，以及文件PASS不可延伸產品runtime。
- 每個 Finding 記唯一ID、文件段落、規範、實際證據、嚴重程度、修正建議、發布阻擋與重測；起草者修正、原獨立角色重測，Head改變重出正式結果，不抹除原失敗。
- 原 FR-EXEC-001 的前輪 BLOCKED_NOT_RUN 保留；本輪僅於實際獨立角色完成固定 Head 覆核後判定其新條件是否補足。FR-GOV-002 平台／保護／必要檢查缺證仍未解除；FR-BRAIN-003 為獨立引用待辦。此處不創設正式缺失等級或替實際 Reviewer 預判。
- 若載體仍不合規，正式 QA／Security 維持 NOT_RUN／BLOCKED；唯讀交接包使用本輪固定 SHA 的全部29文件、原始103固定來源對照、Main正式規範／角色、上述逐項要求、139 Catalog及差異／連結證據、例外授權／期限、Finding表。交給既有授權人員自行出具 COMMENT；停止重複探測，不由起草者代發 PASS。
- 最終 Base／Head／Tree、29檔全文讀回、實際覆核及 Finding 狀態由 PR104 最終報告與 Issue99 同步；凍結文件是執行前快照，動態結果以固定 Head 的正式留言為準。完成本輪後停止，不合main、不啟工程，新增現金NT$0。


### BC 實際獨立首輪與作者修正（受測7bebfab7；重測待新Head）

兩個真正新建、未起草且 `fork_turns=none` 的覆核任務已分別執行：`/root/bc_qa_independent`（QA）、`/root/bc_security_independent`（SECURITY）。它們只從 GitHub 完整 SHA 讀固定規範及29份候選全文，以各自記憶體作檢查、獨立 Finding／判定；未使用 shell／filesystem／本地可變候選、沒有候選修改。共享底層工具／filesystem能力仍存在，沒有宣稱物理OS或權限切除。此處是作者轉錄執行事實，不冒充獨立角色正式結果。

首輪固定 Head `7bebfab79afb459d6a3f6ccae7ceb32d0f2da276`／Tree `6a081d1612ad00bd5452cdd2ce5dd862ad5ef888`；Base `d29780231e9a497edd69f0d1bc73e33a69ed84bc`。QA本人 [FAIL正式COMMENT](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7706662953)，Security本人 [FAIL正式COMMENT](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7706691761)／[完整報告](https://github.com/xk2022/xplore-kaleidoscope/pull/104#pullrequestreview-6335159906)；均非APPROVED／原生Checks／董事長核准。正式結果及代理起訖／方法／每檔blob／負向案例以各角色原文為準，原FAIL永久保留。

| Finding | 角色／嚴重度／首輪證據 | 作者文件修正與尚未完成部分 |
| --- | --- | --- |
| QA104-001 | QA／Medium／DOC0066 v2.0 confirmed缺source，DOC0021 §1明定必填；原Base既有缺口不抵銷本候選完整metadata驗收 | 補真實DEC0008既有依據、DEC0013／14管理方向候選來源及效力界線；不偽造生效或工程核准。待原QA對新Head獨立重測，不由作者關Finding或宣告PASS。 |
| SEC104-001 | SECURITY／Medium／工單索引README存在公司規範禁止的客戶識別欄位，原Base亦有；不複述受限數值 | 本候選索引移除該欄位，保留客戶案名／原任務連結。最新Tree移除子項待原Security重測。main、原Base與可達Git歷史未改，整體Finding保持OPEN；不因舊資料或立追蹤而PASS。 |

Security引用 brain固定main `03_SKILLS/qa_security/owasp_security_audit.md` §2：違規資料須FAIL並要求清除Git歷史；`SECURITY_AGENT`不得自行批准風險例外。SSOT `00_governance/security-policy.md` §3要求停止並通報Owner、由管理者依事件程序處置，必要時清理歷史。DOC0046與本輪禁令禁止Force Push／刪除／改寫歷史，C只調整覆核載體，沒有資料事件處置例外。因此本輪不擅改main、原候選103／其他refs或Git歷史，不將來源連結／安全文件修正冒稱完整歷史清除；由Owner評估main與歷史殘留範圍、必要處置／影響／保全與驗證，再取得董事長明確資料事件授權。實際處置與獨立重測證據未完成前，Security整體FAIL／本案發布BLOCKED保留。

長期治理候選已另保存 [PR105](https://github.com/xk2022/xplore-kaleidoscope/pull/105)，固定Head `63842b22299fa0dd6926aaa30b31b676a5d39b05`／Tree `b83b533ecdf30d08857932e87486872f80bec4b0`、四文件、ADR0015；尚未正式覆核／生效，C不覆蓋105。§1.1與§4逐字保留及遠端讀回證據在105，腦庫最小引用交接稿也保存105評論、不推腦庫。104不必先合105，但若104正式發布後再整合105，須保留104對0046／索引的有效內容、處理版本與候選衝突，重新受影響覆核，不改寫歷史。

本次作者修正僅原29檔內文件，Catalog139及戰略不擴；受測新Head／Tree由Commit／Push後PR104固定，兩位原獨立角色須對新Head重新出具適用結果，舊FAIL不能改成新Head PASS。平台必要證據FR-GOV-002、最終Head董事長核准及既有工程／安全／法律／合約／發布hold仍保留。未合併main、不關103、不推腦庫、不工程，新增現金NT$0。


<a id="foundation-v2-phase234-20261215"></a>

## Foundation V2.0｜Phase 2～4 整合增量工程報告

> **最新輪次**：四庫完整必要工程保存見§15；§1～14保留各前輪固定紀錄、原文及其當時判定。

> **輪次範圍**：§1～12是前輪增量固定交付，原文保留；最新穩定化與DEV準備見本報告§13，未新建平行報告。

任務沿用 **XKS-2026-0009／[Issue #99](https://github.com/xk2022/xplore-kaleidoscope/issues/99)**。本文件是本輪唯一整合工程報告，既有Master仍由DOC0069／DOC0071等各自權威責任承接，沒有新立項、新Master、新Repo、Capability ID或平行Gate。

**本輪可安全完成的增量已實作、測試並本地提交；UPMS缺PG17 fixture造成的完整補驗阻擋已排除。遠端保存及正式獨立覆核仍BLOCKED；新Core直接替換UPMS實測不相容，既有HIGH與事件未解除，所以不能宣稱三庫已全面穩定或可開始命名遷移／Phase5。**

機讀基線與結果見[整合索引](../20_memory/02_TASKS/evidence/XKS-2026-0009/foundation-phase234-artifacts/summary.json)。原始命令、XML／結果、來源hash、失敗與有效重測及受控恢復方式收於本機交接包；未把本機資料冒充GitHub已保存。詳細附件是證據，不是其他正式報告或第二份Catalog。

### 1. 管理決策與治理落文

- **D01**：Phase1盤點管理結案；原個別工程／資安阻擋按實際結果分別處理。
- **D02**：303來源維持 **UNRECOVERED**；沿已核實原始碼、165／18來源增量推進，不再無理由阻住其他工程、不重建或混加歷史數字。
- **D03**：Core主線，Identity隔離PG17／補驗並行，Admin有限並行。Core／Identity破壞性契約整合沒有偷渡為已核准。
- **D04**：三庫基線穩定後、Golden Path前，全面命名另案執行；本輪不改任何Repository、Maven、Java Package或npm名稱。

公司開工與結束唯讀來源仍為 `7753f87504edbc6d2144185f21f23e4fb83d10b5`，Tree `d15127f9729d3463f77bcb52e59e7772760135e9`。company-brain-docs仍為 `3aaa89181347a59e90df83c40074af53b1327930`，沒有寫入。

既有DOC0069與XKS0009已形成最小更新候選，記Phase1結案、D01～D04與本輪真實結果；所有舊輪次、失敗、candidate／pending及工具禁限保留，不轉成confirmed、不假造董事長SHA核准。公司候選分支為 `doc/XKS-2026-0009-foundation-phase234`；公司main沒有合併。

### 2. 固定工程來源與持久化實況

| 庫 | 工作來源Base | 最終本地Head | Tree |
| --- | --- | --- | --- |
| xk-base | fae0903732a39b7275b1ad4b39cea6380ac732aa | f7d8316708397466e1ae82ec2c4b4de19cd51904 | 7ccbd53f47fa13bc1db5d4f3980e3ba89cfc797b |
| xk-upms | 3777a09afcfc3256813506c8b8aaa09b006eef86 | a7583c0aad07f79bba25ebabfb06a37b60ca35f1 | cc859a7cb2f879104ac7814779c28a79831ce6e9 |
| xk-adm | f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded | 528782c0c4c55668865c969ea2d9d4a543dec1ec | bbec815005b9baa32699cfe505fe92106fcd7fb4 |

| 庫 | 永久保留之本地工作分支 | DEV比較Base | 本機候選Merge Tree |
| --- | --- | --- | --- |
| Core | feat/XKS-2026-0009-core-incremental | fae0903732a39b7275b1ad4b39cea6380ac732aa | 7ccbd53f47fa13bc1db5d4f3980e3ba89cfc797b |
| Identity | fix/XKS-2026-0009-identity-verification | 87ecc19f200ea1bde366edf3680e0dd42cd63e8a | cc859a7cb2f879104ac7814779c28a79831ce6e9 |
| Admin | fix/XKS-2026-0009-admin-contract-hardening | f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded | bbec815005b9baa32699cfe505fe92106fcd7fb4 |

三庫工作樹tracked clean、Conventional Commits已完成；本機merge-tree均無衝突。Identity原受測source提交為 `0ae6fbc29d80908742dd5429481ed4b4e23522d3`，其後正常雙親合併origin/dev至原工作枝，父提交為0ae6fbc與87ecc19。只整合AGENTS／README及dev原有架構稿，176執行輸入、production／POM／V1／JAR逐blob不變；最新Head重核18項通過，沒有無理由重跑未受影響176。

**三庫及公司候選均未Push、未建立PR，PR URL目前不存在，不能提供虛假連結；DEV與公司main均未Merge。** 具體原因是DOC0046 §3.1外部整合安全基線缺證，非沒有保存授權。已準備本機增量Git bundles、patch、公司候選及必要證據恢復包，作為阻擋期間的最小替代保存；它不等於GitHub遠端持久化。

### 3. Phase2 Core：實際完成與保留

原 **8個Maven模組**保留，groupId／artifact名稱與版本不改；未新增空模組。

| 原模組／Catalog | 本輪具體增量與驗證 | 尚未延伸宣稱的責任 |
| --- | --- | --- |
| BOM／SFC-0008 | UPMS版本改為明確獨立屬性，解除由Core project.version隱式綁定；pgJDBC管理值從42.7.10調至官方42.7.15；保留版本policy測試 | 不代表目標UPMS三個artifact已實作／採用；42.7.15仍有shaded HIGH |
| Contract／SFC-0001 | 保留SUCCESS／原0-based及C04防線，新增Clock注入與明確LegacyEnvelope／LegacyPage邊界；safe-integer、頁數、flags／count及合法arrays檢查 | 不把顯式相容DTO當原Java ABI的drop-in替代 |
| Web／SFC-0002 | strict legacy wire adapter；選配Auto-configuration的off／missing／host override實測，不改host安全鏈或自動Migration | 舊MVC／Exception／MethodOverride等runtime行為未全面沿用 |
| Persistence／SFC-0003 | audit fields、時鐘／actor邊界、host transaction probe與fail-closed守衛 | 不是已完成JPA／資料庫交易裝配或客戶schema |
| Database TLS／SFC-0004 | 明確JDBC URL／RSA>=3072或P256/P384憑證policy、PG17／TLS1.3連線觀察；真PG Consumer正反例 | 不從pg_stat_ssl冒認實際SCRAM機制或任意peer cert綁定 |
| Security／SFC-0005 | DNS-free IP literal／trusted-proxy CIDR邊界，拒模糊IPv4／embedded IPv4及不可信forwarded資料 | 不是Identity認證服務或所有安全鏈完成 |
| PII／SFC-0006 | allowlist structured redaction、SensitiveValue、拒受限識別欄名／credential值與任意toString洩漏 | 不保證主觀allowlist就是匿名化，host仍須守資料分類 |
| Audit／SFC-0007 | append-only sink SPI、交易前置守衛、失敗傳遞、敏感reference的拒絕／遮蔽 | 不宣稱已做真DB不可竄改或DBA不可變稽核 |

Test Support **SFC-0042**只補實際producer／packaged consumer與fixture缺口；Validation **SFC-0009**沿既有C04及legacy schema／range守衛，不建立新框架；Time **SFC-0010**解決真實Clock注入需求；Crypto **SFC-0012**僅採標準JCA憑證檢查，沒有自創加密或新增通用Crypto artifact。

#### 65、歷史106及108的差異

歷史106的原XML已恢復：受測Commit `d2fcc83938590ca5ccd1331952781a8dbee4c1c8`、Tree `659fbb61445ab4142b0290603f3f06e83e4e86d1`，來源是保存分支3ba2923b之phase3封存。phase4同9 suite為108，保留原106 IDs，再加兩個required non-auth cookie正／負向案例（有cookie成功、缺cookie安全400）；不是任意把106更正成108。

Phase1的65是新版Contract／BOM／namespace／ArchUnit範圍，與歷史完整runtime測試不是同一母集合。本輪142亦不能抵充原runtime能力。**歷史有83項Web runtime行為在新Core尚無完整等價實作／驗收，這是真實能力保留缺口，不能宣稱無退化或V2已完整等價。** 舊來源與測試保留；沒有違反dev AGENTS把整棵舊SM樹搬回，也沒有重寫後刪除舊證據。

### 4. Phase3 Identity：PG17 fixture及完整補驗

從已核實完整來源推進，不從docs-only dev重建工程。production Java、POM、V1、LICENSE／NOTICE沒有修改；只修測試／fixture已證實缺陷與必要文件。

- 既有Flyway helper原先組URL會丟TLS query；現保留經核准的verify-full／channelBinding選項。
- test-only DB切換原先lastIndexOf／replaceAll可能丟query或誤改CA路徑；新增local fixture URL support，限定loopback／合法測試DB／既有TLS query，不允API override改成明文。
- native fixture剔除ambient PGHOSTADDR／PGSERVICE等污染，private/evidence不可互含、秘密權限／marker檢查、只停自有PID。
- 官方PostgreSQL **17.12** source SHA256 `9cf136a703d8ee2f83465c43be4e9e8e7930c82b0bfba13be7e2537be769ac55`核對後，在使用者目錄編譯；沒有系統服務、Docker重探、外部DB或客戶資料。
- 真fixture採loopback、RSA3072＋SAN、TLS1.3、hostssl SCRAM、拒明文，migration／runtime／admin分離；各context全新DB。原V1 SHA256 `d494264bf36c554344d2e36edb3fda89ec73741c2dc868d14ac1704a26828a40`未改。
- 最後實讀runtime非superuser／無BYPASSRLS／擁有domain tables=0／無schema create／無maintenance；audit select／insert允許，update／delete／truncate拒絕。
- 最終BOOT JAR SHA256仍為 `c22c0c4724c6c99c0ec8ab28bee7da8226ffc8eadbed553e3fc27ea5fd45ef70`，與歷史production JAR逐byte相同。固定legacy BASE JAR `6a662afc02eab988eb050e9d5b24e9022b91451ec1c6b1144a28737ee18920f6`及前輪89項通過證據保留，沒有把前輪89冒稱本輪重跑。

本輪完整 **clean verify＋dependency:tree exit0，176 JUnit＝原165＋11新fixture安全回歸，0 failure/error/skip**；另 **18／18 source/JAR checks、5項Python fixture回歸、真HTTPS client 5 distinct cases／15 child invocations、component3與strict TypeScript**通過。15是不同角色執行次數，不是15個新distinct cases。

原50初始化錯誤的fixture原因已排除；原50、首輪175全功能通過但離線repackage缺cache退出失敗、fixture01觀測格式誤判均保留。補原版本plugin依賴後以fresh03完成有效重測，沒有降版、skip、假DB或覆寫失敗。

RLS實讀仍為 **enabled=0／FORCE=0**，未完成選配Tenant的完整17項RLS／RMP實戰；應用層Tenant負例通過不等於資料庫強制隔離完成。JDBC HIGH、法律／分發與303來源缺證仍保留。

### 5. Phase4 Admin：有限修復與原GUI補驗

保留Starter、package／lock／版本及原API wire，沒有新套件或Admin Backend。

1. 真反例證明raw TAB／LF／CR會被WHATWG URL正規化移除，造成配置API前綴逃逸。現拒raw與decoded C0／DEL，不以關Lint規則迴避。
2. 舊UserPage只檢shape，可能接受與固定legacy PageResult不一致的安全整數、頁碼、count／flags。現抽成pure TypeScript `isPageResult<T>`並由UserPage重用，依實際legacy constructor驗七欄／1-based，不偷接新Core wire。
3. 原13項紅燈與一次Lint失敗保留；修後 **125 unit＝原98逐case保留＋27新回歸**，typecheck／lint／build與原8 default browser全部通過。
4. 原3項真auth browser亦在固定528782c完成：3通過、0 skipped／unexpected／flaky。使用既有BootstrapCommand與正常HTTPS owner API／Step-up建立新合成runtime fixture；無SQL業務變更、無新增特權HTTP route。**原外部helper未恢復，本輪是新可追溯fixture，不冒稱歷史原件。**

這3項涵蓋精確leaf pin及錯key拒絕、HTTPS登入／CRUD／CSRF／Refresh／撤權／Session失效／Tenant／Logout；只證明ADM＋固定UPMS BOOT＋legacy BASE範圍，不是新Core已runtime替換或Phase5 PASS。

原九個npm責任已逐項評估：tsconfig、eslint-config、design-tokens、api-client、auth-session、rbac、ui、admin-shell、i18n。只有真實依賴、public API、exports／types／styles／peer及乾淨宿主驗收成立後才抽離；目前仍private Vite app，不造空包、不publish。九套件不等於ADMIN九頂層責任，核心3＋擴充4上限保留。

### 6. 本輪驗證矩陣

| 範圍 | 本輪真實結果 | 不可延伸的聲明 |
| --- | --- | --- |
| Core完整reactor | 142／0 failure/error/skip | 非83舊Web行為已全面實現 |
| 實際舊JAR producer→新Contract/Web JAR consumer | 7項通過，plain Java、無Spring classpath | 非UPMS binary drop-in |
| Core對PG17 Consumer | 7項混合policy／certificate／real JDBC檢查通過，其中4項真JDBC正／負向 | 不證明獨立協商SCRAM機制、PG18或Ed25519 server握手 |
| Identity完整Maven | 176／0 failure/error/skip，verify exit0 | 非Security／RLS／發布PASS |
| Identity真封裝 | 18／18，新Head文件整合後重核仍通過 | 不消除HIGH／法律hold |
| Identity Python／client | 5 fixture回歸、5 distinct live×3角色＝15 invocations、component3、strictTS通過 | 不混加成303或完整Phase5 |
| Admin unit／工具鏈 | 125、typecheck／lint／build通過 | 非九library完成 |
| Admin browser | 8 default＋3真auth，均通過 | 非客戶UAT、遠端CI或新Core全鏈整合 |
| 原始失敗／同儕finding | 原失敗保留；3個Core Medium反例由作者修正，固定source13項限定重核 | 非公司正式QA／Security／ARCHITECT或Gate2 PASS |

Core真TLS Consumer實際驗PG17／TLS1.3／低權runtime角色，並由driver拒錯CA、錯hostname及server拒明文；另有URL／憑證policy正反例。JDBC本身不能取代peer-cert／SCRAM機制的完整獨立證明，限制已保存。

自有fixture／preview測試完成後已收尾；PG03依marker停止並保留資料、env／key保持0600、private目錄0700。19443收尾前已為zombie，未對不明或他人PID送signal，不偽造停止歸因；指定IPv4／IPv6的15432、19443、19444、19445結束探測均無listener。沒有正式部署或接觸客戶資料庫。

### 7. 供應鏈、安全與授權核對

#### 公開資料本機比對

自動審核拒絕將含內部GAV的OSV querybatch送往第三方，因本輪沒有明確授權匯出私有相依中繼資料；**該請求未執行**，沒有透過其他途徑外送同一資料。

替代方式是只GET公開完整Maven公告dump，再在本機用Maven ComparableVersion比對，不傳送私有座標。公開dump7354份、SHA256 `03dfb26472eaf15ece51bbc74ea6180b5c4b6b89771aacbbf64f581f737cc5d9`、Last-Modified為2026-12-13T22:33:34Z。Core實際解析圖＋UPMS解析圖及實體nested/shaded庫共 **147 identity**，本機比對仍命中：

| 實體元件 | 公告 | 判定 |
| --- | --- | --- |
| com.ongres.scram:scram-client:3.2 | GHSA-p9jg-fcr6-3mhf／CVE-2026-53712 | HIGH保留 |
| com.ongres.scram:scram-common:3.2 | 同一公告 | HIGH保留，不算另一事件 |

本次無未支援range判讀；但公開dump時間、任意去標記shaded code、JDK／OS／container／plugin、未知漏洞及private first-party code仍不由此認證。這不是全binary／正式Security PASS。

官方Maven metadata於本輪讀回latest／release仍42.7.15。它已修driver caller guard，不等於已替換內嵌SCRAM3.2；另加外部3.3 dependency不能自稱取代relocated元件。不得採未核准PoC driver、改JAR或接受剩餘風險。

#### 授權metadata

本機盤點含155 Maven列（147既有identity加project roots）及366 npm name-version／1 ADM root，共522列；24列POM license繼承、150列實體JAR證據；8列public POM license仍未完整解析。lock-only optional／平台包與實際安裝、runtime採用分列。

新Core的9份POM／產物與ADM root存在LICENSE／NOTICE metadata缺口，不能套用舊BASE或第三方套件授權。UPMS／legacy BASE自訂內研LicenseRef限制、BouncyCastle原name-only metadata失敗及技術derived證據保留；未擅選dual license、授予新權利或宣稱法律／外部分發完成。

### 8. Core／Identity／Admin相容矩陣

| 組合 | 證據與結論 |
| --- | --- |
| 固定legacy BASE＋UPMS本輪source | 176／18通過；production JAR逐byte歷史同 |
| 上述UPMS＋ADM528782c | 15 live child invocations、component3、strictTS與3真auth browser通過 |
| 新Core原生Contract | 自身142範圍通過；SUCCESS、semantic／Problem、0-based五欄等與legacy不同 |
| 舊JAR實際JSON→新顯式legacy adapter | 7項實際producer／packaged consumer回放通過；只是明確wire邊界 |
| 新Core直接替換UPMS legacy依賴 | **實際INCOMPATIBLE**：compiled StatusController拋 `NoSuchMethodError ApiResponse.success(Object,Clock)`；27個production Java對新Core編譯亦失敗 |
| 新Core原生wire→現有ADM legacy validator | 存在已知success／error／page衝突；未宣稱直接runtime相容，不修改Consumer硬接 |
| Tenant／Resource Scope | 既有app層權限／租戶負例有證據；DB RLS＝0／0，完整選配17項未驗收 |
| Maven／npm封裝 | Core庫內版本統一、跨庫改明確版本屬性；UPMS仍monolith、ADM仍app，不能聲稱3／9目標封裝已完成 |

沒有為求整合PASS改成功碼、分頁索引／字段、JWT／Refresh、資料隔離或既有客戶產品。新的Core不能與legacy同FQCN衝突來源在未驗證classpath中混用。

### 9. 能力ID、基線穩定與命名準備

權威Catalog仍是DOC0080、139唯一ID、blob `95c9d557c18b6fa3620aec5d33204b7b7be73519`，未增刪修改，不在本報告複製完整目錄。

- Core新增／修改責任：SFC-0001～0009、SFC-0010、SFC-0012、SFC-0042，依上文逐項限定；沒有新generic Crypto／Event／Workflow能力。
- Identity修復：SFC-0004、SFC-0018、SFC-0042；保留SFC-0080～0085、0088、0089、0138既有來源。修test fixture不等於新增production Identity功能。
- Admin修復：SFC-0093／0094；保留SFC-0090～0092、0095～0097與原Starter。
- 三振、DEC0012限縮範圍、ADMIN七頂層責任、單租戶優先及產品獨立部署不變，不把三個repo當三個產品重用證據。

| 庫 | 本輪到達的穩定範圍 | 命名／全面遷移準備 |
| --- | --- | --- |
| Core | 八模組實質增量及本機測試、顯式legacy wire邊界 | 舊83 runtime缺口、直接ABI不相容、宿主交易／儲存裝配與授權metadata待處理 |
| Identity | legacy基線已可重現完整176／18；PG fixture可重建 | 最新Core替換、shaded HIGH、選配RLS與目標3 artifact未完成 |
| Admin | 固定legacy上下游下125／8／3可重現；有限缺陷已修 | 九套件／雙宿主pack、上游新wire及授權metadata待處理 |
| 三庫整體 | 有可追溯增量候選與真實Consumer差異 | **尚未具備啟動全面命名遷移的整體條件** |

### 10. 未解除阻擋、責任與最小補救

| 阻擋／缺口 | 適用範圍 | 既有責任角色與最小補救 |
| --- | --- | --- |
| SEC104-001 Medium／OPEN、原Security FAIL | 原事件、歷史風險與適用發布 | 事件Owner／合規Security完成法律、合約、歷史暴露與處置，不由本輪風險接受或結案 |
| SEC106-PLATFORM-001／Required Checks、保護缺證 | 適用正式覆核／整合／發布 | Repo管理者提供原生設定或有效範圍證據；403不當不存在，106限案控制不移用 |
| 四庫外部安全基線UNKNOWN | 本次feat/fix/doc Push、PR及副作用判定 | GM／已授權管理者提供DOC0046 §3.1涵蓋Actions、hooks／Apps、部署、Agent／Autofix、DB Preview／Migration及billing的有效未變更基線 |
| 正式QA／Security未執行 | 三庫最新完整Head及公司B級候選 | GM派現有合規獨立覆核角色；Codex禁限未解除，技術同儕不冒角色PASS，不續C／106例外 |
| Core直接替換／83舊runtime差異 | 新Core導入Identity／Admin | CTO／架構與權責人凍結source／ABI／wire版本策略及合法舊來源採用方式，再以真Consumer收斂；不刪舊測試或全面重寫 |
| SCRAM3.2 HIGH | 實際UPMS內嵌元件及適用整合／發布 | Security／依賴Owner確認完整官方修補或另案正式控制，候選本機功能通過不解除 |
| 授權、IP、LICENSE metadata缺口 | source複用／分發／封裝 | 有權Owner完成實際權利與NOTICE／license政策；不由AI補法審PASS |
| RLS17項／九npm封裝未完成 | 選配Tenant／可交付SDK | 沿既有Master安排明定後續增量，不把原GUI或app build替代 |
| 303來源UNRECOVERED | 歷史聲明核證 | 原持有人提供原run／Commit／XML及口徑；D02已允其他工程繼續，不再以此全面停工 |

本輪沒有自動接受任何剩餘風險。正式QA／Security為NOT_RUN，保留原FAIL；來源／法律／發布hold均分別適用，沒有以一個局部PASS抹掉另一個阻擋。

### 11. 保存、交接與回復

依[DOC0046 §3.1](https://github.com/xk2022/xplore-kaleidoscope/blob/7753f87504edbc6d2144185f21f23e4fb83d10b5/06_engineering/development-workflow.md#31-逐-repository-一次性遠端安全管理基線)，已有效未變基線可沿用，但三庫及公司庫的外部hooks／Apps／部署／Agent／DB／billing紀錄仍含UNKNOWN。原生Workflow範圍只能證明部分條件；公司既有Render／Cursor queued/null suites也不能推無副作用。管理補證要求已在工程持續期間提出，尚未取得完整證據。

因此沒有以GitData或PR繞同一阻擋、沒有Push／PR／DEV Merge／Issue寫入，也沒有自行合併公司main。Issue99與Master的真實結果已準備在本候選，遠端狀態未冒稱已同步。

交接包包含三庫及公司候選之增量Git bundles／patch、此唯一報告、機讀索引、必要來源／測試／安全／失敗與重測證據、無秘密的本輪fixture程式模板。排除runtime env／state、密碼、key、DB、node_modules／Maven cache、完整歷史重複快照及非必要原始dump。它是可下載的本機恢復交付，不取代應有GitHub保存；取得安全基線後再按原授權受控保存及遠端全文／SHA／Tree讀回。

恢復須在相應既有repo以清冊Base為前置，先verify bundle／固定ref／Tree與working tree，不覆蓋未提交工作、不Force Push、不Rebase或刪分支。回復工程時另用受控修正／revert PR，保留本輪失敗與來源；不以回復移除既有去敏化或接受HIGH。

### 12. 下一階段順序與停止點

1. 先補安全保存與正式獨立覆核前提，依精確Head做適用覆核；安全條件未成立不自行DEV Merge。
2. 對Core舊runtime保留及新舊API／ABI／page／error版本策略作具體增量決策，解決直接替換差異，並保留現有legacy Consumer。
3. 完成適用依賴／IP與安全控制、選配RLS及原九套件真pack／雙宿主等明定出口，形成三庫可重現且可整合的穩定基線。
4. 再依D04另案核准全面Repository／Maven／Java／npm命名遷移，保留舊ref、相容窗口與獨立版本；沒有因本輪完成自動啟動。
5. 命名遷移與其Consumer驗收完成、再取得Phase5授權，才啟Golden Path。Registry、Tag、release、CI/CD、發布、部署與採購仍各自授權。

本輪工程停止於此：沒有新Repo、改名、正式Tag、Registry啟用、套件發布、release、部署或採購；新增現金NT$0，未將無法量測的Token／監督工時冒充實績。

<a id="foundation-v2-stabilization-20261215"></a>

### 13. Phase 2～4 穩定化與 DEV 整合準備（2026-12-15 延續輪）

本節更新同一份整合報告，沿用Issue99／XKS-2026-0009、D01～D04及139項Catalog，不另立項或新增能力。前述§1～12保留為前輪固定交付；**本輪最新工程狀態以本節及整合索引的`stabilization`欄為準**。本輪只處理相容、資安、保存與DEV準備，沒有把新功能或正式發布混入。

#### 13.1 恢復、來源與最終候選

優先沿用原工作樹，沒有重新建工程或覆蓋成果。原恢復包679506 bytes、SHA256 `4b1c0caa4b6d5d0bf317c1ceb0c051766cb922514516fb5ec1beff4474f53e04`、164個manifest檔案及四個incremental bundles／patch均逐byte核對；所有Base prerequisites、Head、Tree、分支與原測試證據一致。沒有執行import／patch／restore，也不把原包冒稱含本輪新提交。

| 庫 | 延續來源Head | 最新本機Head | 最新Tree／對dev候選Merge Tree |
| --- | --- | --- | --- |
| Core | f7d8316708397466e1ae82ec2c4b4de19cd51904 | 4aa822d70f64b8a047015981ec00ad03ddb71f1c | 94e7cc6836cc799b45cbb24948be393bd8a8a848 |
| Identity | a7583c0aad07f79bba25ebabfb06a37b60ca35f1 | a7583c0aad07f79bba25ebabfb06a37b60ca35f1 | cc859a7cb2f879104ac7814779c28a79831ce6e9 |
| Admin | 528782c0c4c55668865c969ea2d9d4a543dec1ec | 528782c0c4c55668865c969ea2d9d4a543dec1ec | bbec815005b9baa32699cfe505fe92106fcd7fb4 |

三庫沿用原工作分支，dev比較Base仍分別為`fae0903732a39b7275b1ad4b39cea6380ac732aa`、`87ecc19f200ea1bde366edf3680e0dd42cd63e8a`、`f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded`。公司main仍`7753f87504edbc6d2144185f21f23e4fb83d10b5`／Tree `d15127f9729d3463f77bcb52e59e7772760135e9`，本機從前輪公司候選`cd89d92ca1fd4f61b348fd07acd9c3cc963935a7`繼續普通提交。公司候選完整Head／Tree以本輪外部恢復清冊及交付紀錄固定，避免文件自指hash。

三庫**未Push／PR／DEV Merge**；公司文件亦未Push或合併main，PR URL不存在。未保存成果明記ENGINEERING_PERSISTENCE_BLOCKED，不能稱已完成GitHub持久化。

#### 13.2 相容性：已修復的最小相依問題

已在固定來源重新觀察舊binary在legacy-first回`0000`，直接換新Contract則`NoSuchMethodError`；27份UPMS production Java直接對新Core編譯也失敗。額外以**兩種classpath順序**證實：legacy-first只滿足舊Consumer，新Core原生Consumer失敗；native-first反之。不能以排列兩個同FQCN JAR偷偷解除問題。

新舊差異涵蓋成功碼`0000`／`SUCCESS`、同名ApiResponse constructor／factory ABI、1-based七欄／0-based新分頁、Edddd／semantic／Problem、Dictionary、Spring optional裝配、Web錯誤／Method Override及host security責任。Persistence／Audit仍為宿主交易與儲存組裝責任，不會靠換Contract自動完成。**既有strict契約未改，直接替換受影響項依本輪指令停止，待架構／來源Owner的版本及相容策略決策。** 沒有搬入AGENTS禁止的舊SM實作或片段。

可安全修正的實際缺陷是Security、Persistence、PII三POM含未使用的compile→新Contract相依；其production／test source及bytecode均未引用，r9只是允許上限、非強制相依。移除三條邊後：

- production Java全部不變；保留原八模組，無API、Wire、Security chain、DB schema或版本名稱修改。
- 真Maven解析證明五模組（TLS、Security、PII、Persistence、Audit）不再傳遞新Contract，與legacy完整JAR共存的duplicate FQCN由3降為0。
- 全reactor142項／19 suites、0 failure/error/skip；原142 case IDs完整保留。
- 27份實際UPMS原碼對共存classpath編譯exit0、舊StatusController binary回`0000`，7項packaged Consumer檢查通過。
- 新增的兩個本機Consumer回歸檔只保護這個共存邊界，沒有新增Artifact或把臨時descriptor／本機SNAPSHOT宣稱正式依賴。

這是**保留legacy Contract／Web的選擇性共存**，不是新Contract／Web的直接替換或全面等價。

#### 13.3 原83項及額外2項：逐案實驗結果

原83唯一case IDs逐項綁定phase3原XML、Git blob、原測試方法及斷言；其中29項是filter單元案例，沒有冒稱全是full-stack。phase4新增兩項required-cookie正／負例另列，未被83口徑遺漏。56個唯一方法body及外置10份test Java均對原保存來源核實；沒有改測試、skip或把舊原始碼搬入dev。

| 真實受測組合 | 原83 | 額外2 Cookie | 合計85 |
| --- | --- | --- | --- |
| 保存後期實作`8a8d6fb6…`＋本輪五Core JAR | 83 PASS | 2 PASS | 85 PASS／0 failure/error/skip |
| UPMS實際legacy `594adfc9…`＋本輪五Core JAR | 72 PASS／11 FAIL | 1 PASS／1 FAIL | 73 PASS／12 FAIL／0 error/skip |
| 相同實際legacy，不含五Core JAR的獨立控制組 | 同上 | 同上 | 85逐case結果完全相同 |

12項既有缺口以STAB-WEB-01～12登記在同任務證據：8項安全錯誤／驗證語意（例如缺必要參數／header／非認證cookie回500、return validation誤回400、應有safe field map卻null），4項選配依賴缺失的裝配條件（1項類別過濾、3項實體classpath缺失）。這些是實際差異，未將其接受為合規；也沒有證據可歸因本輪五JAR新增退化。舊來源／JAR保持唯讀，正式Security分級與處置仍待適用角色。

**新Core Web直接等價驗收仍BLOCKED**：缺舊API導致原測試編譯未通過、實際執行0，不記PASS。保存後期85通過不代表目前UPMS已採用該實作；UPMS完整176通過也不能抹掉這12項。逐案矩陣、原失敗／控制組／有效重測及來源責任在整合索引連結的必要證據中保留。

#### 13.4 SCRAM HIGH：官方路徑與實體查核

實體路徑為UPMS BOOT內pgJDBC `42.7.15`之relocated SCRAM client/common `3.2`，同一`GHSA-p9jg-fcr6-3mhf`／`CVE-2026-53712`、兩個元件，並非兩次事件。SBOM127個宣告component以實體nested／shaded補查；只看POM無法識別此問題。

本輪查官方release、Central目錄／metadata、固定官方source與實體JAR：42.7.15未發布unshaded runtime classifier，實體仍3.2；SCRAM3.3修公告，但3.4另修3.3預計算key／OID問題。即使公開API相容，外加3.4依賴也不能覆蓋已relocate的3.2。官方source cache與精確Git blob差一尾LF者，已分別保存原cache及精確blob核對證據，未冒稱逐byte相同。

官方backport42.5.7／42.2.30的PBKDF2上限修補已對實體bytecode確認，沒有把舊公告range命中誤判為已證實未修；但兩者均缺`PGProperty.CHANNEL_BINDING`且實體使用`ChannelBinding.NO`，不符合本案require／42.7.x政策，因此不作drop-in降版。未自行重打包vendor、修改官方座標既有bytes或採用未驗收driver。

42.7.15 caller對require／PLUS的fail-closed guards與目前verify-full／channelBinding=require只是已確認的情境防線，**不等於HIGH解除**；未實驗Ed25519／unsupported-algorithm server握手，不宣稱已證實當前發生降級或完成產品安全驗收。

公開Maven dump沿用原有效快照，在本機對本輪固定8張Core解析圖、UPMS解析圖及實體JAR重新比對147 identities：仍兩元件HIGH、unsupported range 0，沒有隱藏／排除finding，私有metadata網路請求0。首輪因clean後graph改在green-01而完整性守衛中止的失敗亦保留；改用固定實際8圖後才完成。沒有重送前輪被拒的私有GAV外部查詢。

最小方案是待官方符合政策且已含安全SCRAM的42.7.x，再完整回歸；若需modified-vendor組裝，必須另案明確核准、來源／版本／授權／hash與全回歸，**本輪未採用或接受剩餘風險**。

#### 13.5 本輪回歸、載體與停止收尾

| 範圍 | 本輪實際結果 | 適用限制 |
| --- | --- | --- |
| Core | 142、27 UPMS source編譯、7共存Consumer、7 PG/TLS混合檢查通過 | 不等於Web全面等價／新Contract採用 |
| Identity PG17完整 | 176／0 failure/error/skip、18封裝、Python5、component3、strictTS、5 distinct live×3角色＝15 invocations、native TLS4通過 | 原POM／production／V1不變，BOOT仍c22c0c…；303未恢復、RLS/FORCE仍0 |
| Admin受影響E2E | 原auth3全部通過，0 failure/skip/flaky，configured production build exit0 | 固定528＋UPMS c22c／legacy6a＋Core4aa五JAR；不是新Contract／Web或Phase5 |
| Admin未受影響部分 | 13 source/config blobs未變，前輪125／default8及工具鏈證據沿用 | 明記保留，不冒稱本輪重跑 |

本輪GUI採新PG17 fixture專用合成DB、原BootstrapCommand與正常owner HTTPS API，未改production route或SQL業務資料；外部PropertiesLauncher在delegate原UPMS main前，逐一核9類唯一資源／classbytes hash及legacy`0000`，涵蓋五模組、legacy Contract／Page／Web及原UPMS application。未載入新Contract／Web。

測試載體原始失敗均保留：字串自檢被legacy物件／陣列／null約束正確拒絕，改Map後先真JAR provenance-only核對；另一次backend於parent exec結束後觀察為zombie，首輪browser為1 PASS／1 FAIL／1 SKIP（control URLError）。Owner以相同固定組合／合成DB、獨立process session重啟後，原auth3有效重測全過，未改client契約求PASS。三項技術peer finding（ambient override、固定class清冊、state來源混綁）由作者修正，原失敗與獨立限定重核分列；這不是正式QA／Security。

模板僅供另核新private0700目錄之固定fixture；**不能將本次新PID的session證據延伸為任意live-PID重用安全性**。本輪停止前已逐完整argv／UID／getsid核對自有backend35004後只SIGTERM該PID；Identity以ownership marker停本輪PG，資料保留、秘密0600、舊fixture未動。沒有將runtime env／state、密碼、key、DB或秘密derived hash帶進一般報告／Git。

#### 13.6 四庫保存與 DEV：分開判定

本輪重新唯讀讀回公司／brain main、三庫dev／main、7份政策、Issue99既有11則留言及適用管理證據，來源未變；沒有重探已知403／400 API，也沒有新有效基線或例外恢復。已確認workflow blob未變這一部分事實可沿用，不能由此推斷hooks／Apps／Agent／DB／billing皆不存在。

| Repository | 工作分支安全保存 | DEV／公司文件合併 |
| --- | --- | --- |
| xk-base | BLOCKED：缺§3.1實際feat Push／PR事件外部副作用管理證據 | BLOCKED：正式獨立覆核、平台條件未成立；直接Contract／Web仍有適用缺口 |
| xk-upms | BLOCKED：缺實際fix Push／PR事件同類管理證據 | BLOCKED：正式獨立覆核／平台與HIGH、契約缺口適用性未判定 |
| xk-adm | BLOCKED：缺實際fix Push／PR事件同類管理證據 | BLOCKED：正式獨立覆核／平台與上游適用條件未成立 |
| xplore-kaleidoscope | BLOCKED：缺實際doc Push／PR事件同類管理證據 | B級候選，不自行合併；另需精確Head有效覆核及董事長核准 |

**安全保存不先要求正式雙PASS，也不因release-only hold一律禁止**；本輪保存阻擋是具體§3.1缺證。正式DEV則仍須全部適用L0～L2／Consumer、獨立覆核、固定Base／Head／候選Tree、實際Required Checks及適用保護／有效補償，不能用安全保存成功取代。

逐庫最小補件已入既有機讀矩陣：Repository管理者／實際integration Owner提供有效未變基線連結，或Push／PR ref與事件對應的hooks、Apps、部署、Agent／Autofix、DB Preview／Migration、billing／超額控制，含確認人、時間、範圍與失效條件；GM協調核對。設定頁為各repo的`settings/actions`、`settings/hooks`、`settings/installations`；DEV另核`settings/branches`與`settings/rules`。不要傳送Secret實值、Token或新增權限。

現行QA／SECURITY角色仍明文禁止Codex、沒有新合規載體或例外證據；本輪技術peer不冒正式角色，**formal QA／Security NOT_RUN，DEV Merge NOT_RUN**。沒有把停止的C／106例外恢復，也沒有把公司文件合併解除SEC104、平台UNKNOWN、HIGH或法律hold。

#### 13.7 最小決策與交接

1. Repo管理者／integration Owner補上述逐庫有效事件基線；證據成立後，依已授權安全保存，不再重問一般Push權限。缺證前不強推、不用GitData或留言繞過。
2. GM安排現行合規獨立QA／Security，對固定最新Head／候選Tree出具實際結果。手工交接採同清冊唯讀來源，未驗項仍NOT_RUN；不新增帳號、Token、App或永久工具政策。
3. CTO／來源與權利Owner決定Contract／Web版本／相容與合法舊來源採用方式；短期已驗證五模組共存可保留，但不能代替原83全面等價。12既有缺口須按實際案例修復及重測，不能僅重分類或降低標準。
4. 依賴／Security Owner處理官方安全driver或另案vendor方案；Owner法律／分發、RLS等責任與SEC104-001 Medium／OPEN分別維持。303來源仍UNRECOVERED，不擴大停住其他獨立工程。

本輪必要新增成果以原恢復包為前置，另附Core及公司候選incremental bundle／patch與必要結果／XML／矩陣；不覆寫前包驗證，不複製舊歷史實作全文或runtime秘密。這是BLOCKED期間的最小本機恢復交付，**不是遠端保存、正式QA／Security或DEV完成**。Issue99同步內容已準備在同工單候選；缺事件基線時沒有遠端寫入，不冒稱已同步。

三庫全面穩定與命名遷移準備仍**未達條件**。依D04，待契約、適用資安／授權、正式覆核與DEV基線穩定後另案命名，之後才評估Golden Path授權；本輪沒有新Repo／Capability／Module、改名、Phase5、Tag、Registry、release、CI/CD、發布、部署或採購。新增現金NT$0，停止於本輪可安全完成的工程與呈核候選。

<a id="foundation-v2-convergence-20261215"></a>

### 14. D05～D08 穩定化收斂與工程持久化（2026-12-15）

本節延續同Master、Issue99／XKS-2026-0009與本份唯一整合報告。董事長本輪直接核准：**D05 Contract／Web暫時共存並漸進遷移；D06 SCRAM HIGH保留、待官方修補／安全替代；D07有效事件基線成立即保存；D08停止新功能，只修既有阻擋及必要回歸**。此為執行範圍，不是設定已安全、正式角色工具例外、剩餘風險接受或最終Head合併核准。

#### 14.1 固定來源、分支與持久化結果

| Repository | 最新完整本機Head | Tree／對原dev候選Merge Tree | 工作分支 |
| --- | --- | --- | --- |
| xk-base | 4aa822d70f64b8a047015981ec00ad03ddb71f1c | 94e7cc6836cc799b45cbb24948be393bd8a8a848 | feat/XKS-2026-0009-core-incremental |
| xk-upms | 13bd1d7f97910fcb658c7a64bf357a373b4573d4 | 8b701bc445afb804a4963af9dcf5c3965c82af3d | fix/XKS-2026-0009-identity-verification |
| xk-adm | 528782c0c4c55668865c969ea2d9d4a543dec1ec | bbec815005b9baa32699cfe505fe92106fcd7fb4 | fix/XKS-2026-0009-admin-contract-hardening |

三庫dev Base仍為§13固定來源，沒有漂移。公司main仍`7753f87504edbc6d2144185f21f23e4fb83d10b5`／Tree `d15127f9729d3463f77bcb52e59e7772760135e9`；公司本機從`39b9c27f3d3976596d946bbcf5871c5ac9413788`沿原doc分支普通提交，最終完整Head／Tree記於本輪外部交付／恢復清冊，避免自指hash。原恢復包SHA `a85bc73b16be14bf699de9b9281587d89dfbeab05b5cc39038ea0d60f96421a1`已核對，未執行重建或覆蓋。

**四庫均未Push／PR，PR URL不存在，DEV／公司main均未合併。** 這不是D06或未正式QA的一律保存禁令：D07仍缺實際工作分支Push／create事件之完整外部副作用管理證據。基線成立後按原授權保存，不再請示一般Push；若先只有Push範圍成立，可先Push，PR另待其事件證據。

#### 14.2 D07逐庫最小補件

最新公司／brain、三庫main／dev、7份適用政策及Issue99必要讀回未變，沒有新增有效Push-only事實；本輪沒有重探已知403／404設定API或反覆掃全部平台。四庫private、RepoID、權限摘要與既有workflow blob未變等有限事實沿用，不推論所有外部整合皆無。

一次唯讀Cloud Browser訪問Core `settings/hooks`只見GitHub404與Sign in，沒有設定內容。未登入、改設定／權限或探查其他庫頁；結果仍UNKNOWN，不是不存在Webhooks／Apps的證明。

| 庫／保存ref | 最小缺件與責任 | 本輪Save／DEV／Release |
| --- | --- | --- |
| Core feat/XKS-2026-0009-core-incremental | Repo管理者與實際integration Owner確認下列事件事實；GM核對有效性 | Save UNKNOWN；DEV待獨立覆核／平台條件；Release未授權 |
| Identity fix/XKS-2026-0009-identity-verification | 同上，須涵蓋實際backend修補Push／create；不能只套用純文件事件範圍 | Save UNKNOWN；DEV另核HIGH等實際適用性及全部門檻；Release未授權 |
| Admin fix/XKS-2026-0009-admin-contract-hardening | 同上；沿用已證部分，無需重拍不變workflow | Save UNKNOWN；DEV依自身及上游適用條件，不強制三庫同併；Release未授權 |
| 公司 doc/XKS-2026-0009-foundation-phase234 | 同上；doc Push與main PR事件分別列範圍 | Save UNKNOWN；B級候選不得自行合main，另需精確Head正式覆核／董事長核准 |

所缺僅為：①實際Webhook／App／PR Agent／Autofix狀態與事件／ref過濾；②外部部署／Preview／DB分支／Migration是否會被該Push／create或PR觸發；③相關事件計費／超額控制；④確認人、RepoID、時間、證據來源及有效／失效條件。若不適用須有實際Owner事實，不以403／404、零run或本段管理授權補PASS。現有一份有效紀錄可涵四庫，但須分清各Repo／ref／事件；不自訂新期限或要求重複截圖。

必要Settings頁與逐庫欄位已存同工單[最小補件清單](../20_memory/02_TASKS/evidence/XKS-2026-0009/foundation-phase234-artifacts/d07-manual-evidence.json)。不收Secret、token、secret-bearing hook URL、客戶或付款資料。保存、DEV、正式發布分判；平台保護／Required Checks及正式角色門檻不是任意工作分支保存的通用前置。

#### 14.3 D06沒有新修補，不重複掃描

官方定點查證仍為pgJDBC42.7.15／SCRAM3.4，metadata bytes、release及公開runtime檔案清單未變，沒有新安全相容42.7.x或unshaded runtime。實際pgJDBC SHA `9776fca62dfc84f312d5c1aff9791f6f3cf56d518a8eca4a3a8dca7a95ef8881`及兩個relocated SCRAM3.2、同一HIGH公告完整保留。未改依賴、降版、重包vendor、排除finding或重跑無變化SCA。

本輪新BOOT與舊c22c比對，**84個nested JAR逐byte相同**；原解析圖與SBOM127之相依責任保留。SBOM僅按原pin重產／核對，不稱新安全掃描。Runtime可達路徑仍為UPMS DataSource→該driver→內嵌SCRAM；require／PLUS caller guard只是情境防線。UPMS外部DBURL並未由這次HTTP修復自動受Core TLS policy強制，入站server.ssl也不證明出站DB安全；原strict合成fixture成功不外推正式環境。

目前最小隔離是保留合成loopback測試與發布阻擋。官方安全相容版到位才觸發受影響依賴／PG認證／TLS回歸；若需重大替換或modified-vendor，另行呈核。**BLOCKED_SECURITY／HIGH未解除，沒有接受剩餘風險。**

#### 14.4 D05必要host修復與12項既有缺口

Core4aa不改碼、不重跑未變142；保留legacy BASE `594adfc9…`／JAR `6a662afc…`與五個無Contract傳遞相依的新Core模組，拒同FQCN兩Jar靠順序混用。12項Base缺口仍全部OPEN：7項safe-error觸發未見於當前27份原UPMS source；4項optional裝配涉及1類別過濾與3實體classpath缺失，不能把目前完整宿主成功當作瘦宿主驗收。**未見當前觸發不等於N/A、修復或風險接受。**

唯一確證現有觸發面是ManagementController10處與AuthenticationController.forceLogout1處UUID `id`路徑，對應STAB-WEB-08暴露面。修正前一個JUnit迴圈在首次PUT /users無效UUID就失敗，僅證立該首路由`400/E0400/data=null`反例，沒有冒稱11路由皆已逐一red。

本輪新增必要的**UPMS host-only Adapter**：只攔兩Controller內UUID／@PathVariable／id型別錯誤，沿既有固定Base factory回四欄、400／E0400與固定安全`data.id`文字；不取用／回顯rejected值。未知mismatch委派現有Global handler。裝配在Base AutoConfiguration後、已有Global bean才啟用；非component／非configuration的plain holder持有非static Advice，由單一factory註冊，Clock與既有Controller同樣按type注入。排除Base時不擅自補造Global／Adapter，host override與自訂Clock退讓保持。

原27份production source、62個既有production class bytes、POM、V1、JWT／Session、Cookie、CSRF、RBAC、Audit、租戶／資料庫責任均未改；只增加3個host class及一條host AutoConfiguration metadata。沒有複製Base response／page／error／filter實作，也沒有導入新Core Contract／Web或改名。能力僅對應既有SFC-0001／0002／0009的宿主相容邊界及SFC-0042回歸；Catalog139與ID完全不改。

這只修現有host暴露，**不把Base STAB-WEB-08原query案例或其餘11項結案**。原83＋2、後期85PASS／實際legacy73PASS12FAIL／無五模組控制組的證據完整沿用，未重跑或冒稱本輪新Web全面等價。

#### 14.5 真實驗證與失敗連續性

| 批次／固定來源 | 真實結果 | 不能延伸的聲明 |
| --- | --- | --- |
| 中間修補44f49c04155aeca1f777d41e5952ce7635f41a33 | fresh PG17完整184／0 failure/error/skip | 該source commit事後正常固定，7相關class與原受測輸出逐byte驗證；不假造測試時已存在該commit |
| 最終13bd1d7f97910fcb658c7a64bf357a373b4573d4 | 受影響API19＋Adapter unit4＝23／0 failure/error/skip；封裝18通過 | 與184重疊22、新增1；162未受DI變動影響案例按逐類理由／不變source沿用。185是唯一案例證據聯集，**不是最新完整185重跑，也不加總184＋23** |
| 新實體BOOT＋Core4aa五JAR＋ADM528 | 原auth3全部通過，0 failure/skip/flaky，configured build成功 | 不重跑未受影響125／default8，不稱native新Contract／Web已替換 |
| 實際ADM client的外部Vitest | 1案例PASS；CurrentUser權限GET＋2條UUID錯誤HTTP，驗ApiError保留safe id Map、400/E0400、原UI訊息及success validator0次 | 不是3個JUnit；未mock HTTP、未修改client來求PASS，token只在Owner及child記憶體／env |

最終BOOT SHA256為`a1d02bfb142429ec286d9cb2fbb7ca6cdf5963462a4f85756eb8d0dbdc271e1f`。外部前置與真runtime共12類唯一／classbytes hash、legacy`0000`及JARroot metadata綁定，並由上述兩條真路由證明Adapter在packaged BOOT實際生效，不只類存在。

原始失敗均保留：red首路由；初版184中2FAIL／1ERROR（member配置重複註冊及Base排除失效）；DI新testClock污染主context的4unit PASS＋1初始化ERROR；首red collector混入舊XML的錯誤統計；外部Consumer首次PATH缺Node、0案例執行。修正組裝／隔離測試設定／使用原已安裝Node後才取得有效結果，沒有降低檢查或覆寫原FAIL。新fixture各context獨立，失敗01～03與最終04資料均保留；自有backend與PG按完整argv／UID／session或ownership marker停止，秘密留0700／0600私有位置。

#### 14.6 逐庫整合、淘汰出口與停止點

正式QA／Security目前均NOT_RUN；現行角色／工具限制未變，沒有恢復C／106例外。獨立技術peer核對固定source／XML／byte-preservation／實體Consumer，不冒正式Gate2 PASS或原生Checks。Core／Identity／Admin分別固定dev Base／Head／候選Tree，DEV仍待各自適用獨立覆核、平台條件及整合阻擋判讀，沒有強制三庫同合；公司B級候選不自合main。

D05不接受永久雙軌。舊依賴淘汰里程碑放回同Master：來源／權利與版本策略先核定→實際目標83＋2完整驗收及12缺口修正→API／ABI／JSON／安全與Consumer等價→無同FQCN／transitive／BOOT殘留→全部適用覆核與整合條件成立後，才以普通修正提交移除舊依賴及不再需要的host workaround。保留原refs／失敗／回復路徑，不以重排序、刪測試、默認雙profile或未核准Source pin代替；日期未獲Owner指定，不捏造期限或自動展延。D04命名前仍須實證三庫穩定，之後才評估Golden Path。

本輪僅於同工單候選記錄Issue99同步內容，遠端未寫、不冒稱已同步。取得安全事件證據可按D07立即保存；目前仍缺管理事實與合規覆核，SCRAM僅待官方新證據或另核替代，不再重複同樣工程。必要本機增量恢復包以原包為前置，只增Identity／公司候選bundle／patch及必要證據，不含runtime env／state／key／DB／Token或舊Base完整實作。

**SEC104-001 Medium／OPEN、原Security FAIL、303 UNRECOVERED、RLS／法律／平台缺證均保留。** 未啟動命名、Golden Path、release、Tag、Registry、未授權CI/CD、套件發布、部署、採購或公司main合併；新增現金NT$0。完成可安全執行事項後停止，等待管理補件／適用覆核／官方修補或必要另案決策。


<a id="foundation-v2-persistence-20261215"></a>

### 15. 四庫完整必要工程保存候選（2026-12-15）

本輪只執行董事長交辦的工程持久化，沿用D01～D08、Issue99、XKS-2026-0009、同Master與本份唯一整合報告，不啟動功能、修復、全量測試、SCA、命名或Golden Path。原§1～14及各次失敗／重測、303 UNRECOVERED、SEC104-001 OPEN／原Security FAIL、SCRAM HIGH、12項Legacy缺口與Contract／Web淘汰條件保留。

#### 15.1 固定工程來源與新增保存Commit

| 庫 | 原固定source Head／Tree | 新增本機證據保存Head／Tree |
| --- | --- | --- |
| xk-base | `4aa822d70f64b8a047015981ec00ad03ddb71f1c`／`94e7cc6836cc799b45cbb24948be393bd8a8a848` | `789ad58bf6b2090e5fd13ea3a5b06060540a405e`／`f0cdbcef7a3aeb9753dfd3e82bd26c7bd3c293ef` |
| xk-upms | `13bd1d7f97910fcb658c7a64bf357a373b4573d4`／`8b701bc445afb804a4963af9dcf5c3965c82af3d` | `0fc58865201b1c6284db835edb447307444c16cd`／`7efea51e3de26873a80d2a7ace9eea78799737e5` |
| xk-adm | `528782c0c4c55668865c969ea2d9d4a543dec1ec`／`bbec815005b9baa32699cfe505fe92106fcd7fb4` | `058526157075a18e0f4e2b4b0422b8af49d83d55`／`7eb6ee1f7c9fece352eba4d398190952f76ead71` |

公司庫以原711eb51c1bd6ec7f2c3006fe81d535de0e872f4c／Tree566132ae6e15ec85a8fdb1cf9dbba850a6fccac1為普通提交父節點，沿doc/XKS-2026-0009-foundation-phase234保存。其最終Head／Tree於外部交付與遠端讀回記錄固定，避免自指hash。三程式庫原tracked source、tests、POM、lock、Workflow均未改，新增僅必要證據附件；原受測來源不改掛到新文件Commit。

#### 15.2 必要證據完整性與責任歸屬

只Push四個原Head不足以保存Git外實證。本輪將原三輪已核驗最小恢復鏈的可讀evidence、Phase1獨特來源／測試證據與必要收尾索引按實際owner入庫：原795筆映射，加15筆恢復清冊／查核收據／公開授權附件，共810筆；同值或既有同owner Git檔案共用，不重複維護。新增691份payload及各庫manifest／README，Core／Identity／Admin保管各自技術實證，公司庫保管治理／跨庫索引與原恢復清冊；不將整個opaque ZIP／Bundle、JAR、快取或舊BASE完整實作搬入公司。

810筆已由隔離技術peer從staged Git blob逐筆讀回，原bytes／SHA與原source或ZIP member一致。30份原有CRLF／行末空白／空白EOF的資料採utf8-lines-v1 JSON容器：解碼join(lines).encode(UTF8)後逐byte／SHA驗原件，並分列stored與original hash；其餘直接保留原bytes。沒有修剪原失敗證據、關閉diffcheck或改寫結果。程式／測試／設定收據以.source.txt保存，避免自動發現執行，不恢復舊治理工具或建立平行文件權威。公開GHSA資料保留原來源與CC-BY-4.0完整授權，獨立讀回官方license blob一致；不代表相依或產品法律驗收完成。

三庫staged新增172／328／78檔，公司初始附件121檔，均限定evidence責任範圍、原tracked輸入不變且git diff --cached --check為0。公司本節／Master／工單／跨庫索引及收尾資料另作最後驗收。真正來源路徑、去重映射、各自manifest與本輪附錄見[跨庫保存索引](../20_memory/02_TASKS/evidence/XKS-2026-0009/foundation-phase234-artifacts/remote-preservation-index.json)；既有[唯一補件清單](../20_memory/02_TASKS/evidence/XKS-2026-0009/foundation-phase234-artifacts/d07-manual-evidence.json)繼續沿用，不新建同義清單。

#### 15.3 全部工作樹與排除項

三程式庫原始工作樹staged／unstaged／untracked均0；對實際GitHub refs，初始未保存Core2、Identity4、Admin1個Commit，所有遠端ancestry roots本機可讀。除四個canonical庫，唯讀BASE dependency594adfc／90c4a9已存在遠端歷史且clean。另11個無origin或bare／aggregate／scope外roots均有逐項歸屬，不將整個workspace或全部refs盲推。

五個歷史公司validation snapshot的78個跨目錄status項（非78份唯一文件）經115個版本memory-only比對：77項safe bytes可對等已公布Git blobs，其中58項全部版本等於current main同路徑、19項涉及已公布歷史；0 unmatched safe、0獨有待保存Foundation source。另1項命中既有事件受限欄位，只留受控位置／類型／狀態，不保存內容hash、值或可逆遮罩，不複製或新Git化；原快照不動。這不是新事件結案、歷史風險接受或刪除授權。

Secrets、runtime env／state／key／DB、私有原始日誌、快取／node_modules、執行JAR、未核實第三方disassembly等均排除。Git內容預檢與技術peer不是正式Security PASS。完整未保存／排除位置與版本歸屬索引仍在原工單evidence責任範圍。

#### 15.4 遠端保存、DEV與main分判

重新讀最新公司main7753f875／brain3aaa891，正式DOC0046v1.12與DOC0068v1.3仍要求安全工作分支保存，不以完整功能綠燈或正式QA雙PASS作通用保存前置。Library目前沒有main保存程式碼的正式例外：DOC0046 §1與§1.2C明定main純文件；候選Library文字亦未放寬，不藉main或其他API繞過保存條件。

公司PR42／43的舊管理者實際無外部副作用確認確實存在，可沿用有效未變部分；Cursor queued/null原基線已存在。新觀測Render metadata只要求確認其受影響事件scope，不推定已部署／付費，也不將全庫舊證據推翻。Render連線尚需指定既有workspace才能查其服務／Preview／Workflow綁定。三工程庫則仍缺實際Webhook、Apps／Agent、外部部署／DB及費用事件facts；403、來源README、0runs或Push授權不補認PASS。沿用原補件清單，按逐庫／Push與PR事件分判，條件成立即保存，不強制四庫同步。

本候選編寫時四庫未Push／PR，遠端URL不存在，未冒稱已保存；實際結果須以固定最終Head／Tree的遠端讀回為準。正式QA／Security仍NOT_RUN，未恢復C／106例外；三程式庫DEV未合併，公司B級文件不自行合併main。Issue99只更新同工單候選，不冒稱遠端已同步。所有Release／Tag／Registry／套件／部署／採購／歷史改寫均未執行，新增現金NT$0。
