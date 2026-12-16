---
id: XK-DEC-0013
kind: decision
title: Shared Foundation V2.0 Master與Enterprise Capability治理
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.2"
source: "董事長本次XK-SM-V2-MASTER交辦；Q1 B／Q2 A／Q3 A／Q4 B；延續交辦擴充Q1 C及16項優先實證；XKS-2026-0009；董事長2026-12-14三階段戰略Q1=A／Q2=A／Q3=A／Q4=A候選協調與發布前驗收交辦"
recorded_at: "2026-12-14"
related: [XK-DEC-0007, XK-DEC-0008, XK-DEC-0009, XK-DEC-0011, XK-DEC-0012, XK-DOC-0040, XK-DOC-0045, XK-DOC-0046, XK-DOC-0048, XK-DOC-0066, XK-DOC-0068, XK-DOC-0069, XK-DOC-0070, XK-DOC-0071, XK-DOC-0072, XK-DOC-0074, XK-DOC-0075, XK-DOC-0078, XK-DOC-0079, XK-DOC-0080, XK-DEC-0014]
visibility: internal
indexable: true
---

# XK-DEC-0013｜Shared Foundation V2.0 Master＋Enterprise Capability Extension

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

本文件記錄已核准的管理方案；`status: confirmed` 表示決策來源已確認，`publication_status: candidate` 表示本次規範修訂尚未正式發布。兩者不可混用。任務 `XKS-2026-0009`（暫稱 XK-SM-V2-MASTER）關聯既有 L1 主追蹤 [Issue #99](https://github.com/xk2022/xplore-kaleidoscope/issues/99)，不另建平行專案。

## 2026-12-14 三階段戰略核准與本輪候選協調邊界

董事長本次正式管理決策為 **Q1=A／Q2=A／Q3=A／Q4=A**，與下方前輪 V2 Master 的 B／A／A／B 及 Enterprise E-Q1／E-Q2分開記錄，互不改號或偷換原決策。

| 本次戰略議題 | 已確認管理決策 | 正文責任與限制 |
| --- | --- | --- |
| Q1=A | 核准 Foundation → Module → Product 三階段發展戰略 | 公司主戰略 [DOC0078](../04_products/product-development-strategy.md)；不等於最終Head合併令或工程開工令 |
| Q2=A | 核准長期六大 Foundation；現階段維持既有三個核心Repo，全面改名另案 | 技術設計 [DOC0074](../06_engineering/shared-modules-product-plan.md)；Storefront／Integration／Testing不立即建庫 |
| Q3=A | 139項Capability統一由 [DOC0080 Catalog](../06_engineering/shared-capability-catalog.md) 管理 | 其他文件只引用；既有獨立規範條文不因目錄遷出被刪除；不是139項開發工單 |
| Q4=A | 協調主庫PR #104／#103及腦庫PR #32，保留有效成果、不重複建設 | PR #104為本次整合與送審入口；不自動合併、關閉或修改其他未授權分支 |

本輪僅正式文件發布前驗收、候選協調、必要文件修訂與安全持久化，不重新啟動戰略規劃、不擴充產品、不執行任何工程。下方前輪Phase2～6「治理後工程」方向作未來路線保留，不因本輪A／A／A／A或文件治理完成而立即執行。任何工程仍須當次適用啟動授權及實際條件；改名、Registry、Tag、release、CI/CD、部署、採購與合約均未執行。

本次整合把PR #103的有效主庫規範、Master工程設計與唯讀證據納入PR #104候選，沿用既有工單及原ADR，不要求#103必須先合併。其原Head／Base／Tree及歷史評論保留可追溯；整合候選仍須按最新固定Head完整覆核，原#103覆核不自動適用。PR #103原「兩治理庫」條件記於固定來源；本輪在候選相依矩陣中逐項判斷必要性，不以三PR全部合併作預設前置。腦庫僅工程SSOT指標／戰略引用不承載本戰略的獨占規範，主庫完整正文、權責與工具限制不依其待改文字成立，因此其引用更新可獨立待辦；若覆核辨識實際必要跨庫依賴，仍須阻擋對應生效，不以此段繞過。

brain外部整合基線仍UNKNOWN／BLOCKED時，本輪不推送其分支、不修改設定或新增權限。最小引用候選在主庫驗收報告保存，待管理者有效基線與適用B級流程後另案。正式QA／Security的既有工具角色限制不變，無適用隔離角色則記待覆核；技術評閱不能自行冒稱正式雙PASS。**本次不寫入CHAIRMAN-APPROVED、不自行合併任何公司main。**

## 背景與前輪V2 Master決策（保留）

既有 DOC0066／0071 的共用底座、DOC0074／DEC0012 L1 規劃、DOC0075 RMP 藍圖存在抽離時序、錯誤碼及候選發布文字差異。治理查核見 [DOC0072](../06_engineering/shared-module-inventory.md)，不得把歷史規劃或 main 純文件樹當成工程已實作。前輪PR103／brain PR32為本次整合來源；本輪沿用PR104協調入口、原Master與同工單／ADR，保留舊Head、原失敗及覆核，不自行關閉其他候選。先在既有規範修訂，不增平行規範；工程細則統一於 [DOC0071](../06_engineering/shared-module-development-standard.md)。

| 問題 | 已核准選項 | 決策與取捨 |
| --- | --- | --- |
| V2-Q1 | B | 採完整 V2.0 架構；增加完整契約、封裝、能力保留與Consumer驗收工時，降低跨案漂移；不新增未確認業務功能。 |
| V2-Q2 | A | BASE／UPMS／ADM完整八分支，Library專屬成熟度與消費端驗收；保留治理成本，但不建四套營運服務。 |
| V2-Q3 | A | 庫內所有artifact／package統一SemVer，三庫跨庫獨立版本；簡化庫內發版，跨庫以機器可讀相容矩陣管理。 |
| V2-Q4 | B | 治理生效後立即全面重整既有三庫工程架構、能力、契約、測試、套件與治理；保留有效程式及未整合成果，非刪除重寫所有程式。 |

新增管理決策與原Q1～Q4分開編列，避免把擴充Q1 C誤寫為原架構Q1 B變更：

| 擴充議題 | 已核准選項 | 適用與取捨 |
| --- | --- | --- |
| E-Q1 | C | 完整規劃所有已討論、既有及候選共用能力；增加盤點與維護成本，以去重、證據與生命週期治理控制；不等於工程或獨立封裝授權。 |
| E-Q2 | 16項優先評估 | Test Support、Idempotency、Observability、HTTP Integration、Cache、Validation、Crypto、Import、Notify、Workflow、Scheduler、Report、OSS、Time、Lock、Event；逐一查三獨立專案，不以三方法或三測試充數。 |

八分支固定為 `main`、`dev`、`sit`、`uat`、`release/dev`、`release/sit`、`release/uat`、`release/prod`；禁止 `develop` 系列。main僅文件及發布索引。分支、Conventional Commits與所有標準雙親Merge Commit仍依 [DOC0046](../06_engineering/development-workflow.md)，禁Squash、Rebase、Force Push、歷史刪除及工作分支自動刪除。

## 適用與精確修訂範圍

- 治理：`xk2022/xplore-kaleidoscope`原文與決議索引；`company-brain-docs`僅必要工程指引和SSOT引用，依DOC0070不複製正文。
- 工程：僅 `xk2022/xk-base`、`xk2022/xk-upms`、`xk2022/xk-adm`。目標8個Maven／3個Maven／9個npm套件及隔離playground見DOC0071；不建立空模組。這些是庫內封裝單位，不增加頂層「核心3＋擴充4」上限。
- DOC0046 §1.4對三共用庫從按需裁減改為完整八分支；V9 release-only、發布分權、L0～L4、三級寫入、固定SHA／Merge Tree、獨立覆核、實際Required Checks及保護／有限有效補償全部保留。
- DOC0066／0071／0069原工程時序由本次三庫治理後先行重整取代；三振法則仍適用新業務、L2及新增頂層模組。本次例外不解除真實產品首驗或Registry門檻；本擴充不擴大DEC0012首批8／3／9清單與三振法則破例範圍。能力Catalog的完整性不是新能力實作、artifact、Repository或第三方依賴授權。
- DOC0040／0066依語意字串錯誤碼候選修訂，保留四欄位、成功碼及已發布碼相容性規則；本次經完整新B級流程重新確認，不追認DEC0012缺失的歷史Gate。DOC0075產品Problem契約需列相容矩陣，不能取代本次四欄位通用契約。
- DOC0074／0075保留歷史分析與契約來源，明訂本次不開第四庫、不將RMP零舊碼規則擴為三庫有效能力作廢；舊產品不遷移、不改碼。既有Blueprint待核示及租戶鍵差異仍需契約證據，不自動裁決。

## 既有管理決議的保留與未決

DEC0012固定SHA／Tree整包快照過渡策略保留；本機Maven/npm封裝及合成Consumer測試不構成Registry啟用或遠端發版；本次發布前文件驗收不執行這些工程。啟用仍須SM-005權限／額度／零成本驗證、RMP實戰（含DB TLS與完整RLS測試）、董事長Registry啟用及release發布授權全部成立。

DEC0008 LeadFlow首驗、DEC0012 RMP首驗均保留，先後／並行仍需董事長另行確認；前輪V2規劃允許治理後的三庫本機工程與合成驗收先於真實產品導入；本輪文件驗收不執行這些工程，也不標SM-007或RMP實戰PASS。舊案回填仍是遇變更／修補／升版逐模組、個案核准與回歸。本次不重構Little Me、FoodFlow、Logistics、Rotaract、LeadFlow或其他產品。

DEC0012 PR #90真實合併、核准、merged_at及Tree已查得；publication_status候選與獨立QA／Security歷史缺證分開登記，不自改為effective。INFRA-002 V9依PR #43實證為已生效，後續全Merge及DEC0009另依各自實際紀錄；歷史Squash不追溯改寫。

## 前輪Master分階段出口與停止條件（來源狀態保留，本輪僅文件驗收）

| Phase | 必要出口 | 本輪狀態／依賴 |
| --- | --- | --- |
| 0 | main／AGENTS／索引／開啟PR查核、逐條衝突矩陣、V9與DEC0012證據 | 查核成果見DOC0072；缺證與未決不得假稱關閉 |
| 0A | 原文修訂、此ADR、兩治理庫doc PR、固定Base／Head／Merge Tree、完整差異、獨立QA及Security、董事長核准需求 | 候選送審，不自行合併 |
| 0B | 去重完整Shared Capability Catalog，欄位、來源與生命週期完整 | 資料權威已依本次Q3核准遷至[DOC0080](../06_engineering/shared-capability-catalog.md)；DOC0074只留治理與設計，不重複完整目錄 |
| 1（只讀） | 三庫分支／Tag／PR／有效候選／未合併成果、依賴、程式契約Migration測試、安全法律分發、能力保留矩陣、固定SHA／Tree與回復 | 本次新交辦明確允許必要唯讀基線，不等於工程開工；實際Build／測試未執行 |
| 1A | 16項優先能力三個獨立專案實證，分類與工程授權分欄 | 本輪只讀；不足三案保留候選，EXTRACTION_ELIGIBLE不自動開工 |
| 1B | 第三方依賴可取得性、維護／授權／分發／傳遞／公告／BOM及乾淨Build狀態 | 本輪只讀技評；官方metadata可取得不等於乾淨Build PASS |
| 2～4 | BASE／UPMS／ADM既有能力遷移與完整工程化；逐階段測試及相容證據 | 不以README計畫視為實作；不遺失候選成果 |
| 4A | 新能力條件式抽離，逐能力核對三振／封裝價值／責任邊界／明確工程授權 | 本輪不實作；不擅塞BASE或開新Repo |
| 5 | 隔離Consumer／Fixture、API／ABI／型別／Migration／封裝／依賴／隔離／安全授權SBOM、相容矩陣 | 不修改真實產品、不冒充產品UAT |
| 6 | 本機Maven/npm與快照準備；來源SHA／Tree、產物SHA256、Lock、SBOM、Changelog、Migration Guide、相容矩陣與Consumer證據 | 不啟用Registry、不Tag、不release晉升、不遠端發版 |
| 7 | 依重用、成本、風險與產品需求分列既有／本輪重構／可抽離／待三振／不宜自建／第三方直用／需決策 | 規劃列入本輪Catalog生命週期；不以模組數計績效 |

上表「本輪」沿用前輪Master狀態口徑，不是本次重跑或開工宣告。本次Phase A～J文件驗收結果以發布前驗收報告及固定Head PR證據為準。

每Phase按DOC0046／0068安全Commit／Push／遠端讀回保存；FAIL／WIP／BLOCKED仍如實保存，不強制日常雙備份。安全保存阻擋只停受影響成果，不擴大停止其他安全獨立工作。工程C級符合條件可按既有DEV持續授權整合；治理B級一律待董事長精確Head核准，由有權人合併。

遇適用HIGH／CRITICAL、跨租戶隔離失敗、重大契約破壞、必要證據缺失、未確認的客戶程式複用權或實際Required Checks無法滿足時，停止該相依整合／穩定標記／發布，不以總分抵銷。既有JDBC HIGH須重查適用性與修補，不因重構或版本文字變動解除；產品安全例外不自動轉授三庫。連續兩次Gate退回保留失敗，凍結受影響擴張並呈報；不以重寫或刪除能力迴避。

## 不授權事項與最小待核准清單（沿用並受本輪文件限定約束）

新增現金支出NT$0。不新建Repository、不採購升級、不部署、不遠端套件發布、不擅改外部整合設定、不正式Tag或release晉升、不集中SSO／身分服務或微服務部署；`xk-adm-backend`僅保留既有責任設計，實作另案。公司原技能角色的工具限制僅就本次董事長直接指定Codex架構與執行負責人的範圍適用任務例外，不更動全公司權限。QA_AGENT §5、SECURITY_AGENT §8及DEC-2026-1211-04仍禁用Codex；本次未參與撰寫的Codex子代理可提供獨立技術評閱，但不能自行冒充公司正式QA／Security簽核，工具角色適用範圍待董事長確認。

1. 先確認本案允許未參與撰寫的獨立Codex QA／Security子代理作正式覆核，或另派現行授權覆核者；在此之前獨立技術檢閱不構成正式雙PASS，不得合併。
2. 董事長對完成適用覆核的主庫整合PR104另核最終精確Head，必要跨庫依賴按協調矩陣處理；由有權人標準Merge Commit合併、保留工作分支，AI不得執行。A／A／A／A不是最終SHA核准；若Base／Head／Tree變動重核，不沿用舊覆核。
3. 確認LeadFlow與RMP實戰首驗的先後或並行（未決不等於取消任一首驗門檻；阻擋相應首驗結案與遠端發布準備度；本輪無三庫本機工程）。
4. 如需從客戶產品複用來源，另附合約／智慧財產證據；本次不移動任何產品程式。Registry／Tag／release／部署等不在本次核准清單，另案提出。

## 配號、評分與成本

按DOC0020掃完整388個可達Commit、所有遠端分支、歷史差異、archive及正式索引；正式最大DEC0012，0100／0101是已由DEC0010／0011明列的歷史測試樣本，未有0013實際決議，故配0013。XKS任務檔最高0007，但進行中RMP已佔用0008，故避撞配0009，關聯Issue99；未新編專案號。

100分評分規則與設計／工程成熟度／發布準備度三欄分離見DOC0071；原Master首輪尚未盤點工程；前輪已補唯讀盤點，本輪僅文件發布前驗收，不重跑產品或共用庫Build／測試，工程實際成熟度分數仍NOT_ASSESSED、發布準備度BLOCKED，不預填100。治理文件覆核不等於產品L3／L4。研發經手工時以本輪實際時間紀錄，不虛構Token／人工成本；新增現金0，模型實際費用無帳務資料記UNKNOWN，後續逐Phase記錄。

## 擴充能力的封裝與第三方依賴決策

139項Catalog唯一能力資料維護於[DOC0080](../06_engineering/shared-capability-catalog.md)；DOC0066定義頂層責任、三振與七模組，DOC0071定義工程規則，DOC0072放實證。SFC能力資料ID不是XK-DOC／工單／Maven／npm編號，不新增正式配號；本ADR與工單沿最新索引核對後續用0013／0009，未因擴充重複立案。

先評估既有Package；只有三振成立、獨立封裝價值、責任邊界及明確工程授權全具備才新增artifact／package。Notify、OSS、Report、Import、Workflow若需新Repo或擴大三庫責任，只規劃列管理決策，不擅塞BASE。既有九npm套件及8／3 Maven目標不因此增加。

依賴優先JDK→Spring官方→PostgreSQL原生→既有已核准依賴→經驗證新增第三方。每項要有實際採用理由、官方版本與支援／授權／分發、傳遞依賴、安全公告、BOM相容、乾淨Build及移除方案；本輪未Build項記NOT_RUN，不能憑公司文件或metadata宣稱可建置。禁重複框架，不預設Redis、Kafka、RabbitMQ、Elasticsearch、付費Workflow引擎或其他外部服務。

新增候選未實作不自動扣工程分；正式工程範圍內不得省略驗收。設計完成度、工程成熟度、發布準備度與能力覆蓋率分開計算；分母及未評項需有明確規則，不靠排除失敗提高得分。既有100分權重、安全隔離／重大契約／必要證據硬門檻保留。最新只讀結果與原始技評見DOC0072；逐能力權威與生命週期見DOC0080；DOC0074保留架構／工程設計與原估計限制，不以本次重查自動解除舊安全、法律或發布hold。
