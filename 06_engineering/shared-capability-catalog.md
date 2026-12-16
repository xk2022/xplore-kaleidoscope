---
id: XK-DOC-0080
kind: document
title: 共用技術能力目錄
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.1"
management_decision_status: "2026-12-14 Q3=A：139項Capability統一由本Catalog管理；非工程／最終Head合併授權"
source: "董事長2026-12-14 Q1=A／Q2=A／Q3=A／Q4=A及正式發布前驗收授權；原始備案 d297802；PR #103 固定 Head 70b580090ef21a49b9b569c19afd51f67e3cc9a0 DOC0074 §8"
related: [XK-DOC-0066, XK-DOC-0069, XK-DOC-0071, XK-DOC-0072, XK-DOC-0074, XK-DEC-0008, XK-DEC-0012, XK-DEC-0014]
visibility: internal
indexable: true
---

# Shared Capability Catalog｜共用技術能力目錄 V1.0（候選）

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

本文件為三階段戰略的能力資料配套候選；規範、技術架構與工程進度分別見 [DOC0066](shared-modules.md)、[DOC0071](shared-module-development-standard.md)、[DOC0074](shared-modules-product-plan.md)、[DOC0069](shared-module-roadmap.md)。完整規劃不授權新增實作、Artifact、Package、Repository、第三方依賴或外部服務。本次新增現金支出 NT$0，僅文件與必要唯讀查核；所有 Build、Consumer Test、安全實測及套件發布均未於本文件起草中執行。

## 1. 唯一責任、來源與保存方式

- 董事長2026-12-14 Q3＝A已核准139項Capability統一由本Catalog管理；Q4＝A授權候選協調，非最終Head合併核准。本輪在PR #104整合候選將DOC0074全量資料遷出、ADR0013與相關路由改為引用DOC0080，**本檔為該整合候選唯一可編輯能力資料權威**；DOC0074／0071／0066仍各保留獨立架構／工程／頂層治理責任，不因資料遷移刪除有效條文。原 [PR #103 DOC0074 §8固定來源](https://github.com/xk2022/xplore-kaleidoscope/blob/70b580090ef21a49b9b569c19afd51f67e3cc9a0/06_engineering/shared-modules-product-plan.md) 及原始JSON只作歷史唯讀來源，不在兩份文件維護完整能力清單；PR #103／brain #32原分支本輪不改、不關、不合併。
- 沿用 SFC-0001～SFC-0138 資料鍵，完整保留原 138 項能力及 148 個具名輸入映射；SFC-0139 是本次新增的 CRM 戰略候選。SFC 是能力資料鍵，非公司正式文件 ID、工單、Artifact 名或建庫授權。ID 不重用；重名者以 alias／子責任映射，不重複建立工程模組。
- 原來源記錄的實碼存在、未找到、規格草稿、相容或法律缺口均以「來源判讀」保留；本次未重新驗證各產品或共用庫 runtime，不把轉載證據當新實測或最新分支狀態。未檢查不等於不存在。原 16 項三案共 48 筆紀錄含正例、負例與 draft，不能當 48 項已驗收成果。
- 原第三方選型與版本／授權／安全／官方可取得性證據本輪已承接至 [DOC0072 Phase1B（26組候選矩陣）](shared-module-inventory.md#phase1b第三方依賴選型與官方讀回)，逐項technologyOptions／assessmentRef依此回查；[PR #103固定Head之原Phase1B](https://github.com/xk2022/xplore-kaleidoscope/blob/70b580090ef21a49b9b569c19afd51f67e3cc9a0/06_engineering/shared-module-inventory.md#L1010) 保留歷史對照。承接來源技評不等於本輪重測或依賴可用／授權安全PASS；實際工程前仍須依最新固定依賴、版本、授權、傳遞相依、安全與成本重驗。
- 本候選所有逐項資料共同繼承第 2 節的工程授權、維護、測試、抽離與退場欄位。第 4 節載明每項差異、來源證據及特有門檻；共同欄位不是另一套治理制度。
- 正式文件核准、獨立 QA／Security 工具角色、董事長精確 Head 核准及實際合併讀回均另核對。Catalog唯一責任已獲管理確認，但最終候選仍待適用正式QA／Security及董事長精確Head核准；不能自行標confirmed、冒充正式PASS或將Q3視為139項工程開工令。

## 2. 所有能力繼承的欄位與門檻

| 欄位 | 全項適用的明確值與治理依據 |
| --- | --- |
| 工程授權 | 本次只允文件規劃、唯讀查核與文件 PR。原 V2 Master 已確認三庫全面重整管理方向不等於本次改碼授權；新能力、封裝、Repository 與新依賴均 `NOT_GRANTED_BY_CATALOG`。既有責任重整仍需治理生效與適用工程授權，不能沿用本檔直接開工。 |
| 成熟度 | `Package → Artifact → Repository` 是升階順序。規劃或程式存在不等於已獨立 Package；逐項「封裝成熟度」均為未驗收，原首批目標 8／3／9 只表示封裝規劃。升 Artifact 要有獨立消費、契約與發布維護價值；升 Repository 另證明獨立生命週期、Owner、相依及成本並取得正式授權。不得建立空模組。 |
| 三振法則 | 第一案內建、第二案微調、第三個獨立專案有實質相同需求才可抽離；L2 行業模板另需同業第 3 案，不能以跨行業相似介面充數。三個方法、子模組或測試不算三案。證據需逐案固定 SHA／Tree、需求核准狀態、責任共通與差異、測試及複用權。`EXTRACTION_ELIGIBLE` 也不是工程授權。 |
| DEC0012 限縮例外 | 僅原列 BASE 8、UPMS 3（Tenant 選配）、ADM 9 及非 JAR Ops Template；L1 兩案同構項目的抽離時序與 Tenant 新能力首建分別辨識。清單外、L2 行業模板、Notify／OSS／Import／Report／Workflow 等不得擴大援引。DEC0012 正式生效與歷史缺證依查核矩陣，不由目錄補認。 |
| 頂層責任 | ADMIN 核心 3＋擴充 4 上限保留；能力、adapter、庫內 Package／Artifact 不等同頂層模組。TOM／FMS 平級例外不延伸其他領域。不得把商業能力塞入 Foundation Core。 |
| 依賴方向 | Product／App → Module → Foundation；允許略過未用層直接依公開 API／SPI。Foundation 不依產品、模組不依客戶系統；UPMS 可依 BASE 公開契約，不依 ADM；ADM 只經型別／HTTP 契約使用後端。BOM 非 runtime、Testing 不入營運依賴，禁止循環及跨產品直接存取 DB。 |
| 第三方候選 | 優先 JDK → Spring 官方 → PostgreSQL 原生 → 既有已核准依賴 → 經驗證新增依賴。逐項技術選項只是候選，實際版本、支援期、授權／分發權、傳遞依賴、公告、BOM 相容、乾淨 Build、成本及移除方案尚須依 DOC0072 證據驗收；本次不選用或安裝新依賴。不得預設 Redis、Kafka、RabbitMQ、Elasticsearch、付費 Workflow 引擎或新外部服務。 |
| 版本與相容 | 庫內統一 SemVer、跨庫獨立版本及相容矩陣是保留的 V2 管理方向；API／ABI／wire／Schema／exports／設定的破壞均需遷移設計與相容測試。已發布錯誤碼不改名、不重用；保留四欄位與成功碼契約，不能用命名遷移偷渡改契約。正式產物不可變，Registry、Tag、release、發布、部署均另案。 |
| 通用測試與安全 | 契約、單元、整合、架構、相容、Migration、隔離、消費端真包／固定快照、安全及供應鏈證據按能力適用範圍全部驗收。本次測試 `NOT_RUN`，舊測試路徑只是證據索引。合成資料、最小權限、後端授權、預設拒絕、敏資最小化、零憑證／真實客戶資料。 |
| 抽離條件 | 三振或原清單限縮例外可證、來源複用權查實、獨立封裝價值成立、責任與非責任明確、有維護 Owner 與明確工程授權，且契約／隔離／安全／消費端驗收完整。逐能力決定是否維持產品內 Package、直接使用第三方或不自建，無需全部升 Artifact。 |
| 維護責任 | 候選技術 Owner 由現有架構／工程責任鏈承接、GM 排程、QA／Security 獨立覆核，不新增組織或 AI 授權。每能力實際維護人與支援版本於工程啟動前指名；目前 `OWNER_ASSIGNMENT_PENDING`。保留相容矩陣、變更紀錄、安全公告處理、Consumer 回歸、依賴移除與復原指南。 |
| 維護效益與成本 | 實際工時、現金成本、重複維護時間、缺陷、導入時間與效益尚未量測，不預填節省比例或 ROI。原 PR103 逐項低信心維護負擔假設依原值在各能力卡保留，僅為歷史容量假設，不是本輪新估工、預算、報價、承諾、已投入工時或績效實績，也不構成支出／工程授權；不可把重疊估算機械加總。 |
| 淘汰與退場 | 需求消失、責任重複或標準官方能力可取代時評估；先盤所有消費端、資料、安全及法律依賴，公告 deprecated、替代與支援週期，完成遷移／回復／Consumer 回歸並取得適用核准才退場。已發布碼保留政策、必要歷史與既有有效能力不得因整理目錄而刪除。 |
| 停止點 | HIGH／CRITICAL、隔離失敗、重大契約破壞、必要證據或複用權未確認即停受影響整合／穩定標記／發布；原連續兩次 Gate 失敗凍結擴張規則保留。既有安全、法律、合約或發布 hold 不因規劃完成解除。 |

## 3. 本次優先能力與領域映射

16 項優先評估沿原順序保留，詳各自卡片；「優先」是查核順序，非實作排程。原來源未將任何新增獨立能力核准抽離；底層現成能力保留與新 wrapper／封裝提案分欄，`REJECTED_DUPLICATE` 不表示刪除現成能力。

| 順序 | 能力 ID | 能力 |
| --- | --- | --- |
| 1 | SFC-0042 | Test Support |
| 2 | SFC-0015 | Idempotency |
| 3 | SFC-0048 | Observability |
| 4 | SFC-0028 | HTTP Integration |
| 5 | SFC-0013 | Cache |
| 6 | SFC-0009 | Validation |
| 7 | SFC-0012 | Crypto |
| 8 | SFC-0061 | Import |
| 9 | SFC-0058 | Notify |
| 10 | SFC-0064 | Workflow |
| 11 | SFC-0035 | Scheduler |
| 12 | SFC-0062 | Report |
| 13 | SFC-0057 | OSS |
| 14 | SFC-0010 | Time |
| 15 | SFC-0014 | Lock |
| 16 | SFC-0031 | Event |

| 本次領域候選 | 唯一能力／子責任映射 | 保留的產品邊界 |
| --- | --- | --- |
| Commerce | SFC-0134：Catalog／商品／SKU、Pricing／價格、Order／訂單、交易、Availability／庫存；Payment SFC-0059、Customer／CRM SFC-0139、Report SFC-0062 透過公開契約組裝 | Commerce 不等同 Retail 產品；餐飲每日配額與庫存、製作流程與出貨、不同折扣退款規則各留產品，無證據不得強制同一狀態機。 |
| CRM | SFC-0139：客戶、商機、聯絡紀錄；報價／預約／成交由 Sales 產品組裝 | 聯絡人不等同 UPMS User，客戶生命週期與來源同意留 CRM／產品。 |
| OSS／Notify／Payment／Report／Import／Workflow／Scheduler／RAG | SFC-0057／0058／0059／0062／0061／0064／0035／0060 | Scheduler 在能力分類屬觸發／可靠性，若承擔跨產品商業排程須另提 Module 責任候選；不因同名分類重複建庫。 |
| 資料庫／交易／事件／可靠性 | SFC-0003／0004／0014～0027／0029～0041 | 技術機制與業務一致性政策分責；無預設外部中介服務。 |
| UPMS／ADM／文件／在地化／工具 | SFC-0020、0069～0117、0118～0133、0042～0056 | Identity Membership SFC-0138 與產業 Membership SFC-0137 分開；工具先沿既有 Template，Testing 不作 runtime 依賴。 |

現行 `xk-pay` 藍圖與本候選 Payment／Commerce 的責任分解需另列命名及責任修訂；本 Catalog 不自行改名或取消原合法分類。下述「所屬」為邏輯歸屬候選，現行 Repo／套件名仍沿原來源以便追溯；Foundation 命名映射由 DOC0074 維護。

## 4. 完整能力卡片

卡片中 `來源分類`、`生命週期`、`三振` 及證據狀態均保留 PR103 固定 Head 的候選判讀；本次不升格。所有卡片繼承第 2 節完整欄位，特有測試與安全要求列於卡片，不以共同門檻省略。

### SFC-0001｜Contract

- 責任：公開純Java回應、分頁與錯誤碼及SPI契約。非責任：Spring Bean、JPA實體、客戶規則、擅改成功碼或四欄位。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-contract`；Package `com.xk.base.contract`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=；productOwnedDependencies=；adapterBoundaries=；優先 Java records/interfaces；替代 既有公開型別相容包裝。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：四欄位精確集合、碼/HTTP綁定、純JDK編譯及API/ABI回歸。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；四欄位精確集合、碼/HTTP綁定、純JDK編譯及API/ABI回歸。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低前後端契約漂移」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Contract、Pagination、Response Envelope、Semantic ErrorCode；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_DIFFERENT_CONTRACTS`：[固定證據 1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/ApiResponse.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ApiResponse.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ProblemBody.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/BaseErrorCode.java)。Legacy success0000/four-field errors/String timestamp and constructors versus dev SUCCESS/ten-field Problem/OffsetDateTime, changed parameter order. Major source/binary/wire compatibility not established.（僅繼承來源紀錄，本次未重測。）
- 原共享來源紀錄 `DEV_IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ErrorCodeProvider.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ErrorCodeRegistry.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ApiException.java)。13 base codes and duplicate/conflicting HTTP checks are code evidence; not all consumer adoption or backward compatibility.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=contract`；原分類 `A`；具名輸入 A → Contract。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=L`、`indicativePersonHoursPerMonth=[0.5, 2]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0002｜Web

- 責任：HTTP序列化、例外映射與可選Web自動組態。非責任：業務Controller、產品API與自行覆蓋宿主安全策略。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-web`；Package `com.xk.base.web`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0011；key=serialization；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0009；key=validation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring MVC官方能力；替代 宿主既有ControllerAdvice。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：HTTP正反例、未載入時無副作用、消費端Bean覆寫。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；HTTP正反例、未載入時無副作用、消費端Bean覆寫。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「共用框架適配與一致錯誤處理」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Web；同義輸入不增加 Artifact。
- 原共享來源紀錄 `LEGACY_IMPLEMENTED_NEW_DEV_PACKAGE_METADATA_ONLY`：[固定證據 1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/web/config/XkBaseWebAutoConfiguration.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/web/GlobalApiExceptionHandler.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/web/override/MethodOverrideFilter.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/test/java/com/xk/base/web/OptionalIntegrationConditionsTest.java)；[固定證據 5](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/test/java/com/xk/base/web/AutoConfigurationBackoffTest.java)；[固定證據 6](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-web/src/main/java/com/xk/base/web/package-info.java)。New Web POM/smoke is not HTTP implementation. Preserve name-based conditions, bean backoff, null data retention, missing-cookie400 mapping, default-off override and host Security401/403 responsibility.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=web`；原分類 `A`；具名輸入 A → Web。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0003｜Persistence

- 責任：已存在通用持久化型別、審計欄位與持久化SPI。非責任：產品Entity/Repository、業務查詢、完整ORM二次封裝。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-persistence`；Package `com.xk.base.persistence`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `REFACTOR_TARGET_EVIDENCE_PENDING`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Jakarta Persistence/Spring Data；替代 產品直接採官方API。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：ORM映射、樂觀鎖、單向依賴、宿主Schema不被自動修改。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；ORM映射、樂觀鎖、單向依賴、宿主Schema不被自動修改。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少重複持久化基礎設施」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：BaseEntity / Entity Audit fields、Persistence；同義輸入不增加 Artifact。
- 原共享來源紀錄 `DEV_SIX_FUNCTION_MODULES_METADATA_AND_SMOKE_ONLY_INCLUDING_WEB`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-persistence/src/main/java/com/xk/base/persistence/package-info.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-datasource-tls/src/main/java/com/xk/base/datasource/tls/package-info.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-security/src/main/java/com/xk/base/security/package-info.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-pii/src/main/java/com/xk/base/pii/package-info.java)；[固定證據 5](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-audit/src/main/java/com/xk/base/audit/package-info.java)。No actual DB/TLS/JDBC connection, RLS, credential/security, PII encryption, append-only audit implementation established by these package-info files; source rights/extraction require separate scoped evidence.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=persistence`；原分類 `A`；具名輸入 A → Persistence。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0004｜Datasource TLS

- 責任：資料庫連線TLS與通道綁定強制、憑證/主機驗證。非責任：憑證簽發平台、保存真實帳密、自行放寬安全基線。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-datasource-tls`；Package `com.xk.base.datasource.tls`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `REFACTOR_TARGET_EVIDENCE_PENDING`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0026；key=datasource；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 pgJDBC官方TLS/Java TLS；替代 宿主已核准的等效安全配置。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：verify-full/channelBinding=require及錯CA/主機/演算法拒絕，實際DB連線證據。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；verify-full/channelBinding=require及錯CA/主機/演算法拒絕，實際DB連線證據。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中資料庫連線安全防線」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Datasource TLS；同義輸入不增加 Artifact。
- 原共享來源紀錄 `DEV_SIX_FUNCTION_MODULES_METADATA_AND_SMOKE_ONLY_INCLUDING_WEB`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-persistence/src/main/java/com/xk/base/persistence/package-info.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-datasource-tls/src/main/java/com/xk/base/datasource/tls/package-info.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-security/src/main/java/com/xk/base/security/package-info.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-pii/src/main/java/com/xk/base/pii/package-info.java)；[固定證據 5](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-audit/src/main/java/com/xk/base/audit/package-info.java)。No actual DB/TLS/JDBC connection, RLS, credential/security, PII encryption, append-only audit implementation established by these package-info files; source rights/extraction require separate scoped evidence.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=datasource-tls`；原分類 `A`；具名輸入 A → Datasource TLS。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0005｜Security

- 責任：通用安全SPI、請求安全、限流/來源解析等有效能力。非責任：UPMS身份資料模型、產品授權政策、集中SSO。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-security`；Package `com.xk.base.security`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Security/JDK；替代 直接使用已核准官方設定。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：預設拒絕、來源偽造、限流、宿主授權不被降級與安全回歸。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；預設拒絕、來源偽造、限流、宿主授權不被降級與安全回歸。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「安全修補集中、避免各案漂移」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Client IP literal parsing / trusted proxy adapter、Rate Limiting SPI (existing evidence required)、Security；同義輸入不增加 Artifact。
- 原共享來源紀錄 `DEV_SIX_FUNCTION_MODULES_METADATA_AND_SMOKE_ONLY_INCLUDING_WEB`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-persistence/src/main/java/com/xk/base/persistence/package-info.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-datasource-tls/src/main/java/com/xk/base/datasource/tls/package-info.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-security/src/main/java/com/xk/base/security/package-info.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-pii/src/main/java/com/xk/base/pii/package-info.java)；[固定證據 5](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-audit/src/main/java/com/xk/base/audit/package-info.java)。No actual DB/TLS/JDBC connection, RLS, credential/security, PII encryption, append-only audit implementation established by these package-info files; source rights/extraction require separate scoped evidence.（僅繼承來源紀錄，本次未重測。）
- 原共享來源紀錄 `IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/LoginThrottleService.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/TrustedSourceResolver.java)；[固定證據 3](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/AuditService.java)；[固定證據 4](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/application-production.yml)。DB-persistent account/source throttling, trusted-proxy parsing, CSRF Secure HttpOnly refresh cookie, StepUp single-use grants, append-only transaction-bound audit, controlled offline bootstrap, production TLS fail closed.；僅此UPMS實作範圍，不宣稱BASE目標artifact已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=security`；原分類 `A`；具名輸入 A → Security。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0006｜PII

- 責任：敏感資料遮罩、受控加解密介面與最小化規則。非責任：自創密碼學、產品蒐集依據、未確認法定保留期限。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-pii`；Package `com.xk.base.pii`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `REFACTOR_TARGET_EVIDENCE_PENDING`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0012；key=crypto；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Java JCA及已核准遮罩實作；替代 避免收集或由宿主注入保護Provider。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：日誌/例外/序列化零洩漏、金鑰輪替及權限拒絕。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；日誌/例外/序列化零洩漏、金鑰輪替及權限拒絕。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低跨案個資洩漏風險」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：PII；同義輸入不增加 Artifact。
- 原共享來源紀錄 `DEV_SIX_FUNCTION_MODULES_METADATA_AND_SMOKE_ONLY_INCLUDING_WEB`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-persistence/src/main/java/com/xk/base/persistence/package-info.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-datasource-tls/src/main/java/com/xk/base/datasource/tls/package-info.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-security/src/main/java/com/xk/base/security/package-info.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-pii/src/main/java/com/xk/base/pii/package-info.java)；[固定證據 5](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-audit/src/main/java/com/xk/base/audit/package-info.java)。No actual DB/TLS/JDBC connection, RLS, credential/security, PII encryption, append-only audit implementation established by these package-info files; source rights/extraction require separate scoped evidence.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=pii`；原分類 `A`；具名輸入 A → PII。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0007｜Audit

- 責任：通用安全稽核事件、append-only與受控查詢契約。非責任：產品事件規則、任意個資before/after、可覆寫歷史。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-audit`；Package `com.xk.base.audit`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=capabilityId=SFC-0020；key=datascope；kind=HOST_PROVIDED_POLICY_OR_CONTEXT_INPUT_NO_BASE_ARTIFACT_DEPENDENCY；adapterBoundaries=backend=通用最小化稽核事件、append-only與查詢契約；frontend=Operation Log為ADM受控唯讀呈現adapter，不建立第二套稽核來源；nonDuplication=安全稽核資料與UI檢索分責，但共用同一Audit權威事件來源；hostPolicy=資料範圍／身份策略由宿主注入BASE公開SPI，不引入UPMS／ADM artifact或反向依賴。；優先 PostgreSQL權限/Spring事件SPI；替代 宿主既有稽核管線。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：不可修改/刪除、租戶與資料範圍、欄位最小化、追溯完整性。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；不可修改/刪除、租戶與資料範圍、欄位最小化、追溯完整性。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一可追責證據與查詢邊界」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Audit、Operation Log；同義輸入不增加 Artifact。
- 原共享來源紀錄 `DEV_SIX_FUNCTION_MODULES_METADATA_AND_SMOKE_ONLY_INCLUDING_WEB`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-persistence/src/main/java/com/xk/base/persistence/package-info.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-datasource-tls/src/main/java/com/xk/base/datasource/tls/package-info.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-security/src/main/java/com/xk/base/security/package-info.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-pii/src/main/java/com/xk/base/pii/package-info.java)；[固定證據 5](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-audit/src/main/java/com/xk/base/audit/package-info.java)。No actual DB/TLS/JDBC connection, RLS, credential/security, PII encryption, append-only audit implementation established by these package-info files; source rights/extraction require separate scoped evidence.（僅繼承來源紀錄，本次未重測。）
- 原共享來源紀錄 `IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/LoginThrottleService.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/TrustedSourceResolver.java)；[固定證據 3](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/AuditService.java)；[固定證據 4](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/application-production.yml)。DB-persistent account/source throttling, trusted-proxy parsing, CSRF Secure HttpOnly refresh cookie, StepUp single-use grants, append-only transaction-bound audit, controlled offline bootstrap, production TLS fail closed.；僅此UPMS實作範圍，不宣稱BASE目標artifact已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=audit`；原分類 `A,F`；具名輸入 A → Audit、F → Operation Log。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0008｜BOM

