---
title: Stage 3 系統架構／DB／API 設計規格書草稿 — 扶青管理與活動系統（Rotaract Management Platform, RMP）
project: XKS-2026-0008-rotaract-rmp (XKS-2026-0008)
doc_id: S3-ARCH-1
template: 11_templates/stage3-architect-mandatory-architecture-template.md（XK-TPL-ARCH-STAGE3-SPEC）
status: draft
version: v0.1
created_at: 2026-12-13
author: ARCHITECT_AGENT（XK 系統架構部）
base_commit: xplore-kaleidoscope main@3597276（含 PR #85、#86）
location: xplore-kaleidoscope/20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/（新專案倉開立後移入新倉 docs/，總部庫僅留索引）
visibility: internal
---

# 系統架構與資料庫設計規格書（Stage 3 草稿）— 扶青管理與活動系統（RMP）

> **狀態：草稿（DRAFT）｜ARCHITECT 不自審、不自留 PASS**｜待 `SECURITY_AGENT`／`QA_AGENT` 獨立架構安檢、GM 對齊凍結版 PRD 審查，以及董事長就 §十一「一次拍板清單」裁示後，始得升版凍結並交付 `DEVELOPER_AGENT` 拆卡。
> **R2 落點說明**：依公版與 `XK-DEC-0009` R2，本規格書最終應置於專案獨立程式倉 `docs/`；因新專案倉尚未開立（倉名待拍板，見 D-12），本草稿暫存總部庫個案資料夾，新倉開立後一次移入新倉 `docs/architecture/`，總部庫改留索引，不雙頭維護。
> **依據**：同資料夾 `stage1-audit-and-prd-draft.md`（PRD v0.2，含第五節 ARCHITECT `PASS（附條件）`）、`stage1-intake-6plus3-form.md`（v1.1）、`project-initiation-assessment.md`（v0.2）、`stage1-source-audit-summary.md`（v0.2）；公版 `11_templates/stage3-architect-mandatory-architecture-template.md`；`XK-DOC-0048` §2.1 專案類型目錄適用表。
> **資安聲明（`XK-DOC-0023` 方案 B）**：本檔零憑證、零帳密、零 Token、零真實個資、零報價／毛利／合約金額、零特定雇主或客戶資料；範例皆為合成資料（合成地區甲／乙、合成社友 A001）；主機、網段與金鑰一律以 `<佔位符>` 表示。
> **範圍界線**：本檔為架構與契約設計，不含業務程式全碼、不含開發卡拆分；SQL 片段僅為資料庫政策範本，供 Stage 4 依 Flyway 規範落地。

---

## 專案基本資訊

- **專案名稱**：扶青管理與活動系統（Rotaract Management Platform, RMP）
- **專案任務編號**：`XKS-2026-0008`
- **目標專案 Repo**：待董事長確認（ARCHITECT 建議 `xk2022/xk-app-rmp`；不可沿用任何舊倉名稱與內容，見 §八與 D-12）
- **對應 PRD 路徑**：`20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/stage1-audit-and-prd-draft.md`（v0.2，**尚未凍結**；凍結後於新倉 `docs/prd.md` 留鏡像）
- **主責架構師**：`ARCHITECT_AGENT`｜**更新日期**：2026-12-13

---

## 〇、專案定位與 `XK-DOC-0048` 目錄適用

### 0.1 專案定位

| 項目 | 定案內容 |
| :--- | :--- |
| 專案性質 | XK SYSTEM 內部自研、**全新單倉（Greenfield）** 多地區 SaaS 產品（B2B2C 多租戶）；首個免費驗證試點為國際扶輪 3502 地區扶青 |
| 專案類型（`XK-DOC-0046` §1.4） | `APP`（產品形態為多租戶 SaaS；`SAAS` 與 `APP` 預設分支規則相同，依董事長指示歸 `APP`） |
| 架構風格 | **模組化單體（Modular Monolith）**：單一 Spring Boot 部署單元＋單一 PostgreSQL；模組邊界以套件與 ArchUnit 規則強制，Phase 2 視負載再評估拆分 |
| 舊資產關係 | 三個舊倉與雲端舊文件**僅作已歸檔之需求參考**，不複製程式、設定、SQL、資料或帳密（§八 N-5 鐵律） |
| 驗收容量基準（PRD §1.3） | ≥ 2 個合成地區；每地區 ≥ 30 社、≥ 3,000 名合成社友；單場活動 ≥ 500 報名；跨租戶越權測試全數通過 |

### 0.2 `XK-DOC-0048` 頂層八目錄（`APP` 全端倉：八項必備）

新專案倉開立時依 `XK-DOC-0048` v1.3 §2.1 建立下列首層結構；未啟用目錄以 `.gitkeep` 保留。

| # | 首層項目 | 本案用途 | 狀態 |
| :-: | :--- | :--- | :--- |
| 1 | `README.md` | 依 `XK-DOC-0048` 範本；網站類型 `APP`、專案性質「XK 自主規劃」 | 必備 |
| 2 | `AGENTS.md` | 代理人工作守則（方案 B、Git 規範、禁止事項） | 必備 |
| 3 | `docs/` | 本規格書（`docs/architecture/`）、PRD 鏡像、ADR（`docs/adr/`）、OpenAPI 匯出（`docs/api/`）、驗收紀錄 | 必備 |
| 4 | `frontend/` | React + Vite + TypeScript SPA（四入口：公開入口、個人中心、行政工作台、SaaS 管理台） | 必備 |
| 5 | `backend/` | Java 21 + Spring Boot 4.2.x 模組化單體；Flyway 遷移置於 `backend/src/main/resources/db/migration/` | 必備 |
| 6 | `infrastructure/` | 容器與環境組態範本（僅佔位、零實值）、PostgreSQL TLS／`pg_hba.conf` 範本、備份還原規格 | 必備 |
| 7 | `tests/e2e/` | Playwright 端到端（PRD §4.4 五條 E2E，全合成資料） | 必備 |
| 8 | `.github/workflows/` | 骨架階段選配（R4）；授權後由 `ci/*` 分支加入 | 選配→授權後必備 |

---

## 一、技術棧選型定案（依 `XK-DOC-0045` 與 2026-12-12 董事長裁示）

### 1.1 前端技術棧自動選型

| 評估項目 | 定案內容 |
| :--- | :--- |
| **專案商業類型** | 純互動 Web APP（多角色行政系統＋公開活動入口） |
| **選定前端技術棧** | **React + Vite + TypeScript（SPA）**（Q5＝A 已定案），RWD 手機／平板／桌面，對齊 `XK-DOC-0045` |
| **下游 `DEVELOPER` 掛載技能切片** | 現行切片僅 `engineering/frontend_nextjs.md`／`engineering/frontend_angular.md`，**無 React + Vite 切片** → 列阻塞 B-06，建議補建 `engineering/frontend_react_vite.md` |
| **選型理由與 SEO／效能考量** | 行政與個人中心以登入後互動為主，SPA 最合適；公開活動頁 SEO 需求低（Phase 1 接受），Phase 2 如需索引再評估預渲染；建置產物為靜態檔，由反向代理同源服務以簡化 CORS 與 Cookie |

**前端架構規範（套件屬建議，最終於 D-23 鎖定）**

| 面向 | 規範 |
| :--- | :--- |
| 路由與 Layout | 單一專案以路由前綴區分：`/`（公開入口）、`/me`（個人中心）、`/admin`（行政工作台）、`/platform`（SaaS 管理台）；路由守衛僅為 UX，授權以後端為準 |
| API 型別 | 後端 springdoc 產出 OpenAPI 3.1 → 前端以產生器產出 TypeScript 型別與用戶端，禁止手寫型別漂移 |
| 伺服器狀態 | 建議 TanStack Query；Access Token 僅存記憶體，不落 `localStorage` |
| i18n | 建議 react-i18next；語系資源外置 `frontend/src/locales/{locale}/{namespace}.json`（§五） |
| 安全 | 嚴格 CSP（無 inline script）、`X-Content-Type-Options`、`Referrer-Policy`；輸出經 React 轉義，禁用 `dangerouslySetInnerHTML` |
| RWD 與無障礙 | 行動優先斷點；核心流程（註冊、報名、付款回報、簽到）手機可完成；WCAG 2.1 AA 為目標 |

### 1.2 後端與資料庫定案（全公司固定標準）

| 層級 | 標準定案 | 備註 |
| :--- | :--- | :--- |
| **後端語言與框架** | **Java 21 + Spring Boot 4.2.x**（OSS 支援至 2027/12/31） | `Controller -> Service -> Repository` 分層；Spring Data JPA 為主，報表以 JDBC 唯讀查詢；版本由 Spring Boot BOM 管理 |
| **主力資料庫** | **PostgreSQL 17.x**（Flyway Schema 版控，§1.5） | 強制 DB TLS（§1.4）；嚴禁程式內明文硬編碼帳密；擴充 `btree_gist`（期間排除約束） |
| **快取／輔助元件** | Phase 1：**無 Redis**（單實例；Caffeine 本機快取＋Bucket4j 本機限流）；多實例時升級 Redis（D-26） | 工作階段撤銷於單實例同步驅逐快取；多實例時以 PostgreSQL `LISTEN/NOTIFY` 或 Redis Pub/Sub 廣播 |
| **共用骨架匯入** | **預設不直接匯入舊版共用模組 JAR**；依 `06_engineering/shared-module-inventory.md` 評估後於 D-11 定案（引入／抽離／自建） | 若引入須記錄來源倉、分支與 SHA，且僅限對齊 Spring Boot 4.2.x 之版本；**不得引入任何 RMP 舊倉程式** |
| **API 文件** | springdoc-openapi（OpenAPI 3.1），UAT／PROD 關閉 Swagger UI 公開存取 | 契約變更依 `XK-DOC-0040` |
| **測試** | JUnit 5、Testcontainers（PostgreSQL 17）、ArchUnit、Spring Security Test、Playwright | §4.5 RLS 驗證矩陣為 Stage 4 必測 |

**後端模組邊界（模組化單體）**

| 模組 | 職責 | 主要資料表 |
| :--- | :--- | :--- |
| `platform` | 租戶生命週期、品牌與租戶設定、使用量 | `tenants`、`tenant_settings` |
| `identity` | 註冊、Email 驗證、登入、密碼重設、工作階段與撤銷 | `accounts`、`auth_sessions`、`email_tokens` |
| `access` | 權限目錄、角色範本、角色授權、五層授權判斷 | `permission_catalog`、`role_templates`、`role_assignments` |
| `organization` | 地區／分區／社／委員會、停用與恢復 | `organizations`、`organization_translations` |
| `year` | 扶輪年度、7/1 切換、年度確認 | `rotary_years`、`annual_confirmations` |
| `membership` | 入社／認領申請、會籍、退社／OB、會籍歷程 | `membership_applications`、`memberships`、`membership_history` |
| `appointment` | 職務、任派、候任、交接、歷屆服務紀錄 | `positions`、`appointments` |
| `event` | 活動生命週期、可見性、名額 | `events`、`event_translations` |
| `registration` | 報名、候補、人工付款確認、簽到 | `registrations`、`payments`、`payment_events`、`attendances` |
| `todo` | 站內待辦最小版（WF-08） | `todo_items` |
| `privacy` | 同意紀錄、匯出、刪除／去識別化 | `privacy_consent_records`、`privacy_export_jobs`、`privacy_erasure_requests`、`privacy_erasure_tenant_reviews` |
| `audit` | 租戶稽核與平台稽核（append-only） | `audit_logs`、`platform_audit_logs` |
| `shared` | 租戶上下文、加密、錯誤碼、冪等鍵、限流 | `idempotency_keys` |
| `bizmap`／`transfer`（Phase 2 預留） | 扶青地圖、三段式轉社 | §九（Phase 1 不建表） |

- 模組間僅能透過公開 Service 介面或領域事件互動；禁止跨模組直接存取 Repository；ArchUnit 驗證無循環依賴。

### 1.3 資安內建（Spring Security）

