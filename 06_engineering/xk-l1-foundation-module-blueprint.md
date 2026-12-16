---
id: XK-DOC-0075
kind: document
title: XK SYSTEM L1 公司底座模組邊界、倉庫結構與從扶青 RMP 抽出藍圖
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "0.2"
source: "XK 系統架構部（兼首席軟體架構師）2026-12-13 撰寫；依據 XK-DEC-0012、XK-DOC-0074 定案版，以及 xk2022/xk-app-rmp release/dev@05cbf0b（S4-01）唯讀實地檢視"
decision:
  - XK-DEC-0012
  - XK-DEC-0011
  - XK-DEC-0008
related:
  - XK-DOC-0074
  - XK-DOC-0066
  - XK-DOC-0071
  - XK-DOC-0069
  - XK-DOC-0072
  - XK-DOC-0048
  - XK-DOC-0046
  - XK-DOC-0040
  - XK-DOC-0023
recorded_at: "2026-12-13T19:40:00+08:00"
visibility: internal
indexable: true
---

# XK SYSTEM L1 公司底座模組邊界、倉庫結構與從扶青 RMP 抽出藍圖

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

> **V2.0 修訂候選**（`XKS-2026-0009`）：依 [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md) 記錄本次 B／A／A／B；本 PR 合併、遠端讀回及生效條件確認前，新條文不作工程執行依據。

> **三庫 V2.0 範圍修訂**：下文的 RMP 契約、G0～G5及四倉／開倉規劃保留為來源藍圖，不是本次新增Repository或產品改碼的授權。本次沿用既有三庫及其有效工程，不將 RMP 的「零舊碼／N-5」擴張為三庫既有成果作廢，也不把 README 或單一 RMP 測試等同三庫完整能力。BASE BOM僅 dependencyManagement，Contract純Java；UPMS既有Identity等能力與ADM既有CRUD／Layout／Dictionary須逐項保留。

> **契約差異不可吞併**：本次通用回應維持 DOC0040 四欄位；本藍圖§4.1 RMP Problem／RFC9457 與成功信封為產品相容來源，需Phase1逐一列入能力／契約矩陣，不得直接套用成所有產品錯誤格式，也不得靜默刪除原有效契約。`app.tenant_id`（DEC0012）與 `app.current_tenant_id`（本藍圖）等設定鍵差異須由契約相容審查固定並保留遷移證據；未有證據前禁止直接更名。BOM內歷史特定版本描述仍需實際解析與安全驗證，不自動宣稱可建置。

> **文件性質**：首席軟體架構師（Chief Software Architect）之 L1 公司底座**模組邊界與介面契約規格**，為 [XK-DOC-0074](shared-modules-product-plan.md)（規劃書定案版）與 [XK-DEC-0012](../10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md)（正式 ADR）之**落地藍圖**。
> **撰寫單位**：XK 系統架構部｜**日期**：2026-12-13（Asia/Taipei）｜**狀態**：草稿候選（待品保與資安部獨立覆核、董事長核准後生效）
> **邊界**：僅定義模組職責、依賴、介面契約與設定鍵名；**不含實作程式碼、不代拆開發卡**；撰寫者（ARCHITECT）不自審、不自留 PASS。
> **與既有文件關係**：本文不改變 XK-DEC-0012 五項定案；與 XK-DOC-0074 衝突處以 XK-DEC-0012 為準，本文第 9 章列出「對位差異」供後續 `doc/*` PR 修訂。

---

## 0. 結論摘要

1. **L1 範圍不變**：後端 `xk-base` 8 模組＋`xk-upms` 3 模組（含選配 `xk-upms-tenant`）、條件式 `xk-adm-backend`、非 JAR 之 `xk-ops-template`；前端 `@xk-system/*` 9 套件落於 `xk-adm`。L2 行業模板等同業第 3 案再抽。
2. **契約基準以 RMP S4-01 為準**：`xk-app-rmp@05cbf0b` 已以消費端契約測試（93 案例全綠，GATE 1）固定成功信封、分頁、RFC 9457 錯誤、語意字串碼、隱私拒絕規則、DB TLS 離線規則與嚴格 IP 字面解析；L1 實作**必須通過同一組契約**才可交付快照 SHA。
3. **抽出方向**：RMP 目前僅有「契約測試＋一支純字面 IP 工具」，**不存在可整包搬移的底座實作**。因此本藍圖採「**契約先行於 RMP → 實作落於 L1 倉 → RMP 以鎖定 SHA 消費**」，RMP 倉永不持有 L1 副本（對齊 RMP `AGENTS.md` 與 Stage 3 §1.6.3）。
4. **Gate 0～5**：G0 契約凍結 → G1 `xk-base` → G2 `xk-upms`＋`xk-upms-tenant` → G3 `xk-adm` 前端 9 套件 → G4 RMP 以 `backend/l1-lock.yaml` 接回快照 SHA（對應 RMP Stage 4 卡 02～06）→ G5 SM-005 通過後升 GitHub Packages＋Maven BOM／npm。
5. **待董事長拍板 5 項**（第 8 章）：AD-1 ID 策略、AD-2 JWT 預設演算法與 Refresh 傳遞、AD-3 API 路徑分區、AD-4 稽核結構、`xk-ops-template` 開倉方式；均附推薦，可一次回覆「全部採推薦」。

---

## 1. 文件定位與董事長 5 項定案對齊（2026-12-13）

### 1.1 唯讀實證基準

| 倉 | 基準 | 本文實地檢視範圍 |
| --- | --- | --- |
| `xk2022/xplore-kaleidoscope` | `origin/main@3725640` | `06_engineering/shared-modules-product-plan.md`（XK-DOC-0074）、`10_decisions/XK-DEC-0012-*.md`、`06_engineering/README.md` 配號；全庫 `XK-DOC-` 最大編號為 0074（含遠端分支檢索，0075 無衝突） |
| `xk2022/xk-app-rmp` | `release/dev@05cbf0b`（RMP S4-01 PR #2 GATE 1 PASS 後之合併點） | `AGENTS.md`、`backend/pom.xml`、`backend/src/main/java/com/xk/rmp/{RmpApplication,security/IpLiteral}.java`、`backend/src/test/java/com/xk/rmp/{contract,security}/*`、`frontend/{package.json,tsconfig.json,index.html,src/main.tsx}`、`docs/08_development/{S4-01,stage4-plan}.md`、`docs/evidence/{S4-01,gate-1}.md`、`docs/architecture/` Stage 3 鏡像（§1.2～§1.6、§3.5、§4.2～§4.7、§7.6、§十二） |

**未檢視**：`xk-base`、`xk-upms`、`xk-adm` 倉內容（本輪單一聚焦）。RMP `stage4-plan.md` 記載之三倉 `main` HEAD（`0ad3599`、`012c17a`、`5ff4466`）**僅供追蹤、未核准引用**，本文同樣不以其作為依據。

### 1.2 `xk-app-rmp@05cbf0b` 實測事實（本藍圖之對齊錨點）

| 面向 | 實測事實 | 對 L1 的約束 |
| --- | --- | --- |
| 後端版本 | `spring-boot-starter-parent` **4.2.0**、`java.version` **21**、groupId `com.xk`、artifactId `rmp` | `xk-bom` 以 Boot 4.2.x 為父；L1 groupId 維持 `com.xk` |
| 測試依賴 | JUnit Jupiter **5.14.5**（覆寫 Boot 預設 6.x）、Jackson **3**（`tools.jackson`）、ArchUnit **1.4.1**，皆 test scope | `xk-bom` 須鎖定同版；序列化以 Jackson 3 為準 |
| 主程式碼 | 僅 `RmpApplication` 與 `security/IpLiteral`（純 JDK、只用 `InetAddress.getByAddress(byte[])`、零 DNS） | `IpLiteral` 為 `xk-base-security` 首個抽出對象 |
| 回應契約 | `contract/ResponseContract`（測試端）：成功信封、分頁、Problem 欄位**精確集合**、語意碼正則、碼↔HTTP 綁定、隱私標記拒絕、嚴格 JSON | 第 4.1 節逐條轉為 L1 契約 |
| DB TLS | `contract/DbTlsContractTest`：離線規則名 `postgres／sslmode／channelBinding／transport／rsa／algorithm／curve` | `xk-base-datasource-tls` 違規代碼沿用同名 |
| 依賴邊界 | `contract/BoundaryTest`：IP 解析器只可依賴 `java..` 與自身套件（不依賴 UPMS／租戶上下文） | L1 ArchUnit 規則包之第一條 |
| 前端 | 單一 Vite SPA：React **19.2**、TypeScript **~5.9.3**、Vite **^8**、npm `package-lock.json`、`moduleResolution: Bundler`、`strict`、`<html lang="zh-Hant-TW">` | 前端套件須相容 Vite 8／TS 5.9／Bundler 解析；RMP 維持 npm |
| 目錄 | README、AGENTS ＋ `docs/ frontend/ backend/ infrastructure/ tests/ .github/`（未啟用放 `.gitkeep`） | 第 3.3 節各倉目錄樹沿用 |
| 尚未存在 | Flyway migration、SecurityFilterChain、ClientIpResolver、RLS、UPMS、L1 鎖檔（`backend/l1-lock.yaml` 為卡 02 預定） | 第 5 章 Gate 以「預定落點」標示，不宣稱已存在 |

