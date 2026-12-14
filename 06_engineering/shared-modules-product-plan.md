---
id: XK-DOC-0074
kind: document
title: 共用模組拆解與公司化產品規劃（定案版）
status: confirmed
version: "1.1"
source: "XK 系統架構部 2026-12-13 草案（Stage 4 專案前後端共用模組拆解）；董事長 2026-12-13 5/5 關鍵取捨拍板（經 XK SYSTEM 總經理轉達）"
decision:
  - XK-DEC-0012
  - XK-DEC-0008
related:
  - XK-DOC-0066
  - XK-DOC-0071
  - XK-DOC-0072
  - XK-DOC-0069
  - XK-DOC-0045
  - XK-DOC-0040
  - XK-DOC-0023
publication_status: candidate
recorded_at: "2026-12-13T11:23:27+08:00"
effective_when: "doc/shared-modules-adr-and-final-plan PR 取得董事長核准並以標準雙父節點 --merge 實際合併 main、完成遠端讀回後生效；以真實 merged_at（Asia/Taipei）記錄"
visibility: internal
indexable: true
---

# 共用模組拆解與公司化產品規劃（定案版）

> **V2.0 修訂候選**（`XKS-2026-0009`）：依 [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md) 記錄本次 B／A／A／B；本 PR 合併、遠端讀回及生效條件確認前，新條文不作工程執行依據。

> **本次適用界線**：下文保留 2026-12-13 歷史規劃及當時 Phase／Step 名稱。本次 Phase 0～6 依 DEC-0013 與 DOC-0071；只用既有 BASE／UPMS／ADM 三庫，不開庫、不搬產品碼。既有有效三庫能力須盤點保留，全面重構非刪除重寫。L1 可先完成隔離工程與本機驗收，產品導入、xk-ops-template、SM-005遠端發布及RMP實戰另案。§7.1 原待修 DOC0040／0066／0071／0069 在本次候選修訂，未合併前不得稱已生效；LeadFlow／RMP先後仍依§7.2第1項待核示，不以該表「改由RMP首驗」自行取消LeadFlow。

> **DEC-0012 生效證據**：PR #90 已核准並實際合併，但 publication_status 仍 candidate，歷史 QA／Security 與讀回時刻缺證；本次只如實登記（見 DOC0072 Phase0），不追認其Gate，也不將本文件自動改為 effective。

> **文件性質**：首席軟體架構師（Chief Software Architect）規劃書**定案版**，已納入董事長 2026-12-13 的 5/5 拍板（第 5 章）；決策依據與取捨詳見正式 ADR [XK-DEC-0012](../10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md)。
> **撰寫單位**：XK 系統架構部｜**定案日期**：2026-12-13（Asia/Taipei）｜**狀態**：候選（待董事長核准並合併 main 後生效）
> **邊界**：僅設計與規劃；不含實作程式碼、不代拆開發卡；撰寫者（ARCHITECT）不自審、不自留 PASS，須由品保與資安部獨立覆核。
> **與現行規範關係**：本文為 [XK-DOC-0066](shared-modules.md)／[XK-DOC-0071](shared-module-development-standard.md) 的**實作路線與邊界補充**；生效後，與本文及 XK-DEC-0012 衝突之條文以後者為準，並以後續 `doc/*` PR 修訂原文（見第 7 章）。

---

## 0. 結論摘要（定案版）

1. **兩案底座重複度高、已具抽離價值**：Little Me 與御品園便當後端皆為 Spring Boot 4.2.0／Java 21 模組化單體＋PostgreSQL 17＋Flyway，安全分區、RS256 JWT、不透明 Refresh Token、登入節流、四欄位回應封裝、BaseEntity、稽核 append-only 高度同構；底座程式約占後端非空白行數 **22%（Little Me）／28%（御品園）**。
2. **前端四個應用技術版本一致**：兩案皆為「Next.js 16.5.1 前台＋React 19／Vite 7 後台」，Tailwind 4、TypeScript 5.9。
3. **與既有 `xk-base`／`xk-upms`／`xk-adm` 有漂移**：兩案以各自內建（Little Me 單模組、御品園自建 `base-min`／`upms-min`）而非 JAR 依賴；錯誤碼、資料表命名、後台 UI 骨架均與骨架倉候選版不一致。
4. **董事長 2026-12-13 5/5 拍板定案（第 5 章）**：
   1. **L1／L2 抽離時機＝方案 B**：以扶青 RMP（`XKS-2026-0008`）作為第 3 案實戰驗證，同步抽出 **L1 公司底座**；**L2 行業模板**等同業第 3 案出現再抽。
   2. **套件發佈＝方案 C**：初期原始碼快照鎖定 Commit SHA 快速驗證；跑穩（SM-005 通過）後升級為 GitHub Packages＋Maven BOM／npm 正式發版。
   3. **錯誤碼＝方案 B**：全公司統一**語意字串碼**（如 `AUTH_TOKEN_EXPIRED`），取代 `xk-base` 現行數字碼。
   4. **舊案回填＝方案 B**：Little Me、御品園不刻意全面重構，遇二期變更、資安修補或升版時再逐模組漸進替換。
   5. **多租戶預設＝方案 A**：`xk-upms` 預設單租戶；SaaS 多租戶專案（如扶青 RMP）掛選配 `xk-upms-tenant` 啟用 PostgreSQL `FORCE ROW LEVEL SECURITY`。
5. **落地路線**：第 6 章定義扶青 RMP 導入 L1 的 5 個依賴步驟（`xk-base` → `xk-upms` → `xk-adm` 前端 → 開立 `xk-app-rmp` → 升版 GitHub Packages），含前置授權、驗證門檻與部門介面。

---
## 1. 分析範圍與實證基準

| 來源 | 分支／Commit | 讀取方式 | 備註 |
| --- | --- | --- | --- |
| Little Me（`XKS-2026-0002`）`xk2022/xk-app-littleme` | `release/uat` @ `de55f52`（2026-12-12 22:38 UTC+8，PR #29 合併點） | depth=1 唯讀 clone | 與指定 commit 相符 |
| 御品園便當（`XKS-2026-0003`）`xk2022/xk-app-yupinyuan-ordering` | `release/uat` @ `d625127`（2026-12-13 01:45 UTC+8，PR #19 合併點） | depth=1 唯讀 clone | 與指定 commit 相符 |
| 總部庫 `xk2022/xplore-kaleidoscope` | `main` @ `3597276` | 唯讀 | 讀 `06_engineering/shared-modules.md`（XK-DOC-0066）、`shared-module-development-standard.md`（XK-DOC-0071）、`shared-module-inventory.md`（XK-DOC-0072）、`shared-module-roadmap.md`（XK-DOC-0069）、`20_memory/01_COMPANY/decisions/2026-12-11-shared-skeleton-rd-capitalization.md`（DEC-2026-1211-02） |
| `xk2022/xk-base` | `main` @ `0ad3599`（僅 README）；`dev` @ `a4942a2` | 只讀 pom／README／檔案樹 | `dev` 有 Maven 工程 `com.xk:xk-base:0.0.0-SNAPSHOT` |
| `xk2022/xk-upms` | `main` @ `012c17a`；`dev` @ `87ecc19` | 只讀 README／檔案樹 | `dev` 僅 3 檔（AGENTS、README、Phase 1 規劃文件），**尚無程式工程** |
| `xk2022/xk-adm` | `main` @ `5ff4466`；`dev` @ `f15abbc` | 只讀 package.json／README／檔案樹 | `dev` 有前端套件 `@xk-system/admin-starter@0.0.0` |

> 範圍控管：僅以 `gh repo list` 確認倉庫存在，未掃描其他未完成專案倉。行數統計為非空白行（含註解），僅作比例參考；「重疊 a／b」為去除 import 與註解後的相同程式行數比。

---

## 2. 後端共用模組拆解（Backend Shared Modules）

### 2.1 兩案後端結構對照