- 責任：庫內依賴版本及相容約束清單。非責任：執行碼、自動加入未選用依賴、替代宿主依賴治理。
- 所屬候選：治理／BOM（目標架構基礎層；非 runtime）。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-bom`；Package `未指定／先評估內部 Package`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=；productOwnedDependencies=；adapterBoundaries=；優先 Maven dependencyManagement；替代 宿主已核准BOM與明確版本。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：BOM無執行依賴、乾淨解析、傳遞依賴及全庫同版本。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；BOM無執行依賴、乾淨解析、傳遞依賴及全庫同版本。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中相容版本、減少依賴漂移」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：BOM；同義輸入不增加 Artifact。
- 原共享來源紀錄 `DEV_IMPLEMENTED_VERSION_DECLARATIONS`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/pom.xml)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-bom/pom.xml)。BASE artifacts use0.1.0-SNAPSHOT; three UPMS managed coordinates also use project.version. Managed versions do not create dependency edges, but currently assume identical cross-repo version. No new dependency resolution or immutable release proven.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=bom`；原分類 `A`；具名輸入 A → BOM。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0009｜Validation（優先評估）

- 責任：輸入與型別驗證契約，含台灣格式的可選規則。非責任：證明真實身份/地址、業務資格判定、資料治理服務。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-web`；Package `com.xk.base.web`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REJECTED_DUPLICATE`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=LM/YPY具DTO constraint；RMP有IP/TLS/JSON契約驗證，責任不同；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=general=Contract不引Jakarta，Web或宿主提供輸入validator；taiwan=台灣格式規則作具來源的可選規則集；不驗真實身份或地址；nonDuplication=A與G Validation同ID，Document Validation另限檔案結構/解析風險；優先 Jakarta Validation/JDK；替代 產品明確規則或官方驗證器。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：空值/邊界/Unicode/台灣格式與錯誤碼回歸；格式有效不表示真實。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；空值/邊界/Unicode/台灣格式與錯誤碼回歸；格式有效不表示真實。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「避免格式驗證重複與不一致」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Validation、台灣 Validation；同義輸入不增加 Artifact。
- 優先新抽離判讀：`REJECTED_DUPLICATE`；共通責任 型別/格式/容量檢核、錯誤欄位映射及產品無關constraints。；業務差異 產品規則（配額、訂單狀態）不屬通用Validation；RMP strictIP與TLS failclosed不等於DTO annotation需求。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。Jakarta約束和全局異常映射已存在。 路徑：[backend/src/main/java/com/xk/littleme/upms/dto/AdminAuthDtos.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/upms/dto/AdminAuthDtos.java)；[backend/src/main/java/com/xk/littleme/common/api/GlobalApiExceptionHandler.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/common/api/GlobalApiExceptionHandler.java)；[backend/src/test/java/com/xk/littleme/auth/AdminAuthIntegrationTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/auth/AdminAuthIntegrationTest.java)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。Jakarta約束已存在，產品規則留service。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/order/dto/OrderDtos.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/dto/OrderDtos.java)；[backend/app/src/main/java/com/xk/yupinyuan/common/api/GlobalApiExceptionHandler.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/common/api/GlobalApiExceptionHandler.java)；[backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。已有strict解析/TLS/JSON consumer驗證，不能宣稱完整Jakarta DTO Validation已落地。 路徑：[backend/src/main/java/com/xk/rmp/security/IpLiteral.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/main/java/com/xk/rmp/security/IpLiteral.java)；[backend/src/main/java/com/xk/rmp/database/DatabaseTls.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/main/java/com/xk/rmp/database/DatabaseTls.java)；[backend/src/test/java/com/xk/rmp/security/IpLiteralTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/security/IpLiteralTest.java)；[backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java)。
- 原資料鍵與歷史映射：`key=validation`；原分類 `A,G`；具名輸入 A → Validation、G → 台灣 Validation。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0010｜Time（優先評估）

- 責任：Clock注入、Instant/時區轉換與時間計算契約。非責任：排程引擎、工作日政策、把預設時區當業務需求。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-contract`；Package `com.xk.base.contract`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REJECTED_DUPLICATE`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=LM/YPY Clock實作＋RMPtimestamp/租戶時區spec；無獨立Time框架價值證據；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=；productOwnedDependencies=；adapterBoundaries=；優先 java.time/Clock；替代 宿主注入Clock及時區。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：閏日/DST/時區/時鐘跳動、序列化與可重現測試。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；閏日/DST/時區/時鐘跳動、序列化與可重現測試。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「提升可測性與跨時區一致性」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Time；同義輸入不增加 Artifact。
- 優先新抽離判讀：`REJECTED_DUPLICATE`；共通責任 可測Clock注入、ISO時間序列化及時區邊界，不包產品營業/年度規則。；業務差異 LM限流/訂單時限；YPY營業/保留；RMP7/1年度/租戶時區，政策差異不應變共用業務。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。Clock注入與測試已有。 路徑：[backend/src/main/java/com/xk/littleme/security/throttle/InMemoryLoginAttemptLimiter.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/security/throttle/InMemoryLoginAttemptLimiter.java)；[backend/src/test/java/com/xk/littleme/security/throttle/InMemoryLoginAttemptLimiterTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/security/throttle/InMemoryLoginAttemptLimiterTest.java)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。Clock/ZoneId產品用途存在。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/PublicGroupOrderService.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/PublicGroupOrderService.java)；[backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportPeriod.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportPeriod.java)；[backend/app/src/test/java/com/xk/yupinyuan/report/service/ReportPeriodTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/report/service/ReportPeriodTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_AND_CONTRACT`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。目前只有OffsetDateTime契約檢查與時區spec，未有runtime Clock策略。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)；[backend/src/test/java/com/xk/rmp/contract/ResponseContract.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContract.java)；[backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java)。
- 原資料鍵與歷史映射：`key=time`；原分類 `A`；具名輸入 A → Time。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=L`、`indicativePersonHoursPerMonth=[0.5, 2]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0011｜Serialization

- 責任：公開型別序列化適配、版本與欄位一致性。非責任：自定通用JSON框架、將Jackson滲入純JavaContract。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-web`；Package `com.xk.base.web`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring既有Jackson適配；替代 宿主官方ObjectMapper設定。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：null/時間/未知欄位/數值精度及契約回放，禁止敏感欄位洩漏。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；null/時間/未知欄位/數值精度及契約回放，禁止敏感欄位洩漏。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「避免跨庫序列化差異」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Serialization；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=serialization`；原分類 `A`；具名輸入 A → Serialization。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0012｜Crypto（優先評估）

- 責任：安全隨機、雜湊與核准加解密原語之窄介面。非責任：自創演算法/協定、密碼政策/PII流程的第二套實作。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-security`；Package `com.xk.base.security`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REJECTED_DUPLICATE`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=2個JCA PII實作＋RMP AES/HMAC規格；不擴DEC0012 PII/Security例外；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=core=JCA/Spring Security Crypto提供原語；Security/PII依既有責任使用；nonDuplication=不另建Crypto artifact，不複製PasswordEncoder/PII保護流程，不自創演算法；優先 Java JCA/Spring Security Crypto；替代 直接使用已核准官方Provider。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：已知向量、隨機性API、金鑰輪替/錯鑰/篡改拒絕、演算法停用相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；已知向量、隨機性API、金鑰輪替/錯鑰/篡改拒絕、演算法停用相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一安全原語使用，減少誤用」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Crypto；同義輸入不增加 Artifact。
- 優先新抽離判讀：`REJECTED_DUPLICATE`；共通責任 使用JCA與Spring Security既有演算法的鑰匙管理、PII保護及安全hash適配，不自創演算法。；業務差異 LM/YPY AES-GCM+HMAC盲索引schema不同；RMP加密個資/OTP/spec多租戶與輪替策略不同。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。JDK Cipher/Mac等已有實作；不複製實值或客戶程式。 路徑：[backend/src/main/java/com/xk/littleme/security/pii/PiiCipher.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/security/pii/PiiCipher.java)；[backend/src/main/java/com/xk/littleme/security/TokenHashing.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/security/TokenHashing.java)；[backend/src/test/java/com/xk/littleme/security/pii/PiiCipherTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/security/pii/PiiCipherTest.java)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。JDK-only AES/HMAC既有；module新建無必要。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/common/pii/PiiProtector.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/common/pii/PiiProtector.java)；[backend/app/src/test/java/com/xk/yupinyuan/common/pii/PiiProtectorTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/common/pii/PiiProtectorTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。D-24及§3.3/5.3規格有PII與OTP加密hash需求，無新Crypto執行碼。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=crypto`；原分類 `A`；具名輸入 A → Crypto。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0013｜Cache（優先評估）

- 責任：可替換快取SPI、鍵/TTL/失效與租戶隔離。非責任：權限或交易資料唯一來源、預設Redis或分散式服務。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=未有3個相同責任cache需求；no-store、瀏覽器session、限流map不當通用Cache；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `FIXED_SHARED_BASELINE_PLUS_THREE_PRODUCT_READONLY_ASSESSMENT`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Cache/已核准Caffeine；替代 不用快取、PostgreSQL查詢優化。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：失效/過期/穿透/租戶鍵/並發與快取故障降級。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；失效/過期/穿透/租戶鍵/並發與快取故障降級。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在有量測收益時減少重複讀取」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Cache；同義輸入不增加 Artifact。
- 優先新抽離判讀：`DESIGN_ONLY`；共通責任 明確TTL/失效、鍵命名與租戶分區、容量上限，權限/交易來源仍由權威DB判定。；業務差異 LM/YPY API no-store與session儲存非共享Cache；RMP Caffeine是即時撤銷策略，需安全失效保障。；可抽離 `false`，非工程授權。
- 原共享來源紀錄 `IMPLEMENTED_CACHE_ADAPTER_CONTRACT_PENDING`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/DictionaryProvider.tsx)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/dictionary-cache.ts)；[固定證據 3](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/dictionary-adapter.ts)；[固定證據 4](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/IdentityConsole.tsx)。批次字典Adapter、30分鐘TTL、併發合併、失效重載、依User/Tenant/Membership/Org/Permissions隔離；舊預設POST dictionaries/batch adapter存在；IdentityConsole明確注入pendingAdapter，正式service未確認；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`NO_GENERAL_IMPLEMENTATION_FOUND`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。掃描@Cache/Caffeine未命中；session存取不算通用cache實作。 路徑：[frontend/admin/src/lib/api/client.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/api/client.ts)；[frontend/admin/src/lib/auth/session.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/auth/session.ts)；[frontend/admin/src/lib/auth/session.test.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/auth/session.test.ts)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`NO_GENERAL_IMPLEMENTATION_FOUND`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。cache:no-store明確要求不快取；未找到Spring Cache/Caffeine runtime實作。 路徑：[frontend/admin/src/api.ts](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/frontend/admin/src/api.ts)；[backend/app/src/main/java/com/xk/yupinyuan/security/SecurityConfig.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/security/SecurityConfig.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。§1.1/1.3 Caffeine撤銷快取與後續多實例方案；POM/main source未落實。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=cache`；原分類 `A`；具名輸入 A → Cache。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0014｜Lock（優先評估）

- 責任：交易範圍的鎖與競態協調適配。非責任：取代唯一鍵/外鍵/檢查約束、宣稱分散式exactly-once。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-persistence`；Package `com.xk.base.persistence`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REJECTED_DUPLICATE`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=LM/YPY悲觀鎖＋RMPFOR UPDATE/SKIP LOCKEDspec，無自建鎖框架理由；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0019；key=concurrency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL row/advisory lock/JPA；替代 唯一約束/樂觀鎖/條件更新。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：雙連線競態、死鎖/逾時/失敗釋放、交易完整性與租戶範圍。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；雙連線競態、死鎖/逾時/失敗釋放、交易完整性與租戶範圍。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低競態實作錯誤」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Lock；同義輸入不增加 Artifact。
- 優先新抽離判讀：`REJECTED_DUPLICATE`；共通責任 把交易/鎖定/逾時/樂觀版本與完整性約束配合；不承諾分散式鎖或exactly-once。；業務差異 LM庫存/退款、YPY餐飲quota，RMP活動容量/租戶隔離；鎖粒度/排序屬各產品交易。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。PESSIMISTIC_WRITE與並行/約束測試存在。 路徑：[backend/src/main/java/com/xk/littleme/order/repository/OrderRepository.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/repository/OrderRepository.java)；[backend/src/main/java/com/xk/littleme/catalog/repository/ProductRepository.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/catalog/repository/ProductRepository.java)；[backend/src/test/java/com/xk/littleme/order/CheckoutOrderApiTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/order/CheckoutOrderApiTest.java)；[backend/src/test/java/com/xk/littleme/persistence/SchemaConstraintTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/persistence/SchemaConstraintTest.java)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。實際JPA鎖與quota concurrency測試，不算多個專案。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/quota/repository/DailyQuotaRepository.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/quota/repository/DailyQuotaRepository.java)；[backend/app/src/main/java/com/xk/yupinyuan/order/repository/CustomerOrderRepository.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/repository/CustomerOrderRepository.java)；[backend/app/src/test/java/com/xk/yupinyuan/quota/QuotaConcurrencyIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/quota/QuotaConcurrencyIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。§2.3/3.3/6鎖/容量CHECK有明確設計，runtime lock/容量驗收未落實。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=lock`；原分類 `A`；具名輸入 A → Lock。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0015｜Idempotency（優先評估）

- 責任：請求冪等鍵、結果重放與原子狀態轉換契約。非責任：業務成功保證、跨服務exactly-once、付款規則。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `APPROVAL_REQUIRED`；來源生命週期 `DESIGN_ONLY`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=2個實作＋1個實質規格（RMP draft/待複驗）；不宣稱正式三振已完成；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `FIXED_SHARED_BASELINE_PLUS_THREE_PRODUCT_READONLY_ASSESSMENT`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0014；key=lock；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL唯一約束及交易；替代 業務天然唯一鍵/條件更新。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：重複/並行/衝突payload/執行中/失敗重試/TTL及授權隔離。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；重複/並行/衝突payload/執行中/失敗重試/TTL及授權隔離。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「避免重送造成重複副作用」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Idempotency；同義輸入不增加 Artifact。
- 優先新抽離判讀：`APPROVAL_REQUIRED`；共通責任 請求識別、payload指紋、相同請求回放、異內容重用拒絕、並行唯一效果與失敗重試邊界。；業務差異 LM body key/拆單和庫存預留；YPY header key/HMAC及餐飲quota；RMP tenant/principal scoped UUID與JSON回放設計。；可抽離 `false`，非工程授權。
- 原共享來源紀錄 `ERROR_CODES_ONLY_NO_EXECUTION_IMPLEMENTATION_FOUND`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/BaseErrorCode.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/test/java/com/xk/base/contract/ContractTypesTest.java)。IDEMPOTENCY_IN_PROGRESS and IDEMPOTENCY_KEY_MISMATCH enum entries do not implement key storage, duplicate request exclusion, result replay, TTL or transaction guarantees. No Idempotency production class/path found across all16 remote branch production trees or archived legacy.（僅繼承來源紀錄，本次未重測。）
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。測試檔有idempotentRetry與並行不超賣；不是本輪執行PASS。 路徑：[backend/src/main/java/com/xk/littleme/order/service/CheckoutService.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/service/CheckoutService.java)；[backend/src/main/java/com/xk/littleme/order/domain/CheckoutGroup.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/domain/CheckoutGroup.java)；[backend/src/test/java/com/xk/littleme/order/CheckoutOrderApiTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/order/CheckoutOrderApiTest.java)；[docs/evidence/pr4b-gate1.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/evidence/pr4b-gate1.md)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。測試含同key重播與8個並行請求恰一筆；測試案例數不計專案數。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/order/service/PublicOrderService.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/service/PublicOrderService.java)；[backend/app/src/main/java/com/xk/yupinyuan/common/domain/RequestFingerprint.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/common/domain/RequestFingerprint.java)；[backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/groupbuy/GroupOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/groupbuy/GroupOrderIntegrationTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。§3.3 idempotency_keys、§3.6／3.7規格與錯誤碼實在；實際執行管線未實作。規格D項載核定但文件仍draft/待複驗，不自行補認第三案完整核准。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)；[backend/src/main/java/com/xk/rmp/shared/RmpErrorCode.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/main/java/com/xk/rmp/shared/RmpErrorCode.java)。
- 原資料鍵與歷史映射：`key=idempotency`；原分類 `A`；具名輸入 A → Idempotency。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0016｜Query