### 1.3 五項定案對齊表

| # | 董事長定案（XK-DEC-0012） | 本藍圖落點 |
| --- | --- | --- |
| D1 | **方案 B**：以扶青 RMP（`XKS-2026-0008`，`xk-app-rmp@05cbf0b` S4-01）為第 3 案實戰驗證、同步抽出 L1；L2 等同業第 3 案 | 第 2 章模組邊界、第 5 章 Gate；L2 不在本文範圍 |
| D2 | **方案 C**：先**快照鎖定 Commit SHA**，跑穩後升 **GitHub Packages＋Maven BOM／npm** | 第 6 章：鎖檔格式、SemVer、相容契約、升級門檻（含 SM-005） |
| D3 | **方案 B**：全公司**語意字串錯誤碼**（例：`AUTH_TOKEN_EXPIRED`） | 第 4.1 節：100% 對齊 S4-01 `ResponseContract` |
| D4 | **方案 B**：Little Me、御品園不刻意大改，遇二期變更或修補再漸進替換 | 第 6.5 節：舊案相容模式（`envelope` 錯誤格式、RS256、自增 ID） |
| D5 | **方案 A**：`xk-upms` 預設單租戶；SaaS 掛選配 `xk-upms-tenant` 即啟用 PostgreSQL `FORCE ROW LEVEL SECURITY` | 第 2.3 節、第 4.3 節：Fail-Closed 契約與 `actorScope` SPI |

---

## 2. 各模組邊界與職責規格

### 2.0 共通規則（全部 L1 模組適用）

1. 套件根：後端 `com.xk.base.*`、`com.xk.upms.*`、`com.xk.adm.*`；前端 `@xk-system/*`。**零客戶名稱、零業務規則、零憑證實值**。
2. Spring 自動組態一律以 `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` 註冊，類別命名 `*AutoConfiguration`，並以 `@ConditionalOnMissingBean` 讓產品倉可替換；安全相關預設值**不可經設定關閉**（只可收緊）。
3. 設定鍵統一前綴 `xk.`（第 4 章列出）；以 `@ConfigurationProperties` 綁定並於啟動期驗證，違規即 **Fail-Closed 拒絕啟動**。
4. 每個模組都需有**非空**的單元與契約測試；禁止空模組（XK-DEC-0012 §七）。
5. 對外例外只拋 `xk-base-contract` 定義之 `ApiException`（攜帶語意碼），不得把 SQL、堆疊、他租戶或個資字樣帶入訊息。

### 2.1 後端 `xk-base`（8 模組）

| # | 模組 | 職責（放什麼） | 嚴禁放什麼（Non-Goals） | 對外 SPI／AutoConfiguration |
| --- | --- | --- | --- | --- |
| B0 | `xk-bom` | 版本治理：繼承 Spring Boot 4.2.x；鎖定 pgJDBC 42.7.x（支援 `channelBinding`）、Jackson 3、JUnit 5.14.5、ArchUnit 1.4.1、Testcontainers、Bucket4j、Caffeine、BouncyCastle 等；同時列出全部 L1 artifact 版本 | 任何程式碼；任何非 L1 必要之第三方依賴；SNAPSHOT／動態版本 | 無（`<packaging>pom</packaging>`，產品倉以 `import` scope 引入） |
| B1 | `xk-base-contract` | 純 Java 21 契約型別：`ApiResponse<T>`（成功信封）、`PageResult<T>`、`PageQuery`、`ErrorCode`（介面）、`BaseErrorCode`（通用碼列舉）、`ErrorCodeRegistry`、`ApiException`、`FieldError`（`field`＋`reason`）、`ProblemBody`（RFC 9457＋擴充欄位之值物件）；另以 `tests` classifier 提供**消費端契約斷言**（由 RMP `ResponseContract` 規則抽出） | Spring Bean、Jackson 註解、JPA、Servlet、業務碼、在地化訊息文字 | SPI：`ErrorCodeProvider`（各模組／產品以 `ServiceLoader` 註冊自家語意碼） |
| B2 | `xk-base-web` | 單一全域例外處理（`GlobalApiExceptionHandler`）、成功信封與 Problem 序列化（Jackson 3）、401／403 JSON 處理器、`traceId` 產生與 `X-Trace-Id` 回應標頭、`Accept-Language` 訊息解析、分頁參數白名單驗證 | 認證、授權、限流、業務控制器；任何在錯誤本文輸出例外訊息原文 | AutoConfig：`XkWebAutoConfiguration`；SPI：`ProblemTypeResolver`（`type` URI 產生）、`ErrorMessageResolver`（code→在地化 message／detail） |
| B3 | `xk-base-persistence` | 共用實體基底（建立／更新時間、樂觀鎖版本、可插拔 ID 策略：`IdStrategy` = `UUID_V7`／`IDENTITY`）、Flyway 命名規約與檢查、append-only 觸發函式 Migration **範本**（以 `xk_` 前綴，由產品倉排序執行）、交易內非空守衛工具 | 業務實體、任何租戶邏輯（屬 `xk-upms-tenant`）、自動執行 DDL、`spring.flyway` 於 UAT／PROD 啟用 | AutoConfig：`XkPersistenceAutoConfiguration`；SPI：`IdStrategy`、`AuditorProvider` |
| B4 | `xk-base-datasource-tls` | DB TLS 啟動期 Fail-Closed：JDBC URL 參數檢核、伺服器憑證演算法／強度檢核、連線後 `pg_stat_ssl` 自檢、PostgreSQL 主版本檢核；違規以 S4-01 同名規則碼回報 | 連線池調校、帳密來源（屬平台／Secret Manager）、任何允許降級的開關 | AutoConfig：`XkDatasourceTlsAutoConfiguration`（掛 `DataSource` 初始化後）；SPI：`TlsCertificateInspector`（託管環境可替換取憑證方式） |
| B5 | `xk-base-security` | `IpLiteral`（自 RMP 抽出）、`ClientIpResolver`（受信代理 CIDR、右向左剝離）、`RateLimiter` 介面＋本機實作（Bucket4j＋Caffeine）、安全標頭、三區 `SecurityFilterChain` 組裝器（public／member／admin，預設 `denyAll`）、限流鍵規則（IPv6 /64 聚合、異常桶） | JWT 簽發／驗證與帳號（屬 `xk-upms`）、租戶上下文、業務端點白名單內容 | AutoConfig：`XkSecurityAutoConfiguration`；SPI：`SecurityZoneCustomizer`（產品倉宣告各區放行端點）、`AuthenticationFilterProvider`（UPMS 掛入）、`RateLimitPolicyProvider` |
| B6 | `xk-base-pii` | 欄位加密（AES-256-GCM、96-bit 隨機 IV、呼叫端提供 AAD）、信封加密與 `key_version` 輪替、HMAC-SHA256 盲索引、遮罩函式、Logback 遮罩轉換器、敏感標頭／參數黑名單 | 金鑰實值與 KMS 實作（只定義 SPI）、決定哪些欄位屬個資（由產品倉宣告） | AutoConfig：`XkPiiAutoConfiguration`；SPI：`KeyEncryptionKeyProvider`、`BlindIndexKeyProvider`、`AadBinder` |
| B7 | `xk-base-audit` | 稽核事件模型（化名行為者、動作、目標型別與化名 ID、結果、`traceId`、時間）、append-only 寫入服務、Migration 範本（`REVOKE UPDATE, DELETE, TRUNCATE`） | 個資欄位、變更前後之**值**（只記變更欄位名，見 AD-4）、租戶欄位（由產品／tenant 模組擴充） | AutoConfig：`XkAuditAutoConfiguration`；SPI：`AuditSink`（DB／外部）、`ActorPseudonymizer` |

### 2.2 後端 `xk-upms`（3 模組）