| 控制項 | 設計 |
| :--- | :--- |
| 預設拒絕 | `SecurityFilterChain` 未明確放行之路徑一律 401／403；`/api/public/**` 僅放行白名單端點 |
| 路徑隔離 | 三條獨立 `SecurityFilterChain`：`/api/public/**`（匿名、公開投影白名單、限流＋防機器人）、`/api/v1/**`（已登入本人）、`/api/admin/**`（行政角色＋RBAC＋租戶 Scope；`/api/admin/v1/platform/**` 限 PA）。本規格以 `/api/v1/me/**` 與 `/api/admin/v1/platform/**` 取代 PRD §5.1.6 草擬之 `/api/me/**`、`/api/platform/**`，以對齊公版兩區隔離 |
| JWT 與工作階段 | **短效 Access JWT（建議 10 分鐘，ES256 簽章，金鑰由 KMS／Secret Manager 佔位 `kms://rmp/<env>/jwt-signing` 提供）＋可撤銷 Refresh Token**（不透明亂數，伺服端僅存 SHA-256 雜湊於 `auth_sessions`，每次刷新輪替並偵測重放）；Refresh Token 以 `HttpOnly; Secure; SameSite=Strict` Cookie 傳遞，Path 限 `/api/public/v1/auth` |
| **帳號停用立即撤銷** | JWT 內含 `sid`（工作階段 ID）與 `sv`（帳號 `security_version`）；每次請求驗證 `sid` 有效且 `sv` 一致（Caffeine 快取，停用／改密碼／登出時同步驅逐）；停用帳號 → `security_version + 1`＋全部 `auth_sessions` 標記 `REVOKED` → 下一個請求即 401，不等 JWT 到期 |
| 密碼 | Argon2id（參數依 OWASP 建議並以基準測試定案）；最小長度 12、阻擋常見弱密碼清單 |
| 登入保護 | 帳號＋來源 IP 雙維度失敗計數，漸進延遲與暫時鎖定；錯誤訊息不揭露帳號是否存在 |
| Rate Limiting | Bucket4j；預設值見 §7.5，最終值 D-21 |
| 防機器人 | 註冊、訪客報名、密碼重設請求強制驗證碼（供應商 D-22，金鑰佔位） |
| CSRF | API 採 Bearer Access Token；Refresh Cookie 端點加 `SameSite=Strict`＋Origin 檢查＋雙重提交 CSRF Token |
| **敏感欄位應用層加密** | **AES-256-GCM**（每筆隨機 96-bit IV、AAD 綁定 `tenant_id`＋資料表＋欄位＋列 ID）；信封加密：資料金鑰（DEK）以 KMS 主金鑰（佔位 `kms://rmp/<env>/pii-kek`）包裹；欄位存 `key_version` 支援輪替；需查詢之欄位（Email）另存 **HMAC-SHA256 盲索引**（獨立金鑰） |
| 加密範圍 | 帳號 Email、姓名、電話、生日、訪客聯絡資料、匯款回報末五碼、匯出檔；稽核日誌僅存化名識別碼 |
| 日誌 | 結構化 JSON 日誌；個資欄位遮罩器；禁止記錄 Token、Cookie、Authorization 標頭 |
| 標頭與傳輸 | 全站 HTTPS（TLS 1.2+，建議 1.3）、HSTS、CORS 僅允許同源前端網域 |

### 1.4 PostgreSQL 17.x DB TLS 強制組態（禁止回退明文）

| 控制項 | 強制值 | 驗證方式 |
| :--- | :--- | :--- |
| 用戶端 JDBC | `jdbc:postgresql://<db-host>:5432/rmp?sslmode=verify-full&sslrootcert=<ca-bundle-path>&channelBinding=require`（pgJDBC 須為支援 `channelBinding` 參數之 42.7.x 以上版本） | 啟動自檢：查 `pg_stat_ssl` 確認本連線 `ssl = true` 且協定版本符合，否則 fail-fast 拒絕啟動 |
| 伺服器憑證 | **RSA（≥ 3072 bit）或 ECDSA（P-256／P-384）；嚴禁 Ed25519**（`tls-server-end-point` 通道綁定以憑證簽章雜湊演算法計算，Ed25519 憑證無對應定義，會導致 `channelBinding=require` 失敗） | 部署檢核憑證公鑰演算法；CN／SAN 須與 `<db-host>` 相符（`verify-full`） |
| 伺服器 TLS | `ssl = on`；`ssl_min_protocol_version = 'TLSv1.3'`（託管環境不支援時最低 `TLSv1.2` 並以 ADR 記錄） | `SHOW ssl_min_protocol_version` |
| 密碼驗證 | `password_encryption = 'scram-sha-256'`；通道綁定使用 `SCRAM-SHA-256-PLUS` | DBA 檢查角色雜湊格式 |
| `pg_hba.conf` | 首行 `hostnossl all all 0.0.0.0/0 reject`、`hostnossl all all ::/0 reject`；其後僅 `hostssl rmp rmp_app <app-cidr> scram-sha-256`、`hostssl rmp rmp_migrator <deploy-runner-cidr> scram-sha-256`、`hostssl rmp rmp_platform_ro <app-cidr> scram-sha-256`；禁止 `trust`／`md5`／`password` 方法 | 環境驗收：以 `sslmode=disable` 連線必須被拒 |
| 帳密來源 | 一律由 Secret Manager／環境注入（佔位），不進 Git、映像檔或日誌 | 秘密掃描（授權後納入 CI） |
| 測試環境 | Testcontainers 以自簽 ECDSA 測試 CA 啟用 TLS，整合測試同樣使用 `verify-full`＋`channelBinding=require`，避免「測試明文、正式加密」落差 | §4.5 T-TLS-01／02 |

### 1.5 Flyway 遷移規範

1. **命名**：`V<yyyyMMddHHmm>__<module>_<description>.sql`（時間戳版本避免平行分支撞號）；`R__<name>.sql` 僅限 View 與函式。
2. **不可變**：已套用之遷移檔禁止修改；更正一律新增遷移；`validateOnMigrate=true`、`cleanDisabled=true`、`outOfOrder=false`。
3. **角色分離**：遷移由 `rmp_migrator`（`SET ROLE rmp_owner`）於部署管線獨立執行；執行期角色 `rmp_app` **無 DDL 權限**，UAT／PROD 應用 `spring.flyway.enabled=false`。
4. **RLS 同檔原則**：新增任何含 `tenant_id` 之資料表，必須於**同一遷移檔**完成 `ENABLE`＋`FORCE ROW LEVEL SECURITY`＋政策＋`GRANT`；CI 目錄檢查（§4.4）不通過即擋 PR。
5. **資料遷移**：租戶資料回填以逐租戶交易、設定租戶上下文後執行；禁止以 superuser 或 `BYPASSRLS` 繞過。
6. **種子資料**：遷移僅含權限目錄與系統字典；合成測試資料只存在於測試資源與 UAT 專用種子。
7. **向後相容**：破壞性變更採「擴充 → 雙寫／回填 → 收斂」三步，對應 `XK-DOC-0040`。

---

## 二、藍圖先行：Mermaid 藍圖（公版三張強制＋本案指定系統邊界圖）

> 本節共四張圖：任務指定之 **①系統與部署邊界架構圖（2.0）、②多租戶 RLS 核心 ERD（2.1）、③核心認證＋多租戶 RLS 交易／活動報名時序圖（2.3）**，並補齊公版強制之 **業務狀態圖（2.2）**；公版三張（`erDiagram`、`stateDiagram-v2`、`sequenceDiagram`）無缺。

### 2.0 系統與部署邊界架構圖（`flowchart`）

```mermaid
flowchart LR
    subgraph Client["使用者端（手機／平板／桌面瀏覽器）"]
        GU["外部訪客 GU"]
        MB["社友／已註冊使用者 MB/RU"]
        ADM["地區／社幹部 DA/CA/EO"]
        PA["平台管理者 PA"]
    end
    subgraph Edge["邊界層（試點環境，D-15）"]
        RP["反向代理／WAF<br/>TLS 1.3・HSTS・同源"]
        SPA["React + Vite + TS 靜態資源<br/>/ ・/me ・/admin ・/platform"]
    end
    subgraph App["應用層：Spring Boot 4.2.x（Java 21）模組化單體"]
        F1["SecurityFilterChain 1<br/>/api/public/**<br/>限流＋防機器人＋公開投影"]
        F2["SecurityFilterChain 2<br/>/api/v1/**<br/>JWT＋sid/sv 撤銷檢查"]
        F3["SecurityFilterChain 3<br/>/api/admin/**<br/>JWT＋RBAC＋租戶 Scope"]
        TC["TenantContext 攔截器＋交易切面<br/>SET LOCAL app.current_tenant_id"]
        MOD["領域模組<br/>platform・identity・access・organization・year<br/>membership・appointment・event・registration・todo・privacy・audit"]
        JOB["排程（冪等可重跑）<br/>名額保留逾期釋放・年度確認快取・匯出清理"]
    end
    subgraph Data["資料層"]
        PG[("PostgreSQL 17.x<br/>共用 Schema rmp＋tenant_id<br/>ENABLE＋FORCE RLS")]
        OBJ[("加密物件儲存<br/>個資匯出包・CSV 匯出")]
        BAK[("加密備份<br/>每日・RPO 24h／RTO 8h")]
    end
    subgraph Ext["外部服務（佔位，零憑證入 Git）"]
        SMTP["SMTP 中繼（D-14）"]
        KMS["KMS／Secret Manager（D-24）"]
        CAP["防機器人驗證（D-22）"]
    end
    MIG["部署管線 Flyway 遷移<br/>角色 rmp_migrator"]

    GU --> RP
    MB --> RP
    ADM --> RP
    PA --> RP
    RP --> SPA
    RP --> F1
    RP --> F2
    RP --> F3
    F1 --> TC
    F2 --> TC
    F3 --> TC
    TC --> MOD
    MOD -->|"rmp_app 非 superuser・非 BYPASSRLS<br/>verify-full・channelBinding=require"| PG
    MOD -->|"rmp_platform_ro 唯讀"| PG
    JOB --> PG
    MOD --> OBJ
    MOD --> SMTP
    MOD --> KMS
    F1 --> CAP
    MIG -->|"TLS verify-full"| PG
    PG --> BAK
```

### 2.1 ER Model — 多租戶 RLS 核心 ERD（`erDiagram`）

> 標註 `RLS` 之 `tenant_id` 代表該表同時 `ENABLE`＋`FORCE ROW LEVEL SECURITY`；所有表另含公版必備欄位 `created_at`、`updated_at`、`is_deleted`（為圖面精簡部分表省略，完整欄位見 §3.3）。`TENANTS`、`ACCOUNTS`、`AUTH_SESSIONS` 為平台層表（不分租戶，以授權與欄位加密保護）。