| 項目 | Little Me | 御品園便當 |
| --- | --- | --- |
| 建置 | 單一 Maven 模組 `com.xk:littleme`（`backend/pom.xml`，parent `spring-boot-starter-parent:4.2.0`） | Maven 多模組 `yupinyuan-ordering-backend`：`base-min`、`upms-min`、`app` |
| 根套件 | `com.xk.littleme` | `com.xk.yupinyuan`、`com.xk.base`、`com.xk.upms` |
| Java 檔數（main） | 約 190 | 約 200（app）＋1（base-min）＋14（upms-min） |
| 非空白行（main） | 10,104 行，底座類約 2,255 行（約 22%） | 8,684 行，底座類約 2,391 行（約 28%） |
| Migration | Flyway V1–V7（`backend/src/main/resources/db/migration`） | Flyway V1–V6（`backend/app/src/main/resources/db/migration`） |
| 租戶模式 | 單租戶（未見 `tenant_id`／RLS） | 單租戶（未見 `tenant_id`／RLS） |

### 2.2 逐項比對

#### (1) Auth／JWT／RBAC 與 API 分區隔離

| 能力 | Little Me 實證 | 御品園實證 | 判讀 |
| --- | --- | --- | --- |
| 安全分區 | `security/SecurityConfig.java`：`/api/v1/public/**` permitAll、`/api/v1/admin/**` 需 `ROLE_ADMIN`、`/api/v1/member/**` 需 `ROLE_MEMBER`、`anyRequest().denyAll()`、STATELESS | `security/SecurityConfig.java`：相同 public／admin 規則、`denyAll()`、STATELESS、明確關閉 CORS 並設定安全標頭 | **同構**（重疊 21／33）；差異只在有無 member 區 |
| Bearer 過濾器 | `security/BearerTokenAuthenticationFilter.java` | `security/BearerTokenAuthenticationFilter.java` | 同構（重疊 20／38） |
| JWT 簽發驗證 | `security/TokenService.java`（RS256；驗 iss、單一 aud、typ、exp／nbf；Admin Token 帶 session id 與 authorization version）、`JwtKeyConfig.java`（PEM 載入、2048 bits 以上、成對檢查、Fail-Fast） | `upms-min/.../jwt/StaffTokenService.java`、`RsaKeyLoader.java`、`JwtSettings.java` | 演算法與驗證項一致，御品園已抽成子模組 |
| Refresh Token | `security/TokenHashing.java`＋`upms/domain/AdminRefreshToken.java` | `upms-min/.../token/OpaqueTokens.java`＋`upms/domain/RefreshToken.java` | 皆為不透明 Token＋雜湊存放 |
| Session 撤銷 | `upms/domain/AdminSession.java`（V4 含 `LOGOUT`、`ADMIN_FORCED`、`AUTHORIZATION_CHANGED`、`REFRESH_REUSE` 等狀態） | `upms/domain/StaffSession.java`、`SessionRevokeReason.java` | 同構 |
| 密碼 | `PasswordHashingConfig.java`、`PasswordPolicy.java` | `upms-min/.../password/PasswordHashing.java`、`PasswordPolicy.java` | 同構 |
| RBAC | `upms/domain/AdminRole／AdminPermission／AdminRolePermission／AdminUserRole`；權限碼 `p_manage_catalog`、`p_read_admin_user` 等 | `upms-min/.../rbac/Permissions.java`、`FixedRole.java`、`StaffAccessResolver.java`；權限碼 `p_view_order`、`p_manage_menu` 等 | 權限碼皆符合 `xk-upms` 之 `p_{action}_{resource}` 規範 |
| 帳號初始化 | `upms/service/AdminBootstrapRunner.java`、`AdminAccountProvisioner.java` | `upms/service/StaffBootstrapRunner.java`、`StaffAccountProvisioner.java` | 同構 |
| 資料表 | `admin_users`、`admin_roles`、`admin_permissions`、`admin_user_roles`、`admin_role_permissions`、`admin_sessions`、`admin_refresh_tokens` | `staff_users`、`roles`、`permissions`、`staff_user_roles`、`role_permissions`、`menus`、`staff_sessions`、`refresh_tokens` | **語意相同、命名不同**，抽離前須定案標準 Schema |

#### (2) DB TLS 與資料源（`verify-full`、`channelBinding=require`、Fail-Closed）

| 能力 | Little Me：`security/DatabaseTls.java` | 御品園：`security/DatabaseHostnameVerifier.java`＋`application.yml` |
| --- | --- | --- |
| URL 強制 | 以正則強制 `sslmode=verify-full&channelBinding=require&sslrootcert=<絕對路徑>`，不符即啟動失敗 | URL 寫在 `application.yml`，固定 `sslmode=verify-full&channelBinding=require` |
| 主機限制 | 必須 DNS 名稱（拒 IP 字面值）、解析後僅允許私網或同機、根憑證檔必須可讀 | 無額外限制 |
| 憑證演算法 | 全鏈檢查：公鑰限 RSA／EC、簽章限 SHA256/384/512 with RSA/ECDSA、檢查有效期、SAN DNS 比對 | 葉憑證檢查 RSA／EC＋SHA2 簽章，再委派 `PGjdbcHostnameVerifier` |
| 其他 | `gssEncMode=disable`；帳密空白即拒絕啟動 | PostgreSQL JDBC 鎖 42.7.15（README，沿用 SCA-EX-001） |

**判讀**：兩案皆以 RSA／EC 白名單排除 Ed25519。建議合併為單一 `xk-base-datasource-tls`：採 Little Me 的 Fail-Closed URL 與主機驗證＋全鏈檢查，加上御品園「委派 PgJDBC 官方主機名比對」以降低自寫 SAN 比對風險；JDBC 鎖版移入 BOM。

#### (3) `ClientIpResolver` 與 Rate Limiting

| 能力 | Little Me | 御品園 |
| --- | --- | --- |
| 用戶端 IP | `security/ClientIpResolver.java`（17 行）僅取 `request.getRemoteAddr()` | `security/ClientIpResolver.java`（60 行）：設定 `xk.security.trusted-gateway-cidrs`，僅當來源屬受信任閘道 CIDR 且只有單一 `X-Real-IP` 時採用，並正規化 IPv4／IPv6 字面值；`server.forward-headers-strategy: none` |
| 登入節流 | `security/throttle/LoginAttemptLimiter.java`、`InMemoryLoginAttemptLimiter.java`、`ThrottlePolicy.java` | `upms-min/.../throttle/` 同名三檔（`InMemoryLoginAttemptLimiter` 重疊 30／41） |
| 公開端點限流 | 以 `ThrottlePolicy` 套用於結帳、訂單查詢、匯款回報（`PublicCheckoutController`、`OrderAccessVerifier`、`PaymentReportService` 等） | `common/ratelimit/PublicRateLimiter.java`＋`PublicRatePolicy.java`（acquire／assertNotBlocked／recordFailure） |

**判讀**：御品園的受信任閘道版本較完整，應為共用基準；Little Me 若部署於反向代理後方，限流可能以閘道 IP 計數（**觀察項，建議交品保與資安部依部署拓樸確認，本文不修改**）。兩案限流皆為單機記憶體實作，共用模組應定義 `RateLimiter` 介面＋記憶體預設實作，保留改用 PostgreSQL／快取的擴充點。

#### (4) 統一回應封裝、錯誤碼與全域例外處理

| 能力 | Little Me | 御品園 | `xk-base@dev` |
| --- | --- | --- | --- |
| 回應封裝 | `common/api/ApiResponse`（code、message、data、timestamp:Instant） | `base-min/.../ApiResult`（同四欄、timestamp 為 Asia/Taipei `OffsetDateTime`、建構時檢核非空） | `com.xk.base.contract.ApiResponse` |
| 例外 | `common/api/ApiException`（status、code、retryAfter） | `common/api/ApiException`（同；重疊 17／18）＋`ApiDataException` | `error/BusinessException`、`exception/BizException` |
| 全域處理 | `GlobalApiExceptionHandler`＋`SupplementalApiExceptionHandler` | `GlobalApiExceptionHandler`＋`RequestBindingExceptionAdvice`＋`ApiDataExceptionAdvice` | `web/GlobalApiExceptionHandler`（與 Little Me 重疊僅 5／93） |
| 錯誤碼 | 語意字串：`VALIDATION_FAILED`、`MALFORMED_REQUEST`、`UNAUTHORIZED`、`FORBIDDEN`、`NOT_FOUND`、`METHOD_NOT_ALLOWED`、`INTERNAL_ERROR` | 同左，另有 `UNSUPPORTED_MEDIA_TYPE` | 數字碼 `E0400`、`E0401`…`E0500`、`E1000`、`E2000`（`ErrorCode` enum） |
| ProblemDetail | 未使用 | 未使用 | 未使用 |
| 分頁 | `PageParams`、`PageResult`、`PagedResponses` | `PageResult`、`PageResponse` | `PageQuery`、`PageResult` |
| 安全錯誤 JSON | `security/JsonSecurityErrorHandler` | `security/JsonSecurityErrorHandler`（重疊 13／15） | — |