| # | 模組 | 職責 | Non-Goals | 對外 SPI／AutoConfiguration |
| --- | --- | --- | --- | --- |
| B8 | `xk-upms-core` | 帳號、密碼雜湊（Argon2id）與密碼政策、Access JWT 簽發／驗證（**演算法可配置 RS256／ES256**，見 AD-2）、不透明 Refresh Token（伺服端只存雜湊、每次輪替、重放偵測）、工作階段 `sid` 與帳號 `security_version`（`sv`）即時撤銷、權限碼 `p_*` 解析、認證類語意碼（`AUTH_TOKEN_EXPIRED`、`AUTH_STEP_UP_REQUIRED` 等） | Web 控制器、Schema Migration、組織／租戶模型、選單 UI | SPI：`SigningKeyProvider`（KMS 佔位）、`SessionRevocationStore`、`SessionRevocationBroadcaster`（單實例本機、多實例 PG `LISTEN/NOTIFY` 或 Redis）、`PasswordPolicy`、`PermissionResolver` |
| B9 | `xk-upms-starter` | 標準 UPMS Schema Migration 範本、登入／Refresh／登出／個人資料端點契約、JWT 認證過濾器（經 `AuthenticationFilterProvider` 掛入 `xk-base-security`）、Refresh 傳遞策略（`COOKIE`／`BEARER`）、CSRF 與 Origin 檢查（Cookie 模式）、帳號初始化 Runner（僅合成資料） | 租戶、組織層授權、後台參數／字典（屬 `xk-adm-backend`） | AutoConfig：`XkUpmsAutoConfiguration`；SPI：`AccountDirectory`、`LoginAttemptGuard`（帳號＋來源 IP 雙維度，IP 必取自 `ClientIpResolver`） |
| B11 | `xk-upms-tenant`（**選配**） | `TenantContext`（請求範圍唯讀值）、`TenantResolver`（路徑 `{tenantCode}` → 白名單快取 UUID，不接受用戶端 UUID）、交易切面於第一個 SQL 前以參數化 `set_config('app.current_tenant_id', ?, true)`（等同 `SET LOCAL`）同時設 `app.current_account_id`、`app.access_mode`、RLS Policy 與角色 SQL **範本**、CI 目錄檢查 SQL、跨租戶洩漏與 IDOR 測試套件（以 RMP §4.5 之 17 項為基準）、租戶類語意碼（`TENANT_INACTIVE`、`TENANT_CONTEXT_MISSING`） | 組織層（分區／社）資料模型與規則——屬 RMP 領域層；L1 只提供 `ActorScope` SPI 掛點（XK-DOC-0074 §1.6.2 口徑）；session 層 `SET`；任何 `BYPASSRLS` 路徑 | AutoConfig：`XkTenantAutoConfiguration`（`xk.upms.tenant.enabled=true` 才載入）；SPI：`TenantDirectory`、`ActorScopeProvider`、`ActorScopeGuard`（集合查詢必帶 Scope 述詞，第 4.3.4 節） |

### 2.3 後端管理與維運範本

| 項目 | 定位 | 邊界 |
| --- | --- | --- |
| `xk-adm-backend`（B10，**條件式**） | 系統參數／字典、稽核查詢 API；依賴 `xk-upms-starter`、`xk-base-audit` | **不在首批**：RMP Phase 1 以 `tenant_settings` 自建，無需求即不啟動；啟動須依 XK-DEC-0012 §五 回到三振法則另行請示。若啟用：僅 `/api/admin/v1/**`、只透過 UPMS 權限碼授權、不得被 `xk-upms-*` 反向依賴 |
| `xk-ops-template` | **非 JAR**：Dockerfile（多階段、非 root、唯讀檔案系統）、Compose（本機與 release 範本）、反向代理範本（XFF 附加最右側）、PostgreSQL 17 `postgresql.conf`／`pg_hba.conf` TLS 範本、preflight 檢查清單（DB TLS、受信代理 CIDR 格式、禁 `0.0.0.0/0`、必要環境變數存在性）、SBOM／OSV、gitleaks 設定 | 只放 `<placeholder>` 佔位、零實值；不含 CI/CD 自動部署設定（依 XK-DOC-0046 另行授權）；以「鎖定 SHA 整份同步」引用，**不發佈為 Maven／npm 套件** |

### 2.4 前端 `@xk-system/*`（9 套件，落於 `xk-adm`）

| # | 套件 | 執行環境 | 放什麼 | 嚴禁 |
| --- | --- | --- | --- | --- |
| F0a | `@xk-system/tsconfig` | 設定 | `strict`、`moduleResolution: Bundler`、`target ES2022`（對齊 RMP `tsconfig.json`）；`vite-spa`、`next-app` 兩種 preset | 任何程式碼 |
| F0b | `@xk-system/eslint-config` | 設定 | typescript-eslint、零 `any`、server-safe 套件禁用 `window／document／localStorage／sessionStorage／process.env／import.meta.env` 之規則 | 專案特定規則 |
| F1 | `@xk-system/design-tokens` | 共通（server-safe） | 色彩、字級、圓角、間距 Token、WCAG AA 對比檢查、Tailwind 主題 preset；品牌值由產品覆寫 | React、DOM |
| F2 | `@xk-system/api-client` | 共通（server-safe） | 成功信封與 `application/problem+json` 解析（欄位集合同第 4.1 節）、`ApiError`（`status`、`code`、`message`、`traceId`、`errors[]`、`retryAfter`）、逾時、`AuthTokenProvider` 介面、單飛 Refresh 協調器、`Accept-Language` 注入；預設 `credentials: "omit"`（Refresh Cookie 端點例外，由設定指定） | 直接讀環境變數、把 Token 寫入 Storage 或 Cookie |
| F3 | `@xk-system/auth-session` | Client（`"use client"`） | Session 模型、到期緩衝、可插拔存放策略（**RMP 指定 memory**；sessionStorage 僅供舊案相容）、`AuthProvider`／`useAuth` | localStorage 存 Token |
| F4 | `@xk-system/rbac` | 共通＋Client 元件 | `can()`、`visibleNav()`、`PermissionGuard`；權限碼型別由後端 `p_*` 清單產生 | 以前端隱藏取代後端授權 |
| F5 | `@xk-system/ui` | Client | 表單元件、Dialog、Drawer、Toast、EmptyState、Skeleton、Pagination、DataTable（shadcn/ui＋Lucide 基底，對齊 XK-DOC-0066 與設計部 Design System）；五態（載入、空、錯誤、無權限、成功）樣式 | 業務頁面、API 呼叫 |
| F6 | `@xk-system/admin-shell` | Client（SPA 優先） | AdminLayout、Sidebar、PageHeader、LoadState、StandardCrudPage、登入頁骨架；路由以注入介面提供 | 綁定特定 Router 實作 |
| F7 | `@xk-system/i18n` | 共通（server-safe 核心＋Client hook） | 訊息目錄介面、`zh-TW` 預設、語系白名單與偏好順序、`Intl` 日期／數字格式化、語系切換 hook、缺漏鍵偵測；以 `react-i18next` 封裝（Client 入口） | 翻譯內容本身（屬產品） |

**F8 `@xk-system/storefront-kit` 屬 L2，不在首批、RMP 不引用。**

#### 2.4.1 Next.js App Router（SSR／RSC）與 React／Vite（SPA）相容規範

| 規則 | 規範 |
| --- | --- |
| 匯出分層 | 每個套件以 `package.json` `exports` 區分 `"."`（server-safe）與 `"./client"`（Client）；Client 入口檔第一行為 `"use client"`；server-safe 入口**不得**轉匯出 Client 模組 |
| 環境變數 | 套件內**一律不讀** `process.env`、`import.meta.env`；由應用層讀取後注入（例：`createApiClient({ baseUrl })`）。命名：Vite 用 `VITE_*`、Next 用 `NEXT_PUBLIC_*`；**嚴禁**把伺服器端秘密放入任一公開前綴 |
| 路由隔離 | 套件不 import `next/navigation` 或任何 Router；以 `navigate(path)`、`LinkComponent` 注入。RMP 四入口（公開入口、個人中心、行政工作台、SaaS 管理台）為應用層路由，各入口僅載入所需 Client 套件 |
| Storage | Client 套件存取 Storage 前須 `typeof window` 防護；SSR 期間回傳空 Session |
| 建置 | 套件以 TypeScript 原始碼＋`exports` 提供；Vite 直接解析（RMP Vite 8），Next 以 `transpilePackages` 編譯；`peerDependencies` 宣告 `react`／`react-dom` ^19.2 |
| 驗證 | G3 須同時以「Vite 8 SPA 宿主」與「Next.js App Router 宿主」範例建置通過；RMP 本身為 Vite SPA，Next 宿主僅為相容性驗證 |

---

## 3. 依賴 DAG 與多倉結構藍圖

### 3.1 後端模組依賴 DAG（箭頭＝「依賴於」，只能往下）

```mermaid
flowchart BT
  subgraph L0["L0 版本治理"]
    BOM["xk-bom"]
  end
  subgraph L1C["L1 契約（純 Java）"]
    CON["xk-base-contract"]
  end
  subgraph L1I["L1 基礎設施 Starter（xk-base）"]
    WEB["xk-base-web"]
    PER["xk-base-persistence"]
    TLS["xk-base-datasource-tls"]
    SEC["xk-base-security"]
    PII["xk-base-pii"]
    AUD["xk-base-audit"]
  end
  subgraph L1U["L1 身分（xk-upms）"]
    UC["xk-upms-core"]
    US["xk-upms-starter"]
    UT["xk-upms-tenant（選配）"]
  end
  subgraph L1A["L1 後台（條件式）"]
    ADM["xk-adm-backend"]
  end
  subgraph L3["L3 產品"]
    RMP["xk-app-rmp backend"]
  end
  CON --> BOM
  WEB --> CON
  PER --> CON
  TLS --> BOM
  SEC --> CON
  PII --> CON
  AUD --> PER
  UC --> CON
  US --> UC
  US --> SEC
  US --> PER
  UT --> UC
  UT --> PER
  ADM -.-> US
  ADM -.-> AUD
  RMP --> WEB
  RMP --> TLS
  RMP --> PII
  RMP --> AUD
  RMP --> US
  RMP --> UT
```