- 責任：查詢條件、分頁排序與前端查詢狀態適配的共通契約。非責任：通用任意SQL建構器、業務篩選或無界跨租戶查詢。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-persistence`；Package `com.xk.base.persistence`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=capabilityId=SFC-0020；key=datascope；kind=HOST_PROVIDED_POLICY_OR_CONTEXT_INPUT_NO_BASE_ARTIFACT_DEPENDENCY；adapterBoundaries=backend=BASE或產品Repository查詢契約，實際資料範圍由後端強制；frontend=ADM api-client/現有workspace查詢狀態適配，不新增獨立Query package；nonDuplication=後端查詢權限與前端狀態機是同一能力的不同adapter，互不替代；hostPolicy=資料範圍／身份策略由宿主注入BASE公開SPI，不引入UPMS／ADM artifact或反向依賴。；優先 Spring Data規格/JDK型別；前端宿主既有查詢能力；替代 產品Repository與既有前端query工具。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：允許欄位/注入/分頁界線、取消/失敗與資料範圍傳遞。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；允許欄位/注入/分頁界線、取消/失敗與資料範圍傳遞。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一查詢契約而保留產品語意」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Query；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_DIFFERENT_CONTRACTS`：[固定證據 1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/PageQuery.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/PageResult.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/PageQuery.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/CursorResult.java)。Old page1/pageSize15/sort/order/offset/isDescending versus dev page0/size20 and different response names; no migration adapters verified.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=query`；原分類 `A,F`；具名輸入 A → Query、F → Query。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0017｜Transaction

- 責任：交易邊界與傳播、隔離層級及回滾使用指引/SPI。非責任：分散式交易平台、吞掉部分失敗、決定業務原子性。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-persistence`；Package `com.xk.base.persistence`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Transaction/PostgreSQL；替代 產品直接使用官方宣告式交易。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：commit/rollback/巢狀傳播/隔離/逾時與重試安全性。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；commit/rollback/巢狀傳播/隔離/逾時與重試安全性。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低交易語意誤用」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Transaction；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=transaction`；原分類 `A`；具名輸入 A → Transaction。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0018｜Migration

- 責任：模組Migration設計/資源與相容版本契約。非責任：自動替產品排序或執行、高權限長駐、修改已套用版本。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-persistence`；Package `com.xk.base.persistence`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有核准Flyway；替代 產品唯一Migration執行器。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：空庫/支援版本升級/不可逆列示/備份還原及版本衝突。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；空庫/支援版本升級/不可逆列示/備份還原及版本衝突。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「提升可預期升級與回復」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Migration；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=migration`；原分類 `A`；具名輸入 A → Migration。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0019｜Concurrency

- 責任：並行控制原語、取消與資源界限使用契約。非責任：業務一致性策略、另建執行緒框架、無界佇列。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK concurrency/PostgreSQL原子更新；替代 宿主執行器與資料庫約束。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：競態/取消/飢餓/資源耗盡/逾時、明確可見性語意。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；競態/取消/飢餓/資源耗盡/逾時、明確可見性語意。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低資料競態與執行資源風險」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Concurrency；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=concurrency`；原分類 `A`；具名輸入 A → Concurrency。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0020｜Data Scope

- 責任：資料範圍授權SPI、租戶/組織/擁有者限制傳遞與前端展示適配。非責任：硬編碼產品角色/組織政策、以查詢參數替代後端授權。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0069；key=policy；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0089；key=tenant；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=backend=UPMS core Policy SPI+選配tenant RLS，產品定義實際資料範圍；frontend=rbac/admin-shell僅呈現範圍或受控篩選，不產生授權；nonDuplication=A與E同一Data Scope ID；資料層過濾不得由前端Guard取代；優先 UPMS Policy SPI/PostgreSQL RLS；替代 產品自有後端授權規則。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：讀寫/關聯/批次/匯入匯出範圍、缺context拒絕、前端不可擴權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；讀寫/關聯/批次/匯入匯出範圍、缺context拒絕、前端不可擴權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中隔離契約而讓產品保有政策」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Data Scope；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=datascope`；原分類 `A,E`；具名輸入 A → Data Scope、E → Data Scope。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0021｜Soft Delete

- 責任：刪除狀態/可見性與唯一約束相容設計。非責任：把軟刪除當法定刪除、產品保留政策、自動清理真實資料。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-persistence`；Package `com.xk.base.persistence`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0016；key=query；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0018；key=migration；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Data/PostgreSQL partial index；替代 產品明確生命週期與實體刪除。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：已刪資料查詢/復原/關聯/唯一鍵/隔離及Migration回歸。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；已刪資料查詢/復原/關聯/唯一鍵/隔離及Migration回歸。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「避免每案隱性可見性差異」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Soft Delete；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=softdelete`；原分類 `A`；具名輸入 A → Soft Delete。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0022｜Sequence

- 責任：技術識別/序號產生SPI與並發唯一性。非責任：業務編號規則、無缺號承諾、全公司集中編號服務。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-persistence`；Package `com.xk.base.persistence`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0019；key=concurrency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL sequences/JDK UUID；替代 產品既有核准主鍵策略。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：並發唯一/交易回滾/跨節點/格式遷移；不保證連號無缺口。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；並發唯一/交易回滾/跨節點/格式遷移；不保證連號無缺口。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「將技術識別與業務編號分離」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Sequence；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=sequence`；原分類 `A`；具名輸入 A → Sequence。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0023｜History

- 責任：版本歷程/變更快照的存取與相容契約。非責任：取代安全Audit、存敏感完整值、產品保留政策。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `xk-base-persistence`；Package `com.xk.base.persistence`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0006；key=pii；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=capabilityId=SFC-0020；key=datascope；kind=HOST_PROVIDED_POLICY_OR_CONTEXT_INPUT_NO_BASE_ARTIFACT_DEPENDENCY；adapterBoundaries=hostPolicy=資料範圍／身份策略由宿主注入BASE公開SPI，不引入UPMS／ADM artifact或反向依賴。；優先 PostgreSQL版本表/已核准JPA策略；替代 產品明確歷史Schema。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：快照一致/讀取授權/遮罩/升級及還原，不與Audit混寫。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；快照一致/讀取授權/遮罩/升級及還原，不與Audit混寫。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「使歷史能力可控且可追溯」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：History；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=history`；原分類 `A`；具名輸入 A → History。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0024｜Batch

- 責任：可界限批次處理、分塊/檢查點與錯誤回報契約。非責任：業務批次流程、預設引入大型Batch框架、無限重跑。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0038；key=checkpoint；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0019；key=concurrency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK streams/已核准Spring批次能力；替代 產品有限分塊交易。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：容量上限/分塊原子性/取消/重跑/部分失敗及記憶體界限。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；容量上限/分塊原子性/取消/重跑/部分失敗及記憶體界限。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低大批資料處理風險」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Batch；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=batch`；原分類 `A`；具名輸入 A → Batch。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0025｜Archive

- 責任：歸檔格式/檢索/完整性與保留策略介面。非責任：自行決定法定保留、刪原件、日常全庫雙備份要求。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0057；key=oss；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0020；key=datascope；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有授權儲存/校驗機制；替代 產品依DOC0068最小保全。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：校驗/可取回/權限/保留凍結/回復與到期管理授權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；校驗/可取回/權限/保留凍結/回復與到期管理授權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「讓必要長期資料可驗證取回」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Archive；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=archive`；原分類 `A`；具名輸入 A → Archive。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0026｜Datasource

- 責任：受控資料源配置與連線資源生命週期適配。非責任：預設多資料源/分片、自動建立DB、保存連線實值。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring DataSource/JDBC；替代 宿主官方自動組態。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：資源釋放/池界限/配置覆寫/租戶路由不串線與TLS強制。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；資源釋放/池界限/配置覆寫/租戶路由不串線與TLS強制。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少重複連線資源管理」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Datasource；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=datasource`；原分類 `A`；具名輸入 A → Datasource。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0027｜Reconciliation

- 責任：比對/對帳技術模型、差異與人工確認契約。非責任：付款/財稅判定、靜默修正來源、客戶業務沖帳。
- 所屬候選：Foundation Core 既有責任或庫內 package 候選，非自動納入 Core。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0023；key=history；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL/JDK明確比對；替代 產品具體對帳流程。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：重複來源/差異/精度/同批重跑/人工核准與稽核。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；重複來源/差異/精度/同批重跑/人工核准與稽核。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「提升跨來源一致性查核效率」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Reconciliation；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=reconciliation`；原分類 `A`；具名輸入 A → Reconciliation。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0028｜HTTP Integration（優先評估）

- 責任：受控HTTP客戶端、連線/讀取逾時及傳輸適配。非責任：客戶API流程、無條件重試、預設新增外部服務。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=兩案frontend fetch＋RMP外部驗證供應商規格，未證3個同型backend整合需求；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=core=後端對外HTTP機制，不含產品業務對接；nonDuplication=D Integration組合此機制；ADM api-client是瀏覽器adapter而非第二套後端HTTP框架；優先 Spring RestClient/HTTP Interface；替代 JDK HttpClient或宿主已核准客戶端。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：SSRF/重導/大小/逾時/TLS/敏感遮罩/取消與非冪等重試拒絕。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；SSRF/重導/大小/逾時/TLS/敏感遮罩/取消與非冪等重試拒絕。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少HTTP安全與錯誤處理重複」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：HTTP Integration；同義輸入不增加 Artifact。
- 優先新抽離判讀：`DESIGN_ONLY`；共通責任 可替換transport、timeout、錯誤/契約適配、可取消請求與受控retry。；業務差異 LM/YPY管理前端對自家API，LM R2走S3 SDK；RMP Turnstile/SMTP不是相同fetch包裝責任。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。前端fetch與S3 SDK adapter存在，不能互當三個HTTP消費者。 路徑：[frontend/admin/src/lib/api/client.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/api/client.ts)；[backend/src/main/java/com/xk/littleme/media/R2Storage.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/media/R2Storage.java)；[frontend/admin/src/lib/api/client.test.ts](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/admin/src/lib/api/client.test.ts)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。現有自家API fetch adapter，不是通用server HTTP整合。 路徑：[frontend/admin/src/api.ts](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/frontend/admin/src/api.ts)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。D-22 Turnstile及D-14 SMTP具需求規格；backend RestClient adapter未見。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=httpintegration`；原分類 `B`；具名輸入 B → HTTP Integration。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0029｜Retry

- 責任：有限次數/退避/預算與可重試錯誤的技術政策SPI。非責任：對非冪等副作用無條件重試、掩蓋持續失敗。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring官方既有重試能力/明確JDK邏輯；替代 宿主既有retry或不重試。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：非冪等拒絕、最大嘗試/總逾時/抖動/取消與錯誤保留。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；非冪等拒絕、最大嘗試/總逾時/抖動/取消與錯誤保留。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在明確安全條件下吸收短暫失敗」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Retry；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=retry`；原分類 `B`；具名輸入 B → Retry。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0030｜Resilience