**判讀**：三方皆採公司四欄位封裝，但**錯誤碼體系分裂**（兩案語意字串 vs 骨架倉數字碼），兩案前端已依賴字串碼，已於 2026-12-13 拍板採語意字串碼（第 5 章決定 3）。兩案都以「新增 Advice、不改既有 Handler」方式補洞，共用版應一次合併為單一 Handler＋可擴充的例外對映表。ProblemDetail（RFC 9457）建議列為選配轉接器，不改變公司四欄位標準。

#### (5) 稽核日誌與敏資遮罩

| 能力 | Little Me | 御品園 |
| --- | --- | --- |
| 稽核 | `adminsupport/domain/AuditLog`（`audit_logs`：actor、action、target_type、target_id、summary_json、ip）、`AuditTrailService.record(...)` | `audit/domain/AuditLog`（`audit_logs`：actor_id、action、target_type、target_id、before_summary、after_summary、ip，全欄 `updatable=false`）、`AuditLogService`（record、recordChange、search）、`AdminAuditController` |
| Append-only | DB 觸發函式 `lm_forbid_append_only_mutation()` | DB 觸發函式 `xk_forbid_append_only_mutation()`（另有 `AppendOnlyTriggerTest`） |
| 欄位加密 | `security/pii/PiiCipher`（欄位別加解密、金鑰版本、blind index、keyedHash、遮罩函式） | `common/pii/PiiProtector`（加解密、blind index、常數時間比較）、`PiiFormats`（手機正規化與遮罩） |
| 日誌遮罩 | `common/logging/PiiMasking`（JWT、Bearer、敏感鍵值、Email、台灣手機格式）＋`logback-spring.xml` 之 `pii`／`piiEx` 轉換器 | 未見 `logback-spring.xml` 與日誌遮罩轉換器（resources 僅 `application.yml`、`db/`） |

**判讀**：稽核以御品園模型（before／after、不可更新、查詢 API）為基準，觸發函式統一命名 `xk_*`；PII 以 Little Me 的「欄位別＋金鑰版本」為基準吸收御品園常數時間比較；日誌遮罩為御品園缺口，抽離後自動補齊。

#### (6) 部署 preflight、Docker、Runbook 與健康檢查

| 能力 | Little Me | 御品園 |
| --- | --- | --- |
| Preflight | `infrastructure/deployment/preflight.sh`＋Java 進入點 `security/DeploymentCheck.java`（檢查 HTTPS Origin、模式、PII 金鑰、JWT 金鑰、cron、PostgreSQL 17 TLS 連線；失敗只輸出階段名、不輸出值） | `infrastructure/check-release.py`（不讀部署密鑰、不啟動服務的靜態發佈檢查） |
| 容器 | 未見 Dockerfile／Compose | `infrastructure/Dockerfile` 多階段（`eclipse-temurin:21-jre-jammy` 以 UID 10001 執行、`node:24-bookworm-slim`、`nginx-unprivileged`；非 uat／prod profile 拒絕啟動）；`compose.release.yaml`（`cap_drop: [ALL]`、`no-new-privileges`、唯讀掛載、三服務 healthcheck）；`docker-compose.yml`（本機 `postgres:17-alpine`）；`gateway.conf` |
| 健康檢查 | `HealthController`：`GET /api/v1/public/health` | `health/HealthController`：`GET /api/v1/public/health` |
| 供應鏈 | `infrastructure/security/generate-sbom.sh`、`osv-scan.mjs`、`npm-lock-to-cyclonedx.mjs`、`.gitleaks.toml` | `.gitleaks.toml`、`backend/deps.txt` |

**判讀**：兩案互補——Little Me 強在「Preflight＋SBOM／OSV」，御品園強在「容器化＋最小權限 Compose」。此層不做 JAR，而是做成**基礎設施範本**（Ops Template），由維運商務部落地。

### 2.3 建議後端共用模組清單（Maven artifact 建議，`groupId: com.xk`）

| # | Artifact（建議） | 類型 | 內容（來源依據） | 歸屬倉 | 層級 |
| --- | --- | --- | --- | --- | --- |
| B0 | `xk-bom` | pom（BOM） | Spring Boot 4.2.x 對齊、PostgreSQL JDBC 鎖版（42.7.15／SCA-EX-001）、BouncyCastle、embedded-postgres 測試依賴 | `xk-base` | L1 |
| B1 | `xk-base-contract` | 純 Java | 四欄位 `ApiResult`、`FieldViolation`、`PageQuery`／`PageResult`、`ErrorCode`、`ApiException`（含 retryAfter）、字典 `CodeLabel` | `xk-base` | L1 |
| B2 | `xk-base-web` | Spring Boot AutoConfig | 單一 `GlobalApiExceptionHandler`（合併兩案三種 Advice）、`JsonSecurityErrorHandler`、健康檢查端點慣例、選配 ProblemDetail 轉接 | `xk-base` | L1 |
| B3 | `xk-base-persistence` | Spring／JPA | `BaseEntity`（id identity、created_at、updated_at、is_deleted；兩案重疊 29／29）、`xk_forbid_append_only_mutation` 觸發函式 Migration 範本、Flyway 命名規約 | `xk-base` | L1 |
| B4 | `xk-base-datasource-tls` | Starter | 合併 `DatabaseTls`＋`DatabaseHostnameVerifier`（Fail-Closed、RSA／ECDSA 白名單、禁 Ed25519） | `xk-base` | L1 |
| B5 | `xk-base-security` | Starter | 受信任閘道 `ClientIpResolver`、`RateLimiter` 介面＋記憶體實作（合併登入節流與公開限流）、安全標頭、public／member／admin 分區＋denyAll 預設之 FilterChain 組裝器 | `xk-base` | L1 |
| B6 | `xk-base-pii` | Starter | 欄位加密＋金鑰版本＋blind index（合併 `PiiCipher`／`PiiProtector`）、遮罩函式、Logback `pii`／`piiEx` 轉換器 | `xk-base` | L1 |
| B7 | `xk-base-audit` | Starter | `AuditLog`（before／after、不可更新）、`AuditLogService`、append-only Migration | `xk-base` | L1 |
| B8 | `xk-upms-core` | 純 Java＋Spring Security | RS256 簽發驗證、`RsaKeyLoader`、不透明 Refresh 與雜湊、Session 撤銷原因、authorization version、密碼雜湊與政策、`p_*` 權限解析（以御品園 `upms-min` 為骨幹） | `xk-upms` | L1 |
| B9 | `xk-upms-starter` | Starter | 標準 UPMS Schema Migration、後台登入／Refresh／登出契約、帳號初始化 Runner、人員目錄服務 | `xk-upms` | L1 |
| B10 | `xk-adm-backend` | Starter | 系統參數／字典（Little Me `SystemParam`、御品園 `DictItem`／`StoreSetting`）、稽核查詢 API | `xk-adm` | L1 條件式（不在首批；依扶青 RMP 實際需求另行請示啟動） |
| B11 | `xk-upms-tenant`（選配） | Starter | `tenant_id` 規約＋`FORCE ROW LEVEL SECURITY` 範本＋跨租戶洩漏測試套件；扶青 RMP 首用 | `xk-upms` | L1 選配（決定 5） |
| — | `xk-ops-template` | 非 JAR（範本） | Dockerfile、compose.release、gateway、preflight（DeploymentCheck 模式）、release 檢查、SBOM／OSV、gitleaks 設定 | 建議 `xk-template-app`（本輪未讀其內容） | L1 範本 |

**首批 L1 範圍計數（對應決定 1）**：`xk-base` 8 個 artifact（B0–B7）＋`xk-upms` 3 個 artifact（B8、B9、B11）＋非 JAR 的 `xk-ops-template`；B10 `xk-adm-backend` 為條件式、不計入首批。三個核心倉（`xk-base`、`xk-upms`、`xk-adm`）維持不變，上述 artifact 為倉內 Maven Multi-Module 子模組（對齊 XK-DOC-0071 §2），不影響 XK-DOC-0066 之「核心 3＋擴充 4＝7 模組」上限。