**禁止規則（G1／G2 以 ArchUnit 驗證，違規即 FAIL）**

| # | 規則 |
| --- | --- |
| R1 | 無循環依賴（模組間與套件間） |
| R2 | `com.xk.base..` 不得依賴 `com.xk.upms..`、`com.xk.adm..`、任何產品套件（如 `com.xk.rmp..`） |
| R3 | `com.xk.upms..` 不得依賴 `com.xk.adm..` 與產品套件；`xk-upms-core` 不得依賴 Servlet／Spring Web |
| R4 | `xk-base-contract` 只可依賴 `java..`（不得有 Spring、Jackson、JPA） |
| R5 | `IpLiteral` 只可依賴 `java..` 與自身套件（沿用 RMP `BoundaryTest`）；`ClientIpResolver` 不得依賴 UPMS 或租戶上下文 |
| R6 | 除 `ClientIpResolver` 外，任何類別不得呼叫 `getRemoteAddr()` 或讀取 `X-Forwarded-For`、`Forwarded`、`X-Real-IP` |
| R7 | 除 `xk-upms-tenant` 交易切面外，任何類別不得呼叫 `set_config` 或執行 `SET app.*`；禁止 session 層 `SET`（CI grep） |
| R8 | 產品倉不得含 `com.xk.base..`／`com.xk.upms..` 原始碼（防私改 L1 副本） |

### 3.2 前端 `@xk-system/*` 依賴 DAG

```mermaid
flowchart BT
  TSC["@xk-system/tsconfig"]
  ESL["@xk-system/eslint-config"]
  TOK["@xk-system/design-tokens"]
  API["@xk-system/api-client"]
  I18N["@xk-system/i18n"]
  AUTH["@xk-system/auth-session"]
  RBAC["@xk-system/rbac"]
  UI["@xk-system/ui"]
  SHELL["@xk-system/admin-shell"]
  APP["xk-app-rmp frontend（Vite SPA）"]
  ESL --> TSC
  TOK --> TSC
  API --> TSC
  I18N --> TSC
  AUTH --> API
  RBAC --> AUTH
  UI --> TOK
  UI --> I18N
  SHELL --> UI
  SHELL --> RBAC
  APP --> SHELL
  APP --> API
  APP --> I18N
```

- 設定套件（tsconfig、eslint-config）僅為 `devDependencies`。
- server-safe 套件（`design-tokens`、`api-client`、`i18n` 核心）不得依賴任何 Client 套件；`ui` 不得依賴 `api-client`、`auth-session`（純呈現）。

### 3.3 各獨立倉標準目錄樹（對齊 XK-DOC-0048 頂層八項）

八項＝`README.md`、`AGENTS.md`、`docs/`、`frontend/`、`backend/`、`infrastructure/`、`tests/`、`.github/`；未啟用者放 `.gitkeep`（沿用 RMP `AGENTS.md` 口徑）。

**`xk-base`（Maven Multi-Module）**

```text
xk-base/
├── README.md                 # 模組清單、相容矩陣、鎖版方式
├── AGENTS.md                 # 禁業務碼、零客戶名、零憑證、契約測試必過
├── docs/                     # adr/、contracts/（錯誤碼註冊表、Problem 規格）、CHANGELOG.md
├── frontend/.gitkeep
├── backend/
│   ├── pom.xml               # 聚合 POM（parent＝xk-bom）
│   ├── xk-bom/
│   ├── xk-base-contract/
│   ├── xk-base-web/
│   ├── xk-base-persistence/
│   ├── xk-base-datasource-tls/
│   ├── xk-base-security/
│   ├── xk-base-pii/
│   └── xk-base-audit/
├── infrastructure/.gitkeep
├── tests/                    # architecture/（ArchUnit 規則包）、contract/（消費端契約回放）
└── .github/workflows/.gitkeep
```

**`xk-upms`**

```text
xk-upms/
├── README.md / AGENTS.md
├── docs/                     # adr/、schema/（UPMS 與 tenant SQL 範本說明）、CHANGELOG.md
├── frontend/.gitkeep
├── backend/
│   ├── pom.xml               # import xk-bom（鎖定 SHA 建出之版本）
│   ├── xk-upms-core/
│   ├── xk-upms-starter/      # src/main/resources/db/xk-upms/（範本，不自動執行）
│   └── xk-upms-tenant/       # src/main/resources/db/xk-upms-tenant/（RLS／角色／CI 目錄檢查範本）
├── infrastructure/           # testcontainers/（PG17 TLS 測試 CA 產生說明，僅合成）
├── tests/                    # rls/（17 項）、idor/（範本）、architecture/
└── .github/workflows/.gitkeep
```

**`xk-adm`（前端 monorepo＋條件式後端）**

```text
xk-adm/
├── README.md / AGENTS.md
├── docs/                     # adr/、frontend-compat.md（第 2.4.1 節）、CHANGELOG.md
├── frontend/
│   ├── package.json          # pnpm workspaces；turbo.json
│   ├── pnpm-lock.yaml
│   ├── packages/{tsconfig,eslint-config,design-tokens,api-client,auth-session,rbac,ui,admin-shell,i18n}/
│   └── examples/{vite-spa,next-app}/   # 相容性宿主，非產品
├── backend/                  # xk-adm-backend（條件式；未啟用前僅 .gitkeep）
├── infrastructure/.gitkeep
├── tests/                    # e2e/（宿主範例冒煙）
└── .github/workflows/.gitkeep
```

**`xk-ops-template`（非 JAR）**

```text
xk-ops-template/
├── README.md / AGENTS.md     # 只放佔位；同步方式＝鎖定 SHA 整份複製至產品 infrastructure/
├── docs/                     # runbook-template.md、preflight-checklist.md
├── frontend/.gitkeep
├── backend/.gitkeep
├── infrastructure/
│   ├── docker/               # Dockerfile.backend、Dockerfile.frontend、compose.local.yaml、compose.release.yaml
│   ├── gateway/              # 反向代理範本（XFF 附加最右側）
│   ├── postgres/             # postgresql.conf.tls.template、pg_hba.conf.template（hostnossl reject＋hostssl scram-sha-256）
│   ├── preflight/            # 檢查項目定義（非部署腳本）
│   └── security/             # gitleaks、SBOM／OSV 設定
├── tests/                    # 範本自身的格式檢查
└── .github/workflows/.gitkeep
```

**`xk-app-rmp`（現況＋L1 接回後）**

```text
xk-app-rmp/
├── README.md / AGENTS.md
├── docs/                     # architecture/、uiux/、08_development/、evidence/、adr/、api/
├── frontend/                 # Vite SPA；package.json 以鎖定 SHA 之 @xk-system/* tarball 引入（G4）
├── backend/
│   ├── pom.xml               # import xk-bom（G4）
│   ├── l1-lock.yaml          # G4 新增：來源倉、模組、SHA、Tree Hash、校驗值
│   └── src/main/java/com/xk/rmp/{platform,identity,access,organization,...,shared}/
├── infrastructure/           # 由 xk-ops-template 鎖定 SHA 同步，僅佔位
├── tests/e2e/
└── .github/workflows/.gitkeep
```

---

## 4. Spring Boot 4.2.x／Java 21／PostgreSQL 17.x／DB TLS 介面契約

> 本章只定義**型別、規則、設定鍵與錯誤碼**；實作由工程開發部於各 L1 倉完成。

### 4.1 回應與語意字串錯誤碼契約（100% 對齊 `xk-app-rmp@05cbf0b` `ResponseContract`）

#### 4.1.1 成功（`ApiResponse<T>` ↔ C01）

| 規則 | 契約 |
| --- | --- |
| 媒體類型 | `application/json` |
| 欄位集合 | **恰為** `code`、`message`、`timestamp`、`data` 四欄（不得多也不得少；欄位順序不限） |
| `code` | 字串 `SUCCESS`（不得為數字、`OK` 或其他） |
| `message` | 非空字串 |
| `timestamp` | ISO-8601 **含時差**（`OffsetDateTime`），預設 `+08:00` |
| JSON | 拒絕重複鍵、拒絕尾隨內容（序列化端不得產生；消費端驗證須啟用） |

#### 4.1.2 分頁（`PageResult<T>` ↔ C02）

`data` **恰為** `items`、`page`、`size`、`totalElements`、`totalPages` 五欄；`items` 為陣列；`page`、`size`、`totalElements`、`totalPages` 為非負整數；`size > 0`（預設 20、上限 100）；`totalPages = ceil(totalElements / size)`；`items.length ≤ min(size, totalElements)`；空頁為 `0／20／0／0`。游標分頁（稽核等大型清單）另以 `CursorResult<T>`（`items`、`nextCursor`、`limit`）定義，不與 `PageResult` 混用。