- 責任：隔艙/熔斷/限流與故障隔離的窄SPI。非責任：重試的第二套實作、預設熔斷平台/外部依賴。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0029；key=retry；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0019；key=concurrency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0048；key=observability；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring官方及已核准韌性能力；替代 逾時/資源上限/產品降級策略。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：半開/恢復/資源界限/故障級聯與租戶公平性。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；半開/恢復/資源界限/故障級聯與租戶公平性。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「隔離不穩定相依並控制資源」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Resilience；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=resilience`；原分類 `B`；具名輸入 B → Resilience。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0031｜Event（優先評估）

- 責任：事件型別、發布/訂閱SPI與交易/交付語意。非責任：業務事件清單、跨系統exactly-once、預設Broker。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=YPY1個ApplicationEvent實作；LM只跨模組規約；RMP event是活動領域不計事件bus；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Events/候選Spring Modulith；替代 直接呼叫或產品既有事件機制。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：commit前後/回滾/重複/順序/handler失敗/版本相容語意。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；commit前後/回滾/重複/順序/handler失敗/版本相容語意。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低同步耦合並固定交付限制」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Event；同義輸入不增加 Artifact。
- 優先新抽離判讀：`DESIGN_ONLY`；共通責任 明確交易前後發送、同步/非同步交付、重複/失敗語意與payload版本，不將領域名稱當事件基建。；業務差異 YPY通知記錄與訂單交易結合；LM規約並無runtime發佈；RMP活動/付款歷程不是泛用event bus。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`RULE_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。規約允ApplicationEvent；掃描main Java publishEvent/@EventListener未命中。 路徑：[AGENTS.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/AGENTS.md)；[docs/architecture-and-db-spec.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/architecture-and-db-spec.md)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。Spring publisher/listener可見；註解含outbox字樣不等於可靠outbox dispatcher已完成。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/common/event/NotificationRequestedEvent.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/common/event/NotificationRequestedEvent.java)；[backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationRecorder.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationRecorder.java)；[backend/app/src/main/java/com/xk/yupinyuan/order/service/OrderLifecycle.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/service/OrderLifecycle.java)；[backend/app/src/test/java/com/xk/yupinyuan/notify/NotificationIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/notify/NotificationIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/notify/service/NotificationRecorderTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/notify/service/NotificationRecorderTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`NOT_FOUND_FOR_INFRASTRUCTURE`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。event/registration/payment_events是業務活動與狀態紀錄；未找到ApplicationEvent publisher/listener或通用Event能力。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=event`；原分類 `B`；具名輸入 B → Event。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0032｜Outbox

- 責任：同交易記錄待送事件與受控派送/重試契約。非責任：Broker營運、業務流程、單憑outbox保證端到端exactly-once。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0031；key=event；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0037；key=lease；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0038；key=checkpoint；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL交易/候選Modulith；替代 產品現有同交易事件表。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：交易回滾/重送/租約/順序/毒訊息與清理保留。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；交易回滾/重送/租約/順序/毒訊息與清理保留。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少資料成功但事件遺失窗口」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Outbox；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=outbox`；原分類 `B`；具名輸入 B → Outbox。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0033｜Inbox

- 責任：消費端去重/處理紀錄與交易邊界。非責任：替代業務唯一約束、永久存所有payload。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0031；key=event；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL唯一約束/交易；替代 產品冪等處理。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：重複/並行/先記錄後失敗/重跑/保留與隔離。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；重複/並行/先記錄後失敗/重跑/保留與隔離。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低事件重送重複副作用」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Inbox；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=inbox`；原分類 `B`；具名輸入 B → Inbox。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0034｜Messaging

- 責任：訊息傳輸介面與交付語意適配。非責任：預設Kafka/RabbitMQ、提供託管Broker、業務Topic命名。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0031；key=event；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0011；key=serialization；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 現有核准傳輸/Spring官方抽象；替代 資料庫outbox或同步呼叫。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：交付保證/序列化/背壓/重複/失敗/敏感payload與授權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；交付保證/序列化/背壓/重複/失敗/敏感payload與授權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「將傳輸實作與領域處理分離」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Messaging；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=messaging`；原分類 `B`；具名輸入 B → Messaging。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0035｜Scheduler（優先評估）

- 責任：時程觸發SPI、時區/重複執行/失敗控制。非責任：客戶工作流程、預設Quartz或常駐排程服務。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `APPROVAL_REQUIRED`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=2個排程實作＋RMP實質逾期/清除spec，第三規格正式驗收未確認；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0036；key=task；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0037；key=lease；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Scheduling/Java Time；替代 宿主單機排程；有證據才評Quartz。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：DST/時區/誤觸發/重複/漏跑/停機恢復/失敗取消與租戶隔離。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；DST/時區/誤觸發/重複/漏跑/停機恢復/失敗取消與租戶隔離。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一排程安全邊界與測試」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Scheduler；同義輸入不增加 Artifact。
- 優先新抽離判讀：`APPROVAL_REQUIRED`；共通責任 受控排程、時區/重複執行、租約與失敗重試等技術機制；不搬入產品週期規則。；業務差異 LM每10分鐘訂單釋放/媒體清掃；YPY每分鐘團訂quota釋放；RMP逐租戶候補/資料刪除冷靜期。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。@Scheduled已存在；未查得獨立MediaSweepJob重複啟動驗收，此缺口保留。 路徑：[backend/src/main/java/com/xk/littleme/order/service/OverdueOrderReleaseJob.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/service/OverdueOrderReleaseJob.java)；[backend/src/main/java/com/xk/littleme/catalog/service/MediaSweepJob.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/catalog/service/MediaSweepJob.java)；[backend/src/test/java/com/xk/littleme/order/OrderCancellationApiTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/order/OrderCancellationApiTest.java)；[docs/evidence/pr4c-gate1.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/evidence/pr4c-gate1.md)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。已有重跑/保留釋放相關測試程式；本輪未跑。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/GroupHoldReleaseScheduler.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/GroupHoldReleaseScheduler.java)；[backend/app/src/test/java/com/xk/yupinyuan/groupbuy/GroupHoldReleaseIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/groupbuy/GroupHoldReleaseIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/groupbuy/service/GroupHoldReleaseUnitTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/groupbuy/service/GroupHoldReleaseUnitTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。§5.3冷靜期、§6每分鐘SKIP LOCKED釋放需求；未見@Scheduled runtime。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=scheduler`；原分類 `B`；具名輸入 B → Scheduler。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0036｜Task

- 責任：技術工作狀態、取消/重試及受控執行SPI。非責任：專案管理工單系統、客戶任務流程、無界執行器。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0019；key=concurrency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0038；key=checkpoint；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0048；key=observability；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK Executor/Spring Task；替代 產品有限背景工作。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：取消/重送/執行器耗盡/狀態轉換與停機恢復。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；取消/重送/執行器耗盡/狀態轉換與停機恢復。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少背景工作基礎處理重複」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Task；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=task`；原分類 `B`；具名輸入 B → Task。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0037｜Lease

- 責任：有期限工作擁有權、續租與fencing契約。非責任：取代DB完整性鎖、以過期時間宣稱分散式一致性。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0014；key=lock；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL條件更新及fencing token；替代 單節點受控執行。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：雙工作者/續租失敗/時鐘漂移/過期舊持有者與隔離。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；雙工作者/續租失敗/時鐘漂移/過期舊持有者與隔離。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「避免多執行者重複處理」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Lease；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=lease`；原分類 `B`；具名輸入 B → Lease。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0038｜Checkpoint

- 責任：可重跑工作的進度/游標與持久化契約。非責任：保證外部副作用已成功、任意業務回復點。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL/JDK明確游標；替代 產品既有任務進度。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：進度與結果原子性/重啟/游標過期/版本升級及重放。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；進度與結果原子性/重啟/游標過期/版本升級及重放。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低長工作失敗的重做量」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Checkpoint；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=checkpoint`；原分類 `B`；具名輸入 B → Checkpoint。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0039｜State Machine

- 責任：狀態/轉移規則表示與一致性驗證SPI。非責任：內建客戶訂單/核決流程、預設重型狀態機框架。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0019；key=concurrency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK明確轉移表/產品狀態型別；替代 產品直接列舉+條件更新。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：不合法轉移/並行/重放/版本遷移與可達性。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；不合法轉移/並行/重放/版本遷移與可達性。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「讓狀態規則可明確驗證」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：State Machine；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=statemachine`；原分類 `B`；具名輸入 B → State Machine。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0040｜Compensation

- 責任：已確認副作用的補償契約、人工處理與稽核。非責任：宣稱補償等於回滾、替產品決定退款/反沖規則。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0031；key=event；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0023；key=history；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 產品明確補償handler/交易紀錄；替代 人工處理單與受控重試。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：補償失敗/重複/不可逆/部分成功及人工核准。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；補償失敗/重複/不可逆/部分成功及人工核准。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「可追蹤處理跨邊界部分失敗」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Compensation；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=compensation`；原分類 `B`；具名輸入 B → Compensation。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0041｜Dead Letter

- 責任：毒訊息/最終失敗隔離與受控重放介面。非責任：自動丟棄錯誤、無權限重放、預設外部DLQ。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0034；key=messaging；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有核准傳輸或資料庫隔離表；替代 人工錯誤佇列。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：敏感payload/租戶隔離/重放授權/去重/保留期限及稽核。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；敏感payload/租戶隔離/重放授權/去重/保留期限及稽核。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「讓最終失敗可診斷與安全處置」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Dead Letter；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=deadletter`；原分類 `B`；具名輸入 B → Dead Letter。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0042｜Test Support（優先評估）

- 責任：共用測試斷言/工具與前端Test Utils適配。非責任：產品私有測試資料、以三個測試取代三個獨立專案證據。
- 所屬候選：Foundation Testing 長期候選；測試用途，非 runtime。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `test source / fixture candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=2個同型Spring/PG fixture實作＋RMP不同型Consumer契約助手；共用責任仍待切片對照；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `FIXED_SHARED_BASELINE_PLUS_THREE_PRODUCT_READONLY_ASSESSMENT`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=backend=JVM測試來源/內部support候選，不自動新增JAR；frontend=frontend既有workspace內test-utils候選，不自動新增npm package；nonDuplication=Test Utils為前端adapter，同一Catalog能力；Test Fixtures/Consumer Test仍各有不同責任；優先 JUnit及宿主既有前端測試工具；替代 各庫test source內部工具。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：不混入runtime依賴、工具自身正反例、消費端乾淨引用與版本相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；不混入runtime依賴、工具自身正反例、消費端乾淨引用與版本相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少測試樣板與提高契約一致性」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Test Support、Test Utils；同義輸入不增加 Artifact。
- 優先新抽離判讀：`APPROVAL_REQUIRED`；共通責任 重用合成資料建置、契約斷言、DB隔離與測試資源生命週期；只抽產品無關輔助。；業務差異 LM商城帳號/訂單fixture、YPY餐飲API fixture、RMP純JSON/TLS consumer斷言的生命週期不同，不能把三種輔助直接當同一testkit。；可抽離 `false`，非工程授權。
- 原共享來源紀錄 `LIMITED_IMPLEMENTED_CLASSIFIER_AND_TEST_TOOLING; NOT_A_SEPARATE_TEST_SUPPORT_ARTIFACT`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/pom.xml)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/test/java/com/xk/base/contract/ResponseContract.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/tests/contract/README.md)；[固定證據 4](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/test/consumer/src/test/java/com/xk/consumer/JarConsumerIntegrationTest.java)；[固定證據 5](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/scripts/run-candidate-gate.py)；[固定證據 6](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/scripts/package-evidence.py)。ResponseContract tests classifier exists; W1-F consumer replay explicitly not run. Legacy candidate runner/archiving/security test tools exist but were removed from dev and preserved in archive. No new xk-base-test-support module or three-project evidence.（僅繼承來源紀錄，本次未重測。）
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。Spring Security＋真實PG合成帳號fixture；現成程式存在，但本輪未重跑。 路徑：[backend/src/test/java/com/xk/littleme/auth/AuthTestSupport.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/auth/AuthTestSupport.java)；[backend/src/test/java/com/xk/littleme/persistence/PostgresIntegrationTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/persistence/PostgresIntegrationTest.java)；[backend/src/test/java/com/xk/littleme/auth/AdminAuthIntegrationTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/auth/AdminAuthIntegrationTest.java)；[docs/evidence/pr3-gate1.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/evidence/pr3-gate1.md)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。多個fixture仍只算一個餐飲專案。 路徑：[backend/app/src/test/java/com/xk/yupinyuan/support/OrderApiTestSupport.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/support/OrderApiTestSupport.java)；[backend/app/src/test/java/com/xk/yupinyuan/support/AdminApiTestSupport.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/support/AdminApiTestSupport.java)；[backend/app/src/test/java/com/xk/yupinyuan/persistence/PostgresIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/persistence/PostgresIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/PublicOrderIntegrationTest.java)；[docs/evidence/pr4b-gate1.md](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/docs/evidence/pr4b-gate1.md)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。現有consumer斷言，不是已完成共用runtime library或通用Spring/PG fixture。 路徑：[backend/src/test/java/com/xk/rmp/contract/ResponseContract.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContract.java)；[backend/src/test/java/com/xk/rmp/contract/DbTlsContractTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/DbTlsContractTest.java)；[backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContractTest.java)；[docs/evidence/S4-01.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/evidence/S4-01.md)。
- 原資料鍵與歷史映射：`key=testsupport`；原分類 `C,F`；具名輸入 C → Test Support、F → Test Utils。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0043｜Test Fixtures

- 責任：可重現合成資料與已聲明限制的測試Fixture。非責任：真實客戶資料、宣稱Fixture成功等同產品UAT。
- 所屬候選：Foundation Testing 長期候選；測試用途，非 runtime。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `test source / fixture candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0042；key=testsupport；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK builders/JSON合成資料；替代 每產品本地合成Fixture。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：確定性/資料隔離/種子重現、無憑證與個資、Fixture版本相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；確定性/資料隔離/種子重現、無憑證與個資、Fixture版本相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低建測試環境與樣本成本」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Test Fixtures；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=testfixtures`；原分類 `C`；具名輸入 C → Test Fixtures。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0044｜Consumer Test

- 責任：真正套件/快照的隔離消費案例與相容測試。非責任：真實產品UAT、只測workspace symlink、預填相容性。
- 所屬候選：Foundation Testing 長期候選；測試用途，非 runtime。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `test source / fixture candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0042；key=testsupport；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0043；key=testfixtures；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Maven隔離local repo/npm pack；替代 既有授權隔離消費端。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：BASE獨立/UPMS單多租戶/ADM真包、依賴解析/API ABI exports。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；BASE獨立/UPMS單多租戶/ADM真包、依賴解析/API ABI exports。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「提早識別封裝與宿主整合缺陷」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Consumer Test；同義輸入不增加 Artifact。
- 原共享來源紀錄 `LIMITED_IMPLEMENTED_CLASSIFIER_AND_TEST_TOOLING; NOT_A_SEPARATE_TEST_SUPPORT_ARTIFACT`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/pom.xml)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/test/java/com/xk/base/contract/ResponseContract.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/tests/contract/README.md)；[固定證據 4](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/test/consumer/src/test/java/com/xk/consumer/JarConsumerIntegrationTest.java)；[固定證據 5](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/scripts/run-candidate-gate.py)；[固定證據 6](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/scripts/package-evidence.py)。ResponseContract tests classifier exists; W1-F consumer replay explicitly not run. Legacy candidate runner/archiving/security test tools exist but were removed from dev and preserved in archive. No new xk-base-test-support module or three-project evidence.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=consumertest`；原分類 `C`；具名輸入 C → Consumer Test。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0045｜Database Test

- 責任：真實DB隔離測試生命週期與權限/TLS輔具。非責任：把Mock當RLS/TLS實測、預設建立外部DB服務。
- 所屬候選：Foundation Testing 長期候選；測試用途，非 runtime。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `test source / fixture candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0042；key=testsupport；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0018；key=migration；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0004；key=datasource-tls；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 候選Testcontainers/PostgreSQL；替代 已核准隔離本機PostgreSQL。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：PG版本/角色/RLS/TLS/空庫升級回復、環境差異明列。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；PG版本/角色/RLS/TLS/空庫升級回復、環境差異明列。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「建立可重複資料層安全驗證」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Database Test；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=databasetest`；原分類 `C`；具名輸入 C → Database Test。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0046｜Architecture Test

- 責任：可執行依賴/套件/可見性邊界規則。非責任：以資料夾名稱當架構已正確、不合理全域禁令。
- 所屬候選：Foundation Testing 長期候選；測試用途，非 runtime。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `test source / fixture candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0042；key=testsupport；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 候選ArchUnit/編譯依賴解析；替代 Maven dependency tree及靜態檢查。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：反向/循環依賴、Contract純Java、API/SPI與產品污染反例。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；反向/循環依賴、Contract純Java、API/SPI與產品污染反例。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「使架構邊界可持續回歸」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Architecture Test；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=architecturetest`；原分類 `C`；具名輸入 C → Architecture Test。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0047｜Security Test

- 責任：身份/授權/隔離與敏感資料負面案例工具。非責任：替代獨立安全覆核、攻擊真實外部目標、真實憑證。
- 所屬候選：Foundation Testing 長期候選；測試用途，非 runtime。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `test source / fixture candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0042；key=testsupport；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0043；key=testfixtures；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Security Test/既有測試工具；替代 各庫本地隔離安全Fixture。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：未授權/跨租戶/撤銷/重放/TLS失敗/零洩漏且無外部攻擊。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；未授權/跨租戶/撤銷/重放/TLS失敗/零洩漏且無外部攻擊。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「持續保留安全失敗案例」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Security Test；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=securitytest`；原分類 `C`；具名輸入 C → Security Test。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0048｜Observability（優先評估）