**保留在專案層（不抽離）**：Little Me 之 `catalog`、`inventory`、`order`、`payment`、`fulfillment`、`member`；御品園之 `menu`、`quota`、`order`、`groupbuy`、`kitchen`、`report`、`notify`、`settings` 營業規則、`demo`。其中「通知 Provider 介面」（御品園 `NotificationProvider`／`LogOnlyNotificationProvider`）對應總部藍圖 `xk-notify`，依三振法則列為 **Phase 2 候選**。

### 2.4 Mermaid 模組依賴層級圖（單向、無循環）

```mermaid
flowchart BT
  subgraph L0["L0 版本治理"]
    BOM["xk-bom"]
  end
  subgraph L1a["L1 契約層（純 Java，無 Spring Bean）"]
    CON["xk-base-contract"]
  end
  subgraph L1b["L1 基礎設施 Starter"]
    WEB["xk-base-web"]
    PER["xk-base-persistence"]
    TLS["xk-base-datasource-tls"]
    SEC["xk-base-security"]
    PII["xk-base-pii"]
    AUD["xk-base-audit"]
  end
  subgraph L1c["L1 身分與後台"]
    UC["xk-upms-core"]
    US["xk-upms-starter"]
    UT["xk-upms-tenant（選配）"]
    ADM["xk-adm-backend"]
  end
  subgraph L2["L2 行業模板（Phase 2）"]
    COM["commerce-template"]
    ORD["ordering-template"]
  end
  subgraph L3["L3 客戶專案（server）"]
    APP["xk-app-*"]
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
  UT --> PER
  ADM --> US
  ADM --> AUD
  COM --> US
  ORD --> US
  APP --> COM
  APP --> ORD
  APP --> ADM
  APP --> TLS
  APP --> WEB
  APP --> PII
```

**防耦合規則（已列入 XK-DEC-0012 §七配套治理規則）**：
1. 依賴只能「往下」：L3 → L2 → L1 → L0；L1 不得引用 L2／L3 任何型別。
2. `xk-base-contract` 不得含 Spring Bean、JPA 或業務流程（對齊 XK-DOC-0071 §1）。
3. `xk-upms-*` 不得依賴 `xk-adm-*`；`xk-adm-backend` 可依賴 UPMS。
4. 模組間只透過 contract 介面互動；Migration 由各模組提供設計，**由產品倉統一排序執行**（對齊 XK-DOC-0071 §4）。
5. 以 ArchUnit（或同等架構測試）在 CI 驗證以上規則，並禁止空模組。

### 2.5 與既有 `xk-base`／`xk-upms`／`xk-adm` 精確對位表

| 能力 | 總部定位（XK-DOC-0066） | 骨架倉現況 | 兩案現況 | 處置 |
| --- | --- | --- | --- | --- |
| 四欄位回應封裝 | `xk-base` | `xk-base@dev` 已有 `contract/ApiResponse` | 兩案各自實作（LM `ApiResponse`、YPY `ApiResult`） | **直接沿用**骨架倉契約；型別名稱與 timestamp 型別於 Step 1 契約凍結時定案（第 6 章） |
| 錯誤碼與全域例外 | `xk-base`（`E04xx`／`E05xx`／`E1xxx`） | `xk-base@dev` 有 `ErrorCode`、`GlobalApiExceptionHandler` | 兩案用語意字串碼 | **定案（決定 3）**：以語意字串碼取代 `xk-base@dev` 數字碼；兩案現行字串碼視為標準基線，零改動 |
| 分頁契約 | `xk-base` | `PageQuery`／`PageResult` | 兩案各自 `PageResult` 等 | **直接沿用**骨架倉 |
| Entity 稽核欄位 | `xk-base` | 未見 JPA 基底類別 | 兩案 `BaseEntity` 幾乎相同 | **以兩案版本補進** `xk-base-persistence` |
| DB TLS／Fail-Closed | 未明列 | 未見 | 兩案皆有、做法不同 | **新增並重構合併** `xk-base-datasource-tls` |
| ClientIp／限流／安全標頭 | 未明列 | 未見 | 兩案皆有 | **新增** `xk-base-security`（以御品園為基準重構） |
| PII 加密與日誌遮罩 | 未明列（XK-DOC-0071 §4 要求稽核不得洩漏敏資） | 未見 | LM 完整、YPY 缺日誌遮罩 | **新增** `xk-base-pii`（以 LM 為基準重構） |
| 稽核日誌 | 未明列 | 未見 | 兩案皆有 | **新增** `xk-base-audit`（以 YPY 為基準重構） |
| 帳號／角色／權限碼 `p_*` | `xk-upms` | `xk-upms@dev` 僅規劃文件，無程式 | YPY `upms-min` 已成形；LM 內建 | **以 YPY `upms-min` 為骨幹建立** `xk-upms-core`，LM 補 member 區與 session 細節 |
| 組織／多租戶 | `xk-upms`（多租戶隔離基礎） | 無 | 兩案單租戶 | **新增選配** `xk-upms-tenant`，扶青 RMP 首用 |
| 動態選單樹 | `xk-upms` | 無 | YPY 有 `menus` 表；LM 前端寫死 `NAV_ITEMS` | **需重構**：後端選單樹列入 Phase 1 後段 |
| 系統參數／字典 | `xk-adm` | `xk-base@dev` 有字典契約；`xk-adm@dev` 有 `DictionaryProvider` | LM `SystemParam`、YPY `DictItem`／`StoreSetting` | 契約沿用、後端實作新增 `xk-adm-backend` |
| 後台登入與 CRUD 骨架（前端） | `xk-adm` | `@xk-system/admin-starter`（AdminLayout、StandardCrudPage、PermissionGuard、http-client） | 兩案後台皆未採用 | 見第 3 章，前端套件化重構 |
| 業務模組（商品、菜單、訂單、配額、團購…） | 不屬底座 | — | 各自實作 | **保留在專案層**；L2 模板於 Phase 2 評估 |

---

## 3. 前端共用模組拆解（Frontend Shared Packages）

### 3.1 四個前端應用對照

| 應用 | 框架與版本（`package.json` 實測） | 結構重點 | 非空白行 |
| --- | --- | --- | --- |
| LM 前台 `frontend/storefront` | Next.js 16.5.1、React 19.2、Tailwind 4 | `components/ui/`（badge、button、card、drawer、empty-state、field、modal、pagination、price-tag、skeleton、toast）、`lib/api/`（`client.ts`、`errors.ts`）、`lib/design-tokens.ts`（色彩、圓角、字體、WCAG 對比檢查）、`lib/seo.ts` | 6,570（UI／API／Token／SEO 約 883） |
| LM 後台 `frontend/admin` | React 19.2、Vite 7、Vitest | `lib/api/client.ts`（`AdminApiClient`、單飛 Refresh、`ApiError`、`FieldViolation`）、`lib/auth/`（`session.ts` 用 sessionStorage、`auth-context.tsx`、`permissions.ts` 之 `can`／`visibleNav`）、`components/admin-shell.tsx`、`components/ui.tsx`（`DataTable`、`KpiCard`、`AdminDialog`、`PageHeader`、`LoadState`…）、自製 `lib/router.tsx` | 3,986（底座約 1,180） |
| YPY 前台 `frontend/storefront` | Next.js 16.5.1、React 19.2、Tailwind 4 | `api/client.ts`（`credentials: "omit"`）、`api/mock.ts`／`live.ts` 切換、`components/ui.tsx`（Button、Input、Select、Textarea、Price、Alert、Banner、EmptyState、OptimizedImage）、`app/robots.ts`、`sitemap.ts`、`app/liff/` | 2,517（UI／API／SEO 約 273） |
| YPY 後台 `frontend/admin` | React 19.2、Vite 7 | 扁平結構：`api.ts`（`Admin` 類別、記憶體保存 Token、`refreshing ??=` 單飛）、`ui.tsx`（`Sheet`、`Table`、`Badge`、`useResource`、`useSession`） | 2,452（底座約 574） |

> 兩案前台合計 39 個檔案標示 `"use client"`，顯示 App Router 下大量互動元件已在 Client 端，有利於 Client 套件共用。