#### 4.1.3 錯誤（`ProblemBody` ↔ C03）

| 規則 | 契約 |
| --- | --- |
| 媒體類型 | `application/problem+json`（RFC 9457） |
| 欄位集合 | **恰為** `type`、`title`、`status`、`detail`、`instance`、`code`、`message`、`timestamp`、`traceId`、`errors` 十欄 |
| `type`／`instance` | 合法 URI（允許 `about:blank`）；由 `ProblemTypeResolver` 產生 |
| `status` | 400～599，且**等於 HTTP 狀態** |
| `code` | 符合 `[A-Z][A-Z0-9]*(_[A-Z0-9]+)*`；**一碼綁定唯一 HTTP 狀態**（例：`EVENT_CAPACITY_FULL`↔409、`AUTH_TOKEN_EXPIRED`↔401）；舊格式 `RMP-EVT-409-FULL`、數字碼一律禁止 |
| `title`、`detail`、`message`、`traceId` | 非空字串；`detail`／`message` 依 `Accept-Language` 在地化（同碼可配不同語系，C04 正向） |
| `errors` | 陣列（可空）；每項**恰為** `field`、`reason` 兩個非空字串 |
| `timestamp` | 同 4.1.1 |

**與 Spring `ProblemDetail` 的對應**：`xk-base-web` 以 Spring Framework 7 之 `ProblemDetail` 作為內部承載時，擴充欄位須**扁平輸出**為頂層欄位，且不得額外輸出 `properties` 或其他欄位；`instance` 預設為請求路徑。序列化結果須通過 `xk-base-contract` `tests` classifier 之斷言。

#### 4.1.4 隱私拒絕規則（↔ C04）

錯誤與成功本文之**所有鍵與字串值**（含巢狀）不得出現：SQL 關鍵字與 `sql`、`stackTrace`、跨／他租戶字樣、`tenantId`、個資或 Email／電話字樣。`xk-base-web` 須保證：例外訊息原文不進入本文、`INTERNAL_ERROR` 只回 `traceId`。契約斷言失敗時**只報規則名，不印原始 payload**。

#### 4.1.5 語意字串碼註冊與歸屬

| 歸屬模組 | 語意碼（HTTP） |
| --- | --- |
| `xk-base-contract`（`BaseErrorCode`） | `VALIDATION_FAILED`(400)、`MALFORMED_REQUEST`(400)、`UNAUTHORIZED`(401)、`FORBIDDEN`(403)、`NOT_FOUND`(404)、`METHOD_NOT_ALLOWED`(405)、`UNSUPPORTED_MEDIA_TYPE`(415)、`CONCURRENT_MODIFICATION`(409)、`IDEMPOTENCY_IN_PROGRESS`(409)、`IDEMPOTENCY_KEY_MISMATCH`(422)、`INVALID_STATE_TRANSITION`(422)、`RATE_LIMITED`(429，附 `Retry-After`)、`INTERNAL_ERROR`(500) |
| `xk-upms-core` | `AUTH_TOKEN_EXPIRED`(401)、`AUTH_STEP_UP_REQUIRED`(401) |
| `xk-upms-tenant` | `TENANT_INACTIVE`(404)、`TENANT_CONTEXT_MISSING`(500)、`AUTH_SCOPE_FORBIDDEN`(403，由 `ActorScopeGuard` 拋出) |
| 產品（RMP） | `EVENT_CAPACITY_FULL`(409)、`REGISTRATION_DUPLICATE`(409)、`GUEST_*`、`PRIVACY_*`、`ERASURE_*`、`PAYMENT_*` 等（RMP Stage 3 §3.5） |

- `ErrorCode` 介面：`code()`、`httpStatus()`、`messageKey()`；`ErrorCodeRegistry` 於啟動期合併所有 `ErrorCodeProvider`，**重複碼或同碼不同 HTTP 即 Fail-Closed**。
- 碼一經隨版本發佈不得改名、改 HTTP 或重用；淘汰標 deprecated 並保留一個 MAJOR（XK-DEC-0012 D3）。
- **舊案相容**（D4）：`xk.web.error-format=problem`（新案預設，RMP 必用）／`envelope`（Little Me、御品園現行四欄位錯誤本文，替換時沿用、不改對外契約）。

#### 4.1.6 其他橫切標頭

`X-Trace-Id`（所有回應）、`Idempotency-Key`（產生副作用之 POST 必帶，保存請求雜湊與回應 24 小時；同鍵同內容回放、不同內容 422、處理中 409）、`ETag`／`If-Match`（行政端更新）。冪等鍵儲存屬產品倉（含 `tenant_id`），L1 只定義 `IdempotencyStore` SPI（置於 `xk-base-web`）。

### 4.2 DB TLS 契約（`xk-base-datasource-tls`）

| 檢核（違規代碼＝S4-01 規則名） | 強制值 | 時點 |
| --- | --- | --- |
| `postgres` | 伺服器主版本 **17** | 連線後 `SHOW server_version_num` |
| `sslmode` | `verify-full`（`disable／allow／prefer／require／verify-ca`、缺值皆拒） | 啟動前解析 JDBC URL |
| `channelBinding` | `require`（`prefer／disable`、缺值皆拒）；pgJDBC 42.7.x 以上 | 啟動前 |
| `transport` | TLS 啟用且**無明文回退**；連線後查 `pg_stat_ssl` 本連線 `ssl = true` | 啟動前＋連線後 |
| `algorithm` | 伺服器憑證僅 **RSA** 或 **ECDSA**；**Ed25519、DSA、缺值一律拒** | 連線後取得伺服器憑證 |
| `rsa` | RSA ≥ **3072** bit | 同上 |
| `curve` | ECDSA 僅 **P-256／P-384**（P-521 與缺值拒） | 同上 |

- **伺服器端（`xk-ops-template` 範本＋維運驗收）**：`ssl = on`；`ssl_min_protocol_version = 'TLSv1.3'`（託管不支援時最低 TLSv1.2 並以 ADR 記錄）；`password_encryption = 'scram-sha-256'`（通道綁定使用 `SCRAM-SHA-256-PLUS`）；`pg_hba.conf` 首行 `hostnossl … reject`（IPv4／IPv6），其後僅 `hostssl <db> <role> <cidr> scram-sha-256`；禁止 `trust`／`md5`／`password`。
- **設定鍵**：`xk.datasource.tls.required-major`（預設 17）、`xk.datasource.tls.allowed-algorithms`（預設 `RSA,ECDSA`，僅可收緊）、`xk.datasource.tls.rsa-min-bits`（預設 3072，僅可調高）、`xk.datasource.tls.ecdsa-curves`（預設 `P-256,P-384`）、`xk.datasource.tls.verify-on-startup`（預設 `true`；**非 test profile 不可為 false**）。CA 路徑與帳密由 Secret Manager／環境注入，鍵名僅以 `<ca-bundle-path>` 佔位。
- **Fail-Closed**：任一檢核失敗 → 應用拒絕啟動（不降級、不重試明文）；日誌只輸出規則名。
- **測試**：Testcontainers PG 17 以自簽 ECDSA 測試 CA 跑 `verify-full＋channelBinding=require`（T-TLS-01／02），另以 Ed25519 測試憑證驗證被拒；全部合成。

### 4.3 `xk-upms-tenant` Fail-Closed 與 `actorScope` 契約

#### 4.3.1 上下文注入

| 元件 | 契約 |
| --- | --- |
| `TenantContext` | 請求範圍、唯讀；值為 UUID，只能由 `TenantResolver` 設定 |
| `TenantResolver` | 由路徑 `{tenantCode}` 比對 `ACTIVE` 白名單快取取得 UUID；不接受用戶端直接傳入 UUID；查無或非 ACTIVE → `TENANT_INACTIVE`(404) |
| 交易切面 | 每個 `@Transactional` 開始後、第一個 SQL 前，以參數化 `set_config('app.current_tenant_id', ?, true)` 設定（與 `SET LOCAL` 等效、交易結束自動復原）；同時設 `app.current_account_id`、`app.access_mode`（`TENANT`／`SELF`）；**禁止字串拼接 SQL** |
| 交易強制 | 連線池 `auto-commit=false`；租戶 Repository 於無交易時呼叫 → 例外（ArchUnit＋執行期守衛） |
| 缺上下文 | 應用層 → `TENANT_CONTEXT_MISSING`(500＋告警)；資料庫層 → 上下文函式回 NULL、Policy 結果非真 → 讀 0 筆、寫失敗 |
| 非同步 | 排程與匯出逐租戶獨立交易；禁止跨租戶單一交易 |

#### 4.3.2 資料庫契約（範本由 `xk-upms-tenant` 提供，產品倉以自身 schema 名套用）