```mermaid
erDiagram
    TENANTS ||--o{ ORGANIZATIONS : owns
    TENANTS ||--o{ ROTARY_YEARS : defines
    TENANTS ||--o{ EVENTS : hosts
    TENANTS ||--o{ AUDIT_LOGS : records
    ACCOUNTS ||--o{ AUTH_SESSIONS : has
    ACCOUNTS ||--o{ MEMBERSHIP_APPLICATIONS : submits
    ACCOUNTS ||--o{ MEMBERSHIPS : holds
    ACCOUNTS ||--o{ APPOINTMENTS : serves
    ACCOUNTS ||--o{ ROLE_ASSIGNMENTS : granted
    ACCOUNTS ||--o{ REGISTRATIONS : registers
    ACCOUNTS ||--o{ PRIVACY_CONSENT_RECORDS : consents
    ACCOUNTS ||--o{ PRIVACY_ERASURE_REQUESTS : requests
    ORGANIZATIONS ||--o{ ORGANIZATIONS : parent_of
    ORGANIZATIONS ||--o{ MEMBERSHIPS : club_of
    ORGANIZATIONS ||--o{ APPOINTMENTS : within
    ORGANIZATIONS ||--o{ EVENTS : organizes
    MEMBERSHIPS ||--o{ MEMBERSHIP_HISTORY : logs
    MEMBERSHIPS ||--o{ ANNUAL_CONFIRMATIONS : confirmed_by
    ROTARY_YEARS ||--o{ APPOINTMENTS : term_of
    ROTARY_YEARS ||--o{ ANNUAL_CONFIRMATIONS : year_of
    POSITIONS ||--o{ APPOINTMENTS : typed_as
    ROLE_TEMPLATES ||--o{ ROLE_ASSIGNMENTS : template_of
    APPOINTMENTS ||--o{ ROLE_ASSIGNMENTS : derives
    EVENTS ||--o{ EVENT_TRANSLATIONS : localized_by
    EVENTS ||--o{ REGISTRATIONS : receives
    REGISTRATIONS ||--|| PAYMENTS : settles
    REGISTRATIONS ||--o| ATTENDANCES : attends
    PAYMENTS ||--o{ PAYMENT_EVENTS : logs
    PRIVACY_ERASURE_REQUESTS ||--o{ PRIVACY_ERASURE_TENANT_REVIEWS : reviewed_in

    TENANTS {
        uuid id PK
        varchar code UK
        varchar status "PENDING ACTIVE SUSPENDED ARCHIVED"
        varchar default_locale
        varchar time_zone
        timestamptz created_at
        boolean is_deleted
    }
    ACCOUNTS {
        uuid id PK
        bytea email_ciphertext "AES-256-GCM"
        bytea email_blind_index UK "HMAC-SHA256"
        varchar password_hash "Argon2id"
        varchar status "PENDING_VERIFICATION ACTIVE DISABLED ERASED"
        integer security_version
        varchar locale
        boolean is_deleted
    }
    AUTH_SESSIONS {
        uuid id PK
        uuid account_id FK
        bytea refresh_token_hash UK
        varchar status "ACTIVE ROTATED REVOKED EXPIRED"
        timestamptz expires_at
    }
    ORGANIZATIONS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid parent_id FK
        varchar org_type "DISTRICT ZONE CLUB COMMITTEE"
        varchar status "ACTIVE DISABLED"
        boolean is_deleted
    }
    ROTARY_YEARS {
        uuid id PK
        uuid tenant_id FK "RLS"
        varchar year_code
        date starts_on
        date ends_on
        varchar status "PLANNED CURRENT CLOSED"
    }
    MEMBERSHIP_APPLICATIONS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid account_id FK
        uuid club_org_id FK
        varchar status "PENDING APPROVED REJECTED RETURNED WITHDRAWN EXPIRED"
        timestamptz expires_at
    }
    MEMBERSHIPS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid account_id FK
        uuid club_org_id FK
        varchar membership_type "ROTARACT 預留其他類型"
        daterange valid_period "半開區間"
        varchar status "ACTIVE ENDED"
        varchar end_reason "EXIT OB TRANSFER CORRECTION"
    }
    MEMBERSHIP_HISTORY {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid membership_id FK
        varchar event_type
        timestamptz occurred_at
    }
    ANNUAL_CONFIRMATIONS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid membership_id FK
        uuid rotary_year_id FK
        timestamptz confirmed_at
    }
    POSITIONS {
        uuid id PK
        uuid tenant_id FK "RLS"
        varchar code
        uuid default_role_template_id FK
    }
    APPOINTMENTS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid account_id FK
        uuid organization_id FK
        uuid position_id FK
        uuid rotary_year_id FK
        varchar status "DESIGNATE ACTIVE ENDED CANCELLED"
        boolean is_public "預設 false"
    }
    ROLE_TEMPLATES {
        uuid id PK
        uuid tenant_id FK "RLS"
        varchar code
        jsonb permissions
    }
    ROLE_ASSIGNMENTS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid account_id FK
        uuid role_template_id FK
        uuid scope_org_id FK
        uuid source_appointment_id FK
        timestamptz valid_from
        timestamptz valid_to
    }
    EVENTS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid host_org_id FK
        varchar visibility "PUBLIC MEMBERS CLUB"
        varchar status "DRAFT PUBLISHED CANCELLED CLOSED"
        integer capacity
        integer confirmed_count
        bigint version
    }
    EVENT_TRANSLATIONS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid event_id FK
        varchar locale
        varchar field_key
        text content
    }
    REGISTRATIONS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid event_id FK
        uuid registrant_account_id FK "訪客為 null"
        bytea guest_contact_ciphertext
        varchar status "PENDING WAITLISTED CONFIRMED CANCELLED"
        timestamptz hold_expires_at
        uuid idempotency_key
    }
    PAYMENTS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid registration_id FK
        varchar status "NOT_REQUIRED PENDING REPORTED PAID REFUND_PENDING REFUNDED"
        bigint amount_due_minor
    }
    PAYMENT_EVENTS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid payment_id FK
        varchar event_type
        uuid actor_account_id
    }
    ATTENDANCES {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid registration_id FK
        varchar status "NOT_CHECKED_IN CHECKED_IN ABSENT"
    }
    PRIVACY_CONSENT_RECORDS {
        uuid id PK
        uuid account_id FK "RLS 本人"
        uuid tenant_id "平台層同意為 null"
        varchar consent_type
        varchar policy_version
        varchar action "GRANTED WITHDRAWN"
    }
    PRIVACY_ERASURE_REQUESTS {
        uuid id PK
        uuid account_id FK "RLS 本人"
        varchar status
        timestamptz requested_at
    }
    PRIVACY_ERASURE_TENANT_REVIEWS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid erasure_request_id FK
        varchar decision "PENDING APPROVED PARTIAL REJECTED"
    }
    AUDIT_LOGS {
        uuid id PK
        uuid tenant_id FK "RLS"
        varchar actor_pseudonym
        varchar action
        varchar resource_type
        uuid resource_id
        timestamptz occurred_at
    }
```

### 2.2 業務狀態圖（`stateDiagram-v2`）— 報名與名額保留（Q10 預設 B）

> 報名、付款、出席為**三個獨立狀態機**（活動另有 DRAFT→PUBLISHED→CANCELLED／CLOSED）；名額僅由 `PENDING`（保留中）與 `CONFIRMED` 占用。

```mermaid
stateDiagram-v2
    [*] --> PENDING : 提交報名且有名額（付費活動設保留期限）
    [*] --> CONFIRMED : 免費活動且有名額
    [*] --> WAITLISTED : 名額已滿且開放候補
    PENDING --> CONFIRMED : 人工確認付款（付款 PAID）
    PENDING --> CANCELLED : 保留期限逾期釋放（排程冪等）
    PENDING --> CANCELLED : 本人或管理者取消
    WAITLISTED --> PENDING : 釋放名額後同交易遞補（付費）
    WAITLISTED --> CONFIRMED : 釋放名額後同交易遞補（免費）
    WAITLISTED --> CANCELLED : 本人取消或活動結案
    CONFIRMED --> CANCELLED : 取消（已付款者付款轉 REFUND_PENDING）
    CONFIRMED --> [*] : 活動結案（保留報名、付款、出席紀錄）
    CANCELLED --> [*]
    note right of PENDING
      付款 PENDING → REPORTED（匯款回報）→ PAID
      不由系統執行銀行交易
    end note
```

### 2.3 前後端交互時序圖（`sequenceDiagram`）— 核心認證＋多租戶 RLS 交易＋活動報名

```mermaid
sequenceDiagram
    actor User as 社友（合成社友 A001）
    participant FE as React + Vite SPA
    participant SEC as Spring Security（限流／JWT／sid-sv 撤銷檢查）
    participant TC as TenantContext 攔截器＋交易切面
    participant SVC as RegistrationService
    participant DB as PostgreSQL 17.x（rmp_app，FORCE RLS）

    User->>FE: 登入
    FE->>SEC: POST /api/public/v1/auth/login（限流＋失敗鎖定）
    SEC->>DB: 以 email_blind_index 查帳號、Argon2id 驗證、建立 auth_sessions
    DB-->>SEC: 帳號 ACTIVE、session sid
    SEC-->>FE: Access JWT（10 分鐘，含 sid、sv）＋Refresh Cookie（HttpOnly）

    User->>FE: 報名「合成地區乙」公開活動
    FE->>SEC: POST /api/v1/tenants/district-b/events/{eventId}/registrations（Bearer JWT＋Idempotency-Key）
    SEC->>SEC: 限流 → 驗簽 → sid 有效且 sv 一致（停用帳號此處即 401）
    SEC->>TC: 已驗證主體
    TC->>TC: tenantCode 白名單解析為 tenant UUID（租戶須 ACTIVE）
    TC->>DB: BEGIN；set_config('app.current_tenant_id', :tenantUuid, true)；set_config('app.current_account_id', :accountUuid, true)
    TC->>SVC: 進入交易
    SVC->>DB: 冪等鍵查核（同鍵同內容回放原結果）
    SVC->>DB: SELECT … FROM events WHERE id = :eventId FOR UPDATE
    alt 活動屬其他租戶（RLS 過濾為 0 筆）
        DB-->>SVC: 0 筆
        SVC-->>FE: 404 ProblemDetail RMP-RES-404（不揭露存在與否）
    else 同租戶且已發布
        DB-->>SVC: 活動列（鎖定）
        SVC->>SVC: 資格、重複報名、名額判斷
        SVC->>DB: INSERT registrations／payments（WITH CHECK 驗 tenant_id）＋UPDATE events 計數
        SVC->>DB: INSERT audit_logs（化名識別碼）
        SVC->>DB: COMMIT（SET LOCAL 隨交易結束自動清除，連線歸還池無殘留）
        SVC-->>FE: 201 { code, message, data, timestamp }
    end
    FE-->>User: 顯示「已保留名額，請於期限內完成匯款回報」
```

---

## 三、資料庫設計與 RESTful API 契約規格

### 3.1 資料庫設計鐵律（PostgreSQL）

1. **每張資料表強制必備欄位**：`id UUID PRIMARY KEY`（應用端產生 UUIDv7，具時間序、避免列舉）、`created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()`、`updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()`、`is_deleted BOOLEAN NOT NULL DEFAULT FALSE`。append-only 表（稽核、歷程、付款事件）保留 `is_deleted` 以符公版，但以權限禁止 `UPDATE`／`DELETE`。
2. **租戶表**：所有租戶業務表 `tenant_id UUID NOT NULL REFERENCES tenants(id)`；每表建 `UNIQUE (tenant_id, id)`，表間以**複合外鍵 `(tenant_id, x_id)`** 關聯，資料庫層即杜絕跨租戶關聯；物件一律以 `(tenant_id, id)` 取件。
3. **時間**：瞬間一律 `TIMESTAMPTZ`（UTC 儲存）；業務日（入社日、年度起訖）用 `DATE`／`DATERANGE`，以租戶時區判定。
4. **期間**：會籍採 `[起,迄)` 半開區間 `DATERANGE`，以 `btree_gist` 排除約束防止同人同類型期間重疊。
5. **列舉**：狀態欄位用 `VARCHAR`＋`CHECK` 約束；職務與權限範本**不寫死於 Java Enum**（資料驅動）。
6. **並行**：名額以活動列 `SELECT … FOR UPDATE` 序列化；一般編輯以 `version` 樂觀鎖；違反回 409。
7. **金額欄位**：僅以 `BIGINT` 最小貨幣單位＋`currency CHAR(3)` 建模；本文件不含任何實際金額。

### 3.2 核心資料表清單

| 分層 | 資料表 | RLS | 說明 |
| :--- | :--- | :---: | :--- |
| 平台 | `tenants` | 否（授權保護） | 租戶主檔與生命週期 |
| 平台 | `tenant_settings` | 是 | 預設語系、可用語系、時區、規則預設值（冷卻、過期、保留期限） |
| 平台 | `accounts` | 否（欄位加密＋授權） | 全平台帳號（跨地區） |
| 平台 | `auth_sessions` | 否 | Refresh Token 雜湊與撤銷 |
| 平台 | `email_tokens` | 否 | 驗證信／重設密碼一次性權杖（僅存雜湊、短效） |
| 平台 | `permission_catalog` | 否 | 系統權限目錄（遷移種子） |
| 平台 | `platform_audit_logs` | 否（僅 PA 唯讀） | 平台層操作稽核（化名） |
| 租戶 | `organizations`、`organization_translations` | 是 | 地區／分區／社／委員會與多語內容 |
| 租戶 | `rotary_years`、`annual_confirmations` | 是 | 年度與年度確認 |
| 租戶 | `membership_applications`、`memberships`、`membership_history` | 是 | 申請、會籍、歷程 |
| 租戶 | `positions`、`appointments`、`role_templates`、`role_assignments` | 是 | 職務、任派、角色範本與授權 |
| 租戶 | `events`、`event_translations` | 是 | 活動與多語內容 |
| 租戶 | `registrations`、`payments`、`payment_events`、`attendances` | 是 | 報名、人工付款、簽到 |
| 租戶 | `todo_items`、`audit_logs`、`idempotency_keys` | 是 | 待辦、稽核、冪等鍵 |
| 隱私 | `privacy_consent_records`、`privacy_export_jobs`、`privacy_erasure_requests` | 是（本人政策） | 帳號層隱私紀錄（§5.2） |
| 隱私 | `privacy_erasure_tenant_reviews` | 是（租戶政策） | 各租戶 DA 審查刪除請求 |

### 3.3 關鍵欄位／型別／主外鍵（核心表）

