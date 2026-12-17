---
id: XK-DOC-0074
kind: document
title: 共用模組拆解與公司化產品規劃（定案版）
status: 已生效
version: "1.3"
source: "XK 系統架構部 2026-12-13 草案（Stage 4 專案前後端共用模組拆解）；董事長 2026-12-13 5/5 關鍵取捨拍板（經 XK SYSTEM 總經理轉達）"
decision:
  - XK-DEC-0012
  - XK-DEC-0008
  - XK-DEC-0013
  - XK-DEC-0014
related:
  - XK-DOC-0078
  - XK-DOC-0079
  - XK-DOC-0080
  - XK-DOC-0066
  - XK-DOC-0071
  - XK-DOC-0072
  - XK-DOC-0069
  - XK-DOC-0045
  - XK-DOC-0040
  - XK-DOC-0023
revision_status: pending
management_decision_status: "2026-12-14 Q1=A／Q2=A／Q3=A／Q4=A 已確認；非最終Head合併核准"
recorded_at: "2026-12-13T11:23:27+08:00"
visibility: internal
indexable: true
approved_on: "2026-12-13"
approval_evidence: "董事長 2026-12-13 5/5 拍板；[PR #90 CHAIRMAN-APPROVED 6df458d](https://github.com/xk2022/xplore-kaleidoscope/pull/90#issuecomment-7665203537)"
---

# 共用模組拆解與公司化產品規劃（定案版）