**共同模式（可抽離）**：
- **API Client**：四欄位回應解析、`ApiError(status, code, message, violations, retryAfter)`、逾時、Bearer 注入、401 時單飛 Refresh 後重試。
- **Auth／Session**：Access／Refresh 到期緩衝（LM 會員 30 秒、YPY 後台 15 秒）、登出與 Refresh 失敗即清除；存放策略不同（LM sessionStorage、YPY 記憶體）。
- **RBAC UI Guard**：以 `p_*` 權限碼決定選單與按鈕（LM `permissions.ts`；`xk-adm@dev` `PermissionGuard`／`use-permission`）。
- **後台骨架**：Layout＋Sidebar＋PageHeader＋表格＋讀取狀態。
- **前台通用頁型**：購物車、結帳、訪客訂單查詢（兩案都有 `orders/lookup`）、政策頁、SEO。

**現況缺口**：
- **i18n 未預留**：兩案僅以 `Intl` 做格式化（`lib/format.ts`），LM 有 `lib/strings.ts` 集中字串，未見 i18n 框架。
- **後台未採 `xk-adm` 骨架**：XK-DOC-0066 規範 shadcn/ui＋Lucide，兩案後台皆未依賴 `lucide-react`，UI 各自手寫。
- **環境變數命名不一**：LM 後台 `vite.config.ts` 以 `envPrefix: ["VITE_", "NEXT_PUBLIC_ADMIN_"]` 在 Vite 中使用 `NEXT_PUBLIC_ADMIN_API_BASE`；YPY 後台用 `VITE_API_MODE`、`VITE_STAGE`。
- **套件管理**：四個應用皆以 npm（`package-lock.json`）各自管理。

### 3.2 建議 `@xk-system/*` 共用套件（內部 `@xk/*` 同義）

> 指派文件提及 `@xk/*`；實證上 `xk-adm@dev` 已使用 `@xk-system/admin-starter`，建議沿用 `@xk-system/*` 以免改名成本，隨 Step 3 契約凍結（第 6 章）確認；本定案版採沿用 `@xk-system/*`。

| # | 套件 | 執行環境 | 內容與來源 | 層級 |
| --- | --- | --- | --- | --- |
| F0 | `@xk-system/tsconfig`、`@xk-system/eslint-config` | 設定 | TS strict、typescript-eslint、Next／Vite 兩種 preset | L1 |
| F1 | `@xk-system/design-tokens` | 共通（無 React） | 色彩／圓角／字體 Token、WCAG AA 對比檢查（LM `design-tokens.ts`）、Tailwind 4 主題 preset；品牌值由 L3 覆寫 | L1 |
| F2 | `@xk-system/api-client` | 共通（無 React、無 DOM 依賴） | `ApiResult<T>`、`ApiError`、`FieldViolation`、逾時、retry-after、`AuthTokenProvider` 介面、單飛 Refresh 協調器（合併 LM 兩個 client 與 YPY `Admin`） | L1 |
| F3 | `@xk-system/auth-session` | Client（`"use client"`） | Session 模型、到期緩衝、可插拔存放策略（memory／sessionStorage）、`AuthProvider`／`useAuth` | L1 |
| F4 | `@xk-system/rbac` | 共通＋Client 元件 | `can()`、`visibleNav()`、`PermissionGuard`；權限碼型別由後端 `p_*` 清單產生 | L1 |
| F5 | `@xk-system/ui` | Client | Button、Field／Input／Select／Textarea／Checkbox、Badge、Modal／Dialog、Drawer、Toast、EmptyState、Skeleton、Pagination、DataTable（以 shadcn/ui＋Lucide 為基底，對齊 XK-DOC-0066） | L1 |
| F6 | `@xk-system/admin-shell` | Client（Vite SPA） | AdminLayout、Sidebar、PageHeader、LoadState、StandardCrudPage、登入頁（承接 `@xk-system/admin-starter`） | L1 |
| F7 | `@xk-system/i18n` | 共通 | 訊息目錄介面、zh-TW 預設、Intl 格式化（金額、日期，來自兩案 `format.ts`）、語系切換 hook（預留，不強制翻譯） | L1（預留） |
| F8 | `@xk-system/storefront-kit` | Next.js | SEO metadata、robots／sitemap 產生器、購物車與訪客訂單查詢頁型 | L2 候選（Phase 2，不屬首批 L1） |

**首批 L1 前端範圍計數（對應決定 1）**：F0（`tsconfig`、`eslint-config` 2 套）＋F1–F7（7 套）＝**9 套 npm 套件**，皆落於 `xk-adm`；F8 屬 L2，待同業第 3 案再抽。

### 3.3 Monorepo 建議

- **工具**：pnpm workspaces＋Turborepo（快取建置與測試）；套件以 TypeScript 原始碼＋`exports` 欄位提供，Next.js 端以 `transpilePackages` 編譯，Vite 端直接引用。
- **位置**：Phase 1 放在 `xk-adm` 倉 `frontend/packages/*`（`xk-adm` 已是公司前端底座且有 `@xk-system/admin-starter`）；專案倉維持獨立，初期以快照鎖定 Commit SHA 引用，跑穩後升為 GitHub Packages 正式發版（決定 2）。
- **遷移**：導入 pnpm 屬工具鏈變更，僅在共用套件倉與新案採用；既有專案不強制改套件管理器。

### 3.4 Next.js（SSR／App Router）與 React／Vite（SPA）相容邊界

| 規則 | 說明 |
| --- | --- |
| 伺服器安全套件 | `design-tokens`、`api-client` 核心、`i18n` 格式化函式**不得** import React、`window`、`document`、Storage，可在 Server Component 使用 |
| Client 套件 | `auth-session`、`rbac` 元件、`ui`、`admin-shell` 入口檔頂端標示 `"use client"`；Storage 存取一律以 `typeof window` 防護（沿用 LM `session.ts` 寫法） |
| 環境變數隔離 | 套件內**不讀** `process.env` 或 `import.meta.env`；由應用層讀取後以參數注入（例如 `createApiClient({ baseUrl })`）。命名：Next 用 `NEXT_PUBLIC_*`、Vite 用 `VITE_*`（建議收斂 LM 後台的 `NEXT_PUBLIC_ADMIN_` 前綴） |
| 憑證傳遞 | 共用 client 預設 `credentials: "omit"`（YPY 作法），Token 一律經 `AuthTokenProvider` 注入，不寫入 Cookie／localStorage |
| 路由 | 套件不綁定 Next Router 或自製 Router；以 `navigate`／`Link` 介面注入（LM 後台自製 `router.tsx` 可保留於專案層） |
| 型別契約 | 由後端 OpenAPI（LM 已有 `OpenApiContractTest`／`OpenApiGenerator`）產生型別，作為前後端契約來源 |

```mermaid
flowchart BT
  CFG["@xk-system/tsconfig + eslint-config"]
  TOK["@xk-system/design-tokens"]
  API["@xk-system/api-client"]
  I18N["@xk-system/i18n"]
  AUTH["@xk-system/auth-session"]
  RBAC["@xk-system/rbac"]
  UI["@xk-system/ui"]
  SHELL["@xk-system/admin-shell"]
  SK["@xk-system/storefront-kit（Phase 2）"]
  ADMINAPP["專案後台（Vite SPA）"]
  SHOPAPP["專案前台（Next.js）"]
  TOK --> CFG
  API --> CFG
  I18N --> CFG
  AUTH --> API
  RBAC --> AUTH
  UI --> TOK
  UI --> I18N
  SHELL --> UI
  SHELL --> RBAC
  SK --> UI
  SK --> API
  ADMINAPP --> SHELL
  SHOPAPP --> SK
  SHOPAPP --> UI
```

---

## 4. 公司化產品規劃（3-Layer Productization）

### 4.1 三層定義