- 責任：低敏感metrics/tracing/health及correlation SPI。非責任：保存Token/個資/請求全文、預設外部APM或可公開敏感端點。
- 所屬候選：Core／Integration 觀測 adapter 候選，非外部平台。現行來源落點：Repo `xk2022/xk-base`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=2個健康端點實作＋RMP指標/trace規格，完整可觀測契約未有3案；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `FIXED_SHARED_BASELINE_PLUS_THREE_PRODUCT_READONLY_ASSESSMENT`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0006；key=pii；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Actuator/Micrometer/候選OpenTelemetry；替代 宿主既有日誌與metrics API。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：敏感欄位遮罩/標籤基數/採樣/資源界限/端點權限與無backend可用。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；敏感欄位遮罩/標籤基數/採樣/資源界限/端點權限與無backend可用。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「改善排錯與可靠性可見度」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Observability；同義輸入不增加 Artifact。
- 優先新抽離判讀：`DESIGN_ONLY`；共通責任 健康、無敏感資料的結構化診斷、metrics／trace上下文，安全地支援故障定位。；業務差異 LM/YPY自訂health不是Actuator/Micrometer；RMP規格寫Micrometer/traceId/告警仍未實作，不把audit等同telemetry。；可抽離 `false`，非工程授權。
- 原共享來源紀錄 `TRACE_ID_VALUE_MODEL_ONLY_NO_RUNTIME_TRACING_OR_METRICS_IMPLEMENTATION_FOUND`：[固定證據 1](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/backend/xk-base-contract/src/main/java/com/xk/base/contract/ProblemBody.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/fae0903732a39b7275b1ad4b39cea6380ac732aa/docs/contracts/problem.md)；[固定證據 3](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/web/GlobalApiExceptionHandler.java)。traceId field and documented X-Trace-Id do not prove a runtime filter, propagation, MDC, metrics or tracing exporter. Legacy safe logging exists, not a full observability framework. No concrete Observability production class/path found.（僅繼承來源紀錄，本次未重測。）
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`PARTIAL_IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。自訂健康及遮罩可見；POM未宣告Actuator，未見完整metrics/traces管線。 路徑：[backend/src/main/java/com/xk/littleme/HealthController.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/HealthController.java)；[backend/src/main/java/com/xk/littleme/common/logging/PiiMasking.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/common/logging/PiiMasking.java)；[backend/src/test/java/com/xk/littleme/HealthControllerTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/HealthControllerTest.java)；[backend/src/test/java/com/xk/littleme/common/logging/PiiMaskingTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/common/logging/PiiMaskingTest.java)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`PARTIAL_IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。健康端點存在，未見Micrometer/OTel整合；API回應不等同metrics。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/health/HealthController.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/health/HealthController.java)；[backend/app/src/test/java/com/xk/yupinyuan/health/HealthControllerTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/health/HealthControllerTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。§7.2要求內網health、Micrometer、traceId與拒絕事件告警；本輪來源未有對應實作。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=observability`；原分類 `C`；具名輸入 C → Observability。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0049｜Mock

- 責任：受控外部相依模擬與HTTP契約stub。非責任：冒充真實供應商驗收、連到未授權外部服務。
- 所屬候選：Foundation Testing 長期候選；測試用途，非 runtime。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `test source / fixture candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0042；key=testsupport；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0028；key=httpintegration；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有Mockito/候選WireMock；替代 JDK/Spring本機stub。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：失敗/逾時/重試/畸形回應、stub契約版本與網路隔離。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；失敗/逾時/重試/畸形回應、stub契約版本與網路隔離。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低測試外部依賴與不確定性」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Mock；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=mock`；原分類 `C`；具名輸入 C → Mock。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0050｜Seed

- 責任：合成開發/測試種子資料與冪等載入。非責任：正式帳號/預設弱密碼、自動污染UAT或產品資料。
- 所屬候選：Foundation Testing 長期候選；測試用途，非 runtime。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `test source / fixture candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0043；key=testfixtures；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK/Flyway test-only resources；替代 Fixture builders。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：環境誤用拒絕/重跑/隔離/卸除與無真實敏感資料。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；環境誤用拒絕/重跑/隔離/卸除與無真實敏感資料。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「縮短可重現開發環境準備」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Seed；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=seed`；原分類 `C`；具名輸入 C → Seed。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0051｜Codegen

- 責任：由已凍結契約產生型別/客戶端的受控工具。非責任：AI猜API、無審查覆寫產品程式、預設新增產生框架。
- 所屬候選：既有 Template／Developer Tools 優先；不新增 Foundation Repo。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `existing tooling/scripts candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0121；key=template；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有契約工具或窄範本；替代 手工維護小型契約。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：生成可重現/差異審查/無秘密/產物授權及向後相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；生成可重現/差異審查/無秘密/產物授權及向後相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在規模需要時減少型別漂移」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Codegen；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=codegen`；原分類 `C`；具名輸入 C → Codegen。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0052｜Preflight

- 責任：唯讀檢查環境/來源/套件必要前置。非責任：自動修配置/開外部服務/解除hold、把檢查成功當發布。
- 所屬候選：既有 Template／Developer Tools 優先；不新增 Foundation Repo。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `existing tooling/scripts candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK/Node/shell已有工具；替代 文件式檢核清單。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：無副作用/失敗退出/輸出去敏/適用性與零費用。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；無副作用/失敗退出/輸出去敏/適用性與零費用。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「提早辨識具體環境阻擋」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Preflight；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=preflight`；原分類 `C`；具名輸入 C → Preflight。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0053｜Lint

- 責任：可重用靜態風格/型別/禁止模式規則與前端設定路由。非責任：新增與現工具重複的框架、以lint替代行為測試。
- 所屬候選：既有 Template／Developer Tools 優先；不新增 Foundation Repo。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `existing tooling/scripts candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0091；key=eslintconfig；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0090；key=tsconfig；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 現有ESLint/TypeScript/核准Java檢查；替代 宿主既有lint設定。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：規則正反例/版本相容/誤報與機器輸出。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；規則正反例/版本相容/誤報與機器輸出。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一低成本靜態品質檢查」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Lint；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=lint`；原分類 `C`；具名輸入 C → Lint。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=L`、`indicativePersonHoursPerMonth=[0.5, 2]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0054｜SBOM

- 責任：依賴組成/授權/Hash與來源版本的可機讀清單。非責任：掃描結果即法律結論、宣稱未掃包體無漏洞。
- 所屬候選：既有 Template／Developer Tools 優先；不新增 Foundation Repo。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `existing tooling/scripts candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0008；key=bom；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0055；key=release；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有核准CycloneDX/SPDX工具；替代 鎖定依賴清單+授權逐項記錄。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：實際解析與包體一致/直接及傳遞依賴/來源SHA/產物Hash。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；實際解析與包體一致/直接及傳遞依賴/來源SHA/產物Hash。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「提高供應鏈可追蹤性」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：SBOM；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=sbom`；原分類 `C`；具名輸入 C → SBOM。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0055｜Release

- 責任：本機可重現封裝、manifest與版本索引工程能力。非責任：自動Registry/Tag/release晉升/部署授權、平行發布治理。
- 所屬候選：既有 Template／Developer Tools 優先；不新增 Foundation Repo。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `existing tooling/scripts candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0008；key=bom；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0044；key=consumertest；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Maven/npm既有官方工具；替代 固定SHA完整快照。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：乾淨消費/Hash/Lock/SBOM/必要證據與分權核准，未發布不得RELEASED。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；乾淨消費/Hash/Lock/SBOM/必要證據與分權核准，未發布不得RELEASED。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低交付不可重建與來源不一致」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Release；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=release`；原分類 `C`；具名輸入 C → Release。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0056｜Scaffold

- 責任：經審定的骨架/結構導引與最小可跑範本。非責任：預建無需求模組、自動建立Repo/外部設定/產品業務。
- 所屬候選：既有 Template／Developer Tools 優先；不新增 Foundation Repo。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `existing tooling/scripts candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0052；key=preflight；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0053；key=lint；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有repo範本與文件；替代 手工最小骨架。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：無秘密/無空模組/不觸發CI部署、範本來源版本與可移除性。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；無秘密/無空模組/不觸發CI部署、範本來源版本與可移除性。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「一致化初始化而不擴張範圍」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Scaffold；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=scaffold`；原分類 `C`；具名輸入 C → Scaffold。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0057｜OSS（優先評估）

- 責任：物件/檔案存取SPI、授權/大小/型別與隔離契約。非責任：不經核准建立xk-oss或S3服務、產品檔案生命週期。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=LM1個R2實作＋RMP私有物件規格1案；YPY上傳需求未找到；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0020；key=datascope；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Java NIO/經驗證S3相容SDK；替代 產品既有授權檔案機制。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：路徑穿越/副檔/內容/容量/下載權限/租戶隔離/惡意檔案與期限。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；路徑穿越/副檔/內容/容量/下載權限/租戶隔離/惡意檔案與期限。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「一致檔案安全防線與儲存適配」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：OSS；同義輸入不增加 Artifact。
- 優先新抽離判讀：`DESIGN_ONLY`；共通責任 可替換storage adapter、租戶/權限驗證、檔案限制/metadata與生命週期；不含商品/個資業務流程。；業務差異 LM公共商品圖R2與RMP私有個資檔/單次token隔離不同；不能共享公開URL政策。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。有R2 adapter與測試，外部整合/雲端實測未於本輪執行。 路徑：[backend/src/main/java/com/xk/littleme/media/MediaStorage.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/media/MediaStorage.java)；[backend/src/main/java/com/xk/littleme/media/R2Storage.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/media/R2Storage.java)；[backend/src/main/java/com/xk/littleme/media/MediaService.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/media/MediaService.java)；[backend/src/test/java/com/xk/littleme/media/ProductMediaTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/media/ProductMediaTest.java)；[docs/r2-image-upload-spec.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/r2-image-upload-spec.md)；[docs/evidence/r2-storage-key-and-sbom-gate1.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/evidence/r2-storage-key-and-sbom-gate1.md)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`NOT_FOUND`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。本固定snapshot未見upload runtime／OSS adapter，菜單圖片需求不是已實作storage抽象。 路徑：[docs/architecture-and-db-spec.md](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/docs/architecture-and-db-spec.md)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。D-25/§5.3私有加密檔與72小時保留spec；storage runtime未見。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=oss`；原分類 `D`；具名輸入 D → OSS。歷史分類不是新的工程模組。
- 原藍圖責任對照："xk-oss（DOC0066四擴充之一；本次不建Repo）"；只保留原責任來源，新的Foundation／Module分工不能自動覆寫DOC0066頂層七模組規範。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0058｜Notify（優先評估）

- 責任：通道Provider與通知交付/重試/去重/收件偏好SPI。非責任：客戶通知情境/文案、真實發送授權、建立外部通道。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=YPY1個實作＋RMP Email需求1案；LM toast非server通知不計第三案；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0028；key=httpintegration；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0029；key=retry；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0111；key=preference；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Mail/已核准通道SDK；替代 產品既有Provider或人工通知。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：重複/失敗/退訂/收件權限/敏感內容/費用與傳輸安全。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；重複/失敗/退訂/收件權限/敏感內容/費用與傳輸安全。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一通道適配而保留產品情境」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Notify；同義輸入不增加 Artifact。
- 優先新抽離判讀：`DESIGN_ONLY`；共通責任 通道Provider、狀態/重試、敏感內容最小化與訊息去重，不持有客戶通知流程。；業務差異 YPY log-only provider記錄餐飲狀態，RMP交易Email/OTP有防郵件濫用要求；LM前端toast不是第三server需求。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`NOT_FOUND`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。只找到畫面通知；沒有共同server通知通道證據。 路徑：[frontend/storefront/src/components/ui/toast.tsx](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/frontend/storefront/src/components/ui/toast.tsx)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。log-only記錄/事件接收存在，不宣稱Email/LINE已上線。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationProvider.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationProvider.java)；[backend/app/src/main/java/com/xk/yupinyuan/notify/service/LogOnlyNotificationProvider.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/notify/service/LogOnlyNotificationProvider.java)；[backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationRecorder.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/notify/service/NotificationRecorder.java)；[backend/app/src/test/java/com/xk/yupinyuan/notify/NotificationIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/notify/NotificationIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/notify/service/NotificationRecorderTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/notify/service/NotificationRecorderTest.java)；[docs/evidence/pr4c-gate1.md](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/docs/evidence/pr4c-gate1.md)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。§3.7/5.3及D-14 Email/OTP通知需求；無實際sender可驗。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=notify`；原分類 `D`；具名輸入 D → Notify。歷史分類不是新的工程模組。
- 原藍圖責任對照："xk-notify（DOC0066四擴充之一；本次不建Repo）"；只保留原責任來源，新的Foundation／Module分工不能自動覆寫DOC0066頂層七模組規範。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0059｜Payment

- 本次責任補充候選：同時評估「收款」與「付款／撥款」供應商整合；以供應商授權、受款人核對、金額／幣別、重複操作／回調驗簽、結算狀態及可追溯對帳為契約邊界。付款核決、退款政策、財稅入帳與真實資金操作均留產品／財務流程；不處理卡號，不自建金流服務。本次沒有查得三案共同付款證據，僅候選，不擴工程授權。
- 責任：候選支付Provider/驗簽/狀態與退款對接契約。非責任：自行當金流商、財務入帳/商業退款政策、處理卡號。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0028；key=httpintegration；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 已核准金流官方SDK/HTTP；替代 產品直接對接核准供應商。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：驗簽/重放/金額幣別/重複回調/併發退款/敏感資料與法遵。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；驗簽/重放/金額幣別/重複回調/併發退款/敏感資料與法遵。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中高風險支付對接契約」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Payment；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=payment`；原分類 `D`；具名輸入 D → Payment。歷史分類不是新的工程模組。
- 原藍圖責任對照："xk-pay（DOC0066四擴充之一；本次不建Repo）"；只保留原責任來源，新的Foundation／Module分工不能自動覆寫DOC0066頂層七模組規範。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0060｜RAG

- 責任：文件切片/索引檢索/來源引用與待確認契約。非責任：新增商業AI功能、虛構來源、預設向量服務或LLM採購。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0066；key=search；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0020；key=datascope；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有已核准檢索及模型介面；替代 PostgreSQL查詢/產品既有檢索。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：租戶隔離/來源可信度/刪除同步/提示注入邊界/無依據待確認。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；租戶隔離/來源可信度/刪除同步/提示注入邊界/無依據待確認。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在第三案證實後集中可追溯檢索」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：RAG；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=rag`；原分類 `D`；具名輸入 D → RAG。歷史分類不是新的工程模組。
- 原藍圖責任對照："xk-rag（DOC0066四擴充之一；本次不建Repo）"；只保留原責任來源，新的Foundation／Module分工不能自動覆寫DOC0066頂層七模組規範。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0061｜Import（優先評估）

- 責任：資料匯入解析/驗證/錯誤清單與交易邊界SPI。非責任：產品欄位映射/商業轉換、直接寫正式核心表、無限檔案。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=三案均未找到通用資料匯入pipeline；Java import語句不算需求；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0126；key=documentvalidation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0020；key=datascope；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 候選Commons CSV/POI及JDK；替代 產品小型明確匯入流程。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：格式/欄位/容量/公式注入/分塊交易/部分錯誤/冪等及範圍授權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；格式/欄位/容量/公式注入/分塊交易/部分錯誤/冪等及範圍授權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低匯入錯誤與資料污染」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Import；同義輸入不增加 Artifact。
- 優先新抽離判讀：`DESIGN_ONLY`；共通責任 檔案解析、容量/格式、逐列錯誤報告、staging與交易提交邊界。；業務差異 fixture seed不等於資料匯入服務；不同產品映射與法規留產品。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`NOT_FOUND`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。已掃runtime/test路徑與規格，未見通用Excel/CSV import pipeline；合成seed不算。 路徑：[docs/prd-draft.md](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/docs/prd-draft.md)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`NOT_FOUND`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。CSV export是輸出，不得當Import；Java import語句全部排除。 路徑：[docs/prd-draft.md](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/docs/prd-draft.md)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`NOT_FOUND`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。名冊export與GDPR export不是Import；未找到明確通用匯入驗收。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=import`；原分類 `D`；具名輸入 D → Import。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0062｜Report（優先評估）

- 責任：受控查詢結果與報表渲染/匯出SPI。非責任：產品財務指標/任意SQL、繞過Data Scope或租戶授權。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=LM儀表板＋YPY營運報表2案，RMP名冊/隱私export責任不同；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0016；key=query；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0020；key=datascope；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0121；key=template；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK及已核准CSV/PDF/Excel；替代 產品明確查詢/範本。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：欄位授權/範圍/租戶/容量/公式注入/非同步及版本一致。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；欄位授權/範圍/租戶/容量/公式注入/非同步及版本一致。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「重用安全輸出機制」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Report；同義輸入不增加 Artifact。
- 優先新抽離判讀：`DESIGN_ONLY`；共通責任 授權後read model、分頁/格式輸出、可追溯查詢與資料範圍，不含營運計算規則。；業務差異 LM庫存/訂單摘要；YPY餐飲營運彙總/CSV；RMP有名冊/個資export不等於相同營運報表。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`DOMAIN_IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。實作摘要查詢；未證通用Report framework。 路徑：[backend/src/main/java/com/xk/littleme/adminsupport/service/DashboardSummaryService.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/adminsupport/service/DashboardSummaryService.java)；[backend/src/test/java/com/xk/littleme/adminsupport/DashboardSummaryServiceTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/adminsupport/DashboardSummaryServiceTest.java)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`DOMAIN_IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。報表/CSV已有，但計算口徑屬餐飲。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportService.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportService.java)；[backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportCsvService.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/report/service/ReportCsvService.java)；[backend/app/src/test/java/com/xk/yupinyuan/report/AdminReportIntegrationTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/report/AdminReportIntegrationTest.java)；[backend/app/src/test/java/com/xk/yupinyuan/report/service/ReportCsvServiceTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/report/service/ReportCsvServiceTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`DIFFERENT_SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。§3.6/4.7及5.3名冊與個資匯出具有不同授權/隱私生命週期。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=report`；原分類 `D`；具名輸入 D → Report。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0063｜Document

- 責任：文件內容模型、格式適配與元資料契約。非責任：工作流程/客戶版型、未核准電子簽章或內容儲存服務。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK/已核准格式函式庫；替代 產品明確文件模型。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：格式辨識/大小/解析限制/敏感元資料/可重現輸出及來源Hash。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；格式辨識/大小/解析限制/敏感元資料/可重現輸出及來源Hash。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一文件格式邊界與安全處理」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Document；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=document`；原分類 `D`；具名輸入 D → Document。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0064｜Workflow（優先評估）

- 責任：流程狀態/步驟擴充介面及授權/稽核邊界。非責任：硬編碼客戶核決流程、付費流程引擎、與State Machine重複底層。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REJECTED_DUPLICATE`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=3案存在領域狀態機需求，但不等於3案同一通用工作流引擎需求；inspectedIndependentProjects=3；extractionEligibilityGranted=false；固定共享證據狀態 `THREE_PRODUCT_READONLY_ASSESSMENT_NO_SHARED_IMPLEMENTATION_CLAIM`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0039；key=statemachine；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0069；key=policy；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0036；key=task；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0040；key=compensation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK明確流程/既有核准能力；替代 產品直接有限狀態流程。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：步驟權限/越權/並行核決/重複/補償/版本遷移與人工介入。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；步驟權限/越權/並行核決/重複/補償/版本遷移與人工介入。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「有三案證據時重用流程機制」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Workflow；同義輸入不增加 Artifact。
- 優先新抽離判讀：`REJECTED_DUPLICATE`；共通責任 狀態轉移驗證/條件式更新/可審計歷程屬可評共通機制，客戶流程留產品。；業務差異 LM出貨退款訂單；YPY團訂/廚房；RMP報名/隱私冷靜期，不能硬編碼為一個workflow。；可抽離 `false`，非工程授權。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原三案證據 xk-app-littleme：`release/uat@87282a1daec713ef9904730d8578f0c82e6a614f`／Tree `5e041e914fc6fabdd7941527e5c1d7993c425f8d`；`DOMAIN_IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。訂單業務狀態機，非通用workflow engine。 路徑：[backend/src/main/java/com/xk/littleme/order/service/OrderLifecycleService.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/main/java/com/xk/littleme/order/service/OrderLifecycleService.java)；[backend/src/test/java/com/xk/littleme/order/OrderCancellationApiTest.java](https://github.com/xk2022/xk-app-littleme/blob/87282a1daec713ef9904730d8578f0c82e6a614f/backend/src/test/java/com/xk/littleme/order/OrderCancellationApiTest.java)。
- 原三案證據 xk-app-yupinyuan-ordering：`release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`／Tree `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`；`DOMAIN_IMPLEMENTATION`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。餐飲/團訂流程不同且多個子模組只算同案。 路徑：[backend/app/src/main/java/com/xk/yupinyuan/order/service/OrderLifecycle.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/order/service/OrderLifecycle.java)；[backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/GroupOrderLifecycle.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/main/java/com/xk/yupinyuan/groupbuy/service/GroupOrderLifecycle.java)；[backend/app/src/test/java/com/xk/yupinyuan/order/OrderStateMachineTest.java](https://github.com/xk2022/xk-app-yupinyuan-ordering/blob/1e4b924c345d6de5fe7c9fded183efb682d4009e/backend/app/src/test/java/com/xk/yupinyuan/order/OrderStateMachineTest.java)。
- 原三案證據 xk-app-rmp：`dev@6d180d5863cf3e444033531f19e4c8dcb57aeb47`／Tree `2141dcccb352cbcc0527d1bcae67bda2165334b4`；`DOMAIN_SPEC_ONLY`；需求核准已確認 `false`；`NOT_RUN_THIS_ASSESSMENT`。§2.4/2.5/5.3活動/報名/隱私流程為spec，非共用workflow實作。 路徑：[docs/architecture/stage3-architecture-db-api-spec-draft.md](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/docs/architecture/stage3-architecture-db-api-spec-draft.md)。
- 原資料鍵與歷史映射：`key=workflow`；原分類 `D`；具名輸入 D → Workflow。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0065｜Integration

- 責任：跨外部系統適配契約、映射邊界與版本管理。非責任：另建HTTP客戶端/ESB、客戶業務流程、未授權外部設定。
- 所屬候選：Foundation Integration 長期候選／現有 package 優先；Scheduler 與商業流程分責。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0028；key=httpintegration；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0031；key=event；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0011；key=serialization；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有HTTP/Event適配器；替代 產品直接特定整合。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：外部契約/限額/授權/版本漂移/錯誤轉換與可撤除。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；外部契約/限額/授權/版本漂移/錯誤轉換與可撤除。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「可隔離供應商適配而不建立新平台」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Integration；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=integration`；原分類 `D`；具名輸入 D → Integration。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0066｜Search

- 責任：索引/查詢SPI、分頁排序與授權過濾。非責任：預設Elasticsearch、產品排序規則、跨租戶搜尋。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0016；key=query；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0020；key=datascope；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0031；key=event；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL全文/索引；替代 產品SQL與既有搜尋。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：範圍過濾/索引同步/刪除與權限變更/注入/效能及重建。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；範圍過濾/索引同步/刪除與權限變更/注入/效能及重建。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「先用資料庫原生降低服務成本」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Search；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=search`；原分類 `D`；具名輸入 D → Search。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0067｜Geo

- 責任：座標/距離與區域型別及可選地理適配。非責任：客戶派車規則、預設地圖API/付費地理服務。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0009；key=validation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK計算/已核准PostgreSQL地理能力；替代 產品小型明確距離計算。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：座標系/邊界/精度/個資與供應商授權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；座標系/邊界/精度/個資與供應商授權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中地理資料格式與誤差限制」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Geo；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=geo`；原分類 `D`；具名輸入 D → Geo。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0068｜Billing

- 責任：帳務計量/帳單介面與金額一致性候選契約。非責任：自行新增收費產品、財稅認列規則、代替Payment或Invoice。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0129；key=currency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0059；key=payment；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0130；key=invoice；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK BigDecimal/產品明確帳務模型；替代 產品/核准會計服務。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：金額幣別/期別/重複計費/回溯修正/權限與稽核。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；金額幣別/期別/重複計費/回溯修正/權限與稽核。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「若有重用實證再降低帳務重複」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Billing；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=billing`；原分類 `D`；具名輸入 D → Billing。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0069｜Policy

- 責任：授權決策SPI與可解釋的允許/拒絕結果。非責任：產品角色矩陣/商業條件、前端Guard當後端授權。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0083；key=permission；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Security AuthorizationManager/UPMS SPI；替代 產品明確授權服務。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：預設拒絕/缺上下文/政策變更失效/決策追溯與資料範圍。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；預設拒絕/缺上下文/政策變更失效/決策追溯與資料範圍。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「分離通用決策介面與產品政策」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Policy；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=policy`；原分類 `E`；具名輸入 E → Policy。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0070｜Delegation

- 責任：有期限/範圍/可撤銷代理授權契約。非責任：權限無限轉授、客戶代理規則、隱形冒名。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0069；key=policy；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0084；key=session；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS Policy擴充SPI；替代 人工審核或產品有限代理規則。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：轉授深度/期限/撤銷/最小權限/本人與代理稽核。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；轉授深度/期限/撤銷/最小權限/本人與代理稽核。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在有實證時重用安全代理框架」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Delegation；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=delegation`；原分類 `E`；具名輸入 E → Delegation。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0071｜Invitation

- 責任：單次/有期限邀請與接受/撤銷契約。非責任：客戶入會政策、未授權Email發送、公開註冊自動放行。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0085；key=credential；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0079；key=accountlifecycle；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0058；key=notify；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK安全隨機與UPMS憑證型別；替代 人工建帳/產品邀請流程。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：重放/過期/猜測/競態/受邀主體與權限限制。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；重放/過期/猜測/競態/受邀主體與權限限制。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低各案邀請憑證誤用」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Invitation；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=invitation`；原分類 `E`；具名輸入 E → Invitation。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0072｜MFA

- 責任：第二因素註冊/挑戰/回復SPI與安全生命週期。非責任：自創OTP演算法、強制新外部身份服務、繞過既有登入。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0085；key=credential；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0084；key=session；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0012；key=crypto；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 經驗證Spring Security/標準Provider；替代 產品/身份Provider既有MFA。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：重放/速率限制/復原碼/撤銷/時間偏差/因素替換與降級拒絕。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；重放/速率限制/復原碼/撤銷/時間偏差/因素替換與降級拒絕。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中高風險第二因素流程」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：MFA；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=mfa`；原分類 `E`；具名輸入 E → MFA。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0073｜Device

- 責任：已授權裝置識別/Session關聯與撤銷契約。非責任：不透明指紋追蹤、硬體信任保證、客戶監控。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0084；key=session；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0006；key=pii；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0074；key=consent；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS Session與最小化裝置元資料；替代 Session級撤銷。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：偽造/共享裝置/撤銷/保存最小化/裝置變更回歸。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；偽造/共享裝置/撤銷/保存最小化/裝置變更回歸。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「改善Session管理可見性與撤銷」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Device；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=device`；原分類 `E`；具名輸入 E → Device。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0074｜Consent

- 責任：同意版本、用途/撤回紀錄及查詢SPI。非責任：法律有效性背書、客戶個資政策、自動代替使用者同意。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0023；key=history；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL不可變事件/產品同意版本；替代 產品具體法遵紀錄。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：版本/撤回/重複/用途隔離/可稽核及保留限制。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；版本/撤回/重複/用途隔離/可稽核及保留限制。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一同意紀錄完整性」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Consent；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=consent`；原分類 `E`；具名輸入 E → Consent。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0075｜Service Account

- 責任：非人員主體/憑證/範圍與撤銷契約。非責任：通用超級帳號、硬編碼金鑰、預設OAuth/SSO服務。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0085；key=credential；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0069；key=policy；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS Identity/Credential SPI；替代 產品既有最小權限機器主體。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：金鑰輪替/期限/範圍/撤銷/人機主體隔離與稽核。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；金鑰輪替/期限/範圍/撤銷/人機主體隔離與稽核。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少各案機器主體權限誤用」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Service Account；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=serviceaccount`；原分類 `E`；具名輸入 E → Service Account。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0076｜Access Review

- 責任：權限盤點/複核快照與撤權證據契約。非責任：自動認定權限合理、商業核決人選、未授權大批撤權。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0083；key=permission；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0082；key=role；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0069；key=policy；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS只讀權限快照及人工核准介面；替代 人工定期檢核。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：快照固定/差異/完整列舉/覆核人隔離及撤權重驗。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；快照固定/差異/完整列舉/覆核人隔離及撤權重驗。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「提升權限治理可追蹤性」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Access Review；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=accessreview`；原分類 `E`；具名輸入 E → Access Review。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0077｜Federation

- 責任：外部身份信任與主體映射的候選SPI。非責任：此次新增集中SSO/身份服務、預設信任任何IdP。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0085；key=credential；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0069；key=policy；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 標準OIDC/SAML之已核准實作；替代 維持嵌入式單庫身份。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：issuer/audience/簽章/nonce/state/帳號連結/撤銷與信任設定授權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；issuer/audience/簽章/nonce/state/帳號連結/撤銷與信任設定授權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「只有跨系統需求成立時減少身份整合差異」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Federation；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=federation`；原分類 `E`；具名輸入 E → Federation。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0078｜Impersonation

- 責任：明示受控代登入、用途/期限/操作者稽核契約。非責任：隱形冒用、無限制管理者繞權、一般Delegation第二套。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0084；key=session；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0069；key=policy；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0074；key=consent；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS受控Session擴充；替代 不提供代登入或由產品人工協助。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：原操作者可追溯/敏感動作限制/雙重核准/終止/越權拒絕。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；原操作者可追溯/敏感動作限制/雙重核准/終止/越權拒絕。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在明確需求與額外授權下可追蹤支援」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Impersonation；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=impersonation`；原分類 `E`；具名輸入 E → Impersonation。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0079｜Account Lifecycle

- 責任：啟用/停用/鎖定/刪除等身份狀態轉移與Session失效。非責任：客戶人資離職流程、任意刪歷史、未核准註冊政策。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0081；key=user；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0084；key=session；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS核心狀態與產品擴充SPI；替代 產品明確帳號狀態服務。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：停用下一請求拒絕/撤銷/重啟/保留與資料範圍。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；停用下一請求拒絕/撤銷/重啟/保留與資料範圍。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一帳號狀態安全效果」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Account Lifecycle；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=accountlifecycle`；原分類 `E`；具名輸入 E → Account Lifecycle。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0080｜Identity

- 責任：身份主體識別與人員/非人員主體契約。非責任：客戶身份審查/法定驗證、獨立身份服務。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS純Java主體型別；替代 產品主體映射adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：唯一性/主體類別/跨租戶關聯/識別版本遷移。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；唯一性/主體類別/跨租戶關聯/識別版本遷移。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留原有效身份能力」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Identity；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_SHARED_DOMAIN`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/BearerAuthenticationFilter.java)。Authenticated Principal/live Session/User/Membership/Tenant authority; not a dedicated Identity entity.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=identity`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Identity。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0081｜User

- 責任：使用者基本資料與帳號關聯之已存在能力。非責任：客戶會員商業屬性、地址簿或人資領域模型。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0006；key=pii；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS既有使用者模型；替代 產品User擴充/adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：讀寫授權/欄位最小化/並發版本/停用與相容遷移。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；讀寫授權/欄位最小化/並發版本/停用與相容遷移。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留通用帳號資料管理」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：User；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/entity/UserEntity.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)。User entity/repository/CRUD, activation, protected owner and no self escalation.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=user`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → User。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0082｜Role

- 責任：角色定義與主體/權限關聯契約。非責任：硬編碼產品商業角色、角色即全資料可見。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0083；key=permission；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS既有RBAC模型；替代 產品角色配置透過SPI。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：授權關聯/循環/移除失效/租戶隔離與版本回歸。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；授權關聯/循環/移除失效/租戶隔離與版本回歸。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留角色關聯基線」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Role；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/test/java/com/xk/upms/domain/identity/service/ManagementConcurrencyTest.java)。Tenant-scoped role CRUD, protected TENANT_OWNER, role assignments and last-owner concurrency.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=role`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Role。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0083｜Permission