| 資料表 | 關鍵欄位與型別 | 主鍵／唯一／外鍵 |
| :--- | :--- | :--- |
| `tenants` | `code VARCHAR(32)`、`display_name VARCHAR(120)`、`status VARCHAR(16)`、`default_locale VARCHAR(10) DEFAULT 'zh-TW'`、`available_locales TEXT[]`、`time_zone VARCHAR(40) DEFAULT 'Asia/Taipei'`、`archived_at TIMESTAMPTZ` | PK `id`；UK `code` |
| `accounts` | `email_ciphertext BYTEA`、`email_blind_index BYTEA`、`display_name_ciphertext BYTEA`、`password_hash VARCHAR(200)`、`status VARCHAR(24)`、`security_version INT NOT NULL DEFAULT 0`、`locale VARCHAR(10)`、`email_verified_at`、`disabled_at`、`erased_at`、`key_version SMALLINT` | PK；部分唯一 `email_blind_index WHERE status <> 'ERASED'` |
| `auth_sessions` | `account_id UUID`、`refresh_token_hash BYTEA`、`family_id UUID`（重放偵測）、`status`、`expires_at`、`revoked_at`、`revoke_reason VARCHAR(32)` | PK；UK `refresh_token_hash`；FK `account_id` |
| `organizations` | `parent_id UUID`、`org_type VARCHAR(16)`、`code VARCHAR(32)`、`name VARCHAR(120)`（預設語系）、`status`、`disabled_at`、`version BIGINT` | UK `(tenant_id, id)`、`(tenant_id, code)`；FK `(tenant_id, parent_id)` |
| `rotary_years` | `year_code VARCHAR(9)`、`starts_on DATE`、`ends_on DATE`（不含）、`status` | UK `(tenant_id, year_code)`；部分唯一 `(tenant_id) WHERE status='CURRENT'` |
| `membership_applications` | `account_id`、`club_org_id`、`application_type VARCHAR(16)`（JOIN／CLAIM）、`status`、`expires_at`、`decided_by`、`decision_reason VARCHAR(500)`、`proposed_start_on DATE` | 部分唯一 `(tenant_id, account_id, application_type) WHERE status='PENDING'`；FK `(tenant_id, club_org_id)` |
| `memberships` | `account_id`、`club_org_id`、`membership_type VARCHAR(16) DEFAULT 'ROTARACT'`、`valid_period DATERANGE`、`status`、`end_reason`、`source_application_id` | 排除約束 `EXCLUDE USING gist (account_id WITH =, membership_type WITH =, valid_period WITH &&)`；Q7＝A 時另建跨租戶部分唯一 `(account_id, membership_type) WHERE status='ACTIVE'`（違反時對外回通用 409，不揭露他租戶細節） |
| `appointments` | `account_id`、`organization_id`、`position_id`、`rotary_year_id`、`status`、`effective_from`、`effective_to`、`is_public BOOLEAN DEFAULT FALSE`、`visibility_changed_at` | FK `(tenant_id, organization_id)`、`(tenant_id, position_id)`、`(tenant_id, rotary_year_id)` |
| `role_assignments` | `account_id`、`role_template_id`、`scope_org_id`、`source VARCHAR(16)`（APPOINTMENT／DIRECT）、`source_appointment_id`、`rotary_year_id`、`valid_from`、`valid_to`、`revoked_at` | 權限即時計算：`valid_from <= now() < valid_to AND revoked_at IS NULL`（候任者 `valid_from` 為 7/1 租戶時區零時；Q8＝B 僅授予下一年度草稿範圍權限） |
| `events` | `host_org_id`、`rotary_year_id`、`title VARCHAR(200)`、`visibility`、`status`、`starts_at`、`ends_at`、`time_zone`、`reg_opens_at`、`reg_closes_at`、`capacity INT`、`confirmed_count INT`、`held_count INT`、`waitlist_enabled`、`fee_required`、`amount_minor BIGINT`、`currency CHAR(3)`、`payment_hold_hours INT`、`cancel_reason`、`version BIGINT` | CHECK `confirmed_count + held_count <= capacity`；FK `(tenant_id, host_org_id)` |
| `registrations` | `event_id`、`registrant_account_id`（訪客 null）、`guest_contact_ciphertext BYTEA`、`guest_email_blind_index BYTEA`、`status`、`hold_expires_at`、`waitlist_seq INT`、`idempotency_key UUID`、`cancel_reason` | 部分唯一 `(tenant_id, event_id, registrant_account_id) WHERE status IN ('PENDING','WAITLISTED','CONFIRMED')`；訪客同理以盲索引；FK `(tenant_id, event_id)` |
| `payments` | `registration_id`、`status`、`amount_due_minor`、`currency`、`reported_at`、`transfer_ref_ciphertext BYTEA`、`confirmed_by`、`confirmed_at` | UK `(tenant_id, registration_id)`；狀態變更必寫 `payment_events` |
| `attendances` | `registration_id`、`status`、`checked_in_at`、`corrected_by`、`correction_reason` | UK `(tenant_id, registration_id)` |
| `todo_items` | `assignee_account_id`、`assignee_scope_org_id`、`todo_type`、`resource_type`、`resource_id`、`status`、`due_at` | 索引見 §3.4 |
| `audit_logs` | `actor_pseudonym VARCHAR(64)`（HMAC 化名）、`action`、`resource_type`、`resource_id`、`result`、`trace_id`、`detail JSONB`（禁個資）、`occurred_at` | `rmp_app` 僅 `INSERT`／`SELECT` |
| `idempotency_keys` | `idem_key UUID`、`principal_ref VARCHAR(64)`、`request_hash BYTEA`、`response_status INT`、`response_body JSONB`、`expires_at` | UK `(tenant_id, principal_ref, idem_key)` |

### 3.4 高頻查詢複合索引清單

| 資料表 | 索引名稱 | 索引欄位組合 | 查詢用途 |
| :--- | :--- | :--- | :--- |
| `events` | `idx_events_tenant_pub_starts` | `(tenant_id, is_deleted, status, visibility, starts_at DESC)` | 公開行事曆與活動列表（WF-10） |
| `events` | `idx_events_tenant_host_year` | `(tenant_id, host_org_id, rotary_year_id, status)` | 行政工作台本社／本年度活動 |
| `registrations` | `idx_reg_tenant_event_status` | `(tenant_id, event_id, is_deleted, status, created_at)` | 名冊、候補遞補順序 |
| `registrations` | `idx_reg_hold_expiry` | `(tenant_id, hold_expires_at) WHERE status='PENDING'` | 逾期釋放排程 |
| `registrations` | `idx_reg_account_created` | `(registrant_account_id, created_at DESC)` | 個人中心「我的報名」（本人政策） |
| `payments` | `idx_pay_tenant_status` | `(tenant_id, status, reported_at)` | 待核對付款清單 |
| `memberships` | `idx_mbr_tenant_club_status` | `(tenant_id, club_org_id, is_deleted, status)` | 社友名錄（每地區 ≥ 3,000 人） |
| `membership_applications` | `idx_app_tenant_club_pending` | `(tenant_id, club_org_id, created_at) WHERE status='PENDING'` | 審核待辦 |
| `role_assignments` | `idx_ra_account_validity` | `(tenant_id, account_id, valid_from, valid_to) WHERE revoked_at IS NULL` | 每請求權限計算 |
| `appointments` | `idx_appt_tenant_org_year` | `(tenant_id, organization_id, rotary_year_id, status)` | 幹部名單、交接 |
| `todo_items` | `idx_todo_assignee_open` | `(tenant_id, assignee_account_id, status, due_at)` | 站內待辦 |
| `audit_logs` | `idx_audit_tenant_time` | `(tenant_id, occurred_at DESC, id)` | 稽核查詢（游標分頁） |
| `auth_sessions` | `idx_sess_account_active` | `(account_id) WHERE status='ACTIVE'` | 停用帳號時一次撤銷 |

### 3.5 RESTful API 統一回傳格式

**成功（`application/json`）**——沿用公版信封：

```json
{
  "code": "SUCCESS",
  "message": "OK",
  "data": {},
  "timestamp": "2026-12-13T00:00:00+08:00"
}
```

**分頁資料**：`data = { "items": [], "page": 0, "size": 20, "totalElements": 0, "totalPages": 0 }`。

**錯誤（`application/problem+json`，RFC 9457 ProblemDetail，擴充公版欄位）**：

```json
{
  "type": "https://<docs-host>/problems/event-capacity-full",
  "title": "Event capacity full",
  "status": 409,
  "detail": "活動名額已滿，可加入候補。",
  "instance": "/api/v1/tenants/district-b/events/<eventId>/registrations",
  "code": "RMP-EVT-409-CAPACITY",
  "message": "活動名額已滿，可加入候補。",
  "timestamp": "2026-12-13T00:00:00+08:00",
  "traceId": "<trace-id>",
  "errors": [ { "field": "eventId", "reason": "CAPACITY_FULL" } ]
}
```

- `detail`／`message` 依 `Accept-Language` 在地化；錯誤內容不得含個資、SQL、堆疊或他租戶資訊。

**錯誤碼表（命名 `RMP-<領域>-<HTTP>-<原因>`）**

| 錯誤碼 | HTTP | 說明 |
| :--- | :---: | :--- |
| `RMP-VAL-400-INVALID` | 400 | 欄位驗證失敗（`errors[]` 列欄位） |
| `RMP-AUTH-401-UNAUTHENTICATED` | 401 | 未登入、JWT 無效、工作階段已撤銷或帳號停用 |
| `RMP-AUTH-401-STEP_UP` | 401 | 需重新驗證（個資匯出／刪除） |
| `RMP-AUTH-403-FORBIDDEN` | 403 | 已登入但權限或 Scope 不足 |
| `RMP-RES-404` | 404 | 資源不存在**或屬其他租戶**（統一回 404 防列舉） |
| `RMP-TENANT-404-INACTIVE` | 404 | 租戶不存在、暫停或封存 |
| `RMP-CONC-409-VERSION` | 409 | 樂觀鎖版本衝突 |
| `RMP-EVT-409-CAPACITY` | 409 | 名額已滿 |
| `RMP-REG-409-DUPLICATE` | 409 | 重複報名 |
| `RMP-MBR-409-CONFLICT` | 409 | 會籍或申請衝突（已有有效會籍／待審申請／冷卻中） |
| `RMP-IDEM-409-IN_PROGRESS` | 409 | 相同冪等鍵處理中 |
| `RMP-IDEM-422-MISMATCH` | 422 | 相同冪等鍵但請求內容不同 |
| `RMP-STATE-422-TRANSITION` | 422 | 非法狀態轉移（例：已取消活動不可復活） |
| `RMP-RATE-429` | 429 | 觸發限流（附 `Retry-After`） |
| `RMP-TENANT-500-CONTEXT` | 500 | 租戶上下文缺失（fail-closed；屬程式缺陷，告警） |
| `RMP-SYS-500` | 500 | 未預期錯誤（僅回 `traceId`） |

**分頁規範**：`page`（0 起）、`size`（預設 20、上限 100）、`sort=field,asc|desc`（僅白名單欄位）；稽核日誌與大型清單改用游標分頁（`cursor`＋`limit`，回 `nextCursor`）。

**冪等鍵規範**：會建立資源或產生副作用之 `POST`（報名、訪客報名、匯款回報、付款確認、個資匯出／刪除申請、CSV 匯入）**必帶** `Idempotency-Key: <UUID>`；伺服端以（租戶、主體、鍵）保存請求雜湊與回應 24 小時；同鍵同內容回放原回應、同鍵不同內容回 422、處理中回 409。

**其他**：行政端更新用 `ETag`／`If-Match`；所有回應帶 `X-Trace-Id`；API 版本以路徑 `v1` 表示，破壞性變更另開 `v2`。

### 3.6 公開與後台 API 路徑隔離與端點清單

- **公開 API（無須登入）**：`/api/public/v1/**`——註冊、報名、密碼重設等表單強制 **Rate Limiting＋驗證碼／防機器人**；僅輸出公開投影白名單欄位。
- **本人 API（須登入）**：`/api/v1/**`——**Spring Security＋JWT**；`/api/v1/me/**` 走本人 RLS 政策；跨租戶報名以路徑租戶設定上下文。
- **管理後台 API（強制驗證）**：`/api/admin/v1/**`——**Spring Security＋JWT＋RBAC＋租戶／組織 Scope**；路徑 `{tenantCode}` 須與主體授權範圍相符；`/api/admin/v1/platform/**` 僅 PA，且**無租戶個資讀取權**。

**A. 公開端點（`/api/public/v1`）**