1. 租戶業務表帶 `tenant_id`；唯一約束與外鍵納入 `tenant_id`。
2. 同一 Migration 完成 `ENABLE ROW LEVEL SECURITY`＋**`FORCE ROW LEVEL SECURITY`**＋Policy（`USING` 與 `WITH CHECK` 皆比對上下文）＋最小 `GRANT`。
3. 角色：擁有者 `NOLOGIN`；遷移角色經 `SET ROLE` 執行 DDL；執行期角色**非擁有者**、`NOSUPERUSER NOBYPASSRLS`、無 DDL、無 `TRUNCATE`；平台唯讀角色 `default_transaction_read_only = on` 且無個資表授權。
4. CI 目錄檢查（必須 0 筆）：含 `tenant_id` 但未同時 ENABLE＋FORCE 之表；具 superuser／`BYPASSRLS` 之應用或遷移角色；執行期角色擁有之物件。
5. 測試套件：以 RMP §4.5 之 **17 項**（T-RLS-01～15、T-TLS-01～02）為 L1 版基準；產品新增租戶表時重跑。

#### 4.3.3 設定鍵

`xk.upms.tenant.enabled`（預設 `false`＝單租戶，D5）、`xk.upms.tenant.path-variable`（預設 `tenantCode`）、`xk.upms.tenant.setting.tenant`（預設 `app.current_tenant_id`）、`xk.upms.tenant.setting.account`（預設 `app.current_account_id`）、`xk.upms.tenant.setting.access-mode`（預設 `app.access_mode`）、`xk.upms.tenant.cache-ttl`。**無「關閉 Fail-Closed」之設定鍵**。

#### 4.3.4 `actorScope` 組織層 SPI（MEDIUM-01 掛點）

| SPI | 契約 | 歸屬 |
| --- | --- | --- |
| `ActorScopeProvider` | 依當前主體與租戶回傳不可變 `ActorScope`（不透明的組織節點 ID 集合＋是否全租戶） | 介面在 L1；實作（分區／社模型）在 RMP |
| `ActorScopeGuard` | 集合查詢必須帶 Scope 述詞、單筆存取必須驗證目標落於 Scope；Scope 外單筆 → `NOT_FOUND`(404，防列舉)、集合操作越權 → `AUTH_SCOPE_FORBIDDEN`(403) | 介面與預設「無 Scope 即拒絕」行為在 L1 |
| 測試 | 同租戶跨社 IDOR 負向矩陣（RMP §4.7 IDOR-\* 系列）於 RMP 執行；L1 只提供測試範本與替身 | RMP |

### 4.4 `ClientIpResolver` 契約（`xk-base-security`）

| 項目 | 契約 |
| --- | --- |
| 解析基礎 | `IpLiteral`（自 RMP 抽出，行為不變）：IPv4 四段十進位 0～255 禁前導零；IPv6 單一 `::` 壓縮、IPv4-mapped 正規化；拒絕 zone id、主機名、括號與埠（由呼叫端先拆除）；只以位元組建構、**零 DNS 查詢** |
| 受信代理 | `xk.security.client-ip.trusted-proxies`（CIDR 清單，環境變數 `XK_SECURITY_CLIENT_IP_TRUSTED_PROXIES`，逗號分隔）；**預設空＝不信任任何轉發標頭**；格式錯誤或 `0.0.0.0/0`、`::/0` → 啟動失敗；啟動日誌只印條目數量 |
| 框架處理 | `server.forward-headers-strategy=none`；停用容器內建 RemoteIp 處理 |
| 還原演算法 | peer 不受信 → 用 peer、忽略標頭；peer 受信 → 串接多行 XFF、逗號切分（上限 20 hop、總長 2 KB）→ **由右向左**剝離受信 hop → 第一個非受信 IP 為客戶端；全受信 → peer；異常 → fail-safe 用 peer＋異常計數＋**異常桶**（鍵前綴 `anomaly:`） |
| 支援標頭 | 僅 `X-Forwarded-For`；`Forwarded`、`X-Real-IP` 等忽略（擴充須 ADR） |
| 輸出 | `ClientIp`（正規化位址＋限流鍵：IPv4 原值、IPv6 /64 聚合）；稽核／日誌僅記 HMAC 化名（`xk-base-pii` 盲索引金鑰） |
| 單一入口 | 登入鎖定、限流、稽核化名、訪客 OTP、令牌簽發皆須取用其輸出（ArchUnit R6） |
| 驗收 | RMP §7.6.4 IP-T-01～11 為 L1 測試基準；全部使用文件保留位址（`192.0.2.0/24`、`198.51.100.0/24`、`203.0.113.0/24`、`2001:db8::/32`）與私網合成值 |
| 指標 | `xk_client_ip_anomaly_total`、`xk_ratelimit_top_key_share`（單一鍵占比 > 30% 且屬受信範圍 → 告警） |

### 4.5 JWT 與會話撤銷 SPI（`xk-upms-core`／`xk-upms-starter`）

| 設定鍵 | 預設（建議，待 AD-2 拍板） | 說明 |
| --- | --- | --- |
| `xk.upms.jwt.algorithm` | `ES256`（可選 `RS256`） | 新案預設 ES256；舊案替換時可設 RS256 維持相容 |
| `xk.upms.jwt.access-ttl` | `PT10M` | 短效 Access JWT |
| `xk.upms.jwt.signing-key-ref` | `kms://<product>/<env>/jwt-signing`（佔位） | 經 `SigningKeyProvider` 取得；支援 `kid` 輪替 |
| `xk.upms.jwt.issuer`／`audience` | 產品自訂 | 驗證必檢 |
| `xk.upms.refresh.transport` | `COOKIE`（可選 `BEARER`） | COOKIE：`HttpOnly; Secure; SameSite=Strict`，Path 限認證端點，配 Origin 檢查＋雙重提交 CSRF |
| `xk.upms.refresh.ttl` | 產品自訂 | 每次刷新輪替；重放 → 撤銷整個工作階段族 |
| `xk.upms.session.revocation-cache-ttl` | 短期（Caffeine） | 停用、改密碼、登出時同步驅逐 |

- JWT 必含 `sid`、`sv`；每次請求驗證 `sid` 有效且 `sv` 等於帳號現值 → 否則 `UNAUTHORIZED`（停用帳號下一請求即 401）。過期 → `AUTH_TOKEN_EXPIRED`(401)。
- `SessionRevocationStore`：`revoke(sid, reason)`、`revokeAll(accountId, reason)`、`isActive(sid)`；`SessionRevocationBroadcaster`：單實例本機、多實例以 PG `LISTEN/NOTIFY` 或 Redis 廣播。
- Refresh 只存 SHA-256 雜湊；Access Token 前端只存記憶體（`@xk-system/auth-session` memory 策略）。

### 4.6 PII 加密與 Logback 遮罩契約（`xk-base-pii`）

| 項目 | 契約 |
| --- | --- |
| 欄位加密 | AES-256-GCM、每筆 96-bit 隨機 IV；**AAD 由呼叫端經 `AadBinder` 提供**（RMP：`tenant_id`＋表＋欄＋列 ID）；密文格式含 `key_version` |
| 信封加密 | 資料金鑰由 `KeyEncryptionKeyProvider` 包裹（KMS 佔位 `kms://<product>/<env>/pii-kek`）；輪替以 `key_version` 漸進重加密 |
| 盲索引 | HMAC-SHA256、獨立金鑰（`BlindIndexKeyProvider`）；正規化規則（例：Email 小寫去空白）由產品宣告 |
| Logback | 提供遮罩轉換器（建議轉換字 `%xkMask`、`%xkMaskEx`），結構化 JSON 日誌；黑名單鍵（`Authorization`、`Cookie`、`Set-Cookie`、Refresh／動作令牌、下載票、OTP、原始 IP）一律遮罩；例外訊息經遮罩後輸出 |
| 設定鍵 | `xk.pii.kek-ref`、`xk.pii.blind-index-key-ref`、`xk.pii.logging.mask-enabled`（預設 `true`，非 test profile 不可關）、`xk.pii.logging.extra-sensitive-keys` |

### 4.7 Audit SPI（`xk-base-audit`）

| 項目 | 契約 |
| --- | --- |
| 事件欄位 | `occurredAt`、`actorPseudonym`、`action`、`targetType`、`targetPseudonym`、`outcome`、`traceId`、`changedFields`（欄位名清單）、`sourceIpPseudonym` |
| 禁止 | 個資原值、變更前後之值、Token、原始 IP |
| 寫入 | `AuditSink.append(event)`：append-only；DB 實作之表以 `REVOKE UPDATE, DELETE, TRUNCATE` 保護；租戶欄位與 RLS 由產品／`xk-upms-tenant` 擴充 Migration 補上（AD-4） |
| 化名 | `ActorPseudonymizer` 以 `xk-base-pii` 盲索引金鑰產生穩定化名 |

### 4.8 三區 `SecurityFilterChain` 與路徑分區（待 AD-3 拍板）