- 責任：操作權限碼/資源及權限關聯契約。非責任：產品業務允許邏輯、動態表達式任意執行。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS權限碼與Spring Security；替代 產品明確權限驗證。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：未授權/未知碼/碼穩定/撤權即失效與最小權限。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；未授權/未知碼/碼穩定/撤權即失效與最小權限。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「維持前後端權限碼一致」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Permission；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/PermissionCatalog.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java)。23 allowlisted permission codes, live permission resolution, grant subset checks.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=permission`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Permission。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0084｜Session

- 責任：登入Session/Refresh輪替與撤銷之已存在契約。非責任：預設改演算法/傳遞方式、無狀態即免撤銷保證。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0085；key=credential；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS既有Token/Session策略；替代 宿主Session策略adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：過期/重放/並行Refresh/停用/授權版本/撤銷相容回歸。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；過期/重放/並行Refresh/停用/授權版本/撤銷相容回歸。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留有效Session安全能力」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Session；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/AuthService.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/controller/AuthenticationController.java)。Authentication_sessions, rotating refresh-token family, replay revoke, idle/absolute expiry and explicit revocation.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=session`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Session。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0085｜Credential

- 責任：密碼/金鑰/不透明憑證之管理與驗證契約。非責任：自創加密、明文儲存、產品密碼規則硬編碼。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0012；key=crypto；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Spring Security PasswordEncoder/JCA；替代 既有核准憑證Provider。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：錯誤/輪替/雜湊遷移/時序/速率限制/無秘密輸出。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；錯誤/輪替/雜湊遷移/時序/速率限制/無秘密輸出。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中憑證安全生命週期」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Credential；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_EMBEDDED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/RuntimeConfig.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/AuthService.java)；[固定證據 3](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/StepUpService.java)。Argon2id password_hash plus refresh/StepUp hashes; not a standalone Credential domain/table.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=credential`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Credential。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0086｜Group

- 責任：群組及成員關聯的候選通用能力（本輪未找到實作）。非責任：產品社團/會員章程與群組業務流程。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY_NO_IMPLEMENTATION_FOUND`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0069；key=policy；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS既有群組模型；替代 產品群組adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：關聯權限/跨租戶/循環/刪除/角色繼承不擴權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；關聯權限/跨租戶/循環/刪除/角色繼承不擴權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留既有群組而不混入產品領域」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Group；同義輸入不增加 Artifact。
- 原共享來源紀錄 `PLAN_ONLY`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/87ecc19f200ea1bde366edf3680e0dd42cd63e8a/README.md)。Listed only in dev README roadmap; no Group class/API/table found in official source, PoC or reachable source-path history.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=group`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Group。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0087｜Department

- 責任：部門層級/成員關聯之候選通用能力（本輪未找到實作）。非責任：客戶組織編制政策、薪資/職位/人資流程。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY_NO_IMPLEMENTATION_FOUND`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0088；key=organization；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0086；key=group；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0020；key=datascope；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS既有部門模型；替代 產品組織adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：樹循環/移動/資料範圍/刪除及關聯相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；樹循環/移動/資料範圍/刪除及關聯相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留可重用組織層級機制」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Department；同義輸入不增加 Artifact。
- 原共享來源紀錄 `PLAN_ONLY`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/87ecc19f200ea1bde366edf3680e0dd42cd63e8a/README.md)。Listed only in dev README roadmap; no Department class/API/table found; Organization must not be silently renamed Department.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=department`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Department。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0088｜Organization

- 責任：組織識別/成員/層級之已存在能力。非責任：客戶法人模型/商業規則、組織等同租戶之假定。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0089；key=tenant；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 UPMS既有組織型別；替代 產品組織模型adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：階層/關聯/跨租戶/組織切換與資料範圍。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；階層/關聯/跨租戶/組織切換與資料範圍。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留組織能力與租戶分離」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Organization；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql)。Tenant-scoped parent hierarchy and membership organization association, composite FK isolation.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=organization`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Organization。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0089｜Tenant

- 責任：選配租戶上下文、隔離SPI與FORCE RLS驗收契約。非責任：把所有專案強制多租戶、產品社團/客戶業務規則。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-tenant`；Package `com.xk.upms.tenant`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `PARTIAL_APPLICATION_ISOLATION_NOT_FORCE_RLS_NOT_STABLE`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0005；key=security；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 PostgreSQL FORCE RLS/UPMS tenant SPI；替代 預設單租戶、產品獨立部署。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：缺context拒絕/非owner無BYPASSRLS/連線池清理/完整跨租戶矩陣。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；缺context拒絕/非owner無BYPASSRLS/連線池清理/完整跨租戶矩陣。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留單租戶簡潔與可驗證選配隔離」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Tenant；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_APPLICATION_ISOLATION_NO_RLS`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java)。Existing code always tenant-scoped with memberships/composite FK/live authorization; no ENABLE/FORCE ROW LEVEL SECURITY or SET LOCAL implementation; cannot label stable V2 tenant.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=tenant`；原分類 `原Master既有能力保留`；具名輸入 原Master既有能力保留 → Tenant。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0090｜tsconfig

- 責任：可引用TypeScript設定與編譯嚴格度基準。非責任：產品路徑/環境/品牌、另引入建置框架。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/tsconfig`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=；productOwnedDependencies=；adapterBoundaries=；優先 TypeScript官方設定；替代 宿主明確tsconfig。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：繼承/解析模式/型別輸出/宿主版本與無隱含原始碼依賴。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；繼承/解析模式/型別輸出/宿主版本與無隱含原始碼依賴。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低前端編譯設定漂移」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：tsconfig；同義輸入不增加 Artifact。
- 原共享來源紀錄 `APPLICATION_TOOL_CONFIG_PRESENT`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/tsconfig.json)。實際應用工具設定，不是已封裝可跨專案消費的config package。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=tsconfig`；原分類 `F`；具名輸入 F → tsconfig。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=L`、`indicativePersonHoursPerMonth=[0.5, 2]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0091｜eslint-config

- 責任：可重用ESLint設定與版本相容peer契約。非責任：第二套lint框架、與產品無關的全面規則重寫。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/eslint-config`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0090；key=tsconfig；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有ESLint官方生態；替代 宿主已核准lint設定。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：真實消費引用/規則正反例/peer版本及無破壞宿主解析。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；真實消費引用/規則正反例/peer版本及無破壞宿主解析。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一可維護靜態檢查基線」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：eslint-config；同義輸入不增加 Artifact。
- 原共享來源紀錄 `APPLICATION_TOOL_CONFIG_PRESENT`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/eslint.config.js)。實際應用工具設定，不是已封裝可跨專案消費的config package。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=eslintconfig`；原分類 `F`；具名輸入 F → eslint-config。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=L`、`indicativePersonHoursPerMonth=[0.5, 2]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0092｜design-tokens

- 責任：可注入無品牌綁定Token與資產契約。非責任：產品品牌/客戶Logo/商業設計稿、DOM副作用。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/design-tokens`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=；productOwnedDependencies=；adapterBoundaries=；優先 CSS variables/TypeScript常數；替代 宿主Token adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：SSR匯入/主題對比/型別/資產及命名相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；SSR匯入/主題對比/型別/資產及命名相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低主題與樣式硬編碼」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：design-tokens；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_APPLICATION_CSS`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/styles/index.css)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/crud/StandardCrudPage.tsx)。集中theme色彩與字體、btn/field/card等共用類；非獨立design-tokens包；元件及App仍含XK品牌字樣，需分類可配置；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=designtokens`；原分類 `F`；具名輸入 F → design-tokens。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0093｜api-client

- 責任：前端四欄位/錯誤/逾時/取消與transport注入。非責任：虛構API、硬編碼URL/憑證、複製後端HTTP integration。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/api-client`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 宿主fetch/既有HTTP客戶端；替代 宿主transport adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：四欄位/失敗/取消/敏感輸出/SSR安全/exports型別。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；四欄位/失敗/取消/敏感輸出/SSR安全/exports型別。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「維持前後端契約與可替換傳輸」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：api-client；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_LEGACY_CONTRACT`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/types/api.ts)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/lib/http-client.ts)。四欄回應、runtime validator、分頁、型別守衛、GET/POST/PUT/DELETE、Abort及安全錯誤訊息；只接受0000/E數字碼與+08:00 timestamp，拒絕語意錯誤碼；存在import.meta.env耦合；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=apiclient`；原分類 `F`；具名輸入 F → api-client。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0094｜auth-session

- 責任：前端登入/Session生命週期與存取安全適配。非責任：在前端產生後端授權、決定新Token儲存策略。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/auth-session`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0084；key=session；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有前端Session契約；替代 宿主Session adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：過期/撤銷/競態/重整/跨分頁/儲存邊界與型別相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；過期/撤銷/競態/重整/跨分頁/儲存邊界與型別相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留有效登入與Session整合」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：auth-session；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_WITH_HOLDS`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/auth-session.ts)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/AuthProvider.tsx)；[固定證據 3](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/LoginPage.tsx)。Login/CurrentUser/記憶體Bearer/HttpOnlyRefresh/CSRF/401一次重試/403權限重載/登出確認/跨分頁WebLocks；預設未啟用；依賴既有UPMS API；Secure Context WebLocks不支援時拒絕；非SSO服務；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=authsession`；原分類 `F`；具名輸入 F → auth-session。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0095｜rbac

- 責任：前端權限碼型別、Guard與可見性控制。非責任：取代後端授權、客戶角色政策、權限硬編碼。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/rbac`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0083；key=permission；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0094；key=authsession；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React/TypeScript既有Guard；替代 宿主授權狀態adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：未知/撤權/未登入/資源範圍、後端拒絕仍正確處理。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；未知/撤權/未登入/資源範圍、後端拒絕仍正確處理。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一畫面權限展示而不擴權」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：rbac；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_UI_ONLY`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/PermissionProvider.tsx)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/PermissionGuard.tsx)；[固定證據 3](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/use-permission.ts)。hasPermission/Any/All、未載入與未知權限預設拒絕、精確p_action_resource比對；前端Guard不替代後端授權；語意與UPMS契約需相容驗證；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=rbac`；原分類 `F`；具名輸入 F → rbac。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0096｜ui

- 責任：無品牌/無業務的有效共用元件與樣式/可存取性契約。非責任：客戶流程、綁定API與資料Schema、重複載入React。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/ui`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0092；key=designtokens；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0098；key=i18n；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React既有元件/Tailwind或既有核准UI基線；替代 宿主UI adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：a11y/鍵盤/狀態/視覺回歸/peer React單一實例/exports資產。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；a11y/鍵盤/狀態/視覺回歸/peer React單一實例/exports資產。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低重複UI與可存取性缺陷」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：ui；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_COMPONENT_AND_NARROW_USER_ADAPTER`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/crud/StandardCrudPage.tsx)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/auth-session.ts)；[固定證據 3](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/UserManagementPage.tsx)。查詢/分頁/排序/載入/空/錯誤/重試/權限按鈕；Users查詢建立名稱更新與密碼Step-up軟停用；匯出/刪除等通用按鈕不代表後端API存在；Users無啟用、硬刪除或匯出API；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=ui`；原分類 `F`；具名輸入 F → ui。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0097｜admin-shell