| 路徑 | Method | 驗證與限流規則 | 說明 |
| :--- | :---: | :--- | :--- |
| `/tenants/{tenantCode}` | GET | 公開快取 | 地區公開資訊與品牌 |
| `/tenants/{tenantCode}/organizations` | GET | 公開快取、分頁 | 扶青社公開清單 |
| `/tenants/{tenantCode}/events` | GET | 公開快取、分頁、防列舉 | 公開行事曆（`from`／`to` 篩選） |
| `/tenants/{tenantCode}/events/{eventId}` | GET | 公開快取 | 公開活動詳情 |
| `/tenants/{tenantCode}/events/{eventId}/guest-registrations` | POST | **限流＋驗證碼＋冪等鍵** | 外部訪客報名 |
| `/auth/register` | POST | **限流＋驗證碼** | 自助註冊（寄驗證信） |
| `/auth/email-verifications` | POST | 限流 | 驗證 Email 一次性權杖 |
| `/auth/login` | POST | **限流＋失敗鎖定** | 登入，回 Access JWT＋Refresh Cookie |
| `/auth/token/refresh` | POST | Refresh Cookie＋CSRF | 輪替 Refresh Token |
| `/auth/logout` | POST | Refresh Cookie | 撤銷本工作階段 |
| `/auth/password-reset-requests` | POST | **限流＋驗證碼**、一律回 202 | 申請重設密碼（不揭露帳號存在） |
| `/auth/password-resets` | POST | 限流 | 以權杖設定新密碼（撤銷全部工作階段） |
| `/meta/locales` | GET | 公開快取 | 可用語系清單 |

**B. 本人端點（`/api/v1`）**

| 路徑 | Method | 驗證與限流規則 | 說明 |
| :--- | :---: | :--- | :--- |
| `/me` | GET／PATCH | JWT | 個人資料、語系偏好 `locale` |
| `/me/sessions`、`/me/sessions/{sessionId}` | GET／DELETE | JWT | 查看與撤銷登入裝置 |
| `/me/memberships` | GET | JWT | 本人會籍與歷程（跨租戶，本人政策） |
| `/tenants/{tenantCode}/membership-applications` | POST | JWT＋冪等鍵＋每日上限 | 入社／會籍認領申請 |
| `/me/membership-applications/{id}/withdraw` | POST | JWT | 撤回申請 |
| `/me/memberships/{id}/exit-requests` | POST | JWT | 退社／OB 申請（WF-03） |
| `/me/appointments` | GET | JWT | 本人職務與歷屆服務紀錄 |
| `/me/appointments/{id}/visibility` | PATCH | JWT | 歷史經歷公開／隱藏（預設隱藏，WF-07） |
| `/tenants/{tenantCode}/events`、`/tenants/{tenantCode}/events/{eventId}` | GET | JWT | 含會員限定活動之查詢（依資格過濾） |
| `/tenants/{tenantCode}/events/{eventId}/registrations` | POST | JWT＋**冪等鍵**＋限流 | 社友報名（含他地區帳號報名公開活動） |
| `/me/registrations` | GET | JWT | 我的報名（跨租戶，本人政策） |
| `/me/registrations/{id}/cancel` | POST | JWT | 取消報名 |
| `/me/registrations/{id}/payment-reports` | POST | JWT＋冪等鍵 | 匯款回報 |
| `/me/todos` | GET | JWT | 站內待辦 |
| `/me/privacy/consents` | GET／POST | JWT | 同意紀錄查詢與授予／撤回 |
| `/me/privacy/export-requests` | POST | JWT＋**重新驗證**＋冪等鍵＋每日上限 | 建立非同步個資匯出作業（回 202＋狀態連結） |
| `/me/privacy/export` | GET | JWT＋重新驗證 | 取得最近一次匯出作業狀態；完成時回限時、限本人、限次下載連結 |
| `/me/privacy/erasure-requests` | POST | JWT＋**重新驗證**＋冪等鍵 | 申請刪除／去識別化 |
| `/me/privacy/erasure-requests/{id}` | GET | JWT | 查詢刪除申請進度 |

**C. 管理後台端點（`/api/admin/v1/tenants/{tenantCode}` 前綴；JWT＋RBAC＋Scope）**

| 路徑（省略前綴） | Method | 權限（PRD §2.3） | 說明 |
| :--- | :---: | :--- | :--- |
| `/settings` | GET／PUT | DA | 語系、時區、規則預設值 |
| `/organizations`、`/organizations/{id}` | GET／POST／PUT | DA、DO、CA（範圍內） | 組織維護 |
| `/organizations/{id}/disable`、`/enable` | POST | DA、CA | 停用／恢復（WF-12） |
| `/rotary-years`、`/rotary-years/{id}/activate` | GET／POST | DA | 年度建立與切換 |
| `/membership-applications` | GET | DA、CA、CO | 待審清單 |
| `/membership-applications/{id}/approve`、`/reject`、`/return` | POST | DA、CA、CO | 審核（拒絕須填原因） |
| `/memberships`、`/memberships/{id}/history` | GET | DA、DO、ZO、CA、CO（範圍內） | 名錄與歷程 |
| `/memberships/{id}/end` | POST | DA、CA | 退社／OB 直辦（須填原因） |
| `/annual-confirmations` | POST | CA、CO | 年度確認（批次） |
| `/member-imports`、`/member-exports` | POST | DA、CA | CSV 匯入（非同步、冪等）／匯出（限時連結） |
| `/positions`、`/role-templates` | GET／POST／PUT | DA | 職務與權限範本 |
| `/appointments`、`/appointments/{id}/end` | GET／POST | DA、DO、CA | 任派與卸任 |
| `/rotary-years/{id}/handover-confirmations` | POST | DA、CA | 年度交接確認 |
| `/events`、`/events/{id}` | GET／POST／PUT | DA、DO、CA、CO、EO | 活動草稿與更正 |
| `/events/{id}/publish`、`/cancel`、`/close`、`/copy` | POST | 發布權限者 | 生命週期（取消不可復活，僅可複製） |
| `/events/{id}/registrations`、`/events/{id}/registrations/export` | GET | DA、DO、CA、CO、EO | 名冊與付款清冊 |
| `/registrations/{id}/payment-confirmations` | POST | 付款確認權限＋冪等鍵 | 人工確認付款 |
| `/registrations/{id}/refund-status` | PUT | 付款確認權限 | 待退款／已退款紀錄（不執行銀行交易） |
| `/registrations/{id}/attendance` | PUT | 簽到權限 | 簽到與更正（須填原因） |
| `/privacy/erasure-reviews`、`/privacy/erasure-reviews/{id}/decision` | GET／POST | DA | 審查刪除請求（保留事由） |
| `/audit-logs` | GET | DA（唯讀、游標分頁） | 地區業務稽核 |

**D. 平台端點（`/api/admin/v1/platform`，僅 PA）**

| 路徑 | Method | 說明 |
| :--- | :---: | :--- |
| `/tenants`、`/tenants/{tenantId}` | GET／POST／PUT | 租戶建立與品牌設定 |
| `/tenants/{tenantId}/activate`、`/suspend`、`/archive` | POST | 生命週期（封存不刪資料） |
| `/tenants/{tenantId}/initial-admin` | POST | 指派首任地區管理者（以邀請信，PA 不讀取個資） |
| `/tenants/{tenantId}/usage` | GET | 彙總使用量（僅計數，無個資） |
| `/audit-logs` | GET | 平台稽核（化名、經 `rmp_platform_ro` 唯讀） |

---

## 四、【必納 1】品保與資安部 MEDIUM-01 — 多租戶強制 PostgreSQL `FORCE ROW LEVEL SECURITY`

### 4.1 設計原則

1. **三層隔離（縱深防禦）**：①應用層授權（五層判斷：認證 → 租戶 → 組織 → 權限 → 資源狀態）；②資料層複合外鍵與 `(tenant_id, id)` 取件；③**PostgreSQL RLS：所有租戶隔離表同時 `ENABLE ROW LEVEL SECURITY` 與 `FORCE ROW LEVEL SECURITY`**，即使應用漏帶條件或以表擁有者身分執行，也無法跨租戶讀寫。
2. **fail-closed**：未設定 `app.current_tenant_id` 時，所有租戶表 SELECT 回 0 筆、INSERT／UPDATE 被 `WITH CHECK` 拒絕；設定值非 UUID 時轉型錯誤、交易失敗。
3. **無繞過角色**：執行期角色非 superuser、非 `BYPASSRLS`、非表擁有者；任何環境（含 UAT）不得以 superuser 執行應用。

### 4.2 資料庫角色設計（遷移角色與執行期角色分離）

| 角色 | 屬性 | 權限 | 使用者 |
| :--- | :--- | :--- | :--- |
| `rmp_owner` | `NOLOGIN NOSUPERUSER NOBYPASSRLS` | 擁有 Schema `rmp` 與全部物件 | 不直接登入 |
| `rmp_migrator` | `LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEROLE`，`IN ROLE rmp_owner` | DDL（經 `SET ROLE rmp_owner`）；因 FORCE RLS，其 DML 同受租戶政策約束 | 部署管線 Flyway |
| `rmp_app` | `LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOINHERIT` | 僅 DML（依表最小授權；稽核與歷程表僅 `SELECT/INSERT`）；**無 DDL、無 `TRUNCATE`、非擁有者** | 應用主連線池 |
| `rmp_platform_ro` | `LOGIN NOSUPERUSER NOBYPASSRLS`；`default_transaction_read_only = on` | 僅 `SELECT` `tenants`、`platform_audit_logs`、`audit_logs`（化名）與彙總 View；**無個資表授權** | 平台稽核唯讀連線池（獨立 DataSource） |

```sql
-- 環境初始化（由 DBA 以具 CREATEROLE 之管理帳號執行一次；角色密碼另由 Secret Manager 設定，不入 Git）
CREATE ROLE rmp_owner       NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE ROLE rmp_migrator    LOGIN   NOSUPERUSER NOBYPASSRLS NOCREATEROLE NOCREATEDB IN ROLE rmp_owner;
CREATE ROLE rmp_app         LOGIN   NOSUPERUSER NOBYPASSRLS NOCREATEROLE NOCREATEDB NOINHERIT;
CREATE ROLE rmp_platform_ro LOGIN   NOSUPERUSER NOBYPASSRLS NOCREATEROLE NOCREATEDB NOINHERIT;
ALTER ROLE rmp_platform_ro SET default_transaction_read_only = on;
CREATE SCHEMA rmp AUTHORIZATION rmp_owner;
REVOKE ALL ON SCHEMA rmp FROM PUBLIC;
GRANT USAGE ON SCHEMA rmp TO rmp_app, rmp_platform_ro;
```

### 4.3 租戶上下文注入（杜絕連線池殘留污染）

| 元件 | 規範 |
| :--- | :--- |
| `TenantContextResolver`（請求攔截器） | 由路徑 `{tenantCode}` 解析；以**白名單快取**（`status='ACTIVE'` 之 code→UUID）比對，不接受用戶端直接傳入之 UUID；再驗證主體於該租戶具備對應授權，或該端點為本人／公開允許之跨租戶操作 |
| `TenantTransactionAspect`（交易切面） | 每個 `@Transactional` 開始後、第一個 SQL 前執行 `SELECT set_config('app.current_tenant_id', ?, true)`（第三參數 `true` 等同 `SET LOCAL`，且可參數化綁定，**禁止字串拼接 SQL**）；同時設定 `app.current_account_id` 與 `app.access_mode`（`TENANT`／`SELF`） |
| 格式驗證 | 寫入前以 UUID 解析並比對白名單；不符即 404／`RMP-TENANT-500-CONTEXT` |
| 交易強制 | Hikari `auto-commit=false`；租戶 Repository 於非交易環境被呼叫時直接拋例外（ArchUnit＋執行期守衛） |
| 殘留防護 | `SET LOCAL` 只在交易內有效，COMMIT／ROLLBACK 後自動復原；**禁止 session 層 `SET`**（CI grep 規則阻擋）；連線歸還時可選加 `RESET ALL` 雙保險 |
| 非同步／排程 | 排程與匯出作業逐租戶開啟獨立交易並設定上下文；禁止跨租戶批次單一交易 |

