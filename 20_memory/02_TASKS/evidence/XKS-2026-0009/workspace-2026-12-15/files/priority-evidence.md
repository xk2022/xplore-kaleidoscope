# Phase1A｜16項優先能力唯讀實證矩陣

此為交付給主代理整合既有DOC0072／0074的原始評估，不是平行規範。只讀三個獨立真實產品；沒有Build、安裝依賴、測試執行、分支修改、部署或產品檔案變更。每個NOT_FOUND僅限列明固定快照與搜尋邊界，非宣稱全公司不存在。

## 固定來源

| 專案 | ref | Commit SHA | Git Tree |
| --- | --- | --- | --- |
| xk-app-littleme | release/uat | `87282a1daec713ef9904730d8578f0c82e6a614f` | `5e041e914fc6fabdd7941527e5c1d7993c425f8d` |
| xk-app-yupinyuan-ordering | release/uat | `1e4b924c345d6de5fe7c9fded183efb682d4009e` | `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793` |
| xk-app-rmp | dev | `6d180d5863cf3e444033531f19e4c8dcb57aeb47` | `2141dcccb352cbcc0527d1bcae67bda2165334b4` |

三案root未找到LICENSE/COPYING；唯讀需求盤點授權不等於複製、分發或客戶智慧財產再利用授權。RMP規格front matter仍draft（待QA/Security複驗），即使內文說D項核定，也不能自行補認整份正式發布／第三案工程驗收。

## 摘要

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

## PRIORITY-01｜Test Support — APPROVAL_REQUIRED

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

## PRIORITY-02｜Idempotency — APPROVAL_REQUIRED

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

## PRIORITY-03｜Observability — DESIGN_ONLY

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

## PRIORITY-04｜HTTP Integration — DESIGN_ONLY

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

## PRIORITY-05｜Cache — DESIGN_ONLY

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

## PRIORITY-06｜Validation — REJECTED_DUPLICATE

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

## PRIORITY-07｜Crypto — REJECTED_DUPLICATE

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

## PRIORITY-08｜Import — DESIGN_ONLY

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

## PRIORITY-09｜Notify — DESIGN_ONLY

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

## PRIORITY-10｜Workflow — REJECTED_DUPLICATE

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

## PRIORITY-11｜Scheduler — APPROVAL_REQUIRED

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

## PRIORITY-12｜Report — DESIGN_ONLY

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

## PRIORITY-13｜OSS — DESIGN_ONLY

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

## PRIORITY-14｜Time — REJECTED_DUPLICATE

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

## PRIORITY-15｜Lock — REJECTED_DUPLICATE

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

## PRIORITY-16｜Event — DESIGN_ONLY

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

## 實際搜尋與限制

對三快照的Java／TS／TSX／SQL／XML／YAML做path inventory與16類關鍵字命中盤點；實際pattern、所有命中路徑、每案檔數及負向結果保存在priority-evidence.json的scans。檔名/關鍵字只是發現線索，分類已另讀實際責任與規格；Java import、業務event名稱、cache:no-store、同案多子模組都未被算為三案證據。

本次未驗歷史測試log原始產物完整性、不宣稱歷史PASS可套現在；所有現有test/log以固定SHA連結供後續審查。產品repo source／migration／branches／remote settings均未修改。

## 已存在契約差異

RMP [backend/src/test/java/com/xk/rmp/contract/ResponseContract.java](https://github.com/xk2022/xk-app-rmp/blob/6d180d5863cf3e444033531f19e4c8dcb57aeb47/backend/src/test/java/com/xk/rmp/contract/ResponseContract.java)實際斷言成功碼SUCCESS、page/size/totalElements/totalPages及Problem欄位，與Master DOC0040候選0000/pageSize不同。不得以新通用契約覆蓋或刪除有效consumer test；須列入三庫相容/保留矩陣，產品本輪不改碼。