- 責任：Layout/導覽與既有CRUD/Dictionary擴充框架。非責任：產品導航/商業CRUD規則、尚未完成的後端API。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0095；key=rbac；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=existingBehavior=Layout/既有CRUD/Dictionary與導航擴充槽保留；實證待基線；nonDuplication=原admin-shell套件不是所有系統設定與業務CRUD之後端服務；優先 React既有Layout與擴充槽；替代 產品compose既有ui。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：登入/退出/導覽/CRUD錯誤/Dictionary契約/守衛與型別封裝。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；登入/退出/導覽/CRUD錯誤/Dictionary契約/守衛與型別封裝。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留後台有效框架與降低重複」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：CRUD、Layout、admin-shell；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_COMPONENT_STATIC_NAV`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/layout/AdminLayout.tsx)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/IdentityConsole.tsx)。可收合sidebar、行動drawer、focus trap/Escape、breadcrumb/header actions/navItems注入；沒有router套件、動態選單API、menu管理CRUD或後端menu服務；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=adminshell`；原分類 `F,原Master既有能力保留`；具名輸入 F → admin-shell、原Master既有能力保留 → CRUD、原Master既有能力保留 → Layout。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0098｜i18n / Localization

- 責任：前後端語系資源/格式契約與前端注入適配。非責任：翻譯客戶內容、貨幣/稅務業務規則、預設外部翻譯服務。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/i18n`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY_NO_COMPLETE_IMPLEMENTATION_FOUND`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=ORIGINAL_DEC0012_LIST_SCOPE_ONLY_NO_EXTENSION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=frontend=原@xk-system/i18n套件之語系資源/格式adapter；backend=純Java/宿主Locale契約；後端不依賴前端npm；nonDuplication=Localization與i18n同ID，不令Java依賴npm或將貨幣/稅務政策塞入i18n；優先 ECMAScript Intl/Java Locale/既有i18n工具；替代 宿主語系資源adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：fallback/缺鍵/插值/複數/SSR語系隔離與格式相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；fallback/缺鍵/插值/複數/SSR語系隔離與格式相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中語系邊界並降低硬編碼」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Localization、i18n；同義輸入不增加 Artifact。
- 原共享來源紀錄 `NOT_IMPLEMENTED`：未提供路徑。需明確i18n最小契約與驗收，沒有現成實作（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=i18n`；原分類 `F,G`；具名輸入 F → i18n、G → Localization。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0099｜Forms

- 責任：表單輸入/驗證/錯誤映射的UI組合能力。非責任：產品表單欄位/商業規則、另建表單框架。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/ui`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0009；key=validation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React受控表單/既有核准工具；替代 宿主表單compose。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：同步非同步驗證/競態/a11y/錯誤碼與後端欄位契約。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；同步非同步驗證/競態/a11y/錯誤碼與後端欄位契約。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「重用可存取的輸入錯誤互動」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Forms；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_COMPONENT_AND_NARROW_USER_ADAPTER`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/crud/StandardCrudPage.tsx)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/auth-session.ts)；[固定證據 3](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/UserManagementPage.tsx)。查詢/分頁/排序/載入/空/錯誤/重試/權限按鈕；Users查詢建立名稱更新與密碼Step-up軟停用；匯出/刪除等通用按鈕不代表後端API存在；Users無啟用、硬刪除或匯出API；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=forms`；原分類 `F`；具名輸入 F → Forms。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0100｜Data Table

- 責任：分頁/排序/選擇/空錯載入的表格組合能力。非責任：產品資料範圍/欄位授權、無界客戶端資料載入。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/ui`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0016；key=query；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React既有table能力；替代 宿主明確表格元件。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：分頁契約/排序允許欄位/a11y/大量資料/選取權限及型別。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；分頁契約/排序允許欄位/a11y/大量資料/選取權限及型別。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低列表互動重複與契約漂移」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Data Table；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED_COMPONENT_AND_NARROW_USER_ADAPTER`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/crud/StandardCrudPage.tsx)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/auth-session.ts)；[固定證據 3](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/UserManagementPage.tsx)。查詢/分頁/排序/載入/空/錯誤/重試/權限按鈕；Users查詢建立名稱更新與密碼Step-up軟停用；匯出/刪除等通用按鈕不代表後端API存在；Users無啟用、硬刪除或匯出API；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=datatable`；原分類 `F`；具名輸入 F → Data Table。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0101｜Charts

- 責任：圖表資料適配/可存取呈現與主題橋接。非責任：產品KPI算法、預設加入大型圖表框架。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/ui`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0092；key=designtokens；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有核准圖表工具/簡單SVG；替代 表格/宿主既有圖表。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：資料範圍/精度/空值/a11y/包體體積與宿主peer相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；資料範圍/精度/空值/a11y/包體體積與宿主peer相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在有需求時重用呈現層」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Charts；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=charts`；原分類 `F`；具名輸入 F → Charts。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0102｜Upload

- 責任：前端檔案選取/進度/取消/錯誤的UI與transport橋接。非責任：取代OSS後端授權/內容掃描、硬編碼上傳API。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/ui`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0057；key=oss；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Browser File API/fetch；替代 宿主檔案輸入adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：大小/型別提示/取消/重複提交/a11y，後端拒絕正確展示。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；大小/型別提示/取消/重複提交/a11y，後端拒絕正確展示。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「統一上傳互動而保留服務端防線」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Upload；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=upload`；原分類 `F`；具名輸入 F → Upload。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0103｜Feedback

- 責任：通知提示/對話框/載入錯誤等可存取回饋。非責任：Notify訊息通道、產品商業文案、以成功提示替代實際API成功。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/ui`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0098；key=i18n；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React既有UI能力；替代 宿主原生dialog/aria live。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：鍵盤/焦點/讀屏/重複提示/敏感資訊不顯示。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；鍵盤/焦點/讀屏/重複提示/敏感資訊不顯示。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「一致可存取的狀態回饋」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Feedback；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=feedback`；原分類 `F`；具名輸入 F → Feedback。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=L`、`indicativePersonHoursPerMonth=[0.5, 2]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0104｜Hooks

- 責任：已重複的React生命週期/狀態輔助函式。非責任：大量雜物集合、產品業務Hook、第二套狀態管理。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `existing workspace internal feature candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React官方Hooks；替代 元件內小型明確邏輯。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：cleanup/並發render/StrictMode/SSR與依賴正確性。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；cleanup/並發render/StrictMode/SSR與依賴正確性。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「只對實證重複行為降低樣板」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Hooks；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=hooks`；原分類 `F`；具名輸入 F → Hooks。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0105｜Utils

- 責任：經證明跨元件需要的純函式型別/格式輔具。非責任：無邊界工具垃圾桶、重複JDK/Intl功能、隱式環境讀取。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `existing workspace internal feature candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 TypeScript/ECMAScript標準庫；替代 直接標準API。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：純函式/Unicode/邊界/SSR與輸入不可變性。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；純函式/Unicode/邊界/SSR與輸入不可變性。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「有限重用且避免工具包膨脹」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Utils；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=utils`；原分類 `F`；具名輸入 F → Utils。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=L`、`indicativePersonHoursPerMonth=[0.5, 2]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0106｜Print

- 責任：文件與前端列印格式/預覽/分頁的適配契約。非責任：自動列印到真實設備、客戶版型、與Report/Label重複引擎。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `existing ui/admin-shell adapter candidate; backend boundary unresolved`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0121；key=template；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=backend=文件renderer輸出介面及可列印產物；frontend=ui/admin-shell的預覽/print CSS adapter；nonDuplication=F與G Print同ID，不建立兩個print套件；Label只組合既有Print；優先 Browser print CSS/既有文件renderer；替代 宿主手動列印/既有格式輸出。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：分頁/字型/縮放/權限/敏感資料及無自動外部操作。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；分頁/字型/縮放/權限/敏感資料及無自動外部操作。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少文件與UI列印差異」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Print；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=print`；原分類 `F,G`；具名輸入 F → Print、G → Print。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0107｜Config

- 責任：可驗證配置Schema/宿主注入與前端runtime公開配置。非責任：Secrets儲存服務、硬編碼產品URL、後台參數API新實作。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `existing workspace internal feature candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0009；key=validation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK/Spring配置/TypeScript型別；替代 宿主明確環境注入。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：公開/私密分離/非法值拒絕/預設不降安全/版本遷移。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；公開/私密分離/非法值拒絕/預設不降安全/版本遷移。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低配置漂移與秘密誤曝」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Config；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=config`；原分類 `F`；具名輸入 F → Config。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0108｜Dictionary

