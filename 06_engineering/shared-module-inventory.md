---
id: XK-DOC-0072
kind: document
title: 共用模組 Repository 盤點
status: confirmed
version: "1.3"
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核；2026-12-11 編號重編與整併（SM-002）"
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
| 同義重疊及跨前後端能力 | 本次管理決策已授權修訂 | DOC0074唯一canonical資料與alias映射，DOC0066／0071不複製資料；SFC內部鍵非新正式文件號 |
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

本輪工程成熟度／發布準備仍不評虛構分數；只讀盤點不等於工程驗收。Catalog欄位完整率與能力實作覆蓋率在DOC0074依明確分母分列，設計文件技術檢閱需綁本輪新Head；原72.5不自動沿用。所有新依賴clean Build、全傳遞SCA、安全／授權完整閉環與Consumer結果均NOT_RUN／UNKNOWN，不因metadata或單一OSV查詢空結果改PASS。