| 區 | 路徑（建議採 RMP 現行） | 預設 |
| --- | --- | --- |
| public | `/api/public/v1/**` | 匿名、只放行 `SecurityZoneCustomizer` 宣告之白名單、限流＋防機器人 |
| member | `/api/v1/**`（本人 `/api/v1/me/**`） | 需登入 |
| admin | `/api/admin/v1/**`（平台 `/api/admin/v1/platform/**`） | 需登入＋RBAC（＋租戶 Scope） |
| 其餘 | — | `denyAll` |

---

## 5. 從扶青 RMP Stage 4 逐步抽離為獨立倉的檢核點（Gates）與順序

### 5.0 原則

- **對照基準**：`xk-app-rmp@05cbf0b`。RMP 現有可抽出對象只有：`backend/src/main/java/com/xk/rmp/security/IpLiteral.java`（實作）與 `backend/src/test/java/com/xk/rmp/{contract,security}/*`（契約與測試）。其餘標為「RMP Stage 4 卡 02～06 預定落點（尚未存在）」。
- **流向**：契約在 RMP 先固定 → L1 倉實作並通過同一契約 → RMP 以鎖定 SHA 消費。抽出後 RMP 原檔以「改依賴 L1、刪除本地副本」方式收斂（於 G4 由工程開發部以 RMP 工作分支執行），**本文不授權修改 RMP**。
- **分工（每個 Gate 相同）**：架構部定契約與 ADR、不自審；工程開發部於 L1 倉／RMP 工作分支實作；品保與資安部獨立覆核（首行 `Reviewer: <角色>｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`）；總經理控管派工、快照放行與 `--merge` 合入；維運商務部負責 PG 17 TLS 與代理實測、`xk-ops-template` 落地。
- **停損**（XK-DEC-0012 §五）：RMP 連續兩次 GATE 因 L1 缺陷退回或 L1 出現 HIGH 以上資安缺陷 → 凍結後續 Gate，RMP 以現有快照繼續並回報。

### 5.1 Gate 總覽

```mermaid
flowchart LR
  G0["G0 契約凍結<br/>AD-1～AD-4 ADR／S4-01 GATE 2"] --> G1["G1 xk-base 8 模組<br/>快照 SHA"]
  G1 --> G2["G2 xk-upms core／starter<br/>＋xk-upms-tenant（FORCE RLS）"]
  G1 --> G3["G3 xk-adm 前端 9 套件"]
  G2 -. "p_* 權限碼契約凍結" .-> G3
  G2 --> G4["G4 xk-app-rmp 接回<br/>l1-lock.yaml（卡 02～06）"]
  G3 --> G4
  G4 --> G5["G5 GitHub Packages<br/>＋Maven BOM／npm 正式版"]
```

### 5.2 各 Gate 規格

#### G0｜契約凍結與前置

| 項目 | 內容 |
| --- | --- |
| 抽離對象 | 無程式搬移；凍結 `ResponseContract` 規則（C01～C04）、`DbTlsContractTest` 規則名、`IpLiteral` 行為為 L1 契約基線 |
| 驗收門檻 | ① 本文經 QA／SECURITY 覆核並合入 `main`；② AD-1～AD-4 ADR 定稿合入（RMP B-08）；③ RMP S4-01 取得 QA／SECURITY GATE 2；④ `xk-ops-template` 開倉方式拍板；⑤ 第 9 章對位差異列入修訂排程 |
| 跨部介面 | 架構部：ADR 與本文；品保資安：覆核；總經理：合入與開工令；董事長：第 8 章拍板 |

#### G1｜`xk-base`（8 模組）

| 項目 | 內容 |
| --- | --- |
| 抽離對象（RMP 路徑 → L1） | `security/IpLiteral.java` → `xk-base-security`（`com.xk.base.security.ip`，行為不變）；`test/.../security/IpLiteralTest.java`（27 筆＋DNS 陷阱）→ 同模組測試；`test/.../contract/BoundaryTest.java` → `tests/architecture` 規則 R5；`test/.../contract/ResponseContract.java`＋`ResponseContractTest.java` → `xk-base-contract` `tests` classifier＋`xk-base-web` 序列化回放；`test/.../contract/DbTlsContractTest.java` → `xk-base-datasource-tls` 規則與違規代碼 |
| 驗收門檻 | ① `mvn clean verify` 全綠、Surefire 案例 > 0、零跳過；② **RMP C01～C04 正反例全數由 L1 實際序列化通過**；③ DB TLS 離線 21 例（4 正 17 反）＋Testcontainers PG 17 `verify-full＋channelBinding=require` 實測（含 Ed25519 拒絕）；④ IP 27 筆＋零 DNS；⑤ ArchUnit R1～R6 綠燈、無空模組；⑥ PII／遮罩、Audit append-only 測試；⑦ gitleaks（差異＋`git archive` 全檔）0 命中、SBOM／OSV 乾淨；⑧ 相似度檢查確認未引入舊倉內容；⑨ QA／SECURITY 獨立 PASS |
| 出口產物 | `xk-base` 快照：Commit SHA＋Tree Hash＋各 artifact 校驗值 |
| 跨部介面 | 架構部：契約／ADR；工程部：實作；品保資安：覆核；總經理：放行快照 |

#### G2｜`xk-upms`＋選配 `xk-upms-tenant`

| 項目 | 內容 |
| --- | --- |
| 抽離對象 | RMP 現無對應實作；以 RMP Stage 3 §1.3（JWT／Session）、§4.2～§4.5（角色、上下文、Policy、17 項）為**設計輸入**；RMP 卡 03（PG17 TLS、Flyway 角色、租戶上下文）、卡 05（認證）、卡 06（租戶與 `actorScope`）之預定落點 `backend/src/main/java/com/xk/rmp/{identity,platform,access,shared}/` 不另建 L1 重複能力 |
| 驗收門檻 | ① **PG 17.x 試點環境 TLS 實測**證據（維運，RMP B-04）；② **17 項（T-RLS-01～15、T-TLS-01～02）全數通過**；③ CI 目錄檢查 3 項 0 筆；④ Refresh 重放拒絕、停用帳號下一請求 401、ES256／RS256 皆可簽驗；⑤ 單租戶（不掛 tenant）回歸通過；⑥ ArchUnit R1～R3、R7；⑦ 掃描同 G1；⑧ QA／SECURITY 獨立 PASS（RLS 重點） |
| 出口產物 | `xk-upms` 快照 SHA；`xk-upms-tenant` 標示 **0.x 非穩定**（XK-DEC-0012 §五） |
| 跨部介面 | 架構部：Schema 與 tenant 契約；工程部：實作；維運：TLS 實測；品保資安：覆核 |

#### G3｜`xk-adm` 前端 9 套件

| 項目 | 內容 |
| --- | --- |
| 抽離對象 | RMP `frontend/` 目前僅骨架（`main.tsx`、`tsconfig.json`）：`tsconfig.json` 參數 → `@xk-system/tsconfig` `vite-spa` preset 基線；其餘套件依設計部 Design System 與 RMP Stage 3 §1.1、§5.1 規格於 `xk-adm` 新建 |
| 驗收門檻 | ① `examples/vite-spa`（Vite 8、React 19.2、TS 5.9）與 `examples/next-app`（App Router）皆建置通過；② server-safe 套件 lint 0 違規；③ `api-client` 以 G1 契約樣本回放（成功、分頁、Problem、隱私）；④ Token 只在記憶體；⑤ Design Token WCAG AA；⑥ i18n 白名單、缺漏鍵偵測；⑦ 掃描同 G1；⑧ QA／SECURITY 獨立 PASS |
| 出口產物 | `xk-adm` 快照 SHA＋9 個以 `pnpm pack` 產出之 tarball 與 SHA-512 校驗值 |
| 跨部介面 | 架構部：相容邊界；工程部：實作（待 RMP B-06 React Vite 技能切片補齊）；設計部：Token 與元件對齊；品保資安：覆核 |

#### G4｜`xk-app-rmp` 接回快照 SHA 驗證

| 項目 | 內容 |
| --- | --- |
| 抽離對象 | RMP 卡 02：新增 `backend/l1-lock.yaml`、`backend/pom.xml` import `xk-bom`；刪除 `com/xk/rmp/security/IpLiteral.java` 本地版改用 L1（契約測試保留於 RMP 作消費端回歸）；前端以鎖定 tarball 引入；`infrastructure/` 由 `xk-ops-template` 鎖定 SHA 同步 |
| 驗收門檻 | ① 鎖檔 SHA／Tree Hash／校驗值與來源一致（整包同步檢查）；② S4-01 93 案例改以 L1 實際序列化重跑全綠；③ 卡 03：Testcontainers 錯主機、錯 CA、無通道綁定皆拒連，app 無 DDL；④ 卡 04：IP-T-01～11、429；⑤ 卡 06：§4.5 17 項＋§4.7 IDOR 全矩陣逐案列證；⑥ ArchUnit R8（RMP 無 L1 原始碼）；⑦ gitleaks 兩次 0 命中、無舊倉內容（N-5）；⑧ QA／SECURITY 確認首個技術切片（卡 01～06） |
| 出口產物 | RMP 首個技術切片驗收紀錄（`docs/evidence/`）；L1 實戰缺陷清單 |
| 跨部介面 | 工程部：RMP 工作分支實作；架構部：鎖檔清單審核；維運：代理 CIDR 實測（B-10）；品保資安：覆核；總經理：合入 `dev` |