```sql
-- 上下文函式（STABLE；未設定回 NULL → 政策結果非真 → fail-closed）
CREATE OR REPLACE FUNCTION rmp.app_current_tenant() RETURNS uuid
  LANGUAGE sql STABLE PARALLEL SAFE AS
$$ SELECT NULLIF(current_setting('app.current_tenant_id', true), '')::uuid $$;

CREATE OR REPLACE FUNCTION rmp.app_current_account() RETURNS uuid
  LANGUAGE sql STABLE PARALLEL SAFE AS
$$ SELECT NULLIF(current_setting('app.current_account_id', true), '')::uuid $$;

CREATE OR REPLACE FUNCTION rmp.app_access_mode() RETURNS text
  LANGUAGE sql STABLE PARALLEL SAFE AS
$$ SELECT COALESCE(NULLIF(current_setting('app.access_mode', true), ''), 'NONE') $$;
```

### 4.4 RLS Policy SQL 範本

```sql
-- 範本 A：租戶隔離表（每張含 tenant_id 之表於同一遷移檔套用）
ALTER TABLE rmp.events ENABLE ROW LEVEL SECURITY;
ALTER TABLE rmp.events FORCE  ROW LEVEL SECURITY;
CREATE POLICY events_tenant_isolation ON rmp.events
  AS PERMISSIVE FOR ALL TO rmp_app
  USING      (tenant_id = rmp.app_current_tenant())
  WITH CHECK (tenant_id = rmp.app_current_tenant());
GRANT SELECT, INSERT, UPDATE ON rmp.events TO rmp_app;   -- 依表需求最小授權，不授 TRUNCATE

-- 範本 B：本人跨租戶唯讀（我的報名／我的會籍；access_mode = SELF 才生效）
CREATE POLICY registrations_self_read ON rmp.registrations
  AS PERMISSIVE FOR SELECT TO rmp_app
  USING (rmp.app_access_mode() = 'SELF'
         AND registrant_account_id = rmp.app_current_account());

-- 範本 C：帳號層隱私表（以本人帳號隔離）
ALTER TABLE rmp.privacy_erasure_requests ENABLE ROW LEVEL SECURITY;
ALTER TABLE rmp.privacy_erasure_requests FORCE  ROW LEVEL SECURITY;
CREATE POLICY erasure_self ON rmp.privacy_erasure_requests
  AS PERMISSIVE FOR ALL TO rmp_app
  USING      (account_id = rmp.app_current_account())
  WITH CHECK (account_id = rmp.app_current_account());

-- 範本 D：平台稽核唯讀（僅化名資料；rmp_platform_ro 無個資表授權）
CREATE POLICY audit_platform_ro ON rmp.audit_logs
  AS PERMISSIVE FOR SELECT TO rmp_platform_ro
  USING (true);
GRANT SELECT ON rmp.audit_logs TO rmp_platform_ro;

-- 範本 E：append-only 保護
REVOKE UPDATE, DELETE, TRUNCATE ON rmp.audit_logs, rmp.membership_history, rmp.payment_events FROM rmp_app;

-- CI 目錄檢查 1：含 tenant_id 而未同時 ENABLE + FORCE RLS 之表（必須 0 筆）
SELECT c.relname
FROM pg_class c
JOIN pg_namespace n ON n.oid = c.relnamespace
JOIN pg_attribute a ON a.attrelid = c.oid AND a.attname = 'tenant_id' AND NOT a.attisdropped
WHERE n.nspname = 'rmp' AND c.relkind IN ('r', 'p')
  AND (NOT c.relrowsecurity OR NOT c.relforcerowsecurity);

-- CI 目錄檢查 2：執行期與遷移角色不得具 superuser／BYPASSRLS（必須 0 筆）
SELECT rolname FROM pg_roles
WHERE rolname IN ('rmp_app', 'rmp_platform_ro', 'rmp_migrator') AND (rolsuper OR rolbypassrls);

-- CI 目錄檢查 3：rmp_app 不得擁有任何 rmp 物件（必須 0 筆）
SELECT c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'rmp' AND pg_get_userbyid(c.relowner) = 'rmp_app';
```

- **外鍵與唯一約束說明**：參照完整性檢查與唯一索引不受 RLS 過濾；跨租戶唯一衝突（如 Q7＝A 全域單一會籍）一律轉為通用 409，不回傳他租戶資訊。
- **超級管理者（PA）**：不經 `rmp_app` 讀取任何租戶個資表；平台稽核走 `rmp_platform_ro` 唯讀連線池；客服限時代查列 Phase 2（D-27）。

### 4.5 防跨租戶洩漏驗證策略（Testcontainers／PostgreSQL 17 整合測試矩陣）

**測試基礎**：Testcontainers 啟動 `postgres:17`（啟用 TLS、ECDSA 測試憑證），以 `rmp_migrator` 跑完全部 Flyway 後，測試一律以 `rmp_app` 連線；種子為合成地區甲（T1）與合成地區乙（T2），各含社、社友、活動、報名、付款資料。**矩陣為 Stage 4 必測、CI 必過（授權後），任一失敗即擋 PR。**

| 編號 | 情境 | 操作 | 預期結果 |
| :--- | :--- | :--- | :--- |
| T-RLS-01 | 跨租戶讀取 | 上下文 T1，`SELECT` T2 之活動／報名／會籍（以 ID 精確查詢與全表查詢） | **0 筆** |
| T-RLS-02 | 跨租戶更新 | 上下文 T1，`UPDATE` T2 列 | **影響 0 筆** |
| T-RLS-03 | 跨租戶刪除 | 上下文 T1，`DELETE` T2 列 | **影響 0 筆** |
| T-RLS-04 | 跨租戶寫入 | 上下文 T1，`INSERT` 一筆 `tenant_id = T2` | **失敗**（違反 `WITH CHECK`） |
| T-RLS-05 | 改租戶搬移 | 上下文 T1，`UPDATE … SET tenant_id = T2` | **失敗**（違反 `WITH CHECK`） |
| T-RLS-06 | 未設上下文 | 不設 `app.current_tenant_id` 直接 SELECT／INSERT 各租戶表 | SELECT **0 筆**；INSERT **失敗**（fail-closed） |
| T-RLS-07 | 非法上下文 | 設為空字串、非 UUID 字串、注入字串 | 空字串 → 0 筆；非 UUID → **轉型錯誤、交易失敗** |
| T-RLS-08 | 連線池殘留 | 連線池大小 1：交易 1 設 T1 並提交 → 交易 2 不設上下文查詢 | 交易 2 **0 筆**（證明 `SET LOCAL` 無殘留） |
| T-RLS-09 | 並行隔離 | 32 執行緒交錯以 T1／T2 上下文讀寫 | 每執行緒僅見自身租戶資料，0 筆交叉 |
| T-RLS-10 | 擁有者亦受限 | 以 `rmp_migrator`（`SET ROLE rmp_owner`）不設上下文查詢租戶表 | **0 筆**（證明 FORCE 生效） |
| T-RLS-11 | 角色屬性 | 執行 §4.4 CI 目錄檢查 1～3 | 全部 **0 筆** |
| T-RLS-12 | 本人跨租戶唯讀 | `access_mode=SELF`、帳號 A001 查我的報名 | 僅見 A001 於 T1、T2 之報名；他人 0 筆；SELF 模式 UPDATE **影響 0 筆** |
| T-RLS-13 | 超級管理者跨地區唯讀／稽核路徑隔離 | 以 `rmp_platform_ro` 讀 `audit_logs`、嘗試讀 `memberships`、嘗試寫入任何表 | 稽核可讀（僅化名）；個資表 **權限拒絕**；寫入 **唯讀交易錯誤** |
| T-RLS-14 | API 層 IDOR | T1 幹部 JWT 呼叫 `/api/admin/v1/tenants/district-b/...`，及以 T2 資源 ID 呼叫 T1 路徑 | **403／404**，且稽核記錄拒絕事件 |
| T-RLS-15 | 新表防漏 | 故意新增一張含 `tenant_id` 但未 FORCE 之測試表 | CI 目錄檢查 **失敗**（驗證守門機制有效） |
| T-TLS-01 | DB TLS | 以 `sslmode=disable` 或非 SSL 連線 | **拒絕連線** |
| T-TLS-02 | 通道綁定 | `channelBinding=require` 對 RSA／ECDSA 憑證；對 Ed25519 測試憑證 | 前者成功；後者 **失敗**（佐證禁用理由） |

---

## 五、【必納 2】i18n 多語系與 GDPR／個資法預留

### 5.1 i18n 多語系

| 面向 | 設計 |
| :--- | :--- |
| 前端語系資源 | 外置 key-based JSON：`frontend/src/locales/zh-TW/*.json`、`frontend/src/locales/en/*.json`；依命名空間分檔並延遲載入；元件內禁止寫死文字（Lint 規則檢查） |
| 語系決定順序 | ①使用者偏好 `accounts.locale`（登入後）→ ②`Accept-Language`（訪客）→ ③租戶 `default_locale` → ④`zh-TW`；僅接受租戶 `available_locales` 白名單 |
| 缺字 fallback | 使用者語系 → 租戶預設語系 → `zh-TW`；**絕不顯示 key 原文**（CI 檢查各語系 key 完整度） |
| 後端訊息 | Spring `MessageSource`（`messages_zh_TW.properties`、`messages_en.properties`）在地化 ProblemDetail 與系統信；系統信範本依語系分檔 |
| 資料庫多語內容 | **採翻譯附表策略**（`organization_translations`、`event_translations`：`tenant_id`、實體 ID、`locale`、`field_key`、`content`；UK `(tenant_id, entity_id, locale, field_key)`，受 RLS）；主表保留預設語系欄位作 fallback。**不採 JSONB 多語欄位**之理由：附表可受外鍵與 RLS 約束、可逐語系索引與稽核、新增語系不需改 Schema |
| 時區與格式 | 瞬間存 `TIMESTAMPTZ`；顯示與業務判斷（年度切換、報名截止、簽到）依租戶 `time_zone`；日期／數字格式依使用者 locale（`Intl` API） |
| Phase 1 驗收 | `zh-TW` 完整＋`en` 驗證切換機制（D-19）；切換後公開頁與登入／註冊文字正確、無 key 原文；改租戶時區後活動時間與年度判斷正確 |

### 5.2 GDPR／台灣個資法預留

**資料表邊界**

| 資料表 | 層級 | 用途與關鍵欄位 |
| :--- | :--- | :--- |
| `privacy_consent_records` | 帳號層（本人 RLS）；`tenant_id` 可為 null（平台條款）或租戶 ID（地區告知） | `account_id`、`consent_type`（TERMS／PRIVACY_NOTICE／HISTORY_PUBLIC…）、`policy_version`、`action`（GRANTED／WITHDRAWN）、`occurred_at`、`evidence_hash`；**append-only**，以最新事件判定現況 |
| `privacy_export_jobs` | 帳號層（本人 RLS） | `account_id`、`status`（QUEUED／RUNNING／READY／EXPIRED／FAILED）、`object_key_ciphertext`、`expires_at`、`download_count`、`max_downloads` |
| `privacy_erasure_requests` | 帳號層（本人 RLS） | `account_id`、`status`（SUBMITTED／VERIFYING／UNDER_REVIEW／PROCESSING／COMPLETED／REJECTED）、`requested_at`、`verified_at`、`completed_at`、`rejection_reason`、`due_at` |
| `privacy_erasure_tenant_reviews` | 租戶層（租戶 RLS） | 每個有關聯資料之租戶一筆：`erasure_request_id`、`decision`、`retention_basis`（保留事由代碼）、`reviewed_by`、`reviewed_at` |

**流程與邊界**

| 權利 | 設計 |
| :--- | :--- |
| 匯出（`GET /api/v1/me/privacy/export`） | 先 `POST /api/v1/me/privacy/export-requests`（重新驗證＋冪等鍵）建立非同步作業 → 工作者逐租戶以 `SELF` 上下文彙整**僅本人**資料（帳號、基本資料、會籍歷程、職務、報名／付款／出席、同意紀錄）→ 產出 JSON＋CSV 封裝，以 AES-256-GCM 加密存物件儲存 → `GET …/export` 回狀態與限時（建議 15 分鐘）、限本人、限次（建議 3 次）下載連結；檔案建議 7 日後刪除（D-17）；**不得夾帶他人個資** |
| 刪除／去識別化（`POST /api/v1/me/privacy/erasure-requests`） | 申請 → 重新驗證 → 各關聯租戶 DA 審查保留事由（`privacy_erasure_tenant_reviews`）→ 執行 → 完成通知 → 稽核。執行內容：①帳號狀態 `ERASED`、撤銷全部工作階段；②**加密撤銷（crypto-shredding）**：個資欄位以帳號級資料金鑰加密，刪除時銷毀該金鑰，使備份內密文亦不可還原；③可識別欄位覆寫為 null／「已去識別化使用者」；④保留結構關聯（ID、年度事實、統計）；⑤清除盲索引以釋放 Email |
| 去識別化與稽核留存界線 | 歷屆職務：保留組織與年度事實，個人顯示「已去識別化使用者」；報名／付款／出席：保留對帳必要欄位（狀態、時間、金額欄位），個人欄位去識別化；**稽核日誌不刪除、不覆寫**，本即僅存化名；備份：依輪替週期淘汰，並維護「去識別化請求清單」於還原後重放 |
| 處理時限 | GDPR 一般為一個月內回應；`due_at` 預設申請日＋30 日並以待辦提醒 DA（D-18 由董事長／法務確認） |
| PA 限制 | 平台管理者不得代查、代匯出租戶內個資；匯出／刪除全程稽核 |
| 更正與限制處理 | Phase 1 預留更正入口（`PATCH /api/v1/me`）與同意版本欄位；限制處理與異議列 Phase 2 |