- 責任：已存在Enum/CodeLabel與批次字典契約及前端讀取。非責任：產品動態業務設定、此次新增ADM backend實作。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0013；key=cache；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0098；key=i18n；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK Enum與已核准字典API；替代 宿主注入字典Provider。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：未知型別/批次回應/快取失效/碼穩定/權限及語系。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；未知型別/批次回應/快取失效/碼穩定/權限及語系。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留既有字典查詢與顯示契約」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：CodeLabel / Enum Dictionary、Dictionary；同義輸入不增加 Artifact。
- 原共享來源紀錄 `LEGACY_IMPLEMENTED_NEW_DEV_ABSENT`：[固定證據 1](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/dictionary/CodeLabel.java)；[固定證據 2](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/dictionary/DictionaryBatchRequest.java)；[固定證據 3](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/dictionary/DictionaryBatchResponse.java)；[固定證據 4](https://github.com/xk2022/xk-base/blob/a4942a25de418eab2689efae58026302089deac2/backend/src/main/java/com/xk/base/contract/dictionary/DictionaryOption.java)。DTO/consumer tests are not a formal Dictionary service/provider or approved unknown-type policy.（僅繼承來源紀錄，本次未重測。）
- 原共享來源紀錄 `IMPLEMENTED_CACHE_ADAPTER_CONTRACT_PENDING`：[固定證據 1](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/DictionaryProvider.tsx)；[固定證據 2](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/dictionary-cache.ts)；[固定證據 3](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/dictionary-adapter.ts)；[固定證據 4](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/IdentityConsole.tsx)。批次字典Adapter、30分鐘TTL、併發合併、失效重載、依User/Tenant/Membership/Org/Permissions隔離；舊預設POST dictionaries/batch adapter存在；IdentityConsole明確注入pendingAdapter，正式service未確認；僅既有app內能力，不代表目標獨立package／通用擴張已完成。（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=dictionary`；原分類 `F`；具名輸入 F → Dictionary。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0109｜Feature Flag

- 責任：可注入功能開關的型別/評估與顯示介面。非責任：作為授權依據、預設遠端Flag服務、關閉安全基線。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `existing workspace internal feature candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0107；key=config；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0095；key=rbac；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 宿主配置與純函式；替代 一般明確版本配置。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：旗標缺省/範圍/快取/稽核；關閉功能不繞過權限或TLS。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；旗標缺省/範圍/快取/稽核；關閉功能不繞過權限或TLS。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「控制已核准功能呈現風險」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Feature Flag；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=featureflag`；原分類 `F`；具名輸入 F → Feature Flag。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0110｜Announcement

- 責任：公告呈現/狀態/可見性介面與宿主內容注入。非責任：公告CMS後端、未核准對外發送、客戶發布政策。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React/宿主既有公告API；替代 靜態授權公告內容。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：內容XSS/可見範圍/期限/a11y與發布權限。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；內容XSS/可見範圍/期限/a11y與發布權限。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「有重用需求時降低公告UI重複」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Announcement；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=announcement`；原分類 `F`；具名輸入 F → Announcement。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0111｜Preference

- 責任：使用者偏好型別/預設值與宿主儲存SPI。非責任：法定Consent、認證/授權事實來源、產品偏好後端API新建。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `existing workspace internal feature candidate only`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0080；key=identity；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0107；key=config；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0098；key=i18n；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Browser/宿主既有偏好Store；替代 記憶體或產品配置。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：使用者/租戶隔離/預設/版本/儲存失敗與不含秘密。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；使用者/租戶隔離/預設/版本/儲存失敗與不含秘密。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「可替換的偏好呈現與保存邊界」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Preference；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=preference`；原分類 `F`；具名輸入 F → Preference。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0112｜Menu

- 責任：動態導覽樹/權限碼映射與宿主資料適配。非責任：把隱藏選單當後端授權、產品功能清單、虛構Menu API。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY_NO_COMPLETE_IMPLEMENTATION_FOUND`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0095；key=rbac；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0096；key=ui；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React/既有Menu契約；替代 宿主靜態授權導航。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：循環/未知項目/外部URL/權限變更/可存取導覽與相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；循環/未知項目/外部URL/權限變更/可存取導覽與相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留動態選單與導覽框架」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Menu；同義輸入不增加 Artifact。
- 原共享來源紀錄 `NOT_IMPLEMENTED_BEYOND_STATIC_NAV`：未提供路徑。dynamic menu、menu CRUD、權限樹服務未實作（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=menu`；原分類 `F`；具名輸入 F → Menu。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0113｜Job

- 責任：技術背景工作狀態/操作UI的宿主適配。非責任：第二套Scheduler/Task引擎、任意重跑或中止權限。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY_NO_COMPLETE_IMPLEMENTATION_FOUND`；存在性 `NOT_ESTABLISHED_OR_ONLY_PLANNED_AT_INSPECTED_SOURCE`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0036；key=task；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0095；key=rbac；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=frontend=操作既有Task/Scheduler公開API的受權限UI；nonDuplication=不新增另一個Job引擎，也不將Job當Task第二個產品能力；優先 React及宿主已存在Task API；替代 唯讀狀態列表。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：重跑/取消授權、狀態競態/分頁/租戶隔離及不虛構API。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；重跑/取消授權、狀態競態/分頁/租戶隔離及不虛構API。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「集中操作介面而不新增任務服務」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Job；同義輸入不增加 Artifact。
- 原共享來源紀錄 `NOT_IMPLEMENTED`：未提供路徑。沒有Job backend/frontend console，不能列保留已實作能力（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=jobconsole`；原分類 `F`；具名輸入 F → Job。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0114｜Health

- 責任：最小健康狀態SPI與受控管理UI呈現。非責任：公開env/beans/heapdump、將健康等同產品驗收通過。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0048；key=observability；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0095；key=rbac；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Actuator health/宿主最小狀態API；替代 宿主簡單health端點。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：僅公開health/細節需授權/超時/敏感去除與相依差異。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；僅公開health/細節需授權/超時/敏感去除與相依差異。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「提供低敏感運作狀態」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Health；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=health`；原分類 `F`；具名輸入 F → Health。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0115｜Export Center

- 責任：匯出工作/結果下載狀態的前端適配。非責任：報表查詢引擎、繞過資料範圍、長效公開下載連結。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0062；key=report；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0036；key=task；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0057；key=oss；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0095；key=rbac；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React/宿主既有匯出API；替代 產品直接受控下載。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：發起與下載雙授權/過期/租戶隔離/取消/大小與結果來源。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；發起與下載雙授權/過期/租戶隔離/取消/大小與結果來源。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「重用安全匯出操作體驗」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Export Center；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=exportcenter`；原分類 `F`；具名輸入 F → Export Center。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0116｜Maintenance

- 責任：維護狀態/受控操作UI與宿主能力適配。非責任：通用任意命令/SQL控制台、自己執行部署/DB修復。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0114；key=health；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0095；key=rbac；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React/只讀狀態與明確宿主API；替代 維護文件與人工操作。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：高風險動作分權/重認證/稽核/禁止任意命令與敏感輸出。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；高風險動作分權/重認證/稽核/禁止任意命令與敏感輸出。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「改善受控運維可見性與操作防誤」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Maintenance；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=maintenance`；原分類 `F`；具名輸入 F → Maintenance。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0117｜Dashboard

- 責任：可注入指標元件/布局與資料來源適配。非責任：產品KPI算法/真實商務數字、固定品牌儀表板。
- 所屬候選：Foundation Admin；server-safe／browser-only 分入口。現行來源落點：Repo `xk2022/xk-adm`；Artifact `未指定／不自動新增`；Package `frontend/packages/admin-shell`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0101；key=charts；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0100；key=datatable；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0093；key=apiclient；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 React/既有UI及圖表能力；替代 產品compose圖表與表格。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：資料範圍/精度/刷新取消/空值/包體與a11y。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；資料範圍/精度/刷新取消/空值/包體與a11y。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「共用布局和呈現而保留業務指標」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Dashboard；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=dashboard`；原分類 `F`；具名輸入 F → Dashboard。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0118｜Excel

- 責任：受控Excel讀寫/樣式與文件適配。非責任：任意巨量試算表/公式執行、產品欄位映射。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0126；key=documentvalidation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 候選Apache POI；替代 CSV或產品既有受審格式工具。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：zip bomb/容量/公式注入/連外/巨型cell/授權及記憶體上限。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；zip bomb/容量/公式注入/連外/巨型cell/授權及記憶體上限。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「有實證時共用安全試算表處理」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Excel；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=excel`；原分類 `G`；具名輸入 G → Excel。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0119｜PDF

- 責任：受控PDF產生/讀取與字型資產適配。非責任：任意嵌入腳本/外部字型下載、法律有效電子簽章。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0126；key=documentvalidation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 候選Apache PDFBox；替代 瀏覽器列印或既有核准PDF服務。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：解析上限/嵌入內容/字型授權/敏感元資料與可重現輸出。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；解析上限/嵌入內容/字型授權/敏感元資料與可重現輸出。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低PDF包裝與安全處理重複」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：PDF；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=pdf`；原分類 `G`；具名輸入 G → PDF。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0120｜CSV

- 責任：CSV解析/輸出、編碼與公式注入防護適配。非責任：客戶欄位映射/資料轉換規則、把CSV當任意安全資料。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0126；key=documentvalidation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 候選Commons CSV/JDK小範圍實作；替代 產品有限明確CSV處理。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：分隔/跳脫/換行/BOM/編碼/公式注入/長度與容量。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；分隔/跳脫/換行/BOM/編碼/公式注入/長度與容量。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「一致格式邊界與匯出防護」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：CSV；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=csv`；原分類 `G`；具名輸入 G → CSV。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0121｜Template

- 責任：受控模板變數/版本/渲染介面。非責任：客戶版型/任意程式執行/未授權第三方模板引擎。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0011；key=serialization；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK明確插值/既有核准renderer；替代 手工固定輸出。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：模板注入/escaping/允許變數/資源上限/模板版本與授權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；模板注入/escaping/允許變數/資源上限/模板版本與授權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在有重用時降低輸出模板漂移」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Template；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=template`；原分類 `G`；具名輸入 G → Template。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0122｜Barcode

- 責任：標準條碼編解碼與格式驗證適配。非責任：擅自制定商品編碼/GS1授權、掃描設備整合服務。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0009；key=validation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 經驗證標準條碼函式庫候選；替代 產品既有核准工具。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：標準碼制/檢查位/尺寸/編碼邊界與授權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；標準碼制/檢查位/尺寸/編碼邊界與授權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「避免條碼格式重複與不相容」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Barcode；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=barcode`；原分類 `G`；具名輸入 G → Barcode。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0123｜Label

- 責任：標籤版面/尺寸與文件/列印橋接。非責任：客戶物流標籤規則、直接操作真實印表機、另建列印引擎。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0121；key=template；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0122；key=barcode；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0106；key=print；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Template+Print既有適配；替代 產品固定標籤模板。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：尺寸/字型/條碼可讀性/頁面裁切/機密與來源版本。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；尺寸/字型/條碼可讀性/頁面裁切/機密與來源版本。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「共用輸出技術而保留標籤業務」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Label；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=label`；原分類 `G`；具名輸入 G → Label。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0124｜Image

- 責任：影像格式/尺寸/轉檔的有界處理。非責任：生物辨識/人臉分析、客戶品牌素材、任意上傳安全保證。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0126；key=documentvalidation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 Java ImageIO/已核准影像工具；替代 限制既有安全格式並交宿主處理。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：解壓炸彈/尺寸/EXIF敏感資訊/格式混淆/記憶體及授權。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；解壓炸彈/尺寸/EXIF敏感資訊/格式混淆/記憶體及授權。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低影像處理資源與隱私風險」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Image；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=image`；原分類 `G`；具名輸入 G → Image。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0125｜Watermark

- 責任：可追蹤浮水印的文件/影像渲染適配。非責任：DRM或不可移除承諾、洩露使用者實值、版權授權背書。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0119；key=pdf；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0124；key=image；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0121；key=template；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0006；key=pii；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 既有PDF/Image renderer；替代 不提供浮水印或模板文字。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：遮蔽/可讀性/最小化識別/字型與資產授權/可重現。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；遮蔽/可讀性/最小化識別/字型與資產授權/可重現。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低非必要敏感浮水印實作」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Watermark；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=watermark`；原分類 `G`；具名輸入 G → Watermark。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0126｜Document Validation

- 責任：文件格式/容量/欄位與內容結構的可擴充驗證。非責任：法律真偽鑑定/防毒保證、產品商業資料核准。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `format adapter candidate; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0009；key=validation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0063；key=document；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 格式函式庫安全限制+Validation SPI；替代 產品有限白名單格式。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：格式偽裝/巢狀壓縮/容量/畸形檔案/可定位錯誤及隔離。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；格式偽裝/巢狀壓縮/容量/畸形檔案/可定位錯誤及隔離。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「共用輸入防線而明列驗證限制」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Document Validation；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=documentvalidation`；原分類 `G`；具名輸入 G → Document Validation。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0127｜Taiwan Calendar / Holiday

- 責任：可版本化工作日/國定假日與台灣日曆資料介面。非責任：自行判定補班/勞動法適用、無來源宣稱官方假日。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `pure format/types or locale-data adapter; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=general=依Time/Clock的版本化工作日Provider；taiwan=台灣國定假日/補班資料需官方來源、適用日期及授權；nonDuplication=Holiday與台灣Calendar同ID；非Time的第二套時間運算；優先 Java Time+經授權官方資料快照；替代 宿主注入已核准Calendar Provider。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：來源日期/修正版本/跨年/時區/查無資料/授權與可回溯。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；來源日期/修正版本/跨年/時區/查無資料/授權與可回溯。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「避免各案維護不同年度假日資料」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Holiday、台灣 Calendar；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=calendar`；原分類 `G`；具名輸入 G → 台灣 Calendar、G → Holiday。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0128｜Taiwan Address

- 責任：台灣地址/行政區/郵遞區號型別與格式適配。非責任：證明實際地址/住戶身份、預設付費地理編碼服務。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `pure format/types or locale-data adapter; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0009；key=validation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0006；key=pii；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK/版本化經授權公開資料；替代 產品自由文字及人工校核。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：行政區更新/郵遞版本/Unicode/不完整地址與個資最小化。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；行政區更新/郵遞版本/Unicode/不完整地址與個資最小化。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「降低在地格式及版本資料重複」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：台灣 Address；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=address`；原分類 `G`；具名輸入 G → 台灣 Address。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0129｜Currency

- 責任：貨幣代碼/金額精度/格式與四捨五入策略介面。非責任：匯率服務/稅務認列、硬編碼所有業務同一捨入法。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `pure format/types or locale-data adapter; ownership requires decision`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0001；key=contract；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0098；key=i18n；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 BigDecimal/java.util.Currency/Intl；替代 產品明確金額值物件。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：精度/幣別/捨入邊界/序列化與跨前後端一致。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；精度/幣別/捨入邊界/序列化與跨前後端一致。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「防止浮點與金額格式漂移」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：台灣 Currency；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=currency`；原分類 `G`；具名輸入 G → 台灣 Currency。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=M`、`indicativePersonHoursPerMonth=[2, 6]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0130｜Taiwan Invoice

- 責任：發票格式/欄位/驗證與供應商適配候選。非責任：未核准電子發票開立服務/稅務背書/供應商憑證設定。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0131；key=tax；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0129；key=currency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0028；key=httpintegration；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0015；key=idempotency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0007；key=audit；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 核准電子發票官方介面/格式資料；替代 產品直接對接核准發票Provider。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：號碼/字軌/作廢/重複/金額稅額/憑證/法令版本及稽核。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；號碼/字軌/作廢/重複/金額稅額/憑證/法令版本及稽核。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在實證與法遵確認後共用發票邊界」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：台灣 Invoice；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=invoice`；原分類 `G`；具名輸入 G → 台灣 Invoice。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0131｜Taiwan Tax

- 責任：稅別/稅率版本與計算策略介面候選。非責任：自動稅務顧問/所有業務稅法判定、硬編碼永遠不變稅率。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0129；key=currency；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0023；key=history；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 JDK BigDecimal+經核准稅務規則版本；替代 產品由財會確認的明確計算。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：生效日期/精度/含未稅/修法/反例及財會覆核。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；生效日期/精度/含未稅/修法/反例及財會覆核。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「減少重複精度與版本管理」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Tax；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=tax`；原分類 `G`；具名輸入 G → Tax。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0132｜Taiwan Bank

- 責任：銀行代碼/付款資料格式與Provider適配候選。非責任：銀行帳號實值入庫、真實匯款/金融授權、證明帳號所有權。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0009；key=validation；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0006；key=pii；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0059；key=payment；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 版本化經授權銀行代碼/JDK驗證；替代 產品人工核對及既有金融Provider。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：格式與未知碼/代碼版本/個資遮罩/真實付款操作禁令。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；格式與未知碼/代碼版本/個資遮罩/真實付款操作禁令。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「標準化有限格式而保留金融責任」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Bank；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=bank`；原分類 `G`；具名輸入 G → Bank。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0133｜Taiwan Logistics

- 責任：台灣物流Provider/追蹤編碼與狀態適配候選。非責任：運輸TOM核心業務/派車政策、未授權外部物流設定。
- 所屬候選：Module／文件格式／在地化候選；歸屬與獨立封裝待決。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0065；key=integration；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0128；key=address；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0031；key=event；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 已核准物流API/HTTP Interface；替代 產品直接特定物流Provider。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：狀態映射/重複回調/地址個資/追蹤授權/供應商條款。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；狀態映射/重複回調/地址個資/追蹤授權/供應商條款。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在多產品同Provider需求下隔離供應商」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Logistics；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=logistics`；原分類 `G`；具名輸入 G → Logistics。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0134｜Commerce

- 本次子責任明確化候選：Catalog（商品／SKU與可售描述）、Pricing（價格與價目表契約）、Order（訂單資料與生命週期接點）、Transaction（交易一致性與外部支付關聯）、Availability（庫存查詢／保留／釋放介面）。交易技術機制引用 SFC-0017／0015／0014，Payment Provider 引用 SFC-0059；每種商品稅別、客戶議價、取消退款、庫存扣減時機、餐飲每日配額與製作／出貨規則留產品。不把這五個 facet 當成五個已授權 Artifact；實際共通需求、採用數、維護 Owner 與獨立封裝價值均待證。
- 責任：有證據的電商領域模板候選責任索引。非責任：提前搬入商品/訂單/庫存/付款業務、把兩個相似方法算第三案。
- 所屬候選：Module 領域／Product 模板候選；留產品至實證成立。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0059；key=payment；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=responsibility=product-owned inventory；reason=產品領域依賴，不抽入BASE；實際依賴圖待查；status=DESIGN_ONLY；adapterBoundaries=；優先 產品既有領域能力；替代 保留於各產品Repo直到同業第三案成立。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：三個獨立同業需求/流程差異/資料與相容/權限/交易及法律來源。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；三個獨立同業需求/流程差異/資料與相容/權限/交易及法律來源。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「只有規模證實後減少同業重複」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Commerce；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=commerce`；原分類 `H`；具名輸入 H → Commerce。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0135｜Food Ordering

- 責任：有證據的餐飲訂購領域模板候選責任索引。非責任：L1中硬編碼菜單/團購/配額/廚房/截單規則。
- 所屬候選：Module 領域／Product 模板候選；留產品至實證成立。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0010；key=time；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0017；key=transaction；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0059；key=payment；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 產品既有餐飲領域能力；替代 保留各產品明確業務模型。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：同業第三案/配額併發/截單時區/訂單狀態/個資與相容。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；同業第三案/配額併發/截單時區/訂單狀態/個資與相容。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「在第三案成立後整理重複行業機制」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Food Ordering；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=foodordering`；原分類 `H`；具名輸入 H → Food Ordering。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0136｜Transport

- 責任：有證據的運輸領域模板候選責任索引。非責任：歸入ADM七模組/前置新增TOM Repo、硬編碼派車證照規則。
- 所屬候選：Module 領域／Product 模板候選；留產品至實證成立。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0067；key=geo；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0035；key=scheduler；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0020；key=datascope；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 產品既有運輸能力；替代 產品獨立領域模組。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：三案重用/派車約束/資料範圍/交易/法律來源與業務差異。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；三案重用/派車約束/資料範圍/交易/法律來源與業務差異。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「避免技術底座與運輸領域混雜」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Transport；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=transport`；原分類 `H`；具名輸入 H → Transport。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0137｜Membership

- 責任：有證據的會員領域模板候選責任索引。非責任：UPMS內加入積分/會費/社團章程/忠誠計畫業務。
- 所屬候選：Module 領域／Product 模板候選；留產品至實證成立。現行來源落點：Repo `待決`；Artifact `未指定／不自動新增`；Package `未指定／先評估內部 Package`。責任變更待決：true。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `DESIGN_ONLY`；來源生命週期 `DESIGN_ONLY`；存在性 `UNVERIFIED_BY_CATALOG_AUTHOR`。
- 三振與缺口：status=UNPROVEN_THREE_INDEPENDENT_PROJECTS；固定共享證據狀態 `NOT_INSPECTED_IN_CATALOG_AUTHORING`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0081；key=user；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0074；key=consent；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval、capabilityId=SFC-0068；key=billing；kind=USES_CONTRACT_OR_ADAPTER; not artifact dependency approval；productOwnedDependencies=；adapterBoundaries=；優先 產品既有會員領域能力；替代 UPMS身份+產品會員擴充。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：三案同責任/身份與會員分離/同意/費用/隔離及資料遷移。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；三案同責任/身份與會員分離/同意/費用/隔離及資料遷移。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「有證據後重用會員領域而非污染身份底座」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Membership；同義輸入不增加 Artifact。
- 實際重用證據：本卡原來源未提供可成立的共享實作固定路徑／三案證明，保留未核實，不能當不存在或三振通過。
- 原資料鍵與歷史映射：`key=membership`；原分類 `H`；具名輸入 H → Membership。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=VH`、`indicativePersonHoursPerMonth=[12, 32]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0138｜Identity Membership

- 責任：已存在的User與Tenant／Organization／Role成員關係、授權版本與存取上下文。非責任：產業會員章程、會費／積分／會員商務生命週期；不取代產品資料範圍政策。
- 所屬候選：Foundation Identity；產品政策仍留產品。現行來源落點：Repo `xk2022/xk-upms`；Artifact `xk-upms-core`；Package `com.xk.upms`。責任變更待決：false。
- 封裝成熟度：未驗收；Package → Artifact → Repository 依第 2 節升階，不以既有程式或規劃落點推認封裝完成。來源分類 `REFACTOR_EXISTING`；來源生命週期 `REFACTOR_EXISTING_WITH_COMPATIBILITY_SECURITY_LEGAL_GATES`；存在性 `IMPLEMENTED_OR_PARTIAL_AT_FIXED_SHARED_SOURCE`。
- 三振與缺口：status=EXISTING_RETENTION_REQUIRES_CODE_EVIDENCE_NOT_NEW_EXTRACTION_EXCEPTION；固定共享證據狀態 `FIXED_SHA_PATHS_READ_NOT_RUNTIME_RETESTED`。工程授權依第 2 節，本次不實作。
- 相依與第三方候選：logicalDependencies=capabilityId=SFC-0081；key=user；kind=PRESERVED_SHARED_DOMAIN_CONTRACT、capabilityId=SFC-0089；key=tenant；kind=PRESERVED_SHARED_DOMAIN_CONTRACT、capabilityId=SFC-0088；key=organization；kind=PRESERVED_SHARED_DOMAIN_CONTRACT、capabilityId=SFC-0082；key=role；kind=PRESERVED_SHARED_DOMAIN_CONTRACT；productOwnedDependencies=；adapterBoundaries=；優先 UPMS純Java主體型別；替代 產品主體映射adapter。版本／法律／供應鏈／乾淨 Build 依第 2 節，未重驗。
- 測試及安全特有要求：唯一性/主體類別/跨租戶關聯/識別版本遷移。相容要求：逐項凍結公開型別/SPI/HTTP/exports、錯誤與設定/資料語意；唯一性/主體類別/跨租戶關聯/識別版本遷移。未執行測試，不標 PASS。
- 維護、抽離及退場：第 2 節全部適用；預期效益僅假設「保留原有效身份能力」，實際效益及維護成本未量測。
- Alias／輸入覆蓋：Identity Membership、UPMS Tenant Membership；同義輸入不增加 Artifact。
- 原共享來源紀錄 `IMPLEMENTED`：[固定證據 1](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[固定證據 2](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql)。User↔Tenant membership, authorization_version, organization and roles; preserve even if not separately listed by new target modules.（僅繼承來源紀錄，本次未重測。）
- 原資料鍵與歷史映射：`key=identitymembership`；原分類 `EXISTING_RETENTION`；具名輸入 EXISTING_RETENTION → Identity Membership。歷史分類不是新的工程模組。
- 原來源維護假設（非實際）：PR #103固定來源之 `maintenanceCost.band=H`、`indicativePersonHoursPerMonth=[6, 16]`；低信心穩定後月維護容量假設，非初次實作估工、非實際投入、非現金成本、非預算或工程授權，不與其他能力機械加總。

### SFC-0139｜CRM（本次新增戰略候選）

- 責任：客戶主檔、聯絡人、商機、聯絡紀錄的可重用領域契約候選；Sales 可組裝預約、報價與成交追蹤，Retail 可透過最小公開客戶識別關聯交易。
- 非責任：UPMS 帳號／身份驗證、產品銷售漏斗與獎金政策、客戶專屬接觸流程、把聯絡人自動等同登入使用者、擅自共用客戶資料庫。
- 所屬候選：Module CRM；先留產品內 Package，Artifact／Repository 未指定、未核准；`xk-module-crm` 僅命名候選。技術 Owner／維護人待依既有責任鏈指派。
- 實際重用證據：本次未提供三個獨立專案的固定 SHA／Tree、同責任需求與複用權證據；`NOT_INSPECTED`，不因 Sales 產品線候選而算一案已採用。
- 三振狀態：`UNPROVEN_THREE_INDEPENDENT_PROJECTS`；不適用 DEC0012 例外。成熟度 `DESIGN_ONLY`，Package／Artifact／Repository 均未驗收。
- 第三方候選：既有已核准 JDK／Spring／PostgreSQL 能力；是否需要現成 CRM 服務或函式庫以需求、授權、安全與成本另評；本次不新增依賴／外部服務。
- 相依方向：CRM 可依 Foundation 公開契約與 Identity 最小識別 SPI；產品組裝 CRM，不反向依賴產品；不存產品專屬角色或擅跨產品 DB 讀寫。
- 測試及安全：聯絡資料欄位及資料範圍授權、個資蒐集用途與最小保留、去重／併發更新、商機狀態契約、聯絡歷程不可越權、匯出／刪除／Migration／消費端回歸。實測 `NOT_RUN`。
- 工程授權、抽離、維護與退場：第 2 節全部適用；新能力僅已規劃，待實證與明確工程授權，未建立模組／Repo，未搬用客戶程式或資料，未調整報價或合約。

## 5. 去重與新增能力入列規則

原 A～H 具名來源、原 Master 額外保留能力及 Identity Membership 全映射至 SFC-0001～0138；本次新增 CRM 為 SFC-0139，不重編舊 ID。原多次出現的 Data Scope → SFC-0020、Query → SFC-0016、Test Utils → SFC-0042、Operation Log → SFC-0007、Print → SFC-0106、台灣 Validation → SFC-0009、Calendar／Holiday → SFC-0127、Localization／i18n → SFC-0098、CRUD／Layout → SFC-0097，均不新增獨立工程單位。

Commerce 的商品／SKU、價格、訂單、交易、庫存目前是 SFC-0134 之規劃子責任，不以列完整清單直接拆新 Artifact；只有實證證明不同維護生命週期時才追加穩定 ID。Payment 的收款、付款與供應商整合需依資料與法律邊界評估，不把原 xk-pay 的庫存交易鎖與退款業務全部歸入 Foundation；RAG 保留既有藍圖，不冒稱正式商業訂閱。

後續「其他領域」不是空 Other 模組。入列需具名責任與非責任、與既有能力去重結果、獨立產品固定來源／權利／資料隔離、三振或另案明確決議、維護 Owner、工程與封裝授權及測試安全條件；未齊者保留 `DESIGN_ONLY`。不得以 Repository 數量、文件數量、程式碼行數或主觀評分衡量成功。

## 6. 本次文件驗收界線

原 138 能力 ID 不遺失且各自保留名稱、責任／非責任、落點候選、存在性／生命周期、三振與來源差異、第三方選項、測試安全特有條件。16 項優先評估保留 48 筆原三案紀錄；本次只驗證編排完整性，不重新宣告舊來源碼、依賴或測試通過。新增 CRM 狀態明列未核實。

正式 QA／Security 覆核與精確 Base／Head／Tree 驗收由公司授權、未參與起草的適用角色完成；本檔作者自檢不構成獨立 PASS。治理尚未正式生效、覆核工具角色待決及現有安全／法律／產品 hold 依主衝突矩陣保留。本候選不解除阻擋，不觸發工程開發。