#### G5｜升級 GitHub Packages＋Maven BOM／npm 正式發版

| 項目 | 內容 |
| --- | --- |
| 前置 | ① RMP Phase 1 實戰驗證通過（含 DB TLS 實測與 17 項）；② **SM-005 通過**（權限、免費額度、成本；不購買付費資源）；③ 董事長核准啟用 Registry 並授權 release 發版（XK-DOC-0046） |
| 驗收門檻 | 見第 6.3 節；切換後 RMP 全測試與 17 項回歸通過 |
| 跨部介面 | 架構部：版本與相容策略；工程部：發版與切換；品保資安：覆核；總經理：發版授權 |

---

## 6. 發佈、版本與相容契約

### 6.1 快照期鎖檔（G1～G4）

- 後端 `backend/l1-lock.yaml` 每筆至少含：`repo`、`module`、`commit`（40 碼 SHA）、`tree`（Tree Hash）、`checksum`（artifact SHA-256）、`contract-version`（第 6.2 節之 0.x 版號）、`scanned-by`（SECURITY 覆核紀錄連結）。
- 前端：`package.json` 以 `file:` 指向鎖定 SHA 產出之 tarball，`package-lock.json` 記錄 `integrity`；RMP 維持 npm，不強制 pnpm。
- 禁止：`dev`／`main` 浮動引用、`SNAPSHOT`、git 分支 URL、局部修改副本。升版以 PR 更新 SHA 並重跑 §4.5、§4.7 與 ArchUnit。

### 6.2 SemVer 規則

| 版本段 | 觸發 |
| --- | --- |
| MAJOR | 刪除／改名公開型別或 SPI 方法、語意碼改 HTTP 或刪除（須先 deprecated 一個 MAJOR）、設定鍵移除、回應欄位集合變動、預設安全行為收緊而影響既有消費者 |
| MINOR | 新增語意碼、新增 SPI（具預設實作）、新增選配設定鍵、新增套件匯出 |
| PATCH | 錯誤修正、安全修補（不改公開契約） |

- 快照期一律 `0.x`（`0.MINOR` 視同不相容）；G5 首次正式版為 `1.0.0`。
- `xk-bom` 與所有 L1 artifact 同版號發行（單一版本線）；npm 9 套件亦同版號。

### 6.3 G5 升級門檻（全部成立）

1. SM-005 通過；RMP Phase 1 驗收通過；董事長授權。
2. 連續兩個快照週期無契約破壞、無 HIGH 以上缺陷。
3. 發版 CI：單元、整合、架構、契約、相容性、遷移範本、SBOM／OSV、gitleaks 全綠（CI 依 XK-DOC-0046 另行授權）。
4. 不可變版本、正式環境禁 SNAPSHOT 與動態版本；CHANGELOG、整合指南、相容矩陣齊備。
5. `xk-upms-tenant` 須於 RMP 通過 17 項後方可由 0.x 升穩定版。

### 6.4 相容契約

- L1 對外相容面＝第 4 章之型別、SPI、設定鍵、語意碼與回應欄位集合；以 `xk-base-contract` `tests` classifier 與 RMP 契約回放把關。
- 每個 MINOR 須與前一 MINOR 之消費端契約測試相容。

### 6.5 舊案漸進替換相容模式（D4）

| 舊案現況 | 相容設定 |
| --- | --- |
| 四欄位錯誤本文 | `xk.web.error-format=envelope` |
| RS256＋Bearer Refresh | `xk.upms.jwt.algorithm=RS256`、`xk.upms.refresh.transport=BEARER` |
| 自增主鍵 | `IdStrategy.IDENTITY` |
| 單租戶 | 不掛 `xk-upms-tenant` |

替換順序沿用 XK-DEC-0012 §六：`xk-base-datasource-tls` → `xk-base-security` → `xk-base-pii` → 其餘；一次一模組、個案核准、UAT 期間不夾帶（資安修補經總經理核准除外）。

---

## 7. 跨部責任矩陣（RACI 摘要）

| 工作 | 架構部 | 工程開發部 | 品保與資安部 | 維運商務部 | 總經理 | 董事長 |
| --- | --- | --- | --- | --- | --- | --- |
| 本文與 ADR | R/A | C | 覆核 | C | 合入 | 核准 |
| L1 實作（G1～G3） | C（契約） | R | 覆核 | C | A | — |
| PG 17 TLS／代理實測 | C | C | 覆核 | R | A | — |
| RMP 接回（G4） | C（鎖檔審核） | R | 覆核 | C | A | — |
| 正式發版（G5） | R（版本策略） | R（發版） | 覆核 | C | A | 授權 |

---

## 8. 待董事長拍板項（可一次回覆「全部採推薦」）

| # | 題目 | 選項 | 首席架構師推薦 |
| --- | --- | --- | --- |
| P1（AD-1） | L1 主鍵策略 | A 全面 UUIDv7；B 可插拔，**新案預設 UUIDv7**、舊案 `IDENTITY`；C 全面自增 | **B**（RMP 用 UUIDv7、舊案零改動） |
| P2（AD-2） | JWT 預設演算法與 Refresh 傳遞 | A 預設 ES256＋HttpOnly Cookie，可配置 RS256／Bearer；B 預設 RS256＋Bearer | **A**（對齊 RMP 定案；舊案以相容設定維持 RS256） |
| P3（AD-3） | API 路徑分區 | A 採 RMP `/api/public/v1`、`/api/v1`、`/api/admin/v1`；B 採 L1 草案 `/api/v1/{public｜member｜admin}` | **A**（符合公司 public／admin 兩區硬規，RMP 零改動） |
| P4（AD-4） | 稽核表結構 | A 化名＋變更欄位名、不存值；B 保留 before／after 值 | **A**（零個資，對齊 RMP 與 XK-DOC-0023） |
| P5 | `xk-ops-template` 落點 | A 新開私有倉 `xk-ops-template`；B 併入既有範本倉 | **A**（邊界清楚、可獨立鎖 SHA；開倉由總經理執行） |

**非拍板、但需總經理追蹤**：XK-DEC-0008「LeadFlow 首驗」與 RMP 首驗之順序（XK-DOC-0074 §7.2 第 1 項）；兩舊案合約對通用底座複用之確認（同第 3 項）。

---

## 9. 對位差異與後續修訂（不阻擋本文）

| # | 差異 | 處置 |
| --- | --- | --- |
| A-1 | XK-DEC-0012 D5 寫 `SET LOCAL app.tenant_id`；RMP 規格與本文採 `app.current_tenant_id` | 以 `app.current_tenant_id` 為準，後續 `doc/*` PR 修正 DEC 用字 |
| A-2 | XK-DOC-0074 B1 寫 `ApiResult`／`FieldViolation`、Problem 為「選配轉接」；S4-01 要求 `errors[].{field,reason}` 且新案錯誤一律 `problem+json` | 本文以 S4-01 為準：`FieldError(field, reason)`、新案 `problem` 為預設、`envelope` 僅舊案相容 |
| A-3 | RMP Stage 3 §3.5 錯誤碼表未列 `AUTH_TOKEN_EXPIRED`，但 S4-01 契約以其對應 401 | 歸屬 `xk-upms-core`；請 RMP Stage 3 錯誤碼表補列 |
| A-4 | RMP Stage 3 §7.6 設定鍵 `app.security.trusted-proxies` | RMP 尚未實作，建議卡 04 直接採 L1 鍵 `xk.security.client-ip.trusted-proxies`；指標名同步改 `xk_` 前綴 |
| A-5 | XK-DOC-0074 前端相容驗證寫 Vite 7；RMP 實際為 Vite 8 | G3 以 Vite 8 為基準，Vite 7 僅為舊案相容觀察 |
| A-6 | XK-DOC-0074 `xk-ops-template` 建議落 `xk-template-app`；RMP `stage4-plan.md` 記載「未能確認」 | 依 P5 拍板 |

---

## 10. 邊界聲明與零敏資自檢

- 本文僅含架構規格、介面契約與設定鍵名；無實作程式碼、無開發卡拆分；未修改 `xk-app-rmp` 或任何 L1 倉。
- 撰寫者 ARCHITECT 不自審、不自留 PASS；合併採標準雙父節點 `--merge`、禁 Squash／Rebase、保留分支，由總經理經董事長核准後執行。
- 零敏資自檢：零真實個資、零憑證／金鑰／Token／密碼實值（僅 `<placeholder>` 與 `kms://` 佔位）、零商務價格與金額、零特定雇主或客戶敏感名稱、零禁用工具字眼、零簡體異體字；IP 範例僅用文件保留位址與私網合成值。檢查命令與結果見 PR 說明。