---

## 六、交易與業務規則落地要點

| 規則 | 架構落地 |
| :--- | :--- |
| 並行報名不超額（PRD §3.6） | 活動列 `FOR UPDATE`＋`CHECK (confirmed_count + held_count <= capacity)` 雙重保護；Stage 4 必測「500 名額、1,000 並行請求、成功數＝500」 |
| 名額保留逾期釋放（Q10＝B） | 排程每分鐘逐租戶以 `FOR UPDATE SKIP LOCKED` 取逾期 `PENDING`，同交易釋放並遞補候補；冪等可重跑 |
| 7/1 年度切換 | 權限與年度判斷以「現在時間＋租戶時區」即時計算，不依賴排程；排程僅更新快取與產生待辦 |
| 年度確認（N-4＝A） | 狀態由日期即時推導：7/1～7/31 寬限、8/1 起未確認為待確認；`annual_confirmations` 僅記錄確認事實；必測 7/31、8/1 邊界 |
| 候任權限（Q8＝B） | 候任任派產生 `role_assignments`，範圍限下一年度草稿資源，`valid_from`＝7/1 零時（租戶時區）才取得正式權限；卸任以 `valid_to` 失效 |
| 稽核 | 登入、權限變更、審核、付款確認、簽到更正、匯出、刪除、租戶狀態變更一律寫稽核（化名） |
| 備份還原 | RPO 24 小時、RTO 8 小時；每日加密備份＋每季至少一次還原演練（D-16） |

---

## 七、部署、環境與營運

### 7.1 環境與分支

| 環境 | 用途 | 資料 | 對應發布分支 |
| :--- | :--- | :--- | :--- |
| DEV | 開發整合 | 合成資料 | `release/dev` |
| SIT | 系統整合測試 | 合成資料 | `release/sit` |
| UAT | 試點前驗收 | 合成資料（試點個資須另經組織同意且不入 Git） | `release/uat` |
| PROD | 3502 試點 | 經同意之試點資料 | `release/prod` |

- 各環境獨立資料庫、獨立金鑰與獨立 SMTP 設定（開發／UAT 僅測試信箱沙盒）；環境啟用須另經管理授權。

### 7.2 Phase 1 部署拓撲

- 單一 Spring Boot 實例（容器）＋單一 PostgreSQL 17.x（TLS 強制）＋反向代理（同源服務 SPA 與 API）；試點環境容量（記憶體、連線數、休眠限制）於 D-15 實測確認。
- 連線池建議：`rmp_app` 最大 10、`rmp_platform_ro` 最大 2（試點負載）。

### 7.3 可觀測性

- `/actuator/health` 僅內網，其餘 Actuator 端點關閉或內網限定；Micrometer 指標；`traceId` 貫穿日誌與錯誤回應；RLS fail-closed 錯誤與跨租戶拒絕事件設告警。

### 7.4 CI／CD（授權後由 `ci/*` 加入）

- 建置、單元與整合測試（含 §4.5 矩陣）、ArchUnit、OpenAPI 差異檢查、相依套件弱點掃描、秘密掃描、前端 Lint／型別檢查／語系完整度；CD 依 `XK-DOC-0046` 僅經 `release/*` 且須人工核准。

### 7.5 Rate Limiting 預設值（建議，D-21 定案）

| 端點 | 維度 | 預設 |
| :--- | :--- | :--- |
| 登入 | IP＋帳號 | 每 15 分鐘 10 次；連續失敗 5 次暫鎖 15 分鐘 |
| 註冊、密碼重設請求 | IP | 每小時 5 次＋驗證碼 |
| 訪客報名 | IP＋活動 | 每小時 10 次＋驗證碼 |
| 會籍申請 | 帳號 | 每日 5 筆（沿用 WF-01 參考值，租戶可調） |
| 一般已登入 API | 帳號 | 每分鐘 120 次 |
| 公開查詢 | IP | 每分鐘 60 次 |

---

## 八、【必納 3】N-5 資安鐵律 — Greenfield 從零建倉

### 8.1 鐵律條文

1. **新專案倉從零建立**：以空白倉初始化，依 §0.2 八目錄與公司最新標準自行建立骨架。
2. **嚴禁複製、搬移或引用**任何舊倉（盤點摘要所列三個舊倉）之：程式碼、設定檔（含各環境設定檔）、SQL 與資料傾印、種子／測試腳本、建置與部署封裝檔、Git 歷史（禁止 fork、禁止以舊倉為 template、禁止 subtree／子模組）。
3. **嚴禁沿用舊帳密與示範帳密**：舊倉、雲端簡述文件或簡報中出現之任何登入帳號、密碼、金鑰、Token 均視為已洩漏，不得出現在新倉、文件、測試或種子中；新倉所有帳密由新環境重新產生並置於 Secret Manager。
4. **需求參考僅限已去識別化文件**：舊規則只能透過本總部庫已核定之 PRD 與盤點摘要（文字規則）引用，不得回頭讀取舊倉內容作為實作來源。
5. **全新識別**：新倉使用全新名稱（D-12）、全新 JWT 簽章金鑰、全新 PII 主金鑰、全新資料庫與角色。

### 8.2 新倉開立前零殘留資安檢核清單（交 `SECURITY_AGENT` 逐項勾核）

- [ ] 新倉以空白初始化建立（非 fork、非 template、非 mirror），首個 commit 僅含 §0.2 骨架與 README／AGENTS。
- [ ] 新倉可見性為 **Private**；分支保護依 `XK-DOC-0046`（APP 八分支）設定。
- [ ] 秘密掃描對新倉全歷史 0 命中，並納入 pre-commit／CI。
- [ ] `.gitignore` 預先排除 `.env*`、金鑰檔、本機設定檔、傾印檔與建置產物。
- [ ] 設定檔僅含佔位（環境變數引用），無任何實值；`.env.example` 僅列變數名稱。
- [ ] 檔案相似度檢查：新倉原始碼與舊倉無複製片段（結果附 PR）。
- [ ] 種子與測試資料全為合成（合成地區甲／乙、合成社友編號），無真實姓名、聯絡方式、證號。
- [ ] 新環境資料庫、角色、DB 帳密、JWT 金鑰、PII 主金鑰皆為新產生，與舊系統無共用。
- [ ] 舊倉治理（Public 舊倉轉 Private、舊設定輪替、示範帳密失效、舊部署封裝檔處置）已由董事長或資安確認處置狀態（D-10；不阻擋設計，但阻擋 PROD 上線）。
- [ ] 相依套件來源僅限官方公開倉庫與公司核准之共用模組（記錄來源倉、分支與 SHA）。

---

## 九、【必納 4】Phase 2 架構預留

> Phase 1 **不建表、不實作**；以下為命名空間、資料模型與擴充點預留，確保 Phase 2 不需重構 Phase 1 核心模型。

### 9.1 扶青地圖（BizMap，對應 MAP-A～MAP-E；N-1）

| 預留項目 | 設計 |
| :--- | :--- |
| 模組命名空間 | 後端套件 `bizmap`；API 前綴 `/api/public/v1/tenants/{tenantCode}/bizmap/**`、`/api/v1/me/businesses/**`、`/api/admin/v1/tenants/{tenantCode}/bizmap/**` |
| `industry_categories`（產業分類） | 受控產業字典（平台預設＋租戶擴充）：`code`、`parent_code`、多語名稱（翻譯附表）、`sort_order`、`is_active` |
| `business_profiles`（租戶 RLS） | 名稱、產業（多對多 `business_industries`）、營業聯絡欄位（電話／Email／網站／地址）**各自加密＋各自公開開關**（`phone_public`、`email_public`、`website_public`、`address_public`），不得自動帶入會員私人值；`listing_public BOOLEAN DEFAULT FALSE` 總公開開關 |
| `business_locations`（租戶 RLS，座標模糊化） | 精確座標 `lat_exact`／`lng_exact NUMERIC(9,6)`（加密或僅內部可讀）；公開投影只輸出 `lat_public`／`lng_public NUMERIC(7,3)`（約百公尺級）或行政區中心點，由 `location_precision`（EXACT／APPROX／AREA）與 `location_public_consent_at` 控制；無同意即不上圖 |
| `business_maintainers` | 一公司多人維護（帳號關聯，納入 GDPR 匯出／刪除範圍） |
| 公開投影政策 | 地圖與列表共用同一公開政策服務，地圖不可用時列表等價可用；單筆壞座標排除不影響整批 |
| 地圖供應商 | 供應商介面抽象可替換；瀏覽器金鑰限制來源、伺服器金鑰不出現在公開頁；不自動地理編碼（座標人工確認）；供應商與費用 Phase 2 選型 |
| 曝光資格連動 | 由會籍＋年度確認（N-4）即時計算；付費廣告、付款紀錄、曝光權益三者分離（Phase 2，不含價格） |

### 9.2 三段式轉社（WF-04；N-2）

- **Phase 1 替代**：退社（`end_reason='EXIT'`）後重新申請入社；`memberships.end_reason` 已預留 `TRANSFER`，`membership_history` 可記錄完整歷程（會籍歷程表）。
- **Phase 2 資料表預留**：`membership_transfer_requests`（屬原社租戶：`tenant_id`、`account_id`、`source_membership_id`、`target_tenant_id`、`target_club_org_id`、`status`、`expires_at`）與 `membership_transfer_approvals`（屬核准方租戶：`tenant_id`、`transfer_request_id`、`approver_side` SOURCE／TARGET、`decision`）；跨租戶執行以單一受控資料庫函式（`SECURITY DEFINER`、固定 `search_path`、僅授權工作者角色）於**同一交易**完成「結束原會籍＋建立新會籍＋寫雙方歷程」，不留半筆轉社。

```mermaid
stateDiagram-v2
    [*] --> REQUESTED : 本人提出轉社申請
    REQUESTED --> SOURCE_APPROVED : 原社核准
    REQUESTED --> REJECTED : 原社拒絕（須填原因）
    REQUESTED --> CANCELLED : 本人撤回
    SOURCE_APPROVED --> TARGET_APPROVED : 目標社／地區核准
    SOURCE_APPROVED --> REJECTED : 目標方拒絕
    SOURCE_APPROVED --> EXPIRED : 逾期失效（須重審）
    TARGET_APPROVED --> COMPLETED : 本人最終確認，同一交易結束原會籍並建立新會籍
    TARGET_APPROVED --> EXPIRED : 逾期未確認
    REJECTED --> [*]
    CANCELLED --> [*]
    EXPIRED --> [*]
    COMPLETED --> [*]
```

### 9.3 其他 Phase 2 預留

- Q9 共同主辦：預留 `event_host_relations`（活動、協辦租戶、角色）與活動級授權；名冊跨租戶可見範圍須另經董事長定義。
- 線上金流：`payments`／`payment_events` 已為事件化模型，Phase 2 接金流僅新增來源類型。
- 通知中心／LINE：`todo_items` 為通知來源，Phase 2 加通道分派。

---

## 十、逐案勾選啟用分支確認表（依 `XK-DOC-0046` §1.4 專案類型對照表）

- **本案專案類型**：`APP`
- **勾選規則**：`APP` 預設勾選完整八分支；勾選本表不構成 CI/CD、建倉或發布授權。