| 層級 | 定義 | 後端 | 前端 | 變更節奏 | 負責 |
| --- | --- | --- | --- | --- | --- |
| **L1 公司底座共用層** | 所有專案必用之技術底座，零業務規則、零客戶名稱 | B0–B9＋B11（B10 條件式）、`xk-ops-template` | F0–F7 | 慢、SemVer、需架構＋品保資安雙覆核 | 系統架構部設計；工程開發部實作；品保與資安部獨立覆核 |
| **L2 行業垂直產品模板** | 同業共通流程與資料模型，參數化而非寫死 | **精品／品牌電商模板**（抽象自 LM：商品＋變體＋尺寸表、庫存異動、預購批次、結帳群組、拆單出貨、匯款回報、退款、訂單狀態歷程）；**餐飲訂餐／團膳模板**（抽象自 YPY：菜單＋選項群組、每日配額與異動、訂單定價器、團購單與保留釋放、廚房備料單、營運報表） | F8 storefront-kit；後台業務頁型 | 中，跟著第三個同業案驗證 | 系統架構部定邊界；工程開發部實作 |
| **L3 客戶客製層** | 單一客戶獨有 | 專屬商業規則（如 LM `ShippingRules`、YPY `OrderingPolicy`／營業時間）、金流／物流／外部串接（如 YPY LINE LIFF 路由與通知 Provider 實作） | 品牌視覺 Token 覆寫、文案、頁面組合 | 快，隨客戶需求 | 專案團隊 |

```mermaid
flowchart TB
  subgraph L3["L3 客戶客製層"]
    C1["品牌視覺／文案"]
    C2["專屬商業規則"]
    C3["金流・物流・LINE 等外部串接"]
  end
  subgraph L2["L2 行業垂直產品模板"]
    T1["精品／品牌電商模板（自 Little Me 抽象）"]
    T2["餐飲訂餐／團膳模板（自御品園抽象）"]
  end
  subgraph L1["L1 公司底座共用層"]
    K1["xk-base（契約・Web・持久化・TLS・安全・PII・稽核）"]
    K2["xk-upms（身分・JWT・RBAC・選配多租戶）"]
    K3["xk-adm（後台骨架・參數字典）"]
    K4["@xk-system/* 前端套件"]
    K5["Ops 範本（Docker・Preflight・SBOM）"]
  end
  L3 --> L2 --> L1
```

> 註：L1 與 L2 之間的「訂單狀態歷程、訪客訂單查詢、營業設定」在兩案都有類似概念，但領域語意不同（電商出貨 vs 餐飲取餐），**暫不升為 L1**，待第三案驗證。

### 4.2 分期抽離路線圖（定案版）

| 階段 | 目標 | 主要交付 | 出場條件 |
| --- | --- | --- | --- |
| **Phase 0：決策凍結**（已完成） | 把兩案已驗證的共同做法與董事長 5/5 拍板寫成公司標準 | 本規劃書定案版（`XK-DOC-0074`）、正式 ADR（`XK-DEC-0012`） | 董事長核准並以標準雙父節點 `--merge` 合入 `main`（候選，尚未生效） |
| **Phase 1：L1 抽離與首案驗證**（與扶青 RMP 同步） | 扶青 RMP 作為第 3 案，實戰驗證並同步抽出 L1 | 第 6 章 Step 1–5：`xk-base` 8 模組、`xk-upms` 3 模組、前端 9 套件、`xk-ops-template`；先以快照鎖 SHA，再升版 GitHub Packages＋BOM／npm | RMP Phase 1 實戰驗證通過；SM-005 驗證通過；L1 一個完整發佈週期無重大回歸 |
| **Phase 2：L2 模板與舊案漸進替換** | 同業第 3 案出現時抽 L2；舊案遇變更時逐模組替換 | 電商／餐飲模板（僅抽已在兩案以上重複者）、F8、`xk-notify`（若第三案需要）；LM／YPY 逐模組替換（決定 4） | 第 3 個電商或餐飲案立項；舊案替換經個案核准與回歸 |

```mermaid
flowchart LR
  P0["Phase 0<br/>決策凍結<br/>（本定案）"] --> P1["Phase 1<br/>L1 抽離＋扶青 RMP 驗證<br/>（Step 1–5）"] --> P2["Phase 2<br/>L2 模板（等同業第 3 案）<br/>＋舊案漸進替換"]
```

### 4.3 導入時機策略（新案優先、舊案漸進替換）

1. **新案優先**：扶青 RMP 為首個「從 L1 起盤」的消費者；Step 5 完成並穩定後，所有新 `xk-app-*` 必須從 L1 起盤（符合 XK-DOC-0066「共用底座優先」紅線）。在 L1 穩定前，RMP 以快照鎖 SHA 引用。
2. **舊案不刻意重構（決定 4）**：Little Me、御品園不做專案式全面重構；僅在下列情況，逐模組替換為 L1：
   - 二期變更需求觸及該模組；
   - 資安修補（例如 JDBC 漏洞、JWT 驗證問題）需要同步修正；
   - 升版（Spring Boot 次版本、依賴大版本）時順帶切換。
3. **替換單位**：一次只換一個模組（例如先換 `xk-base-datasource-tls`），以既有整合測試（LM `DatabaseTlsTest`、YPY `DatabaseHostnameVerifierTest` 等）作為回歸防線；替換規則詳見 XK-DEC-0012 §六。
4. **成本口徑**：依 DEC-2026-1211-02，骨架通用化回填成本由公司吸收、認列研發資產並獨立記帳，不轉嫁客戶。

### 4.4 ROI 評估

**量化（以實測行數推估，須於扶青 RMP 實測校正）**：

| 指標 | 實測基準 | 預期效益 |
| --- | --- | --- |
| 後端底座自建量 | LM 約 2,255 行、YPY 約 2,391 行（占後端 22–28%） | 新案後端約 2,000 行以上改為引用，**預估後端自建量減少約 20–25%** |
| 後台前端底座自建量 | LM 約 1,180 行、YPY 約 574 行（占後台 23–30%） | 新案後台骨架改用 `admin-shell`＋`ui`，**預估後台自建量減少約 25%** |
| 安全測試資產 | LM 有 `DatabaseTlsTest`、`JwtKeyConfigTest`、`SecurityHeadersAndLogMaskingTest`、`CrossLayerIsolationTest` 等；YPY 有 `ClientIpResolverTest`、`JwtKeyFailFastTest`、`AppendOnlyTriggerTest` 等 | 隨模組帶走，新案不需重寫同類測試 |
| 資安修補半徑 | 目前同一弱點需在每個專案各修一次 | L1 修一次、各案升版即可 |

**定性**：交付一致性提高（同一套安全預設）、審查負擔下降（品保與資安部只需深審 L1 一次）、新案啟動更快、技術資產可累積為公司研發資產。

### 4.5 風險與控管

| 風險 | 說明 | 控管 |
| --- | --- | --- |
| 為共用而共用 | 違反三振法則、過早抽象拖慢交付 | L1 只收「兩案已同構＋安全必要」項目（三振法則破例界線見 XK-DEC-0012 §五）；L2 等第三個同業案 |
| 單點耦合 | L1 一個缺陷影響全部專案 | SemVer、BOM 固定版本、正式環境禁 SNAPSHOT（XK-DOC-0071 §3）、相容矩陣、雙覆核 |
| 版本拖累 | Spring Boot 升級被 L1 綁住 | L1 與 Spring Boot 次版本同步發佈；專案保留延後升版權（如隆通驗收期例外） |
| 契約破壞 | 錯誤碼或回應格式變更造成前端壞掉 | Step 1 先凍結契約（語意字串碼，決定 3）；以 OpenAPI＋前端契約測試（LM `check-frontend-contract.mjs`）把關 |
| 發佈基礎設施成本 | 私有 Registry 權限與額度 | 依 SM-005 驗證後才啟用（決定 2）；未驗證前採原始碼快照＋SHA 鎖定 |
| 舊案回歸 | 回填造成已驗收功能退化 | 漸進替換、單模組、個案核准（SM-010） |
| 資安合規 | 共用模組誤含客戶資訊或憑證 | 共用模組零客戶名稱、零憑證、展示只用合成資料；gitleaks 與 SBOM／OSV 納入 L1 CI |

---

## 5. 2026-12-13 董事長 5/5 拍板定案紀錄

> 原「待拍板討論題」已全數定案；各方案利弊保留於 [XK-DEC-0012](../10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md) 之「取捨與後果」。**拍板人**：董事長 陳祿元（2026-12-13，經 XK SYSTEM 總經理轉達）。

