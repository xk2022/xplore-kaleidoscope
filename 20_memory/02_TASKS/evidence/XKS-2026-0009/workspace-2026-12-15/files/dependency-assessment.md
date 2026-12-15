# Phase 1B 第三方依賴選型與治理實證（唯讀）

工單 `XKS-2026-0009`；觀察時間 `2026-12-14T14:31:07.435124+00:00`。本文件是供既有DOC0074／0072整合的查核工作資料，不是新增正式規範，也不新增artifact、package、Repo或第三方依賴授權。

## 查核範圍與來源

Read-only Git object and POM/package/lock parsing; official Central/npm metadata/POM/docs GET; five OSV exact-package queries. No install, Maven/npm build, containers, remote workflow, repo edits, purchase or service activation.

- BASE dev `fae0903732a39b7275b1ad4b39cea6380ac732aa`／Tree `c610ac442bd86af1993129a26ac56dfd69f985c6`：backend/pom.xml、backend/xk-bom/pom.xml。
- UPMS有效fix候選 `91dcb1a8a94c92a36320443705f6ab337af3a128`／Tree `0f6e5ec3354ddd165e21d483d56cb5b8d67f4d9e`：backend/pom.xml；dev純文件不代表有效工程不存在。
- ADM dev `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded`／Tree `45239c22f47b72acd2e58743f83047f75ada7689`：frontend/package.json與package-lock.json（369鎖定套件條目；沒有workspaces/peerDependencies）。

所有候選的乾淨Build、實際effective POM／完整dependency tree、全傳遞SCA／SBOM均 **NOT_RUN**。官方POM存在、metadata200或直接OSV回空，均不等於可建置、BOM相容或安全PASS。先JDK，再Spring官方、PostgreSQL原生、已核准依賴；新增第三方必有實際理由與退出方案。

## 重要發現

- **DEP-F01／HIGH**：org.postgresql:postgresql42.7.10 exact OSV returns GHSA-98qh-xjc8-98pq/CVE-2026-42198 HIGH fixed42.7.11 and GHSA-j92g-9f8w-j867/CVE-2026-54291 HIGH fixed42.7.12。處理：Retain applicable security/release hold; no engineering edit under readonly scope; audit actual driver artifacts including shaded SCRAM before any解除。
- **DEP-F02／COMPATIBILITY_REVIEW**：BASE explicitly JUnit5.14.5 vs Boot4.2 BOM6.1.3; property/managed only not proof dependency resolution。處理：preserve tests, execute clean convergence/consumer tests only in authorized engineering phase。
- **DEP-F03／GOVERNANCE_CONFLICT**：BASE BOM manages UPMS artifact versions as ${project.version}, conflicting with cross-repo independent versions。處理：future explicit compatibility-version mapping; no reverse dependency from BASE to UPMS; no automatic coordinated version bump。
- **DEP-F04／MAINTENANCE**：ADM lock eslint9.39.5 official npm metadata deprecated: This version is no longer supported。處理：controlled upgrade assessment and regression; no automatic dependency update。
- **DEP-F05／LEGAL_REVIEW**：JUnit EPL-2.0; axe MPL-2.0; ArchUnit POM Apache+BSD; source/third-party notices and test bundle distribution need individual review。處理：no blanket all-MIT/Apache or test-scope exemption; licenses do not release existing proprietary/customer distribution hold。
- **DEP-F06／EVIDENCE_LIMIT**：Boot4.2.0 Central and official requirements verified; OSS support-end company assertion not independently confirmed due403. PostgreSQL17.12/EOL2029-11-08 verified。處理：do not amend support policy dates as verified without official schedule evidence; no downgrade assumption。
- **DEP-F07／EVIDENCE_LIMIT**：WireMock metadata release is beta; Jakarta Validation release is milestone. Separate stable3.13.2/managed3.1.1 exactPOMs verified。處理：metadata release/latest not default production adoption; full graph/build/advisories await selected candidate。
- **DEP-F08／EVIDENCE_LIMIT**：pgJDBC42.7.15 direct OSV query empty, but old DEC0011 shaded SCRAM HIGH/security exception not covered or released。處理：keep original hold and analyze actual shaded JAR/SBOM with exact advisory and fixed source evidence。

## 依賴候選矩陣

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

## 官方來源與精確版本（2026-12-14讀回）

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

### Boot4.2 BOM關鍵管理值

`Framework7.1.0／Security7.2.0／JUnit Jupiter6.1.3／Jackson3.1.8／Testcontainers2.0.5／Caffeine3.3.1／JakartaValidation3.1.1／Micrometer1.18.0／OTel1.68.0／pgJDBC42.7.14／Quartz2.5.2`。BASE對JUnit及pgJDBC有顯式不同值。BOM管理值不代表實際artifact已載入。

### ADM實際鎖定版本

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

## 安全查詢限度與既有阻擋

唯讀OSV POST /v1/query查詢5個精確座標（不是寫入或掃描執行）：pgJDBC42.7.10返回兩個HIGH；42.7.15、BC1.87、Bucket4j8.23.0、Jackson-databind3.1.8返回空列表。只涵蓋該座標在該資料庫當下的direct匹配，**不覆蓋JAR內嵌／shade後程式、全傳遞依賴、執行時可達性或舊例外條件**；不得據此解除DEC0011 JDBC HIGH、安全／法律／分發／發布hold。

採用任何新依賴前仍須：選定精確版本及授權範圍→官方維護/支援→license與NOTICE/分發→完整傳遞圖與SBOM→當時安全公告→BOM/peer收斂與乾淨Build→原有與新增Consumer/安全測試→明確工程授權。尚未符合者保留DESIGN_ONLY／APPROVAL_REQUIRED。

本輪沒有工程程式變更、依賴新增或安裝、Build、外部服務、Registry、Tag、release、採購或部署；新增現金NT$0，Token與總工時帳務UNKNOWN。