| 啟用勾選 | 分支名稱 | 職責與 CI/CD 權限（`XK-DOC-0046` §1） | 預設啟用規則（依專案類型） |
| :---: | :--- | :--- | :--- |
| ☑ | `main` | 純文件管理、版本索引；遠端 CI 禁止、CD 禁止 | `APP`：預設 ☑ |
| ☑ | `dev` | Development 功能與修復；遠端 CI 禁止、CD 禁止 | `APP`：預設 ☑ |
| ☑ | `sit` | System Integration Testing 異動；遠端 CI 禁止、CD 禁止 | `APP`：預設 ☑ |
| ☑ | `uat` | User Acceptance Testing 異動；遠端 CI 禁止、CD 禁止 | `APP`：預設 ☑ |
| ☑ | `release/dev` | DEV 發布；唯一 CI/CD 入口之一，須 DEV 環境管理授權 | `APP`：預設 ☑ |
| ☑ | `release/sit` | SIT 發布；唯一 CI/CD 入口之一，須 SIT 環境管理授權 | `APP`：預設 ☑ |
| ☑ | `release/uat` | UAT 發布；須 UAT 當次人工發布核准及品質通過 | `APP`：預設 ☑ |
| ☑ | `release/prod` | Production 發布；須 PROD 當次人工發布核准及品質通過 | `APP`：預設 ☑ |

- **預設值彙總**：`APP` 完整八分支（另含工作分支 `<type>/XKS-2026-0008-<slug>`）。
- **備註**：無偏離預設。
- **紅線**：全公司所有分支（含 `doc/*`）一律採用標準雙親 `--merge`（禁用 Squash Merge 與 Rebase）；嚴禁將程式分支直接 Merge 到 `main`。

---

## 十一、【必納 6】PRD 剩餘開放題與技術預設建議 — 董事長一次拍板清單

> 使用方式：董事長可回覆「全部採 ARCHITECT 預設」或逐題改選；改選者由 ARCHITECT 依「影響」欄調整本規格書後升版。D-01～D-10 為 PRD 既有題（Q6–Q10、N-1～N-5），D-11 起為 Stage 3 技術題。

| 題號 | 議題 | ARCHITECT 預設技術方案 | 若改選之影響 |
| :--- | :--- | :--- | :--- |
| D-01（Q6） | 多租戶隔離策略 | **A**：共用 PG＋共用 Schema＋`tenant_id`＋複合外鍵＋**ENABLE＋FORCE RLS**（MEDIUM-01） | B（每租戶 Schema）：遷移逐 Schema、連線路由複雜；C（每租戶 DB）：連線池、備份、監控成本隨租戶線性成長；RLS 矩陣需改寫 |
| D-02（Q7） | 會籍規則 | **A**：全平台單一有效扶青會籍、所屬社審核；預留 `membership_type` | B：唯一約束改（租戶、人）；C：需主社別與權限疊加；D：兩階段審核狀態機＋複審角色 |
| D-03（Q8） | 候任幹部權限 | **B**：候任可管理下一年度草稿，7/1 正式生效 | A：移除候任草稿權限（較簡單）；C：與卸任失效原則衝突；D：租戶規則引擎，測試組合大增 |
| D-04（Q9） | 跨地區共同主辦 | **Phase 1＝A 能力**（單一主辦＋他地區帳號可報名），模型預留 `event_host_relations`，**B 之共同管理延 Phase 2** | Phase 1 即採 B：需活動級跨租戶授權與名冊可見範圍，RLS 增跨租戶政策，範圍與風險上升 |
| D-05（Q10） | 付費活動名額 | **B**：保留名額至付款期限，逾期釋放＋候補；預設保留 72 小時（租戶可調） | A：未付款長期占位；C：以已付款計名額，競態更複雜；D：活動級政策組合，測試量倍增 |
| D-06（N-1） | 扶青地圖定位 | **A**：Phase 2；Phase 1 僅 §9.1 預留 | B／C：Phase 1 新增商家實體、公開聯絡資料、地圖供應商與付費曝光，範圍與隱私風險擴大 |
| D-07（N-2） | 三段式轉社 | **A**：Phase 2；Phase 1 以退社＋重新申請替代，預留狀態機與歷程 | B：Phase 1 需跨租戶受控交易函式與雙方核准流程 |
| D-08（N-3） | 註冊門檻 | **A**：自助註冊＋Email 驗證＋幹部審核；推薦碼 Phase 2 評估 | B：需推薦碼發放、驗證、稽核與防濫用 |
| D-09（N-4） | 年度確認 | **A**：Phase 1 納入，7 月寬限／8/1 待確認，日期即時推導 | B：移除後名冊年度正確性下降，地圖曝光連動失去依據 |
| D-10（N-5） | 舊倉與雲端資產治理 | 董事長親辦或指派 `SECURITY_AGENT` 處置；**阻擋 PROD 上線、不阻擋設計** | 不處置：方案 B 風險持續 |
| D-11 | 共用模組（BASE／UPMS／ADM）引用策略 | **預設自建**對齊 SB 4.2.x 之認證／RBAC 基礎；依 `shared-module-inventory.md` 評估後，僅引入已對齊 4.2.x 且通過資安檢核之版本（記錄倉／分支／SHA） | 直接引入未對齊版本：相依衝突與升級成本；全部自建：初期工時較高但耦合最低 |
| D-12 | 新專案倉名稱與可見性 | `xk2022/xk-app-rmp`、**Private**（依 `XK-DOC-0049`；不沿用舊倉名） | 改名僅影響文件索引；設 Public 須另做揭露審查 |
| D-13 | 正式網域與 DNS | 試點採公司既有網域下之子網域（名稱待定）；自訂網域 Phase 2 | 獨立網域屬採購，須董事長核准 |
| D-14 | SMTP 服務 | 具 SPF／DKIM／DMARC 之交易信服務；開發／UAT 用沙盒 | 自架 SMTP：送達率與維運風險高 |
| D-15 | 試點環境與 PG 17 TLS | 於 XK 既有免費試點環境實測 PG 17.x、`verify-full`＋`channelBinding=require`、RSA／ECDSA 憑證與容量；不符即改用可驗證 TLS 之環境 | 放寬 TLS：違反公司 DB TLS 公版，不建議 |
| D-16 | RPO／RTO 與備份 | RPO 24 小時、RTO 8 小時；每日加密備份、每季還原演練 | RPO 1 小時：需 WAL 連續歸檔與更高成本 |
| D-17 | 資料留存期限 | 稽核日誌 3 年；付款與報名紀錄 5 年（去識別化後保留）；未驗證帳號 30 日清除；被拒申請 1 年；匯出檔 7 日；刪除請求紀錄 5 年 | 縮短：稽核與爭議舉證能力下降；延長：最小保存原則風險上升（需法務意見） |
| D-18 | 個資請求處理時限 | 受理後 30 日內完成（待辦提醒 DA） | 縮短增加 DA 負擔；延長可能不符 GDPR |
| D-19 | Phase 1 第二語系 | `en`（僅驗證切換機制） | 改其他語系：僅影響翻譯資源 |
| D-20 | 工作階段策略 | 10 分鐘 Access JWT（ES256）＋輪替式 Refresh Token（14 日、閒置 7 日失效）＋`sid/sv` 即時撤銷 | 改純伺服端 Session：需 Session 儲存與全面 CSRF 防護；延長 JWT 效期：風險窗口增加 |
| D-21 | Rate Limiting 參數 | 依 §7.5 預設值 | 放寬：濫用風險；收緊：誤擋正常使用者 |
| D-22 | 防機器人驗證供應商 | Cloudflare Turnstile（金鑰佔位） | 改其他供應商：僅影響介接層 |
| D-23 | 前端套件組合 | React Router、TanStack Query、react-i18next、React Hook Form＋Zod；UI 元件庫待 UI/UX 定案 | 改選：影響開發切片，不影響 API 契約 |
| D-24 | KMS／Secret Manager | 採託管環境 Secret Manager；PII 主金鑰與 JWT 金鑰分離、可輪替 | 以環境變數直存金鑰：輪替與稽核不足，不建議 PROD |
| D-25 | 個資匯出物件儲存 | 私有加密物件儲存＋限時簽名連結 | 存資料庫：體積與備份膨脹 |
| D-26 | Redis 導入時機 | Phase 1 不導入；多實例時導入 | Phase 1 即導入：多一元件之維運與 TLS 設定 |
| D-27 | PA 限時代查（客服支援） | Phase 2 評估；Phase 1 PA 無租戶個資讀取權 | Phase 1 納入：需限時授權、雙人覆核與完整稽核 |
| D-28 | 合成資料容量驗收 | 依 PRD §1.3（2 地區、30 社、3,000 人、500 報名）建立合成資料產生器 | 調整容量：影響效能測試基準 |

---

## 十二、阻塞項與 Stage 4 前置

| 編號 | 阻塞／前置 | 負責 | 影響 |
| :--- | :--- | :--- | :--- |
| B-01 | 董事長一次拍板 §十一（至少 D-01～D-09、D-11～D-13） | 董事長 | PRD 升版凍結與本規格書升版 |
| B-02 | `SECURITY_AGENT` 架構安檢（含 MEDIUM-01 落實確認）、`QA_AGENT` 覆核 §4.5 測試矩陣 | SECURITY／QA | 本規格書過關門檻 |
| B-03 | GM 對齊凍結版 PRD 審查（PRD 目前仍為 DRAFT） | GM | 交付 DEVELOPER 拆卡 |
| B-04 | 試點環境 PG 17.x DB TLS 與容量實測（D-15） | 維運／架構 | PROD 可行性 |
| B-05 | N-5 舊資產治理處置（D-10） | 董事長／SECURITY | 阻擋 PROD 上線 |
| B-06 | 補建 `engineering/frontend_react_vite.md` 技能切片 | GM 指派 | DEVELOPER 前端交底 |
| B-07 | 新專案倉開立（D-12）須另經管理授權；開立後本檔移入新倉 `docs/architecture/` | GM／董事長 | R2 落點合規 |

---

## 十三、資安內建與 Stage 3 交接檢核（交 `SECURITY` 與 `GM` 簽核）

> ARCHITECT 僅勾選「草稿已涵蓋」之項目，**不代表覆核通過**；覆核狀態由 SECURITY／QA／GM 填寫。

- [x] 前端自動選型（React + Vite + TypeScript SPA）與後端 `Java 21 + Spring Boot 4.2.x + PostgreSQL 17.x` 已於草稿定案（待拍板項見 §十一）。
- [x] 三張 Mermaid 藍圖（`erDiagram`、`stateDiagram-v2`、`sequenceDiagram`）皆已產出，另附系統與部署邊界圖及 Phase 2 轉社狀態圖。
- [x] 所有資料表皆包含 `id`、`created_at`、`updated_at`、`is_deleted` 與高頻查詢複合索引（§3.1、§3.4）。
- [x] API 已落實統一回傳格式＋ProblemDetail、`public`／`v1`／`admin` 路徑隔離、Spring Security + JWT（可即時撤銷）與公開表單限流＋驗證碼（§1.3、§3.5、§3.6）。
- [x] MEDIUM-01：租戶表 `ENABLE`＋`FORCE ROW LEVEL SECURITY`、非 superuser／非 `BYPASSRLS` 角色分離、`SET LOCAL` 上下文注入、防跨租戶驗證矩陣（§四）。
- [x] DB TLS：`sslmode=verify-full`、`channelBinding=require`、RSA／ECDSA 禁 Ed25519、`hostssl`、`SCRAM-SHA-256`、禁回退明文（§1.4）。
- [x] i18n／GDPR 預留與資料表邊界（§五）；N-5 零舊碼建倉鐵律與檢核清單（§八）；Phase 2 BizMap／轉社預留（§九）。
- [x] 嚴格遵循 `XK-DOC-0023` 方案 B（零憑證、零帳密、零真實個資、零特定雇主或客戶資料）。
- [ ] **資安部 `SECURITY_AGENT` 架構安檢狀態**：`待檢`
- [ ] **品保 `QA_AGENT` 測試矩陣覆核狀態**：`待檢`
- [ ] **總經理 `GROK GM` 對齊凍結版 PRD 審查狀態**：`待審`（PRD 尚未凍結）

---

## 修訂紀錄

| 版本 | 日期 | 變更 | 作者 |
| :--- | :--- | :--- | :--- |
| v0.1 | 2026-12-13 | 初稿：依總部庫 `main@3597276` 與 Stage 3 公版產出；納入 MEDIUM-01 FORCE RLS、DB TLS、i18n／GDPR 預留、N-5 零舊碼建倉鐵律、Phase 2 BizMap／轉社預留、Mermaid 藍圖、DB Schema、API 契約與董事長一次拍板清單（D-01～D-28） | ARCHITECT_AGENT |