> **狀態：已生效**｜核准日：2026-12-13｜證據：董事長 2026-12-13 5/5 拍板；[PR #90 CHAIRMAN-APPROVED 6df458d](https://github.com/xk2022/xplore-kaleidoscope/pull/90#issuecomment-7665203537)

> **本次管理確認與發布界線（2026-12-14）**：董事長Q1＝A核准Foundation → Module → Product；Q2＝A核准長期Core／Identity／Admin／Storefront／Integration／Testing六大Foundation、現階段維持三核心Repo，全面改名另案；Q3＝A核准139項能力唯一由DOC0080管理；Q4＝A核准協調PR #104／#103／brain #32、保留有效成果且不重複建設。上述是戰略內容及候選協調授權，**不是最終Head SHA合併核准，不含工程、改名或發布操作**。本輪只做文件與架構安全覆核、候選整合及遠端保存，不自行合併任何公司main，新增現金支出NT$0。
>
> **歷史／當前閱讀界線**：本整合候選以PR #103固定Head的§0～7、§9～10為有效內容基底，保留原始分析、工程設計、估算、失敗與缺證；歷史「本次」「本PR」「Phase」「已完成」按原記錄日期解讀，不視為本輪執行結果。§8已依Q3遷出逐項資料，§11承接PR #104長期架構與命名遷移規劃。原管理決策、未解契約／來源／安全hold與工程停止點未因整合解除；正式覆核與精確SHA核准狀態依本輪最終驗收紀錄，不沿用舊Head評論。

> **V2.0 修訂候選**（`XKS-2026-0009`）：依 [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md) 記錄本次 B／A／A／B；本 PR 合併、遠端讀回及生效條件確認前，新條文不作工程執行依據。

> **本次適用界線**（原Master首輪，另見本輪擴充附錄）：下文保留 2026-12-13 歷史規劃及當時 Phase／Step 名稱。本次 Phase 0～6 依 DEC-0013 與 DOC-0071；只用既有 BASE／UPMS／ADM 三庫，不開庫、不搬產品碼。既有有效三庫能力須盤點保留，全面重構非刪除重寫。L1 可先完成隔離工程與本機驗收，產品導入、xk-ops-template、SM-005遠端發布及RMP實戰另案。§7.1 原待修 DOC0040／0066／0071／0069 在本次候選修訂，未合併前不得稱已生效；LeadFlow／RMP先後仍依§7.2第1項待核示，不以該表「改由RMP首驗」自行取消LeadFlow。

> **DEC-0012 生效證據**：PR #90 已核准並實際合併，但 publication_status 仍 candidate，歷史 QA／Security 與讀回時刻缺證；本次只如實登記（見 DOC0072 Phase0），不追認其Gate，也不將本文件自動改為 effective。

> **文件性質**：首席軟體架構師（Chief Software Architect）規劃書**定案版**，已納入董事長 2026-12-13 的 5/5 拍板（第 5 章）；決策依據與取捨詳見正式 ADR [XK-DEC-0012](../10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md)。
> **撰寫單位**：XK 系統架構部｜**定案日期**：2026-12-13（Asia/Taipei）｜**起草時狀態**：候選（其後經 PR #90 核准合併生效，見檔首狀態列）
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
| **Step 1** | **`xk-base` L1 骨架**：`xk-bom`、`-contract`（含語意字串 `ErrorCode`）、`-web`、`-persistence`、`-datasource-tls`、`-security`、`-pii`、`-audit` 共 8 個 artifact，於 `xk-base` 倉 `dev` 以 C 級 PR 逐步建置；產出可鎖版之快照（Commit SHA＋Tree Hash）。對應 SM-003 | 總經理派工；各 PR 依 XK-DOC-0046 進 `dev`（由工程開發部合併，XK-DOC-0046 §2.1）；不購買資源 | ① 依賴方向架構測試（ArchUnit 或同等）綠燈、無空模組；② 語意碼契約測試（兩案現行字串碼全數涵蓋）；③ DB TLS Fail-Closed 測試（沿用兩案 `DatabaseTlsTest`／`DatabaseHostnameVerifierTest` 之案例；RSA／ECDSA 通過、Ed25519 被拒）；④ PII 與日誌遮罩測試、Audit append-only 觸發測試；⑤ gitleaks／SBOM／OSV 乾淨；⑥ 品保與資安部獨立覆核 PASS | 架構部：契約與 ADR；工程部：實作；品保資安：覆核；總經理：放行快照 |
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

## 8. Capability Catalog 權威責任遷移（2026-12-14 管理決策 Q3＝A）

董事長已核准 **139 項 Capability 統一由 [Shared Capability Catalog（XK-DOC-0080）](shared-capability-catalog.md) 管理**。本文件只保留底座／產品化設計、Master 工程關係、獨立治理條文與必要摘要；不再維護完整能力索引、逐項原始 JSON 或第二份機器可讀目錄。原 SFC-0001～0138 與148具名歷史映射完整遷入同一 Catalog，CRM 為 SFC-0139，原 ID 不重編不重用。Catalog 是技術資產管理目錄，不是139項立即開發工單。

原完整資料固定保留於 [PR #103 Head 70b5800 的 DOC0074 §8](https://github.com/xk2022/xplore-kaleidoscope/blob/70b580090ef21a49b9b569c19afd51f67e3cc9a0/06_engineering/shared-modules-product-plan.md#8-shared-capability-catalog唯一能力資料權威候選)，作歷史唯讀來源，不再當本候選另一個可編輯權威。原 `SHARED_CAPABILITY_CATALOG_BEGIN/END` 資料區、§8.1全量表、§8.2衍生覆蓋數與§8.3 canonical JSON 在本整合候選移出；資料欄位／alias／證據／成熟度與數值驗收由DOC0080負責，不刪除原固定Commit。

權威責任分工維持：DOC0066定頂層責任／ADMIN上限，DOC0071定工程驗收規則，DOC0072存固定來源實證，DOC0069存同一Master任務與停止點，DOC0080存逐項能力管理資料。本章遷出不刪除其他章具有獨立規範責任的8／3／9範圍、契約／相容／資料隔離與停損條文，也不將資料權威遷移擴成新工程授權。

名稱相同不必然責任相同；跨後端／前端／在地化仍以adapter或子責任表示，資料授權、租戶及分發邊界須獨立驗。生命週期、三振證據、工程授權與封裝候選分開判定；Owner或落點待決不能自行建庫，也不把Notify／OSS／Report／Import／Workflow為湊數塞入BASE。全量規劃不擴DEC0012限縮例外、不新增Artifact／Repo／第三方依賴、不補認Build／安全／穩定發布。

PR #104本整合候選一併承接原PR #103有效治理／工程文件及ADR0013之Catalog引用責任；PR #103本身尚未合併、分支不改不關。腦庫PR #32仍未取得有效外部整合基線，現階段只保留其固定歷史來源與最小引用候選，不因本章擅自推送；腦庫更新是否為發布必要依賴依實際責任判定，不預設三PR必須全數合併。

## 9. 三庫最終架構候選與能力遷移界線

本節是送董事長審閱的V2架構候選，仍非已實作或已穩定聲明；完整驗收契約以DOC0071為唯一工程規範。實際dev與封存／未合併工程的SHA／Tree和保留矩陣見DOC0072。本輪必要只讀盤點不能代替未執行的Build、相容或產品UAT。

| Repo | 固定目標封裝 | 依賴與隔離 | 遷移判定 |
| --- | --- | --- | --- |
| BASE | com.xk；xk-bom、contract、web、persistence、datasource-tls、security、pii、audit | Contract純Java；BOM僅版本管理、不runtime；框架功能可選Auto-configuration、公開API／SPI分離；無產品反向依賴 | 同時保留當前Contract與legacy有效來源，不能因新dev有測試就刪舊契約；其餘空殼不算功能完成，新增候選不增加artifact |
| UPMS | com.xk；core、starter、tenant（選配） | core依base-contract與公開SPI；starter裝配合法實作；單租戶預設，tenant選用／FORCE RLS；不依ADM、不部署SSO服務 | dev文件樹不等於無能力；有效未合併線與隔離PoC逐一保留、比較與遷移。Group／Department若只有規劃不能新增未確認功能 |
| ADM | frontend/packages原九個@xk-system/*；apps/playground | npm Workspaces；server-safe與browser-only入口；api-client／tokens可獨立消費，React宿主依賴合理peer；playground合成隔離不部署 | 既有登入／Session／RBAC／CRUD／Layout／Dictionary逐項保留；app打包≠library封裝；字典服務待契約者不虛構後端 |

```mermaid
flowchart LR
  BW[base-web] --> BC[base-contract / pure Java]
  BP[base-persistence] --> BC
  BS[base-security] --> BC
  BT[base-datasource-tls] --> BC
  BPI[base-pii] --> BC
  BA[base-audit] --> BC
  UC[upms-core / API SPI] --> BC
  US[upms-starter / assembly] --> UC
  UT[upms-tenant / opt-in] --> UC
  US -. optional base adapters .-> BS
  US -. optional TLS adapter .-> BT
  UT -. persistence SPI .-> BP
  SH[admin-shell] --> UI[ui]
  UI --> DT[design-tokens]
  SH --> RB[rbac]
  SH --> I18[i18n]
  SH --> AS[auth-session]
  AS --> API[api-client]
  PG[isolated playground] --> SH
```

箭頭表示候選依賴方向，實際圖需工程解析驗證，不能當現況。跨語言HTTP契約以JSON／型別回放連接，ADM不runtime依賴Java artifact。RBAC策略及租戶Data Scope由產品／後端判定，前端Guard只控制體驗。tsconfig／eslint-config為工具型dev依賴，BOM為版本型管理，不是執行期服務；不得用BOM引入未選功能。BASE不以`${project.version}`把UPMS固定到BASE版本，跨庫以明確版本／相容矩陣管理；目前BOM耦合須工程遷移，不能只改文件宣稱解除。

### 9.1 重大相容差異與停止條件

| 差異 | 目前只讀證據 | 必要處理 |
| --- | --- | --- |
| 成功碼 | BASE新Contract／RMP測試用SUCCESS；DOC0040與ADM實作／legacy用0000 | 原Master四欄位及已生效契約維持，凍結雙向映射／版本相容與Consumer回放後才遷移；未授權前不改產品、不直接強推SUCCESS或刪舊測試 |
| 錯誤格式 | BASE Problem十欄與舊四欄位錯誤信封不同；ADM validator只接0000或E四碼 | 語意錯誤碼與格式是兩個不同breaking風險；明列API／型別／HTTP／JSON字段相容矩陣，必要產品契約改動另案核准 |
| 分頁 | 新page／size／totalElements及0-based與原page／pageSize／total等1-based不同 | 不以相似DTO名視相容；升版、adapter與完整正反例／邊界驗收，產品不得未授權切換 |
| 能力／來源 | BASE legacy／UPMS未合併來源／ADM歷史Squash造成ancestry差異 | 按Tree與逐能力比對，保留原ref及測試。合併狀態不自動證明行為等效或授權可複用 |
| 安全與法律 | BASE受管JDBC版本公告、UPMS已有HIGH及分發hold、來源LICENSE缺口 | 每庫解析適用性／修補／合法分發證據；重構、BOM升版文字或direct OSV空結果不自動解除hold |

## 10. 工時、成本、風險與長期路線

以下為未來工程工作量估算區間（person-hours），不是已投入、報價或交期承諾；並行代理wall-clock不等於人工工時，未追蹤部分標UNKNOWN。已授權本輪讀取起始顯式時間2026-12-14T14:23:03Z，結束觀察點另記PR；模型帳務／人工監督時數不可見，UNKNOWN。新增現金NT$0，未採購或啟用外部服務。

| 工作包 | 估計person-hours | 不確定性與前置 |
| --- | ---: | --- |
| 正式治理覆核與候選補證 | 6～12 | QA／Security工具角色裁定、Required Checks／保護或有限補償、董事長精確Head核准 |
| BASE原核准範圍重整 | 40～80 | 雙契約／分頁遷移、legacy能力、非Contract六模組實作深度與JDBC修補 |
| UPMS原核准範圍重整 | 64～120 | 未合併有效能力、RLS、來源法律hold與Session／Credential回歸 |
| ADM原九套件工程化 | 56～104 | app轉library、型別／exports／peer、舊數字錯誤碼及CRUD／字典相容 |
| 三庫Consumer與完整驗收 | 48～88 | 真實PG TLS／RLS環境、乾淨依賴、Migration與跨模式回歸；不含產品UAT |
| 本機封裝與固定快照準備 | 16～32 | 產物／來源manifest、SBOM／Lock、文件及授權分發；不含Registry或release |
| 原Master工程合計（含治理） | 230～436 | 只作容量規劃；來源／介面或法律未決可能增加重評，不能先承諾交期 |
| 16優先項進一步需求／PoC規格深化（非實作） | 每項2～6；共32～96 | 逐項另確認範圍，不把16項直接納入已核准工程或合計隱性加碼 |

新增候選實作未估工，需三振、責任、合法來源、具體驗收及工程授權後逐項估；不能把完整Catalog候選乘固定時數當實作承諾。Catalog內維護成本是相對量級與估算，非實測ROI；需產品採用後用缺陷／升版／工時證據校正。

| 風險 | 影響 | 控制／最小決策 |
| --- | --- | --- |
| 新舊API／分頁／錯誤契約漂移 | 重大破壞，原高測試數不代表消費相容 | 凍結能力矩陣與雙向Consumer回放；必要契約取捨另決策 |
| UPMS有效工程不在dev | 只看dev將遺失Identity等能力 | 固定所有有效候選與封存Tree，不覆蓋或淘汰未判定來源 |
| JDBC及既有安全hold | 隔離／身份風險，不得以分數抵銷 | 實際依賴與公告、有效修補／控制及覆核；未解除阻擋適用整合／發布。SEC-01（pgJDBC 42.7.15 內嵌 SCRAM 3.2，CVE-2026-53712）依全公司風險接受 [QUALITY_GATES.md §8 RA-2026-001](QUALITY_GATES.md#8-sec-01-全公司風險接受條文ra-2026-001) 處理（候選，待董事長核准），SCA 結果標記為「已風險接受」，不得改成 PASS |
| License／客戶共用碼複用權未知 | 分發／抽離受阻 | 只讀需求證據不等於授權複製；管理者提供合約／LICENSE依據 |
| Catalog被誤作實作清單 | 空模組、責任膨脹與新外部成本 | 六類狀態、工程授權分欄、8／3／9與七模組不變；新責任另核 |
| 官方依賴可取得但未乾淨Build | false PASS／重複框架 | 版本、維護、授權、transitive／公告與Build分欄；本輪NOT_RUN |

### 10.1 Phase7路線圖判讀

- 已存在能力：以DOC0072固定來源程式／測試路徑與Catalog具體evidence成立者為準；可能仍帶hold，不稱穩定。
- 本輪核准重構能力：原8／3／9的既有有效責任，不擴充客戶業務能力；先處理契約、JDBC／TLS、安全與分發。
- 下一階段可抽離能力：三案實質重用及封裝價值成立者仍需工程核准；本輪未補認第三案draft需求為正式。
- 待三振：所有缺第三個獨立合格需求／實作證據的能力，保持DESIGN_ONLY或APPROVAL_REQUIRED，不建空殼。
- 不宜自建：自創加密、通用完整workflow引擎、為規劃引入事件broker／分散式cache等無需求框架；優先標準技術／既有實作。
- 第三方直用：JavaTime／JCA、JakartaValidation、PG約束／鎖等，在正式依賴治理與宿主適用證據內採用，不為每功能包一層新artifact。
- 需額外決策：新Repo／頂層責任、16項新增工程、來源複用權、重大契約取捨、覆核工具角色、產品首驗順序。Catalog lifecycle／授權欄為逐項清單，不另建平行任務體系。

---

<a id="三階段戰略技術設計候選2026-12-14"></a>

## 11. 三階段技術資產與產業產品化架構整合（V1.0 候選）

本章為 2026-12-14 三階段戰略之技術設計候選；本輪在PR #104承接原PR #103的有效§0～7及§9～10，§8依管理決策Q3改為DOC0080唯一目錄引用。不改寫原核准、失敗、工程或合併紀錄，也不表示原PR #103已合併。公司方向由 [戰略主文件](../04_products/product-development-strategy.md) 維護，產品線由 [產業路線](../04_products/industry-product-roadmap.md) 維護，能力資料由 [Shared Capability Catalog](shared-capability-catalog.md) 維護，任務與實際停止點由 [工程路線](shared-module-roadmap.md) 維護。本章不另定報價、角色授權或驗收制度。

### 11.1 決策、候選與工程授權分開判讀

| 類別 | 可確認內容 | 本章處置與界線 |
| --- | --- | --- |
| 既有正式規範 | DOC0066／0071 之底座優先、三振法則、ADMIN 核心 3＋擴充 4 上限、單租戶優先、產品獨立部署；DOC0046／0068 之分級寫入、持久化與 V9 品質要求 | 持續適用；同議題後續決策須依真實合併、覆核及生效條件查證，不只看 `status` |
| 已確認管理方向 | 原備案所載 V2.0 三庫全面重構、完整八分支 Library 語意、庫內統一／跨庫獨立版本；完整能力目錄及 16 項優先評估；三庫 Foundation 全面命名重整方向 | 保留；V2.0 Master／Enterprise 原候選依 PR #103 固定 Head `70b580090ef21a49b9b569c19afd51f67e3cc9a0` 及 ADR0013 引用，不冒稱已合併或本次取得工程開工令 |
| 已確認戰略內容／仍待精確發布驗收 | Q1＝A三階段、Q2＝A六大Foundation現階段三庫、Q3＝A139項Catalog唯一、Q4＝A三PR協調；A0～A4對照、`xk-module-*`／`xk-product-*`與完整命名映射仍為配套設計候選 | 管理確認已落文，不重問四題；正式文件仍待適用獨立覆核與董事長最終Head核准，不自動取代DOC0049、開庫、改名或啟動工程 |
| 工程另案 | 實際改名、三庫改碼、產品採用、Registry、release、正式 Tag、外部整合或部署 | 本次全部未執行；不能因文件完成或候選合併推定所有工程與發布已獲授權 |

原備案完整保留於 [2026-12-14 公司記憶](../20_memory/01_COMPANY/foundation-to-product-three-stage-plan-2026-12-14.md)。原 Master Q1=B、Q2=A、Q3=A、Q4=B 與擴充 E-Q1=C、16 項優先評估不是兩組互相取代的 Q1。治理生效與實際工程仍依原候選之停止條件及本次文件限定範圍判定。

### 11.2 六大 Foundation 藍圖與維護邊界

| Foundation | 技術責任與目標封裝 | 非責任／邊界 | 現階段落點與獨立條件 |
| --- | --- | --- | --- |
| Core | 純 Java Contract、Web 適配、Persistence 共通支援、DB TLS、通用 Security、PII、Audit；BOM 在 A0 管理依賴版本 | 無商品、訂單、客戶流程、業務角色；Contract 無 Spring Bean／JPA；不變成所有工具的集合 | 沿用 `xk-base`；目標名 `xk-foundation-core`；維持原 8 個 Maven 目標（含 BOM），先保留有效能力再遷移 |
| Identity | Identity／User／Role／Permission／Session／Credential 與既有組織能力；core、starter、tenant 選配 | 產品保留業務角色、組織語意、資料範圍與政策；無獨立中央帳號服務或 SSO；不依 Admin | 沿用 `xk-upms`；目標名 `xk-foundation-identity`；維持原 3 個 Maven 目標；Tenant 不是全案必裝 |
| Admin | 共用 Admin Shell、權限體驗、表格、表單、CRUD／Dictionary 擴充契約、前端 SDK；原 9 套 npm 套件 | 不持有產業頁面、客戶品牌或業務流程；前端 Guard 不取代後端授權；Admin 後端仍屬條件式設計 | 沿用 `xk-adm`；目標名 `xk-foundation-admin`；原 9 套件及合成 playground；不因改名擴張 B10 工程 |
| Storefront | 共用顧客前台元件、品牌 Token、可存取性、SEO、頁型與產業模板的技術掛點 | 商品選購、餐飲取餐等流程屬 Product；不得以 SPA 取代公司公開 SEO 選型 | 長期候選；先在現有授權 Package／模板內累積證據，不新庫；原 F8 `storefront-kit` 的 L2 候選與三振門檻保留 |
| Integration | HTTP／事件技術契約、外部適配 SPI、逾時、有限重試、追蹤、可測替身 | 金流商務、物流規則與客戶同步政策屬 Module／Product；不預設 broker 或外部服務 | 長期候選；原能力的責任與測試仍留來源模組；正式抽離前驗證實質重用及獨立維護價值 |
| Testing | Test Support、合成 Fixture、契約回放、Consumer Test、品質驗證與安全測試支援 | 不進營運執行期依賴；不以共用測試通過取代各產品 UAT／發布驗收 | 長期候選；先在既有庫 test scope／devDependencies 管理；獨立封裝與建庫均須正式工程授權 |

Storefront、Integration、Testing 必須同時具備可追溯重用證據、清楚責任、獨立維護價值、負責人、相容策略、測試與工程授權，才可由 Package 升 Artifact；獨立 Repository 再確認發布與權限隔離必要性。六大分類不表示六個 Repository，也不增加 ADMIN 上限。Infrastructure、DevOps、Developer Tools 優先沿用既有 Template；DOC0076 所載 `xk-ops-template` 建立回執保留為歷史事實，不因本案刪除、重建或改名。

### 11.3 A0～A4 目標架構與既有層級對照

為避免與既有架構 L0～L3 及工程品質 L0～L4 混淆，本戰略使用 **A（Architecture）分類**；A0～A4為區分架構與品質驗收的目標分類設計候選，不能在規格中省略前綴。

| 本戰略分類 | 目標責任 | 舊架構對照（DOC0074／0075） | 品質層級關係 |
| --- | --- | --- | --- |
| A0 治理與基礎設施 | BOM、工程治理、品質資產、Template 與基礎設施規範 | 舊 L0 版本治理；納入治理與範本視角 | 不等於品質 L0；品質 L0 仍為語法／Lint／型別 |
| A1 Foundation | 六大技術底座分類；目前三核心庫 | 舊 L1 技術底座；Storefront 等未成立者仍是候選 | 與品質 L1 單元／契約測試無對應等號 |
| A2 Module | 共用領域或技術能力，依證據與成熟度封裝 | 舊 L1 中擴充能力須逐項分類；沒有可直接重編的單一舊層級 | 與品質 L2 整合／Build 無對應等號 |
| A3 Product | Retail／Restaurant／Logistics／Sales／Membership 標準產品候選 | 舊 L2 行業模板之後續產品化視角 | 不等於品質 L3 正式發布證據驗收 |
| A4 App | 客戶品牌、配置、專屬規則與交付系統 | 舊 L3 客戶產品／專案 | 不等於品質 L4 實際目標環境發布驗收 |

允許依賴由較高 A 編號指向較低 A 編號，可跳過無需使用的層；禁止低層反向依賴高層與循環。A0 的治理適用、BOM 版本管理及範本同步是不同關係，不是把文件或範本當 runtime library。測試支援用 test scope／devDependencies，不建立正式執行期依賴。

```mermaid
flowchart TD
  APP["A4 App：客戶品牌與交付"] --> PRODUCT["A3 Product：產業標準產品候選"]
  APP --> MODULE["A2 Module：共用領域能力"]
  PRODUCT --> MODULE
  MODULE --> FOUNDATION["A1 Foundation：技術底座"]
  PRODUCT --> FOUNDATION
  APP --> FOUNDATION
  FOUNDATION -. "版本管理／治理引用" .-> GOV["A0 BOM、治理、品質及Template"]
```

同分類內若有協作，只經穩定 Contract／SPI 並證明無循環；例如 Identity 只依 Core 公開契約，Core 不依 Identity／Admin，Identity 不依 Admin，Admin 透過 HTTP／型別契約使用後端，沒有 Java runtime 依賴。產品間不得以共用資料表或直接讀寫另一產品資料庫整合；透過授權 API／事件契約與自有資料隔離完成。Module 不得引用客戶 App 型別或資料庫。

### 11.4 Module 與產品組裝原則

Commerce、CRM、OSS、Notify、Payment、Report、Import、Workflow、Scheduler、RAG 是領域能力分類候選，不是各自新建 Repo／Artifact 的核准名單。Commerce 商品、價格、訂單、交易、庫存等不放入 Foundation Core；產品持有交易規則與狀態機。Notify 與 Payment 的 Provider 技術可有 Integration SPI，業務通知內容、收付款政策與交易狀態由產品負責。既有 `xk-pay` 金物流／庫存／退款責任與新 Commerce／Payment 切分有重疊，須先在 Catalog 與衝突矩陣定責，不可同建兩套相同核心。

優先 Package 隔離，三振成立後再論證 Artifact 的相容、測試、版本與獨立消費價值；獨立 Repository 須再有維護／發布／權限邊界必要性與正式授權。第三個「相同需求」須為獨立產品的實質責任，不以三個方法、測試或同案三個端點充數；規格候選不等於已實作採用。DEC0012 例外僅其首批 8／3／9 與範本；L2 產業模板不破例，tenant 首建選配不得推為所有能力先抽離的先例。TOM／FMS 與 ADMIN 平級之既有例外不可擴張為其餘模組自動豁免。

顧客前台以共用元件＋產業模板＋客戶品牌組裝，公開 SEO 按 DOC0045 採 Next.js；需登入後台依正式選型採 React／TypeScript／Vite，使用 Admin Shell 與產業功能擴充。後端優先 Modular Monolith，組裝 Foundation、經核准 Module 及產業專屬模組。客戶現階段各自部署、資料隔離；特定已核准 SaaS 個案的 tenant 選配不代表全公司改為統一多租戶平台。中央管理入口、SSO、統一 SaaS 是後續另案。

### 11.5 Repository 分類候選與新舊名稱映射

DOC0049 §12 目前共用庫沿用 `xk-<模組>`，網站／應用鎖定五前綴；本章不能直接改動其正則或追溯現有名稱。下列為需正式命名決議之候選分類：`xk-foundation-*` 技術底座、`xk-module-*` 共用能力、`xk-product-*` 標準產品、`xk-app-*` 客戶交付、`xk-template-*` 工程範本、`xk-lp-*` 一頁式網站。既有合法 `xk-corp-*`、`xk-brand-*`、`xk-shop-*`、文件庫與歷史例外保留，不因新的 App 視角強制改名。網站主要交付目的仍依 DOC0049 判定。

| 原 Repository | 目標候選 | 改名不等於 |
| --- | --- | --- |
| `xk-base` | `xk-foundation-core` | 新建／刪除重建或擴增業務責任 |
| `xk-upms` | `xk-foundation-identity` | 啟用中央身分服務、SSO 或所有案多租戶 |
| `xk-adm` | `xk-foundation-admin` | 啟動 Admin 後端或新增產業模組 |

三庫沿原 Repository ID 遷移，保留 Commit、Tree、分支、PR、Issue、Tag 與歷史核准。新舊 URL 對照須登錄，GitHub redirect 不能代替 Remote／文件／整合更新驗收，不刪舊歷史或另庫搬移。

#### Maven 與 Java 完整映射候選

公司 `groupId=com.xk` 保留為候選設計；不更動產品的 groupId。下表是座標／命名遷移，不代表列示模組皆已實作或發布；parent 聚合 POM 不額外計入首批能力數。

| 舊／原目標 Artifact | 新 Artifact 候選 | Java 根套件候選 |
| --- | --- | --- |
| `xk-base`／`xk-base-parent`（聚合） | `xk-foundation-core-parent` | 原 `com.xk.base.*` 對應 `com.xk.foundation.core.*` |
| `xk-bom` | `xk-foundation-bom` | 無 Java 程式碼；A0 版本管理 |
| `xk-base-contract` | `xk-foundation-core-contract` | `com.xk.foundation.core.contract` |
| `xk-base-web` | `xk-foundation-core-web` | `com.xk.foundation.core.web` |
| `xk-base-persistence` | `xk-foundation-core-persistence` | `com.xk.foundation.core.persistence` |
| `xk-base-datasource-tls` | `xk-foundation-core-datasource-tls` | `com.xk.foundation.core.datasource.tls` |
| `xk-base-security` | `xk-foundation-core-security` | `com.xk.foundation.core.security` |
| `xk-base-pii` | `xk-foundation-core-pii` | `com.xk.foundation.core.pii` |
| `xk-base-audit` | `xk-foundation-core-audit` | `com.xk.foundation.core.audit` |
| `xk-upms-parent`（聚合） | `xk-foundation-identity-parent` | 原 `com.xk.upms.*` 對應 `com.xk.foundation.identity.*` |
| `xk-upms-core` | `xk-foundation-identity-core` | `com.xk.foundation.identity.core` |
| `xk-upms-starter` | `xk-foundation-identity-starter` | `com.xk.foundation.identity.starter` |
| `xk-upms-tenant` | `xk-foundation-identity-tenant` | `com.xk.foundation.identity.tenant` |
| `xk-adm-backend`（條件式，未授權首批實作） | `xk-foundation-admin-backend` | 原 `com.xk.adm.*` 對應 `com.xk.foundation.admin.*`；僅保留設計 |

#### npm 完整映射候選

`@xk-system` scope 保留為候選，須由 SM-005 驗證 Registry 擁有者／命名空間與發布、消費權限；不因既有套件名存在就推定可發布。所有九套件改用 `foundation-admin-*` 前綴；屬 Admin 歸屬不表示未來技術拆分已核准。

| 舊／原目標 Package | 新 Package 候選 |
| --- | --- |
| `@xk-system/tsconfig` | `@xk-system/foundation-admin-tsconfig` |
| `@xk-system/eslint-config` | `@xk-system/foundation-admin-eslint-config` |
| `@xk-system/design-tokens` | `@xk-system/foundation-admin-design-tokens` |
| `@xk-system/api-client` | `@xk-system/foundation-admin-api-client` |
| `@xk-system/auth-session` | `@xk-system/foundation-admin-auth-session` |
| `@xk-system/rbac` | `@xk-system/foundation-admin-rbac` |
| `@xk-system/ui` | `@xk-system/foundation-admin-ui` |
| `@xk-system/admin-shell` | `@xk-system/foundation-admin-shell` |
| `@xk-system/i18n` | `@xk-system/foundation-admin-i18n` |
| `@xk-system/admin-starter`（既有整包） | 依能力保留矩陣拆往上述套件；不另自動保留第十套新 package |

原 F8 `@xk-system/storefront-kit` 仍為後續候選，待 Storefront 責任、三振及工程授權後另定，不提前命名或建立。原套件 `exports` 子路徑、型別命名、CSS／Token、配置鍵與公開 API 需要逐項相容分析，不能僅搜尋替換。

### 11.6 遷移順序、版本與相容性

1. **只讀凍結**：逐庫固定 Repository ID、所有有效來源 ref／Commit／Tree、未合併 PR、Tag、能力與測試路徑、Maven／npm／Java imports、AutoConfiguration／ServiceLoader、反射、序列化類名、設定鍵、Migration、腳本、Remote、內外連結與平台整合；不要只查 main 文件樹。
2. **契約與合法來源凍結**：能力保留矩陣逐項決定沿用／遷移／替換／待決；客戶來源須有合約／IP 複用證據，第三方有授權／分發／傳遞依賴及安全證據。保留歷史原件與失敗，不因重命名作廢有效工程。
3. **隔離設計演練**：依賴改名圖、雙名稱相容期、Consumer 測試、回復清單及影響範圍送審；不建立正式改名 ref、Tag、套件或發布。確認 DOC0049 差異、Registry scope 與相容取捨後另取得工程令。
4. **未來經授權才執行三庫工程**：先 Core 公開契約，再 Identity、Admin 消費；同一工作包同步來源座標、Java roots、npm imports、POM／Lock／exports／型別／文件／測試。Repository URL 變更按管理排程獨立核准；禁止用刪庫重建模擬改名。
5. **驗收與漸進消費**：乾淨 Maven／npm 產物、API／ABI／型別、配置、Migration、單租戶／tenant、安全及 Golden Path 全部留證；實際產品導入另案，舊案維持原交付優先與觸發式漸進替換。無需採用的產品不強迫切換。

庫內全部 artifact／package 統一 SemVer，Core／Identity／Admin 跨庫獨立版本。BOM 明確列每庫固定版本與相容矩陣，不以 `${project.version}` 把 Identity 強制綁至 Core 同號。BOM import 僅管理版本、不引入未選功能。Java package、Maven／npm 座標及 exports 改名有破壞性風險：已發布者按 SemVer 評估 major；未發布 0.x 亦須凍結新契約與 Consumer 基準，不因沒有正式版就跳過驗收。舊正式產物不可覆寫、搬號或以相同版本發布不同內容；若需 relocation POM／相容 facade／棄用期，必須另有測試與發布授權，不預設兩個命名空間長期平行維護。

快照過渡仍記來源庫＋完整 SHA＋Tree，整包同步、不局部私改；產物另記 SHA-256／npm integrity、固定依賴與 Lock、SBOM、CHANGELOG、Migration Guide、相容矩陣。Git 固定 SHA 快照不是 Maven 動態 `-SNAPSHOT`。尚未核准 Registry 時不得以本機 package／install／pack 成功稱正式發布。SM-005、RMP 實戰、董事長 Registry 啟用與對應 release 授權門檻全部保留。

回復採還原上一個已驗收固定來源、相依與產物，保留新工作分支與失敗證據；不 Reset 共享分支、Force Push、刪除新舊 Tag 或重寫 Migration。資料庫如涉及不可逆變更，先停止採用並提出可驗證備份／還原方案；本次未改任何資料庫。

### 11.7 Golden Path 整合驗收候選與停止點

Golden Path 為三庫組裝的隔離合成 Consumer，置於未來已授權工程分支／fixture，不新建 Repository、不連客戶資料。Consumer 必須從真正 package／tarball 安裝，不能依 workspace symlink、未宣告全域依賴或直接 import 原始碼取得假成功。現階段只有驗收設計，未執行 Build／Consumer／TLS／RLS。

| 情境 | 必要證據與負向案例 |
| --- | --- |
| 起盤與契約 | 固定三庫 SHA／Tree／版本／Hash；Core Contract 純 Java 單獨引用不帶 Spring；四欄位、成功碼、錯誤碼、分頁／Dictionary 與 HTTP／前端型別回放 |
| 登入與權限 | Login／Refresh／Logout／Session 撤銷、失效與重放拒絕；Admin Shell 顯示與後端每次授權一致，無權限 CRUD／IDOR 被拒 |
| 標準 CRUD | 合成 Entity、表格／表單／驗證／分頁與五態 UI，傳輸 URL 與品牌由宿主注入；客戶流程與真實訂單不在 fixture |
| Migration／資料安全 | 模組提供設計、Consumer 唯一排序執行；空庫與支援版本升級、回復；已套用檔不改寫；PG17 DB TLS 正反向實測 |
| 單租戶與選配 Tenant | 不掛 Tenant 回歸；掛載時 FORCE RLS、非表擁有者／無 BYPASSRLS、缺 context 預設拒絕、跨租戶／連線池清理／IDOR 與完整 17 項基準 |
| 前端／封裝相容 | Next.js server-safe 與 Vite browser-only 宿主；exports／型別／樣式／peer／React 不重複、乾淨安裝；具體宿主版本以鎖檔及已核准矩陣確認 |
| 安全與可維護性 | 秘密掃描、SAST／SCA／授權分發、PII／Audit 防線、架構無循環／反向依賴、來源與重建一致；原失敗與有效重測留存 |

合成驗收只代表其明定範圍；RMP／LeadFlow 首驗次序仍待決，不能取消任一真實實戰門檻或將 fixture PASS 寫成客戶 UAT。品質 L0～L4、V9 實際 Required Checks、獨立 QA／Security、管理授權、平台保護／有效有限補償及發布狀態契約仍逐項適用；候選分數、文件數或通過案例數不抵銷硬性失敗。

下列差異須在改碼或消費前解決：成功碼 `0000`／`SUCCESS`；四欄位錯誤／Problem 十欄；1-based `page/pageSize/total`／0-based `page/size/totalElements`；API 路徑分區；`app.tenant_id`／`app.current_tenant_id`；JWT／Refresh 預設；Audit before／after 值與化名欄位；鎖檔五欄／擴充 schema；npm Workspaces 與舊 pnpm／Turborepo；跨庫同版本與獨立版本；舊碼「逐模組新寫」與 V2「保留有效能力」。這些差異分屬契約、工程策略及治理生效問題，不由本章自行裁決。完整判定見本次規範衝突矩陣。

治理未生效、未取得相應工程授權、合法來源不明、能力遺失風險、重大契約破壞、隔離失敗、適用 HIGH／CRITICAL、必要證據或強制檢查缺失，均停止受影響採用／整合／穩定宣告／發布。原 DEC0012「RMP 因 L1 缺陷連續兩次 GATE 退回或 HIGH 以上即凍結後續抽離」停損保留；安全保存與其他無依賴的唯讀規劃按原授權繼續。本次沒有解除任何既有安全、法律、合約或發布 hold。

本次已依Q3完成候選內容的目錄責任遷出：§8改為 [DOC0080](shared-capability-catalog.md) 唯一引用，不保留全量清單／JSON副本；原固定Head保留歷史。原ADR0013及本候選路由須對齊同一權威，只遷目錄責任、不改原Master管理決策。PR #103與brain #32原分支不改、不關、不合併；後續如欲合併其剩餘差異，須對新Base／Head／Tree逐段重審，不能把本候選與兩舊PR直接依序合併，造成重複或舊條文回填。