| # | 議題 | 定案方案 | 定案內容 | 與架構部推薦 |
| --- | --- | --- | --- | --- |
| 1 | L1／L2 抽離時機 | **B** | 以扶青 RMP（`XKS-2026-0008`）為第 3 案實戰驗證，同步抽出 L1（`xk-base` 8 模組、`xk-upms` 3 模組、`xk-adm` 前端 9 套件＋`xk-ops-template`）；L2 等同業第 3 案再抽 | 一致 |
| 2 | 套件發佈模式 | **C** | 初期原始碼快照鎖定 Commit SHA 快速驗證；待驗證跑穩（如 SM-005 通過）後升級 GitHub Packages＋Maven BOM／npm 正式發版 | 一致 |
| 3 | 統一錯誤碼 | **B** | 全公司統一採語意字串碼（如 `AUTH_TOKEN_EXPIRED`），取代 `xk-base` 現行數字碼 | 一致 |
| 4 | 舊案回填策略 | **B** | Little Me（`XKS-2026-0002`）與御品園便當（`XKS-2026-0003`）不刻意全面重構；遇二期變更、資安修補或升版時逐模組漸進替換 | 一致 |
| 5 | 多租戶預設 | **A** | `xk-upms` 維持預設單租戶；SaaS 多租戶專案掛載選配 `xk-upms-tenant` 即啟用 PostgreSQL `FORCE ROW LEVEL SECURITY` | 一致 |

**對本規劃書各章的連動更新**：第 0 章結論、第 2.3／2.5 節（模組清單與對位表，錯誤碼列已更新）、第 3.2／3.3 節（前端 9 套件範圍與發佈方式）、第 4.1–4.3 節（路線圖與回填策略）均已與上述 5 項一致；原草案之 Phase 0「ADR-001～006」改由單一正式 ADR XK-DEC-0012 承載。

**各項定案之實務界定（架構部設計）**：
1. **決定 1**：「9 套前端套件」＝ F0 的 `tsconfig`／`eslint-config`（2 套）＋F1–F7（7 套）；F8 `storefront-kit` 屬 L2。B10 `xk-adm-backend` 為條件式，不在首批。
2. **決定 2**：快照採「整包同步、不准局部修改」，每次同步記錄來源倉、Commit SHA 與 Tree Hash；升版條件見 XK-DEC-0012 §三決定 2。
3. **決定 3**：通用碼維持現行單詞（`UNAUTHORIZED`、`VALIDATION_FAILED`…），領域碼採 `<領域>_<原因>`（大寫底線），發佈後不得改名或重用；四欄位回應結構不變。
4. **決定 4**：回填觸發、單位與回歸門檻見 XK-DEC-0012 §六。
5. **決定 5**：`xk-upms-tenant` 啟用即強制 `FORCE ROW LEVEL SECURITY`、應用帳號非表擁有者且無 `BYPASSRLS`、附跨租戶洩漏測試套件。

---

## 6. 扶青 RMP（`XKS-2026-0008`）導入 L1 底座之開倉與落地順序建議

### 6.0 前提與守則

- **依據**：決定 1（RMP 為第 3 案，同步抽出 L1）、決定 2（先快照鎖 SHA，後升版）、決定 5（RMP 掛 `xk-upms-tenant`）。RMP Stage 3 規格書草稿（PR #89，撰寫時尚未合併）之 DB TLS 與 17 項 RLS 測試矩陣為驗證基準。
- **N-5 零舊碼鐵律**：`xk-app-rmp` 為**從零建立之私有新倉**（非 fork、非 template、非 mirror），嚴禁複製或引用任何舊 Rotaract／RMP 倉的程式碼、帳密或資料。L1 抽離來源**僅限** Little Me 與御品園兩個已完成 Stage 4 的公司專案之底座類程式，且**排除** [XK-DOC-0072](shared-module-inventory.md) 盤點中列為「範圍授權參考」的舊 Rotaract 倉（`xk-app-rotaract`）。
- **跨案複製必清邊界**：自兩案抽離時須清除客戶名稱、品牌、聯絡方式與業務硬編碼（XK-DOC-0008 紅線 7；XK-DOC-0066 檢查清單）。
- **零憑證／零個資**：快照與範本不得含真實憑證、金鑰、連線字串實值（XK-DOC-0023 方案 B）。
- **分工**：架構部定義契約與 ADR，不代寫業務全碼、不代拆卡、不自審；工程開發部實作與 PR；品保與資安部獨立覆核（首行格式 `Reviewer: …｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`）；總經理控制開倉、派工與合入節奏；維運商務部落地 `xk-ops-template` 與部署。

### 6.1 依賴順序總覽

```mermaid
flowchart LR
  S0["前置<br/>本 PR 合入＋RMP D-01～D-28 拍板"] --> S1["Step 1<br/>xk-base L1 骨架<br/>語意碼／TLS／Security／PII／Audit"]
  S1 --> S2["Step 2<br/>xk-upms core／starter<br/>＋選配 tenant（FORCE RLS）"]
  S1 --> S3["Step 3<br/>xk-adm 前端 9 套件<br/>pnpm＋Turborepo"]
  S2 -. "p_* 權限契約凍結" .-> S3
  S2 --> S4["Step 4<br/>開立 xk-app-rmp（私有、零舊碼）<br/>導入 L1 快照 SHA＋ops-template"]
  S3 --> S4
  S4 --> S5["Step 5<br/>RMP Phase 1 驗證通過<br/>升版 GitHub Packages＋BOM"]
```

Step 3 僅需 Step 1 的回應／錯誤碼契約與 Step 2 的權限碼契約**凍結**即可啟動，不必等 Step 2 完整實作；Step 4 必須等 Step 1–3 的快照 SHA 皆產出。

### 6.2 分步建議

