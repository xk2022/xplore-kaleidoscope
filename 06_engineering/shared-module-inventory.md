---
id: XK-DOC-0072
kind: document
title: 共用模組 Repository 盤點
status: confirmed
version: "1.2"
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

####### DEC0011／遠端保存基線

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