| Step | 內容 | 前置授權 | 驗證門檻（出口條件） | 部門介面 |
| --- | --- | --- | --- | --- |
| **前置** | 本規劃書與 XK-DEC-0012 合入 `main`；RMP Stage 3 之 D-01～D-28 由董事長一次拍板，其中 **D-11（共用模組引用策略）須由「預設自建」改為「引入 L1 快照」**、D-12（倉名 `xk-app-rmp`、Private）；Stage 3 規格書於 PR #89 合併後以後續 PR 對齊 | 董事長核准（`CHAIRMAN-APPROVED <SHA>`）；總經理以 `--merge` 合入，AI 不自行合併 | 文件索引與編號無衝突；RMP Stage 3 與本章無矛盾（尤其 JWT 演算法，見第 7 章待核示項 2） | 總經理：控制合入與排程；架構部：提出修訂；品保資安：覆核 |
| **Step 1** | **`xk-base` L1 骨架**：`xk-bom`、`-contract`（含語意字串 `ErrorCode`）、`-web`、`-persistence`、`-datasource-tls`、`-security`、`-pii`、`-audit` 共 8 個 artifact，於 `xk-base` 倉 `dev` 以 C 級 PR 逐步建置；產出可鎖版之快照（Commit SHA＋Tree Hash）。對應 SM-003 | 總經理派工；各 PR 依 XK-DOC-0046 進 `dev`（一般 DEV 持續授權範圍）；不購買資源 | ① 依賴方向架構測試（ArchUnit 或同等）綠燈、無空模組；② 語意碼契約測試（兩案現行字串碼全數涵蓋）；③ DB TLS Fail-Closed 測試（沿用兩案 `DatabaseTlsTest`／`DatabaseHostnameVerifierTest` 之案例；RSA／ECDSA 通過、Ed25519 被拒）；④ PII 與日誌遮罩測試、Audit append-only 觸發測試；⑤ gitleaks／SBOM／OSV 乾淨；⑥ 品保與資安部獨立覆核 PASS | 架構部：契約與 ADR；工程部：實作；品保資安：覆核；總經理：放行快照 |
| **Step 2** | **`xk-upms`**：以御品園 `upms-min` 為骨幹抽出 `xk-upms-core`／`xk-upms-starter`，補 Little Me 的 member 區與 session 細節；另建選配 `xk-upms-tenant`（`tenant_id` 規約、`FORCE ROW LEVEL SECURITY` 範本、跨租戶洩漏測試套件）。對應 SM-004、SM-006 | Step 1 出口通過；總經理派工；`xk-upms` 倉 `dev` PR | ① **PostgreSQL 17.x 試點環境 TLS 實測**（`sslmode=verify-full`、`channelBinding=require`、RSA／ECDSA 憑證、禁 Ed25519、`hostssl`＋SCRAM）取得證據；② **17 項 RLS 測試矩陣全數通過**（含應用帳號非擁有者、無 `BYPASSRLS`、未帶 `app.tenant_id` 時預設拒絕、跨租戶／IDOR 洩漏）；③ 兩案 Session 撤銷與 Refresh 重放測試遷移後通過；④ 單租戶預設情境（不掛 tenant）回歸通過；⑤ 品保資安獨立覆核 PASS | 架構部：UPMS Schema 標準與 tenant 契約；工程部：實作；品保資安：覆核（RLS 重點） |
| **Step 3** | **`xk-adm` 前端骨架**：於 `xk-adm` 倉建立 pnpm＋Turborepo `@xk-system/*` 9 套件（`tsconfig`、`eslint-config`、`design-tokens`、`api-client`、`auth-session`、`rbac`、`ui`、`admin-shell`、`i18n`），以 TypeScript 原始碼＋`exports` 提供。對應 SM-008、SM-009 | Step 1 錯誤碼契約與 Step 2 `p_*` 權限契約凍結；導入 pnpm 僅限共用套件倉與新案（既有專案不強制） | ① Next.js 16（Server Component 可用之 server-safe 套件）與 Vite 7 兩種宿主範例皆可建置；② server-safe 套件無 `window／document／Storage／process.env` 依賴（lint 檢查）；③ 前後端契約測試以語意碼為準；④ 設計 Token 通過 WCAG AA 對比檢查；⑤ 品保資安覆核 PASS | 架構部：相容邊界與套件契約；工程部：實作；品保資安：覆核 |
| **Step 4** | **開立 `xk-app-rmp` 私有新倉**（嚴守 N-5）並導入 L1：以快照方式引入 Step 1–3 產出之**鎖定 SHA** 清單與 `xk-ops-template`（Dockerfile、`compose.release`、gateway、preflight、release 檢查、SBOM／OSV、gitleaks） | **董事長核准開倉**（含倉名與 Private）；**總經理控制開倉與初始 commit**；Stage 3 規格書已定案且 D-01～D-28 拍板 | ① 新倉以空白初始化，首個 commit 僅含骨架與 README／AGENTS；② 快照目錄與來源 SHA／Tree Hash 一致（整包同步檢查）；③ 依賴方向架構測試綠燈；④ gitleaks 零命中、無舊倉內容；⑤ preflight 於 UAT 前通過；⑥ 品保資安覆核 PASS | 總經理：開倉與合入；工程部：導入與業務開發；維運商務部：範本落地與部署；架構部：快照清單與契約；品保資安：覆核 |
| **Step 5** | **升版 GitHub Packages＋BOM／npm 正式發版**，RMP 由快照切換為版本依賴 | **RMP Phase 1 實戰驗證通過**；**SM-005 驗證通過**（權限、額度、免費方案可行性；不購買付費資源）；董事長核准啟用 Registry 並授權 release 發版（依 XK-DOC-0046） | ① 正式版採 SemVer 與不可變版本、BOM 固定、正式環境禁 SNAPSHOT／動態版本；② 發版 CI 通過（單元、整合、架構、相容性、安全、遷移）；③ 切換後 RMP 全測試與 17 項 RLS 回歸通過；④ CHANGELOG、整合指南、相容矩陣齊備；⑤ 品保資安覆核 PASS | 架構部：版本與相容策略；工程部：發版與切換；品保資安：覆核；總經理：發版授權與時程 |

### 6.3 驗證門檻與停損

- **快照紀律（Step 1–4）**：快照只准「整包同步」，禁止在 RMP 倉內局部修改 L1 程式；缺陷一律回 L1 倉修正後重新同步新 SHA。
- **停損**：任一步驟出口條件未通過，不得進入下一步；若 L1 缺陷造成 RMP 連續兩次 GATE 退回或出現高風險（HIGH 以上）資安缺陷，凍結後續抽離並回報總經理與董事長，RMP 以現有快照繼續、不擴大 L1 範圍。
- **誠實證據**：未實際執行並留存證據之項目（TLS 實測、17 項 RLS）不得標記為通過。

---

## 7. 後續連動修訂與待核示項

### 7.1 需另案修訂之既有文件（B 級 `doc/*` PR，非本 PR 範圍）

| 文件 | 需修訂內容 | 依據 |
| --- | --- | --- |
| XK-DOC-0040（`api-and-data.md`） | 錯誤碼段落由 `E04xx／E05xx` 數字碼改為語意字串碼規則與範例 | 決定 3 |
| XK-DOC-0066（`shared-modules.md`） | §1 `xk-base` 錯誤碼描述；三振法則補列 L1 破例界線；§「不預設架設私有 Registry」補列 SM-005 後升級條件 | 決定 1、2、3 |
| XK-DOC-0071（`shared-module-development-standard.md`） | §3 發佈（快照→GitHub Packages 條件）與「RC 先由 LeadFlow 驗證」改由 RMP 首驗 | 決定 1、2 |
| XK-DOC-0069（`shared-module-roadmap.md`） | SM-003～010 與第 6 章 Step 對應、狀態更新；SM-007／SM-010 順序 | 決定 1、4 |
| XK-DOC-0072（`shared-module-inventory.md`） | 補入 LM `de55f52`、YPY `d625127` 與三骨架倉 `dev` 證據；排除舊 Rotaract 倉參考 | 第 1 章、N-5 |
| RMP Stage 3 規格書（PR #89 合併後） | D-11 改為引入 L1 快照；JWT／Refresh 策略與 L1 對齊 | 第 6 章前置 |

### 7.2 待核示項（需總經理或董事長確認）

1. **XK-DEC-0008「LeadFlow 為首個整合驗證產品」**與本定案「RMP 為 L1 首驗」之順序關係，需確認是否調整 SM-007 或並行。
2. **JWT／Refresh 策略差異**：RMP Stage 3 草稿採 ES256＋HttpOnly Cookie 傳遞 Refresh Token；兩案 L1 基線為 RS256＋Bearer／不透明 Refresh。架構部建議 `xk-upms-core` 以「簽章演算法可插拔、Refresh 傳遞策略可配置」設計吸收，最終預設值於 Step 2 契約凍結時由架構部提出、董事長確認。
3. **兩案底座複用之合約與智慧財產條款**：自客戶專案抽離底座程式前，需由總經理確認各案合約允許公司複用通用底座（DEC-2026-1211-02 已定成本口徑，非授權條款確認）。
4. **B10 `xk-adm-backend`** 是否隨 RMP 啟動，待 RMP 需求確認後另行請示。
5. **兩項附帶資安觀察**（已建議轉品保與資安部評估，本部不改專案碼）：Little Me `ClientIpResolver` 僅讀 `getRemoteAddr()`（反向代理環境之限流風險）；御品園尚未見 `logback-spring.xml` 日誌遮罩轉換器。

---

## 附錄 A：主要實證檔案索引

- LM 後端：`backend/src/main/java/com/xk/littleme/{security,security/pii,security/throttle,common/api,common/domain,common/logging,upms,adminsupport}/`、`backend/src/main/resources/{application.yml,logback-spring.xml,db/migration/V1–V7}`
- YPY 後端：`backend/app/src/main/java/com/xk/yupinyuan/{security,common/api,common/persistence,common/pii,common/ratelimit,upms,audit,health}/`、`backend/base-min/.../com/xk/base/api/ApiResult.java`、`backend/upms-min/.../com/xk/upms/{jwt,password,rbac,throttle,token}/`
- LM 基礎設施：`infrastructure/deployment/preflight.sh`、`infrastructure/security/*`、`tests/e2e/contract/check-frontend-contract.mjs`
- YPY 基礎設施：`infrastructure/{Dockerfile,compose.release.yaml,docker-compose.yml,gateway.conf,check-release.py}`
- 前端：LM `frontend/storefront/src/{components/ui,lib/api,lib/design-tokens.ts}`、`frontend/admin/src/{lib/api,lib/auth,components}`；YPY `frontend/storefront/src/{api,components/ui.tsx}`、`frontend/admin/src/{api.ts,ui.tsx}`
- 骨架倉：`xk-base@dev` `backend/src/main/java/com/xk/base/{contract,error,exception,web}`；`xk-adm@dev` `frontend/src/{components,features/auth,features/dictionary,lib/http-client.ts}`

## 附錄 B：零敏資自檢

本文件已以正則與人工複檢：零真實個資、零憑證／密碼／Token／API Key、零金額類商務敏感資料、零特定雇主或客戶敏感名稱、零禁用工具字眼、零簡體異體字。檢查結果：**0 命中**（自檢命令與結果見 PR 說明）。
