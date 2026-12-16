---
title: Stage 3 系統架構／DB／API 設計規格書草稿 — 扶青管理與活動系統（Rotaract Management Platform, RMP）
project: XKS-2026-0008-rotaract-rmp (XKS-2026-0008)
doc_id: S3-ARCH-1
template: 11_templates/stage3-architect-mandatory-architecture-template.md（XK-TPL-ARCH-STAGE3-SPEC）
status: draft（v1.2 修訂版，待 QA／SECURITY 複驗）
version: v1.2
created_at: 2026-12-13
revised_at: 2026-12-13
author: ARCHITECT_AGENT（XK 系統架構部）
base_commit: xplore-kaleidoscope main@e0f2961（含 PR #85、#86、#88、#89）；v0.1 基準為 main@3597276
revision_scope: v1.1＝2026-12-13 董事長定案（關閉 QA/SECURITY MEDIUM-01～05）、D-01～D-28 定案、銜接 L1 公司底座；v1.2＝2026-12-13 董事長方案 A 統一基準（關閉 QA/SECURITY R-M-01～R-M-04，對齊設計部 PR #91）
location: xplore-kaleidoscope/20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/（新專案倉 https://github.com/xk2022/xk-app-rmp〔Private〕已建立；本檔經 QA／SECURITY 複驗後移入新倉 docs/architecture/，總部庫僅留索引）
visibility: internal
---

# 系統架構與資料庫設計規格書（Stage 3 草稿）— 扶青管理與活動系統（RMP）

## 版本修訂摘要（v1.2｜2026-12-13 董事長方案 A 統一基準：關閉 QA/SECURITY R-M-01～R-M-04，與設計部 PR #91 100% 對齊）

> **退回原因**：品保與資安部複驗判定 PR #91／#92 因各自對照對方 v0.1 舊版而產生 4 項跨規格衝突。本版**以設計部 PR #91（Head `59bc064`）現行內容與董事長方案 A 為唯一基準**重新對齊，不再引用 PR #88 舊版。

| 編號 | 衝突 | v1.2 統一口徑（方案 A） | 落點 |
| :-: | :--- | :--- | :--- |
| R-M-01 | 刪除撤回／冷靜期 | 補回 **`COOLING_OFF` 7 日冷靜期**（欄位 `cooling_off_until`、DB `CHECK`、狀態機、API、Mermaid 狀態圖）；冷靜期內本人可自助撤回（`WITHDRAWN`）；冷靜期滿自動進入 `UNDER_REVIEW` 後**不可**自助撤回（`409 ERASURE_WITHDRAW_WINDOW_EXPIRED`） | §2.4、§3.3、§3.5、§5.2、§5.3.3 |
| R-M-02 | 訪客報名前是否 OTP、憑證模型 | **報名前不設 Email OTP**（免登入直接報名，保留 CAPTCHA、限流、輸入檢核、冪等鍵）；**後續管理全面統一**為「Email OTP → **15 分鐘、單次使用**之雜湊令牌」，移除可延長之工作階段憑證與確認信管理連結 | §2.5、§3.7.1～§3.7.3 |
| R-M-03 | 訪客報名清單與訪客匯出缺漏 | 補**訪客報名查詢清單端點**（`GUEST_LIST` 令牌，防列舉、限流）；補**訪客驗證後自助匯出**（非同步、15 分鐘單次下載令牌、檔案 72 小時、最多重簽 3 次，與會員一致） | §3.6、§3.7.4、§3.7.7 |
| R-M-04 | 匯出保留期與重簽次數 | 全文統一：**15 分鐘單次下載令牌＋檔案保留 72 小時＋最多重簽 3 次**（會員與訪客同一基準），已移除其他版本字樣 | §5.2、§5.3.2、§3.7.7、D-17 |

---

## 版本修訂摘要（v1.1｜2026-12-13 董事長定案：關閉 QA/SECURITY MEDIUM-01～05）

| 編號 | 議題 | v1.1 修訂落點 | 狀態 |
| :-: | :--- | :--- | :--- |
| MEDIUM-01 | 分區／扶青社組織層隔離 | §4.6 組織層 `actorScope` 查詢強制規則與跨社讀寫隔離矩陣；§4.7 同租戶跨社 IDOR 負向測試矩陣（CI 必過） | 設計已補，待 QA／SECURITY 複驗 |
| MEDIUM-02 | 訪客報名（採方案 B：Phase 1 保留免登入） | §3.7 訪客報名（v1.2：報名前免 OTP；後續管理統一 15 分鐘單次 Email 驗證令牌）、取消、匯款回報、報名清單、GDPR 驗證匯出／刪除之完整契約；§3.2／§3.3 新增資料表；§7.5 限流 | 設計已補，待 QA／SECURITY 複驗 |
| MEDIUM-03 | 反向代理真實 IP | §7.6 `ClientIpResolver` 與受信代理清單規則、XFF 防偽造、整合測試驗收案例 | 設計已補，待 QA／SECURITY 複驗 |
| MEDIUM-04／05 | GDPR（採方案 A，v1.2 對齊設計部 PR #91） | §5.2／§5.3 刪除申請 `COOLING_OFF` 7 日冷靜期、撤回端點與 `WITHDRAWN` 狀態（DB `CHECK`、§2.4 狀態圖）、本人自助申請與 15 分鐘單次下載令牌（檔案 72 小時、最多重簽 3 次） | 設計已補，待 QA／SECURITY 複驗 |
| D-01～D-28 | 一次拍板清單 | §十一 全數更新為「2026-12-13 董事長核定定案」；新倉 `xk2022/xk-app-rmp`（Private）已建立 | 已定案 |
| L1 底座 | 以扶青 RMP 為第 3 案同步抽出 L1 公司底座 | §1.6 `xk-base`／`xk-upms`（含選配 `xk-upms-tenant`）／`xk-adm`／`xk-ops-template` 對位、快照鎖 SHA 引用策略與開倉落地順序；§3.5 錯誤碼改採語意字串碼 | 已定案（對位差異列 ADR 待決） |

> **狀態：草稿（DRAFT）｜ARCHITECT 不自審、不自留 PASS**｜待 `SECURITY_AGENT`／`QA_AGENT` 獨立架構安檢、GM 對齊凍結版 PRD 審查，以及董事長就 §十一「一次拍板清單」裁示後，始得升版凍結並交付 `DEVELOPER_AGENT` 拆卡。
> **R2 落點說明**：依公版與 `XK-DEC-0009` R2，本規格書最終應置於專案獨立程式倉 `docs/`；新專案倉 `xk2022/xk-app-rmp`（Private）已於 2026-12-13 建立（D-12 定案），本檔仍暫存總部庫個案資料夾，待 QA／SECURITY 複驗後一次移入新倉 `docs/architecture/`，總部庫改留索引，不雙頭維護（移入屬管理授權動作，見 §十二 B-07）。
> **依據**：同資料夾 `stage1-audit-and-prd-draft.md`（PRD v0.2，含第五節 ARCHITECT `PASS（附條件）`）、`stage1-intake-6plus3-form.md`（v1.1）、`project-initiation-assessment.md`（v0.2）、`stage1-source-audit-summary.md`（v0.2）；公版 `11_templates/stage3-architect-mandatory-architecture-template.md`；`XK-DOC-0048` §2.1 專案類型目錄適用表。
> **資安聲明（`XK-DOC-0023` 方案 B）**：本檔零憑證、零帳密、零 Token、零真實個資、零報價／毛利／合約金額、零特定雇主或客戶資料；範例皆為合成資料（合成地區甲／乙、合成社友 A001）；主機、網段與金鑰一律以 `<佔位符>` 表示。
> **範圍界線**：本檔為架構與契約設計，不含業務程式全碼、不含開發卡拆分；SQL 片段僅為資料庫政策範本，供 Stage 4 依 Flyway 規範落地。

---

## 專案基本資訊

- **專案名稱**：扶青管理與活動系統（Rotaract Management Platform, RMP）
- **專案任務編號**：`XKS-2026-0008`
- **目標專案 Repo**：`xk2022/xk-app-rmp`（Private；2026-12-13 董事長定案並已建立；從零建倉，不可沿用任何舊倉名稱與內容，見 §八與 D-12）
- **文件版本**：v1.2（2026-12-13，依方案 A 基準關閉 R-M-01～R-M-04，對齊設計部 PR #91；v1.1 為關閉 MEDIUM-01～05、D-01～D-28 定案、銜接 L1 底座）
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
| **共用骨架匯入** | **2026-12-13 定案（D-11）：以 RMP 為第 3 案同步抽出 L1 公司底座**（`xk-base`／`xk-upms`＋選配 `xk-upms-tenant`／`xk-adm`＋`xk-ops-template`），初期以**原始碼快照鎖定 Commit SHA** 引用，跑穩後升 GitHub Packages＋Maven BOM／npm；細節見 §1.6 | 引用須記錄來源倉、SHA 與模組版本；禁止浮動分支引用；**不得引入任何 RMP 舊倉程式**（N-5） |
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
| `guest` | 訪客（免登入）Email 驗證、一次性動作令牌、訪客取消／匯款回報／GDPR 請求（§3.7） | `guest_verification_challenges`、`guest_action_tokens`、`guest_privacy_requests` |
| `todo` | 站內待辦最小版（WF-08） | `todo_items` |
| `privacy` | 同意紀錄、匯出、刪除／去識別化 | `privacy_consent_records`、`privacy_export_jobs`、`privacy_export_download_tickets`、`privacy_erasure_requests`、`privacy_erasure_tenant_reviews` |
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
| Rate Limiting | Bucket4j；預設值見 §7.5，最終值 D-21；限流鍵一律取自 `ClientIpResolver`（§7.6），禁止直接讀取 `getRemoteAddr()` 或 `X-Forwarded-For` |
| **組織層授權（MEDIUM-01）** | 租戶 RLS 之上再加一層「分區／社」`actorScope` 強制規則（§4.6）；同租戶跨社 IDOR 負向測試矩陣（§4.7）為 CI 必過門檻 |
| **訪客免登入操作（MEDIUM-02）** | 報名免 Email OTP（CAPTCHA＋限流＋輸入檢核＋冪等鍵，§3.7.3）；後續查詢清單、取消、匯款回報、GDPR 匯出與刪除一律須 Email OTP ＋ **15 分鐘單次**一次性動作令牌（§3.7），嚴禁僅憑報名編號或手機號操作 |
| 防機器人 | 註冊、訪客報名、密碼重設請求強制驗證碼（供應商 D-22，金鑰佔位） |
| CSRF | API 採 Bearer Access Token；Refresh Cookie 端點加 `SameSite=Strict`＋Origin 檢查＋雙重提交 CSRF Token |
| **敏感欄位應用層加密** | **AES-256-GCM**（每筆隨機 96-bit IV、AAD 綁定 `tenant_id`＋資料表＋欄位＋列 ID）；信封加密：資料金鑰（DEK）以 KMS 主金鑰（佔位 `kms://rmp/<env>/pii-kek`）包裹；欄位存 `key_version` 支援輪替；需查詢之欄位（Email）另存 **HMAC-SHA256 盲索引**（獨立金鑰） |
| 加密範圍 | 帳號 Email、姓名、電話、生日、訪客聯絡資料、匯款回報末五碼、匯出檔；稽核日誌僅存化名識別碼 |
| 日誌 | 結構化 JSON 日誌；個資欄位遮罩器；禁止記錄 Token、Cookie、Authorization 標頭，亦不得記錄 `X-Guest-Action-Token`、`X-Export-Ticket`、OTP 與原始 IP（僅存 HMAC 化名） |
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

### 1.6 L1 公司底座銜接（2026-12-13 董事長定案：以扶青 RMP 為第 3 案實戰驗證，同步抽出 L1）

**1.6.1 董事長定案摘要（本案適用）**

| 議題 | 定案 | 對本規格之影響 |
| :--- | :--- | :--- |
| L1／L2 抽離時機（方案 B） | 以扶青 RMP 當第 3 案，同步抽出 L1 公司底座；L2 行業模板待同業第 3 案再抽 | RMP 不再「預設自建」共用底座，改為 L1 首位消費者與驗證者（D-11） |
| 套件發佈（方案 C） | 初期快照鎖定 Commit SHA；跑穩後升 GitHub Packages＋Maven BOM／npm | §1.6.3 引用策略 |
| 統一錯誤碼（方案 B） | 全公司採語意字串碼（如 `AUTH_TOKEN_EXPIRED`） | §3.5 錯誤碼表由 `RMP-<領域>-<HTTP>-<原因>` 改為語意字串碼 |
| 舊案回填（方案 B） | Little Me、御品園不刻意大改，遇變更再漸進替換 | 不影響本案；本案不得反向修改兩案程式 |
| 多租戶預設（方案 A） | `xk-upms` 預設單租戶；SaaS 專案掛選配 `xk-upms-tenant` 啟用 PostgreSQL `FORCE ROW LEVEL SECURITY` | §四 之 RLS 範本與 §4.5 洩漏測試為 `xk-upms-tenant` 設計輸入；RMP 為首用 |

**1.6.2 RMP 能力 ↔ L1 模組對位**

| RMP 規格落點 | L1 對位模組 | 差異與處置 |
| :--- | :--- | :--- |
| 統一回傳信封、語意字串錯誤碼、全域例外（§3.5） | `xk-base-contract`、`xk-base-web`（隸屬 `xk-base`；`xk-bom` 管理版本） | RMP 保留 RFC 9457 擴充欄位（`traceId`、`errors[]`）以選配 ProblemDetail 轉接實作 |
| 必備欄位、Flyway 命名、append-only 觸發函式（§3.1、§1.5） | `xk-base-persistence` | **AD-1**：L1 現行 `BaseEntity` 為資料庫自增主鍵；RMP 規定 UUIDv7 → 須支援可插拔 ID 策略 |
| DB TLS fail-closed（§1.4） | `xk-base-datasource-tls` | 一致；RMP 之 `channelBinding=require` 與 Ed25519 禁用測試（T-TLS-01／02）回饋 L1 |
| `ClientIpResolver`、限流介面、安全標頭、三條 `SecurityFilterChain`（§1.3、§7.6） | `xk-base-security` | MEDIUM-03 規則（§7.6）為 L1 版規格：受信代理預設空、右向左剝離 |
| 欄位加密、盲索引、日誌遮罩（§1.3） | `xk-base-pii` | RMP 之 AAD 綁定 `tenant_id`＋表＋欄＋列 ID；L1 須允許呼叫端提供 AAD 內容 |
| 稽核（`audit_logs`，§3.3） | `xk-base-audit` | L1 提供 append-only 範本；`tenant_id`、化名欄位與 RLS 政策由 RMP 遷移擴充（**AD-4**） |
| 帳號、Session、JWT、Refresh 輪替、`sid／sv` 即時撤銷（§1.3） | `xk-upms-core`、`xk-upms-starter` | **AD-2**：L1 規劃為 RS256；RMP 定案 ES256 → 簽章演算法須可配置（RS256／ES256） |
| 租戶上下文、RLS 政策範本、跨租戶洩漏測試套件（§四） | `xk-upms-tenant`（選配，RMP 首用） | §4.3～§4.5 為設計輸入；組織層 `actorScope`（§4.6）屬 RMP 領域層，不納入 L1（待第二個多租戶案再評估） |
| 系統參數／字典 | `xk-adm-backend`（Phase 1 後段） | RMP 以 `tenant_settings` 自建，不阻擋；日後再對位 |
| 前端：tsconfig／eslint、design-tokens、api-client、auth-session、rbac、ui、admin-shell、i18n（§1.1） | `@xk-system/*`（F0–F7；F8 storefront-kit 屬 L2 候選，RMP 不引用），落於 `xk-adm` | Access Token 僅存記憶體（auth-session 採 memory 策略）；`react-i18next` 由 i18n 套件封裝；UI 基礎對齊設計部 D-04 |
| 部署 preflight／runbook、Dockerfile、Compose、SBOM／OSV、gitleaks 設定 | `xk-ops-template`（非 JAR 範本） | RMP `infrastructure/` 以範本起盤，僅佔位、零實值 |

**1.6.3 引用策略（初期：原始碼快照鎖定 Commit SHA）**

1. RMP 倉以 `backend/l1-lock.yaml`（前端以 lockfile）記錄 L1 來源倉、模組、**Commit SHA** 與校驗值；禁止引用 `dev`／`main`／`SNAPSHOT` 等浮動版本。
2. 預設作法：CI 於鎖定 SHA 檢出 L1 倉並建置至專案私有套件目錄；**不將 L1 原始碼複製進 RMP 倉**（避免雙頭維護與 N-5 殘留判定混淆）。環境不允許時改為 vendoring，須以 ADR 記錄並標註 SHA。
3. 升版以 PR 更新 SHA，並須重跑 §4.5 RLS 矩陣、§4.7 IDOR 矩陣與 ArchUnit；缺陷於 L1 倉修正後更新 SHA，**RMP 倉不得私改 L1 副本**。
4. 升為 GitHub Packages＋Maven BOM／npm 的條件：RMP 通過 QA／SECURITY 驗收、L1 模組契約測試穩定、BOM 發佈流程經品保與資安部覆核；由 ADR 定案。
5. N-5 相容：L1 僅限公司共用資產（`xk-base`、`xk-upms`、`xk-adm`、`xk-ops-template`），不含任何 RMP 舊倉內容；引入前由 `SECURITY_AGENT` 對各鎖定 SHA 做秘密掃描與相似度檢查，記錄來源倉與 SHA。

**1.6.4 對位差異待決（ADR 追蹤；不阻擋本規格，阻擋 Stage 4 開工）**

| 編號 | 差異 | 建議 | 負責 |
| :-: | :--- | :--- | :--- |
| AD-1 | `BaseEntity` 主鍵策略（自增 vs UUIDv7） | L1 提供可插拔 ID 生成策略；RMP 用 UUIDv7 | ARCHITECT（ADR）、品保與資安部覆核 |
| AD-2 | JWT 簽章演算法（RS256 vs ES256） | `xk-upms-core` 支援兩者可配置；RMP 用 ES256 | 同上 |
| AD-3 | API 路徑分區（L1 草案 `/api/v1/{public｜member｜admin}/**` vs 本案 `/api/public/v1`、`/api/v1`、`/api/admin/v1`） | 本案路徑符合公司 `public`／`admin` 兩區隔離硬規；建議 L1 ADR 對齊本案 | 同上 |
| AD-4 | 稽核表結構（L1 before／after vs RMP 化名＋禁個資 `detail`） | L1 範本不含個資欄位；RMP 以擴充遷移補租戶欄位 | 同上 |

**1.6.5 扶青 RMP 導入 L1 底座之開倉／落地順序（建議；開發卡由 GM／DEVELOPER 依此拆分，ARCHITECT 不代拆卡）**

| 順序 | 事項 | 負責（建議） | 前置／出口條件 |
| :-: | :--- | :--- | :--- |
| 0 | 契約凍結：L1 ADR（回應與錯誤碼、路徑分區、認證模型、AD-1～AD-4）定稿並經品保與資安部覆核 | ARCHITECT／QA／SECURITY | ADR 合入 `main` |
| 1 | 本規格 v1.1 經 QA／SECURITY 複驗；GM 完成 PRD 凍結 | QA／SECURITY／GM | 複驗通過、PRD 凍結 |
| 2 | `xk-app-rmp` 以空白初始化八目錄骨架（`XK-DOC-0048`），本檔移入 `docs/architecture/`；§8.2 零殘留檢核逐項勾核 | GM／SECURITY | 管理授權；檢核清單全綠 |
| 3 | L1 最小集先行（於各 L1 倉開發）：`xk-bom`、`xk-base-contract／web／persistence／datasource-tls／security／pii／audit`、`xk-upms-core／starter`、`xk-upms-tenant`（RLS 範本＋洩漏測試套件）、`@xk-system/*` F0–F7 最小集；`xk-ops-template` 起盤 | DEVELOPER／維運商務部 | 產出鎖定 SHA；各模組單元與契約測試通過 |
| 4 | RMP 以鎖定 SHA 起垂直切片 1：認證＋租戶上下文＋RLS 矩陣（§4.5）＋IDOR 矩陣（§4.7）＋DB TLS 自檢＋`ClientIpResolver` 驗收（§7.6） | DEVELOPER | QA／SECURITY 閘門 1 通過 |
| 5 | 後續業務切片：組織→會籍→活動→報名→付款→訪客（§3.7）→隱私（§5.3）→i18n | DEVELOPER | 各切片閘門 |
| 6 | 驗收後回饋 L1：升 1.0、發佈 GitHub Packages＋Maven BOM／npm；RMP 改為版本引用；Little Me／御品園維持「遇變更再漸進替換」 | ARCHITECT／GM | ADR 定案 |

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
    ACCOUNTS ||--o{ PRIVACY_EXPORT_JOBS : exports
    PRIVACY_EXPORT_JOBS ||--o{ PRIVACY_EXPORT_DOWNLOAD_TICKETS : issues
    TENANTS ||--o{ GUEST_VERIFICATION_CHALLENGES : verifies
    GUEST_VERIFICATION_CHALLENGES ||--o{ GUEST_ACTION_TOKENS : issues
    REGISTRATIONS ||--o{ GUEST_ACTION_TOKENS : authorizes
    TENANTS ||--o{ GUEST_PRIVACY_REQUESTS : receives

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
        text org_path "物化路徑 供 actorScope 子樹比對"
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
        varchar registration_ref UK "訪客公開編號 高熵不可列舉"
        varchar source "MEMBER GUEST"
        varchar status "PENDING WAITLISTED CONFIRMED CANCELLED"
        timestamptz hold_expires_at
        uuid idempotency_key
    }
    PAYMENTS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid registration_id FK
        varchar status "NOT_REQUIRED PENDING REPORTED PAID REFUND_PENDING REFUNDED"
        smallint report_count "訪客／本人回報上限 3"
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
        varchar status "SUBMITTED VERIFYING COOLING_OFF UNDER_REVIEW PROCESSING COMPLETED REJECTED WITHDRAWN"
        timestamptz requested_at
        timestamptz cooling_off_until "進入冷靜期起 7 日"
        timestamptz withdrawn_at
    }
    PRIVACY_EXPORT_JOBS {
        uuid id PK
        uuid account_id FK "RLS 本人"
        varchar status "QUEUED RUNNING READY EXPIRED FAILED"
        bytea package_sha256
        timestamptz file_expires_at "就緒後 72 小時"
        smallint issued_count "上限 3"
    }
    PRIVACY_EXPORT_DOWNLOAD_TICKETS {
        uuid id PK
        uuid export_job_id FK
        uuid account_id FK "RLS 本人"
        bytea ticket_hash UK "SHA-256"
        timestamptz expires_at "簽發後 15 分鐘"
        timestamptz consumed_at "下載即失效"
    }
    GUEST_VERIFICATION_CHALLENGES {
        uuid id PK
        uuid tenant_id FK "RLS"
        varchar purpose "GUEST_LIST CANCEL PAYMENT_REPORT GDPR_EXPORT GDPR_EXPORT_DOWNLOAD GDPR_ERASURE"
        bytea email_blind_index
        bytea otp_hmac
        smallint attempts
        timestamptz expires_at
    }
    GUEST_ACTION_TOKENS {
        uuid id PK
        uuid tenant_id FK "RLS"
        uuid challenge_id FK
        uuid registration_id FK "可為 null"
        varchar purpose
        bytea token_hash UK "SHA-256"
        timestamptz expires_at "15 分鐘"
        timestamptz consumed_at "單次使用"
    }
    GUEST_PRIVACY_REQUESTS {
        uuid id PK
        uuid tenant_id FK "RLS"
        varchar request_type "EXPORT ERASURE"
        bytea email_blind_index
        varchar status "ERASURE: SUBMITTED VERIFYING COOLING_OFF UNDER_REVIEW PROCESSING COMPLETED REJECTED WITHDRAWN; EXPORT: QUEUED RUNNING READY EXPIRED FAILED"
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
        SVC-->>FE: 404 ProblemDetail NOT_FOUND（不揭露存在與否）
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

### 2.4 GDPR 刪除申請狀態圖（`stateDiagram-v2`）— `COOLING_OFF` 7 日冷靜期與撤回（`WITHDRAWN`；R-M-01）

> **全文唯一口徑，與設計部 PR #91（S-15「刪除狀態機」、S-20）完全一致，帳號刪除與訪客刪除共用同一狀態機**：`SUBMITTED → VERIFYING → COOLING_OFF（7 日，可自助撤回）→ UNDER_REVIEW（DA 審查，不可自助撤回）→ PROCESSING（不可撤回）→ COMPLETED／REJECTED`；撤回僅限 `SUBMITTED／VERIFYING／COOLING_OFF`，終態 `WITHDRAWN`。董事長 2026-12-13 方案 A：補回 7 日冷靜期；冷靜期滿自動進入 `UNDER_REVIEW` 後不可自助撤回（`409 ERASURE_WITHDRAW_WINDOW_EXPIRED`）。

```mermaid
stateDiagram-v2
    [*] --> SUBMITTED : POST erasure-requests（重新驗證＋冪等鍵）
    SUBMITTED --> VERIFYING : 身分與衝突檢查（進行中報名、任職提示）
    VERIFYING --> COOLING_OFF : 驗證通過；cooling_off_until＝進入時間＋7 日；建立各租戶審查單（僅供檢視）
    COOLING_OFF --> UNDER_REVIEW : cooling_off_until 屆滿（排程條件式更新；審查單解鎖）
    UNDER_REVIEW --> PROCESSING : 各租戶審查皆完成且至少一方核准
    UNDER_REVIEW --> REJECTED : 全部租戶駁回（附法定保留事由）
    SUBMITTED --> WITHDRAWN : POST …/withdraw
    VERIFYING --> WITHDRAWN : POST …/withdraw
    COOLING_OFF --> WITHDRAWN : POST …/withdraw（cooling_off_until 前；審查單標記 VOID）
    PROCESSING --> COMPLETED : 去識別化與加密撤銷完成、寄送完成通知
    WITHDRAWN --> [*]
    REJECTED --> [*]
    COMPLETED --> [*]
    note right of COOLING_OFF
      撤回與屆滿轉 UNDER_REVIEW 皆為
      WHERE status ... 條件式更新，
      並以資料庫時間 now() 為準
    end note
    note right of UNDER_REVIEW
      不可自助撤回：
      409 ERASURE_WITHDRAW_WINDOW_EXPIRED
    end note
```

### 2.5 訪客報名與後續管理時序圖（`sequenceDiagram`）— 報名前免 OTP；管理一律 15 分鐘單次令牌（R-M-02／R-M-03）

```mermaid
sequenceDiagram
    actor G as 外部訪客（合成）
    participant FE as React SPA（公開入口）
    participant SEC as 公開 SecurityFilterChain（ClientIpResolver＋限流＋驗證碼）
    participant SVC as GuestService
    participant DB as PostgreSQL 17.x（FORCE RLS）
    participant MAIL as 交易信服務

    Note over G,SVC: 一、報名（不設 Email OTP 前置門檻）
    G->>FE: 填姓名／Email／必要欄位＋勾選個資告知
    FE->>SEC: POST /api/public/v1/tenants/{tenantCode}/events/{eventId}/guest-registrations（驗證碼＋Idempotency-Key）
    SEC->>SVC: 通過限流（IP／Email 盲索引／活動）與輸入檢核
    SVC->>DB: 同交易建立報名（FOR UPDATE 名額）；重複 Email 不報錯、不建立第二筆
    SVC-->>MAIL: 非同步寄確認信（內含報名編號；不含任何管理連結或令牌）
    SVC-->>FE: 201 同形回應（outcome 與保留期限；不回報名編號、不揭露是否重複）

    Note over G,SVC: 二、後續管理（查詢清單／取消／匯款回報／GDPR）：每個動作一次驗證、一枚 15 分鐘單次令牌
    G->>FE: 進入「管理我的訪客報名」，輸入 Email
    FE->>SEC: POST …/guest-verifications（purpose＝GUEST_LIST＋驗證碼）
    SVC->>DB: 以 Email 盲索引比對；寫入 challenge（OTP 僅存 HMAC）
    SVC-->>MAIL: 僅在該 Email 於本租戶有訪客報名時才寄 6 位數 OTP
    SVC-->>FE: 一律 202 同一回應本文（防列舉）
    G->>FE: 輸入 OTP
    FE->>SEC: POST …/guest-verifications/{challengeId}/verify
    SVC->>DB: 條件式驗證（10 分鐘內、嘗試 ≤ 5）→ 建立 guest_action_tokens（SHA-256、15 分鐘、單次）
    SVC-->>FE: 200 { actionToken }（僅此一次）
    FE->>SEC: GET …/guest-registrations（X-Guest-Action-Token）
    SVC->>DB: 同交易：令牌條件式消耗＋依 Email 盲索引查本租戶清單
    SVC-->>FE: 200 清單（含報名編號、狀態、可執行動作旗標）；令牌已失效

    G->>FE: 點「取消報名」
    FE->>SEC: POST …/guest-verifications（purpose＝CANCEL＋registrationRef）→ OTP → verify → 新令牌
    FE->>SEC: POST …/guest-registrations/{registrationRef}/cancel（X-Guest-Action-Token＋Idempotency-Key）
    SVC->>DB: 同交易：令牌條件式消耗＋狀態轉移＋稽核
    SVC-->>FE: 200（令牌失效；重放回 401 GUEST_ACTION_TOKEN_INVALID）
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
| 隱私 | `privacy_consent_records`、`privacy_export_jobs`、`privacy_export_download_tickets`、`privacy_erasure_requests` | 是（本人政策） | 帳號層隱私紀錄（§5.2、§5.3） |
| 訪客 | `guest_verification_challenges`、`guest_action_tokens`、`guest_privacy_requests` | 是（租戶政策；公開端點以路徑租戶設定上下文） | 訪客 Email OTP、一次性動作令牌、訪客 GDPR 請求（§3.7） |
| 隱私 | `privacy_erasure_tenant_reviews` | 是（租戶政策） | 各租戶 DA 審查刪除請求 |

### 3.3 關鍵欄位／型別／主外鍵（核心表）

| 資料表 | 關鍵欄位與型別 | 主鍵／唯一／外鍵 |
| :--- | :--- | :--- |
| `tenants` | `code VARCHAR(32)`、`display_name VARCHAR(120)`、`status VARCHAR(16)`、`default_locale VARCHAR(10) DEFAULT 'zh-TW'`、`available_locales TEXT[]`、`time_zone VARCHAR(40) DEFAULT 'Asia/Taipei'`、`archived_at TIMESTAMPTZ` | PK `id`；UK `code` |
| `accounts` | `email_ciphertext BYTEA`、`email_blind_index BYTEA`、`display_name_ciphertext BYTEA`、`password_hash VARCHAR(200)`、`status VARCHAR(24)`、`security_version INT NOT NULL DEFAULT 0`、`locale VARCHAR(10)`、`email_verified_at`、`disabled_at`、`erased_at`、`key_version SMALLINT` | PK；部分唯一 `email_blind_index WHERE status <> 'ERASED'` |
| `auth_sessions` | `account_id UUID`、`refresh_token_hash BYTEA`、`family_id UUID`（重放偵測）、`status`、`expires_at`、`revoked_at`、`revoke_reason VARCHAR(32)` | PK；UK `refresh_token_hash`；FK `account_id` |
| `organizations` | `parent_id UUID`、`org_type VARCHAR(16)`、`org_path TEXT`（物化路徑，如 `/<district>/<zone>/<club>`，供 `actorScope` 子樹比對，§4.6）、`code VARCHAR(32)`、`name VARCHAR(120)`（預設語系）、`status`、`disabled_at`、`version BIGINT` | UK `(tenant_id, id)`、`(tenant_id, code)`；FK `(tenant_id, parent_id)`；索引 `(tenant_id, org_path text_pattern_ops)` |
| `rotary_years` | `year_code VARCHAR(9)`、`starts_on DATE`、`ends_on DATE`（不含）、`status` | UK `(tenant_id, year_code)`；部分唯一 `(tenant_id) WHERE status='CURRENT'` |
| `membership_applications` | `account_id`、`club_org_id`、`application_type VARCHAR(16)`（JOIN／CLAIM）、`status`、`expires_at`、`decided_by`、`decision_reason VARCHAR(500)`、`proposed_start_on DATE` | 部分唯一 `(tenant_id, account_id, application_type) WHERE status='PENDING'`；FK `(tenant_id, club_org_id)` |
| `memberships` | `account_id`、`club_org_id`、`membership_type VARCHAR(16) DEFAULT 'ROTARACT'`、`valid_period DATERANGE`、`status`、`end_reason`、`source_application_id` | 排除約束 `EXCLUDE USING gist (account_id WITH =, membership_type WITH =, valid_period WITH &&)`；Q7＝A 時另建跨租戶部分唯一 `(account_id, membership_type) WHERE status='ACTIVE'`（違反時對外回通用 409，不揭露他租戶細節） |
| `appointments` | `account_id`、`organization_id`、`position_id`、`rotary_year_id`、`status`、`effective_from`、`effective_to`、`is_public BOOLEAN DEFAULT FALSE`、`visibility_changed_at` | FK `(tenant_id, organization_id)`、`(tenant_id, position_id)`、`(tenant_id, rotary_year_id)` |
| `role_assignments` | `account_id`、`role_template_id`、`scope_org_id`、`source VARCHAR(16)`（APPOINTMENT／DIRECT）、`source_appointment_id`、`rotary_year_id`、`valid_from`、`valid_to`、`revoked_at` | 權限即時計算：`valid_from <= now() < valid_to AND revoked_at IS NULL`（候任者 `valid_from` 為 7/1 租戶時區零時；Q8＝B 僅授予下一年度草稿範圍權限） |
| `events` | `host_org_id`、`rotary_year_id`、`title VARCHAR(200)`、`visibility`、`status`、`starts_at`、`ends_at`、`time_zone`、`reg_opens_at`、`reg_closes_at`、`capacity INT`、`confirmed_count INT`、`held_count INT`、`waitlist_enabled`、`allow_guest BOOLEAN NOT NULL DEFAULT TRUE`（是否開放訪客報名）、`fee_required`、`amount_minor BIGINT`、`currency CHAR(3)`、`payment_hold_hours INT`、`cancel_reason`、`version BIGINT` | CHECK `confirmed_count + held_count <= capacity`；FK `(tenant_id, host_org_id)` |
| `registrations` | `event_id`、`registrant_account_id`（訪客 null）、`registration_ref VARCHAR(16)`（高熵公開編號：CSPRNG 80-bit、Crockford Base32，不可由序號推得）、`source VARCHAR(8)`（MEMBER／GUEST）、`guest_contact_ciphertext BYTEA`、`guest_email_blind_index BYTEA`（報名時不驗證 Email，僅供重複檢查與後續管理比對）、`status`、`hold_expires_at`、`waitlist_seq INT`、`idempotency_key UUID`、`cancel_reason` | 部分唯一 `(tenant_id, event_id, registrant_account_id) WHERE status IN ('PENDING','WAITLISTED','CONFIRMED')`；訪客同理以盲索引；UK `(tenant_id, registration_ref)`；FK `(tenant_id, event_id)` |
| `payments` | `registration_id`、`status`、`amount_due_minor`、`currency`、`report_count SMALLINT NOT NULL DEFAULT 0 CHECK (report_count <= 3)`、`reported_at`、`transfer_ref_ciphertext BYTEA`、`confirmed_by`、`confirmed_at` | UK `(tenant_id, registration_id)`；狀態變更必寫 `payment_events` |
| `attendances` | `registration_id`、`status`、`checked_in_at`、`corrected_by`、`correction_reason` | UK `(tenant_id, registration_id)` |
| `todo_items` | `assignee_account_id`、`assignee_scope_org_id`、`todo_type`、`resource_type`、`resource_id`、`status`、`due_at` | 索引見 §3.4 |
| `audit_logs` | `actor_pseudonym VARCHAR(64)`（HMAC 化名）、`action`、`resource_type`、`resource_id`、`result`、`trace_id`、`detail JSONB`（禁個資）、`occurred_at` | `rmp_app` 僅 `INSERT`／`SELECT` |
| `guest_verification_challenges` | `purpose VARCHAR(24)`（GUEST_LIST／CANCEL／PAYMENT_REPORT／GDPR_EXPORT／GDPR_EXPORT_DOWNLOAD／GDPR_ERASURE）、`email_blind_index BYTEA`、`registration_id UUID`（可為 null）、`guest_privacy_request_id UUID`（可為 null）、`otp_hmac BYTEA`（HMAC-SHA256；金鑰佔位 `kms://rmp/<env>/guest-otp-pepper`，禁存明文 OTP）、`attempts SMALLINT`、`max_attempts SMALLINT DEFAULT 5`、`send_count SMALLINT`、`status`（PENDING／VERIFIED／LOCKED／EXPIRED）、`ip_pseudonym VARCHAR(64)`、`expires_at`（建立後 10 分鐘）、`verified_at` | PK；FK `(tenant_id, registration_id)`；索引 `(tenant_id, email_blind_index, created_at DESC)` |
| `guest_action_tokens` | `challenge_id`、`purpose`、`registration_id`（可為 null）、`guest_privacy_request_id`（可為 null）、`email_blind_index BYTEA`、`token_hash BYTEA`（SHA-256；令牌 256-bit 高熵，僅回應本文出現一次）、`expires_at`（簽發後 15 分鐘）、`consumed_at`（單次使用） | PK；UK `token_hash`；FK `(tenant_id, challenge_id)` |
| `guest_privacy_requests` | `request_type`（EXPORT／ERASURE）、`email_blind_index`、`status`（ERASURE：SUBMITTED／VERIFYING／COOLING_OFF／UNDER_REVIEW／PROCESSING／COMPLETED／REJECTED／WITHDRAWN，與會員刪除同一狀態機；EXPORT：QUEUED／RUNNING／READY／EXPIRED／FAILED，與會員匯出同一狀態集）、`due_at`、`cooling_off_until`（ERASURE；進入冷靜期＋7 日）、`retention_basis`、`decided_by`、`withdrawn_at`、`package_sha256 BYTEA`、`object_key_ciphertext BYTEA`、`ready_at`、`file_expires_at`（`ready_at`＋72 小時）、`issued_count SMALLINT NOT NULL DEFAULT 0`、`max_issuances SMALLINT NOT NULL DEFAULT 3`、`CHECK (issued_count <= max_issuances)`；`CHECK` 依 `request_type` 限制 `status` 集合 | PK；部分唯一 `(tenant_id, email_blind_index, request_type) WHERE status IN ('SUBMITTED','VERIFYING','COOLING_OFF','UNDER_REVIEW','PROCESSING','QUEUED','RUNNING','READY')`（同類型進行中僅一筆） |
| `privacy_export_jobs` | `account_id`、`status`、`object_key_ciphertext BYTEA`、`package_sha256 BYTEA`、`package_size_bytes BIGINT`、`ready_at`、`file_expires_at`（`ready_at`＋72 小時）、`issued_count SMALLINT NOT NULL DEFAULT 0`、`max_issuances SMALLINT NOT NULL DEFAULT 3`、`CHECK (issued_count <= max_issuances)` | PK；索引 `(account_id, created_at DESC)`；部分唯一 `(account_id) WHERE status IN ('QUEUED','RUNNING')` |
| `privacy_export_download_tickets` | `export_job_id`、`account_id`、`ticket_hash BYTEA`（SHA-256；令牌 256-bit 高熵）、`expires_at`（簽發後 15 分鐘）、`consumed_at`（下載即失效）、`ip_pseudonym` | PK；UK `ticket_hash`；FK `export_job_id` |
| `privacy_erasure_requests` | `account_id`、`status VARCHAR(16)`、`requested_at`、`verified_at`、`cooling_off_until TIMESTAMPTZ`（進入 `COOLING_OFF` 時＝`now()`＋7 日；`CHECK ((status='COOLING_OFF') <= (cooling_off_until IS NOT NULL))`）、`withdrawn_at`、`withdraw_reason VARCHAR(200)`、`completed_at`、`rejection_reason`、`due_at`（申請日＋30 日，含冷靜期）；`CHECK (status IN ('SUBMITTED','VERIFYING','COOLING_OFF','UNDER_REVIEW','PROCESSING','COMPLETED','REJECTED','WITHDRAWN'))`；`CHECK ((status = 'WITHDRAWN') = (withdrawn_at IS NOT NULL))` | PK；部分唯一 `(account_id) WHERE status IN ('SUBMITTED','VERIFYING','COOLING_OFF','UNDER_REVIEW','PROCESSING')`（進行中僅一筆；撤回後可重新申請，重新計算冷靜期） |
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
| `organizations` | `idx_org_tenant_path` | `(tenant_id, org_path text_pattern_ops)` | `actorScope` 子樹比對（§4.6） |
| `registrations` | `idx_reg_tenant_ref` | `UNIQUE (tenant_id, registration_ref)` | 訪客以報名編號查詢（§3.7） |
| `guest_verification_challenges` | `idx_gvc_tenant_email_time` | `(tenant_id, email_blind_index, created_at DESC)` | 訪客 OTP 發送頻率與鎖定判斷 |
| `guest_action_tokens` | `idx_gat_token_hash` | `UNIQUE (token_hash)` | 令牌條件式消耗 |
| `privacy_export_download_tickets` | `idx_pedt_ticket_hash` | `UNIQUE (ticket_hash)` | 下載令牌條件式消耗 |
| `privacy_erasure_requests` | `idx_per_account_active` | `(account_id) WHERE status IN ('SUBMITTED','VERIFYING','COOLING_OFF','UNDER_REVIEW','PROCESSING')` | 撤回與進行中檢查 |
| `privacy_erasure_requests` | `idx_per_cooling_due` | `(cooling_off_until) WHERE status = 'COOLING_OFF'` | 冷靜期屆滿排程掃描（冪等條件式轉 `UNDER_REVIEW`） |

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
  "code": "EVENT_CAPACITY_FULL",
  "message": "活動名額已滿，可加入候補。",
  "timestamp": "2026-12-13T00:00:00+08:00",
  "traceId": "<trace-id>",
  "errors": [ { "field": "eventId", "reason": "CAPACITY_FULL" } ]
}
```

- `detail`／`message` 依 `Accept-Language` 在地化；錯誤內容不得含個資、SQL、堆疊或他租戶資訊。

**錯誤碼表（2026-12-13 董事長定案：全公司統一採語意字串碼，不再採 `RMP-<領域>-<HTTP>-<原因>` 編碼；對位 `xk-base-contract` `ErrorCode`，§1.6）**

| 錯誤碼（`code`） | HTTP | 說明 |
| :--- | :---: | :--- |
| `VALIDATION_FAILED` | 400 | 欄位驗證失敗（`errors[]` 列欄位） |
| `MALFORMED_REQUEST` | 400 | 請求本文無法解析或標頭格式不合 |
| `UNAUTHORIZED` | 401 | 未登入、JWT 無效、工作階段已撤銷或帳號停用 |
| `AUTH_STEP_UP_REQUIRED` | 401 | 需重新驗證（個資匯出／刪除、下載令牌簽發） |
| `GUEST_VERIFICATION_FAILED` | 401 | 訪客 Email OTP 驗證失敗、過期或已鎖定（不區分原因，防列舉） |
| `GUEST_ACTION_TOKEN_INVALID` | 401 | 訪客動作令牌缺漏、過期、已使用或用途／對象不符 |
| `FORBIDDEN` | 403 | 已登入但權限不足 |
| `AUTH_SCOPE_FORBIDDEN` | 403 | 組織層 Scope 不足（分區／社範圍外之集合查詢或操作，§4.6） |
| `NOT_FOUND` | 404 | 資源不存在**、屬其他租戶或屬 Scope 外**（統一回 404 防列舉） |
| `TENANT_INACTIVE` | 404 | 租戶不存在、暫停或封存 |
| `METHOD_NOT_ALLOWED` | 405 | 方法不被允許（不洩漏資源存在性） |
| `CONCURRENT_MODIFICATION` | 409 | 樂觀鎖版本衝突 |
| `EVENT_CAPACITY_FULL` | 409 | 名額已滿 |
| `REGISTRATION_DUPLICATE` | 409 | 重複報名 |
| `MEMBERSHIP_CONFLICT` | 409 | 會籍或申請衝突（已有有效會籍／待審申請／冷卻中） |
| `IDEMPOTENCY_IN_PROGRESS` | 409 | 相同冪等鍵處理中 |
| `ERASURE_WITHDRAW_WINDOW_EXPIRED` | 409 | 刪除申請已超過可撤回窗口（`COOLING_OFF` 已屆滿而進入 `UNDER_REVIEW`／`PROCESSING`／已終結），無法自助撤回 |
| `PRIVACY_REQUEST_IN_PROGRESS` | 409 | 已有同類型進行中之匯出／刪除請求 |
| `PRIVACY_EXPORT_NOT_READY` | 409 | 匯出尚未就緒（`QUEUED`／`RUNNING`） |
| `PRIVACY_EXPORT_LINK_EXHAUSTED` | 409 | 下載令牌簽發次數已達上限（3 次） |
| `PRIVACY_EXPORT_EXPIRED` | 410 | 匯出檔已逾 72 小時保存期或下載令牌已過期／已使用 |
| `IDEMPOTENCY_KEY_MISMATCH` | 422 | 相同冪等鍵但請求內容不同 |
| `INVALID_STATE_TRANSITION` | 422 | 非法狀態轉移（例：已取消活動不可復活） |
| `PAYMENT_REPORT_NOT_ALLOWED` | 422 | 付款或報名狀態不允許匯款回報（非待付款／待核帳、保留期限已過、回報次數已達上限） |
| `RATE_LIMITED` | 429 | 觸發限流（附 `Retry-After`） |
| `TENANT_CONTEXT_MISSING` | 500 | 租戶上下文缺失（fail-closed；屬程式缺陷，告警） |
| `INTERNAL_ERROR` | 500 | 未預期錯誤（僅回 `traceId`） |

- **命名規則**：基礎碼沿用 L1 契約（`VALIDATION_FAILED`、`UNAUTHORIZED`、`FORBIDDEN`、`NOT_FOUND`、`INTERNAL_ERROR` 等）；領域碼採 `<DOMAIN>_<REASON>` 大寫底線語意字串；碼值一經發布不得改義，新增須經契約變更（`XK-DOC-0040`）；HTTP 狀態碼與語意字串碼分離，前端僅依 `code` 分支。

**分頁規範**：`page`（0 起）、`size`（預設 20、上限 100）、`sort=field,asc|desc`（僅白名單欄位）；稽核日誌與大型清單改用游標分頁（`cursor`＋`limit`，回 `nextCursor`）。

**冪等鍵規範**：會建立資源或產生副作用之 `POST`（報名、訪客報名、匯款回報、付款確認、個資匯出／刪除申請、CSV 匯入）**必帶** `Idempotency-Key: <UUID>`；伺服端以（租戶、主體、鍵）保存請求雜湊與回應 24 小時；同鍵同內容回放原回應、同鍵不同內容回 422、處理中回 409。

**其他**：行政端更新用 `ETag`／`If-Match`；所有回應帶 `X-Trace-Id`；API 版本以路徑 `v1` 表示，破壞性變更另開 `v2`。

### 3.6 公開與後台 API 路徑隔離與端點清單

- **公開 API（無須登入）**：`/api/public/v1/**`——註冊、報名、密碼重設等表單強制 **Rate Limiting＋驗證碼／防機器人**；僅輸出公開投影白名單欄位。
- **本人 API（須登入）**：`/api/v1/**`——**Spring Security＋JWT**；`/api/v1/me/**` 走本人 RLS 政策；跨租戶報名以路徑租戶設定上下文。
- **管理後台 API（強制驗證）**：`/api/admin/v1/**`——**Spring Security＋JWT＋RBAC＋租戶／組織 Scope**；路徑 `{tenantCode}` 須與主體授權範圍相符，且資源 ID 與篩選條件另受 §4.6 組織層 `actorScope` 強制規則約束（分區／社範圍外一律 403 或 404）；`/api/admin/v1/platform/**` 僅 PA，且**無租戶個資讀取權**。

**A. 公開端點（`/api/public/v1`）**

| 路徑 | Method | 驗證與限流規則 | 說明 |
| :--- | :---: | :--- | :--- |
| `/tenants/{tenantCode}` | GET | 公開快取 | 地區公開資訊與品牌 |
| `/tenants/{tenantCode}/organizations` | GET | 公開快取、分頁 | 扶青社公開清單 |
| `/tenants/{tenantCode}/events` | GET | 公開快取、分頁、防列舉 | 公開行事曆（`from`／`to` 篩選） |
| `/tenants/{tenantCode}/events/{eventId}` | GET | 公開快取 | 公開活動詳情 |
| `/tenants/{tenantCode}/guest-verifications` | POST | **限流（IP／Email 盲索引／報名編號）＋驗證碼**；一律回 202 | 訪客後續管理之 Email OTP 驗證請求（`purpose`：`GUEST_LIST`／`CANCEL`／`PAYMENT_REPORT`／`GDPR_EXPORT`／`GDPR_EXPORT_DOWNLOAD`／`GDPR_ERASURE`；§3.7.2）；**報名本身不需此步** |
| `/tenants/{tenantCode}/guest-verifications/{challengeId}/verify` | POST | 限流＋嘗試上限 5 次 | 驗證 OTP，換發一次性動作令牌（§3.7.2） |
| `/tenants/{tenantCode}/events/{eventId}/guest-registrations` | POST | **驗證碼（CAPTCHA）＋冪等鍵＋限流＋輸入檢核（免登入、免 Email OTP）** | 外部訪客報名（§3.7.3；Phase 1 免登入，方案 B） |
| `/tenants/{tenantCode}/guest-registrations` | GET | 動作令牌（`GUEST_LIST`，單次）＋限流 | **訪客報名查詢清單**（本租戶內該已驗證 Email 之報名與資料請求紀錄；§3.7.4） |
| `/tenants/{tenantCode}/guest-registrations/{registrationRef}/cancel` | POST | **動作令牌（CANCEL）＋冪等鍵＋限流** | 訪客取消報名（§3.7.5） |
| `/tenants/{tenantCode}/guest-registrations/{registrationRef}/payment-reports` | POST | **動作令牌（PAYMENT_REPORT）＋冪等鍵＋限流** | 訪客匯款回報（§3.7.6） |
| `/tenants/{tenantCode}/guest-privacy/export-requests` | POST | 動作令牌（GDPR_EXPORT）＋冪等鍵 | 訪客申請個資匯出（§3.7.7） |
| `/tenants/{tenantCode}/guest-privacy/exports/{requestId}/download` | GET | 動作令牌（GDPR_EXPORT_DOWNLOAD，單次） | 訪客下載匯出檔（§3.7.7） |
| `/tenants/{tenantCode}/guest-privacy/erasure-requests` | POST | 動作令牌（GDPR_ERASURE）＋冪等鍵 | 訪客申請刪除／去識別化（§3.7.7） |
| `/tenants/{tenantCode}/guest-privacy/erasure-requests/{requestId}/withdraw` | POST | 動作令牌（`GDPR_ERASURE`，綁定該請求，單次） | 訪客於 `COOLING_OFF` 內撤回刪除申請（§3.7.7） |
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
| `/me/privacy/export-requests` | POST | JWT＋**重新驗證**＋冪等鍵＋每日上限（1 次進行中、每日 3 次） | 本人自助申請個資匯出，建立非同步作業，回 202＋`exportId`（§5.3） |
| `/me/privacy/export` | GET | JWT | 取得最近一次匯出作業狀態（等同 `/me/privacy/exports/{latestId}`） |
| `/me/privacy/exports/{exportId}` | GET | JWT（本人 RLS） | 匯出作業狀態；`READY` 時回 `sha256`、`sizeBytes`、`fileExpiresAt`、`remainingDownloads`（不含下載位址） |
| `/me/privacy/exports/{exportId}/download-links` | POST | JWT＋**重新驗證（10 分鐘內）**＋冪等鍵＋限流 | 簽發**一次性下載令牌**（15 分鐘、單次、計入 3 次上限；§5.3） |
| `/me/privacy/exports/{exportId}/download` | GET | JWT＋`X-Export-Ticket` 標頭（令牌）＋限流 | 串流下載匯出檔；**令牌於開始傳輸前即原子消耗**；回 `X-Content-SHA256` |
| `/me/privacy/erasure-requests` | POST | JWT＋**重新驗證**＋冪等鍵 | 本人自助申請刪除／去識別化 |
| `/me/privacy/erasure-requests/{requestId}` | GET | JWT（本人 RLS） | 查詢刪除申請進度（`SUBMITTED／VERIFYING／COOLING_OFF／UNDER_REVIEW／PROCESSING／COMPLETED／REJECTED／WITHDRAWN`；回 `coolingOffUntil`、`withdrawable`） |
| `/me/privacy/erasure-requests/{requestId}/withdraw` | POST | JWT＋冪等 | **撤回刪除申請**（僅 `SUBMITTED／VERIFYING／COOLING_OFF`〔冷靜期內〕可撤回；進入 `UNDER_REVIEW` 後 `409 ERASURE_WITHDRAW_WINDOW_EXPIRED`；§5.3.3） |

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
| `/privacy/erasure-reviews`、`/privacy/erasure-reviews/{id}/decision` | GET／POST | DA | 審查會員刪除請求（保留事由）；**`COOLING_OFF` 期間僅可檢視、決策回 `409 INVALID_STATE_TRANSITION`**；`UNDER_REVIEW` 起可決策；已 `WITHDRAWN` 之審查單標記 `VOID` 不再受理 |
| `/privacy/guest-requests`、`/privacy/guest-requests/{id}/decision` | GET／POST | DA | 審查訪客刪除請求（`COOLING_OFF` 僅檢視）、查看訪客匯出請求狀態（僅本租戶；§3.7.7；匯出無管理者處理入口） |
| `/audit-logs` | GET | DA（唯讀、游標分頁） | 地區業務稽核 |

**D. 平台端點（`/api/admin/v1/platform`，僅 PA）**

| 路徑 | Method | 說明 |
| :--- | :---: | :--- |
| `/tenants`、`/tenants/{tenantId}` | GET／POST／PUT | 租戶建立與品牌設定 |
| `/tenants/{tenantId}/activate`、`/suspend`、`/archive` | POST | 生命週期（封存不刪資料） |
| `/tenants/{tenantId}/initial-admin` | POST | 指派首任地區管理者（以邀請信，PA 不讀取個資） |
| `/tenants/{tenantId}/usage` | GET | 彙總使用量（僅計數，無個資） |
| `/audit-logs` | GET | 平台稽核（化名、經 `rmp_platform_ro` 唯讀） |

### 3.7 訪客（免登入）報名與後續管理完整契約（MEDIUM-02 方案 B；v1.2 依董事長方案 A 統一基準修訂，關閉 R-M-02／R-M-03）

> **定案（與設計部 PR #91 S-02、S-17～S-20 一致）**：
> 1. **報名前不卡 Email OTP**：Phase 1 免登入直接報名，防護為 CAPTCHA、限流、輸入檢核與冪等鍵。
> 2. **後續管理全面統一**：查詢報名清單、取消報名、匯款回報、GDPR 刪除與自助匯出，一律先通過 Email OTP，換發 **15 分鐘、單次使用**之雜湊令牌；**不存在**可延長之工作階段憑證、不存在確認信內之管理連結、驗證有效期內亦不免再次驗證。
> 3. **路徑決策**：訪客端點一律掛於 `/api/public/v1/tenants/{tenantCode}/…`，不提供僅憑 `eventId` 之無租戶路徑——租戶上下文（RLS）必須由白名單 `tenantCode` 解析後才能設定（§4.3）。

**3.7.1 設計原則**

| # | 原則 | 落地 |
| :-: | :--- | :--- |
| 1 | **報名免 OTP，以多重防護取代** | 報名端點須通過：驗證碼（CAPTCHA，供應商 D-22）、限流（IP／Email 盲索引／活動，§7.5）、輸入檢核（Email 格式與長度、欄位白名單、本文大小上限）、`Idempotency-Key`；每活動每 Email 僅一筆進行中報名（盲索引部分唯一索引）；同租戶每 Email 進行中訪客報名上限 5 筆（租戶可調）；活動設定 `allow_guest` 旗標，DA／EO 可隨時關閉訪客報名 |
| 2 | **防列舉：報名回應同形** | 無論該 Email 是否已有報名，一律回 `201` 同形本文（`outcome` 為依當下名額計算之「若為新報名會得到之結果」，重複者**不**新建資料、不占名額）；**回應不含報名編號**；報名編號只經確認信寄送。兩條路徑執行相同步驟數並皆入列寄信，延遲不可區分；重複者寄「你已有報名，如需管理請至訪客管理入口」說明信（不含令牌或連結） |
| 3 | **未驗證 Email 之殘餘風險與緩解**（須列入 QA／SECURITY 殘餘風險接受項） | 風險：他人以你的 Email 代報名、占名額、對第三方 Email 寄確認信。緩解：①CAPTCHA＋限流；②確認信每 Email 每活動 24 小時最多 1 封，且不含任何管理連結或令牌；③信末附「非本人報名請至訪客管理入口取消」；④付費活動僅保留名額至付款期限（預設 72 小時）逾期自動釋放；⑤活動可關閉訪客報名；⑥單一活動訪客報名暴增（超過近期基準 10 倍）告警；⑦後續任何管理動作皆須證明郵箱所有權，冒名者無法取消、改動或讀取他人報名 |
| 4 | **一次性動作令牌** | 驗證成功換發不透明 256-bit 令牌（CSPRNG），資料庫僅存 SHA-256；**15 分鐘、單次使用、綁定 `purpose`＋對象（`registration_id`／`guest_privacy_request_id`）＋Email 盲索引**；僅以 `X-Guest-Action-Token` 標頭傳遞，**禁止出現在 URL、日誌、Referer**；消耗採條件式更新 `WHERE consumed_at IS NULL AND expires_at > now()`，與業務狀態轉移同一交易；令牌之 `purpose` 不可轉用（`GUEST_LIST` 令牌不能取消） |
| 5 | **OTP 保護** | 6 位數 CSPRNG；僅存 HMAC-SHA256（金鑰佔位 `kms://rmp/<env>/guest-otp-pepper`）；10 分鐘過期；單一 challenge 最多嘗試 5 次、超過即 `LOCKED`；重寄間隔 ≥ 60 秒、單一 challenge 最多寄 3 次；常數時間比對 |
| 6 | **每個動作一次驗證（取捨）** | 單次令牌使「驗證一次＝完成一個動作」；UI 流程為「選擇動作 → 取得驗證碼 → 驗證 → 送出」。**設計部 S-17 之「延長驗證」與「驗證有效期內免再次輸入」須移除**（§5.3.1、B-09）；OTP 寄送沿用 60 秒節流與每小時次數上限 |
| 7 | **冪等與稽核** | 所有訪客 `POST` 必帶 `Idempotency-Key`；驗證請求、驗證成功／失敗、令牌簽發／消耗、狀態變更寫稽核（化名：Email 盲索引、IP 以 HMAC 化名；不記錄 OTP、令牌、明文 Email） |
| 8 | **回應最小化** | 回應僅含 `registrationRef`（僅清單與管理動作）、狀態與必要時間；Email 與電話一律遮罩，不回傳加密欄位或內部 ID |
| 9 | **租戶與 RLS** | 訪客相關三表皆含 `tenant_id`，同一遷移檔 `ENABLE`＋`FORCE ROW LEVEL SECURITY`＋範本 A 政策（§4.4）；公開端點以路徑租戶設定上下文，`access_mode=TENANT` |

**3.7.2 驗證端點（後續管理專用；報名不使用）**

`POST /api/public/v1/tenants/{tenantCode}/guest-verifications`

```json
{
  "purpose": "CANCEL",
  "email": "<guest-email>",
  "registrationRef": "<registration-ref>",
  "captchaToken": "<captcha-token>"
}
```

| `purpose` | 必填欄位 | 綁定對象 | 備註 |
| :--- | :--- | :--- | :--- |
| `GUEST_LIST` | `email` | Email 盲索引 | 僅在該 Email 於本租戶有訪客報名或資料請求時才實際寄出 OTP |
| `CANCEL`／`PAYMENT_REPORT` | `email`、`registrationRef` | `registration_id` | 僅 `source=GUEST`；Email 盲索引須與該報名相符才寄信 |
| `GDPR_EXPORT`／`GDPR_ERASURE` | `email`；撤回刪除另帶 `requestId` | Email 盲索引（撤回綁定 `guest_privacy_request_id`） | 範圍限**本租戶**內以該 Email 為聯絡人之訪客資料；撤回須重新驗證 |
| `GDPR_EXPORT_DOWNLOAD` | `email`、`requestId` | `guest_privacy_request_id` | 匯出就緒後下載用；每次驗證計入簽發上限 3 次（§3.7.7） |

- **回應**：一律 `202` `{"code":"SUCCESS","message":"OK","data":{"challengeId":"<uuid>","expiresInSeconds":600,"resendAfterSeconds":60},"timestamp":"…"}`（條件不符時 `challengeId` 亦為隨機 UUID，驗證時失敗；不寄信）。
- **限流**：同 Email 盲索引每小時 5 次、同 `registrationRef` 每小時 5 次、同來源 IP（`ClientIpResolver`，§7.6）每小時 10 次，皆需先通過驗證碼；超限 `429 RATE_LIMITED`（附 `Retry-After`）。

`POST /api/public/v1/tenants/{tenantCode}/guest-verifications/{challengeId}/verify`，本文 `{"otp":"<6-digit>"}`

- **成功**：`200` `data = { "actionToken": "<opaque-256bit>", "purpose": "CANCEL", "expiresInSeconds": 900 }`（令牌僅此一次出現於回應本文，`Cache-Control: no-store`）。
- **失敗**：`401 GUEST_VERIFICATION_FAILED`（不分原因）；累計 5 次失敗 → challenge `LOCKED`，並對同 Email 盲索引暫停新驗證 15 分鐘。

**3.7.3 訪客報名（免登入、免 Email OTP）**

`POST /api/public/v1/tenants/{tenantCode}/events/{eventId}/guest-registrations`｜標頭：`Idempotency-Key`

```json
{
  "email": "<guest-email>",
  "displayName": "<guest-display-name>",
  "phone": "<guest-phone-optional>",
  "answers": { "<field-key>": "<value>" },
  "consents": [ { "type": "PRIVACY_NOTICE", "policyVersion": "<policy-version>" } ],
  "captchaToken": "<captcha-token>"
}
```

- 成功 `201`：`data = { "outcome": "CONFIRMED｜PENDING_PAYMENT｜WAITLISTED", "holdExpiresAt": "<付費活動保留期限，其餘為 null>", "emailNotice": true }`；**不含報名編號**（見 §3.7.1 原則 2）。名額規則同 §六（`FOR UPDATE`＋`CHECK`）。
- 重複報名：回同形 `201`，不新建資料；超過「每 Email 進行中上限 5 筆」→ `429 RATE_LIMITED`；活動不存在、非公開或 `allow_guest=false` → `404 NOT_FOUND`。
- 同意紀錄寫入 `privacy_consent_records`（訪客以 Email 盲索引關聯，無 `account_id`）；聯絡資料以 AES-256-GCM 加密；Email 與姓名不寫入日誌。
- 確認信由非同步佇列寄出，內含報名編號與管理入口說明，**不含任何令牌、驗證碼或一次性連結**。

**3.7.4 訪客報名查詢清單（R-M-03 新增）**

`GET /api/public/v1/tenants/{tenantCode}/guest-registrations`｜標頭：`X-Guest-Action-Token`（purpose＝`GUEST_LIST`，單次）

```json
{
  "code": "SUCCESS", "message": "OK", "timestamp": "2026-12-13T00:00:00+08:00",
  "data": {
    "items": [
      {
        "registrationRef": "<registration-ref>",
        "event": { "eventId": "<uuid>", "title": "<event-title>", "startsAt": "2026-03-21T18:30:00+08:00", "timeZone": "Asia/Taipei", "status": "PUBLISHED" },
        "status": "PENDING",
        "payment": { "status": "PENDING", "holdExpiresAt": "2026-03-10T23:59:00+08:00" },
        "actions": { "cancel": true, "paymentReport": true }
      }
    ],
    "privacyRequests": [
      { "requestId": "<uuid>", "type": "ERASURE", "status": "COOLING_OFF", "coolingOffUntil": "2026-12-28T09:00:00+08:00", "withdrawable": true }
    ]
  }
}
```

| 項目 | 規則 |
| :--- | :--- |
| 範圍 | 僅**本租戶**內以該已驗證 Email 盲索引為聯絡人之 `source=GUEST` 報名與訪客資料請求；他地區資料不回（設計部 A-05）；最近 50 筆，依建立時間遞減，**無分頁**（令牌單次使用） |
| 令牌 | `GUEST_LIST` 於請求開始即條件式消耗；重放 `401 GUEST_ACTION_TOKEN_INVALID`；清單內之 `actions` 僅為 UI 提示，**實際執行仍須另取 `CANCEL`／`PAYMENT_REPORT` 令牌** |
| 防列舉 | OTP 僅在有紀錄時寄出（§3.7.2）；驗證成功但無紀錄 → `200` 空陣列；回應不含 Email、電話、完整姓名、末五碼、內部 ID；`Cache-Control: no-store` |
| 限流 | 每令牌僅一次；每 IP 每分鐘 10 次、每 Email 盲索引每小時 10 次 |

**3.7.5 訪客取消報名**

`POST /api/public/v1/tenants/{tenantCode}/guest-registrations/{registrationRef}/cancel`｜標頭：`X-Guest-Action-Token`（purpose＝`CANCEL`，綁定該報名）、`Idempotency-Key`｜本文：`{"reason":"<optional-max-200>"}`

| 項目 | 規則 |
| :--- | :--- |
| 前置條件 | 報名 `source=GUEST`；狀態 `PENDING／WAITLISTED／CONFIRMED`；活動尚未開始且未結案，否則 `422 INVALID_STATE_TRANSITION` |
| 驗證 | 令牌有效、未使用、purpose 與綁定報名一致；`registrationRef` 與令牌綁定不符 → `401 GUEST_ACTION_TOKEN_INVALID`（不揭露報名是否存在） |
| 同交易效果 | 令牌條件式消耗 → 報名 `CANCELLED` → 釋放名額並遞補候補（§六）→ 已付款者付款轉 `REFUND_PENDING`（未入帳者僅於 `payment_events` 記 `REGISTRATION_CANCELLED`）→ 稽核 |
| 重放 | 相同 `Idempotency-Key` 回放原結果；令牌重用 `401 GUEST_ACTION_TOKEN_INVALID` |
| 回應 | `200`：`{ "registrationRef", "status": "CANCELLED", "paymentStatus" }` |

**3.7.6 訪客匯款回報**

`POST /api/public/v1/tenants/{tenantCode}/guest-registrations/{registrationRef}/payment-reports`｜標頭：`X-Guest-Action-Token`（purpose＝`PAYMENT_REPORT`，綁定該報名）、`Idempotency-Key`

```json
{ "transferredOn": "2026-12-20", "accountLast5": "<5-digits>", "note": "<optional-max-200>" }
```

| 項目 | 規則 |
| :--- | :--- |
| 前置條件 | 報名 `PENDING` 且 `hold_expires_at > now()`；`payments.status ∈ {PENDING（待付款）, REPORTED（待核帳）}` 且 `report_count < 3`；不符回 `422 PAYMENT_REPORT_NOT_ALLOWED` |
| 同交易效果 | 令牌條件式消耗 → `payments.status = REPORTED`、`report_count + 1`、`reported_at` → `accountLast5` 欄位加密存 `transfer_ref_ciphertext` → 寫 `payment_events(REPORTED, actor_type=GUEST, ip_pseudonym)` → 為付款確認權限者（主辦社範圍，§4.6）建立 `todo_items` → 稽核 |
| 冪等與限流 | 必帶 `Idempotency-Key`；同 `registrationRef` 每小時 5 次、同 IP 每小時 10 次；每筆最多 3 次回報 |
| 不執行金流 | 僅記錄回報，付款由行政人工核帳（`PAID`）後報名才轉 `CONFIRMED`；不上傳截圖（設計部 D-09＝A） |
| 回應 | `200`：`{ "paymentStatus": "REPORTED", "reportCount": 1 }` |

**3.7.7 訪客 GDPR 驗證匯出／刪除（範圍限本租戶；與會員同一基準，R-M-03／R-M-04）**

| 端點 | 令牌／驗證 | 行為 |
| :--- | :--- | :--- |
| `POST …/guest-privacy/export-requests` | purpose＝`GDPR_EXPORT`＋`Idempotency-Key` | 建立 `guest_privacy_requests(EXPORT)`（`QUEUED`）→ `202 { requestId }`；工作者以本租戶、該 Email 盲索引彙整**僅該訪客**之報名／付款（去除他人資料）／同意紀錄，JSON＋CSV 封裝、AES-256-GCM 加密並計 SHA-256；`READY` 後寄「匯出已就緒」通知（**不含連結與個資**）；進度見 §3.7.4 清單之 `privacyRequests` |
| `GET …/guest-privacy/exports/{requestId}/download` | purpose＝`GDPR_EXPORT_DOWNLOAD`（須重新 OTP 驗證；綁定該請求；**15 分鐘、單次**） | 令牌於傳輸前原子消耗；檔案自 `READY` 起保留 **72 小時**；令牌**最多簽發 3 次**（於 verify 時以條件式 `issued_count < max_issuances` 計數）；回 `X-Content-SHA256`、`Cache-Control: no-store`；過期回 `410 PRIVACY_EXPORT_EXPIRED`、用盡回 `409 PRIVACY_EXPORT_LINK_EXHAUSTED`、未就緒回 `409 PRIVACY_EXPORT_NOT_READY` |
| `POST …/guest-privacy/erasure-requests` | purpose＝`GDPR_ERASURE`＋`Idempotency-Key`（OTP 驗證即滿足 `VERIFYING`） | 建立 `guest_privacy_requests(ERASURE)`，同交易走 `SUBMITTED → VERIFYING → COOLING_OFF`，`cooling_off_until＝now()＋7 日`，回 `202 { requestId, status: "COOLING_OFF", coolingOffUntil }`；寄「已受理」通知（僅狀態，不含連結） |
| `POST …/guest-privacy/erasure-requests/{requestId}/withdraw` | purpose＝`GDPR_ERASURE`（綁定該請求；須**新的** OTP） | 條件式 `UPDATE … SET status='WITHDRAWN' … WHERE id=:id AND email_blind_index=:e AND (status IN ('SUBMITTED','VERIFYING') OR (status='COOLING_OFF' AND cooling_off_until > now()))`；影響 0 筆且屬本人請求 → `409 ERASURE_WITHDRAW_WINDOW_EXPIRED`；非本人／不存在 → `404 NOT_FOUND`；已 `WITHDRAWN` 重送 → `200` 冪等 |

- **冷靜期屆滿**：排程以條件式 `UPDATE … WHERE status='COOLING_OFF' AND cooling_off_until <= now()` 轉 `UNDER_REVIEW`（冪等），DA 審查單解鎖；**冷靜期內 DA 僅可檢視、不可決策**（決策端點回 `409 INVALID_STATE_TRANSITION`）；`UNDER_REVIEW` 起不可自助撤回。
- **防冒名刪除**：必須通過該 Email 之 OTP；範圍以「已驗證 Email 盲索引＋本租戶」為界，無法指定他人報名或 Email；受理、撤回、冷靜期結束、審查結果皆寄通知至該 Email，使本人得以察覺並於冷靜期內撤回。
- **執行內容**：進行中之未來活動報名先取消並釋放名額；覆寫 `guest_contact_ciphertext`、清除 `guest_email_blind_index`、移除同意紀錄之可識別欄位；保留報名與付款事實欄位（對帳必要），與會員去識別化一致（§5.2）。

**3.7.8 訪客端點自動化驗收（納入 CI 必過）**

| 編號 | 情境 | 預期 |
| :--- | :--- | :--- |
| G-T-01 | 僅憑 `registrationRef`（無令牌）呼叫取消／匯款回報 | `401 GUEST_ACTION_TOKEN_INVALID` |
| G-T-02 | 僅憑手機號或 Email 呼叫任何訪客管理動作 | 無對應端點可用；一律須 OTP 驗證 |
| G-T-03 | 令牌重放（同令牌第二次使用） | `401 GUEST_ACTION_TOKEN_INVALID`；業務狀態不變 |
| G-T-04 | 令牌用途錯置（`GUEST_LIST` 或 `CANCEL` 令牌打匯款回報）／對象錯置（A 報名令牌打 B 報名） | `401 GUEST_ACTION_TOKEN_INVALID` |
| G-T-05 | 令牌過期（15 分鐘後）／OTP 過期（10 分鐘後）／連續 5 次錯誤 OTP | 一律 401；第 5 次錯誤後 challenge `LOCKED`，第 6 次即使 OTP 正確亦失敗 |
| G-T-06 | 列舉：存在與不存在之報名編號、相符與不符之 Email 發驗證請求 | 回應狀態碼、本文結構與延遲（容許抖動）不可區分；僅相符者收到信 |
| G-T-07 | 匯款回報於 `PAID／REFUND_*／NOT_REQUIRED`、保留逾期、第 4 次回報 | `422 PAYMENT_REPORT_NOT_ALLOWED` |
| G-T-08 | 並行：同令牌 2 個並行取消請求 | 僅 1 個成功，另一個 401；名額計數正確 |
| G-T-09 | 訪客 A 以自身驗證嘗試對訪客 B 之報名發起管理、刪除或匯出 | 無法綁定他人資料；結果僅含 A 之資料 |
| G-T-10 | 日誌／稽核內容掃描 | 無 OTP、令牌、明文 Email、原始 IP |
| G-T-11 | 免 OTP 報名：缺驗證碼、超限流、非法欄位 | 分別回 `400 VALIDATION_FAILED`／`429 RATE_LIMITED`；不建立資料 |
| G-T-12 | 同 Email 對同活動重複報名 | 同形 `201`；**不新建第二筆**、不占名額；回應不含報名編號；與首次報名之回應結構與延遲不可區分 |
| G-T-13 | 報名後確認信內容 | 含報名編號，**不含**令牌、OTP 或任何管理連結 |
| G-T-14 | `GUEST_LIST`：使用一次後重放；用於非清單端點 | 重放 401；非清單端點 401 |
| G-T-15 | `GUEST_LIST` 對無任何紀錄之 Email | 驗證請求 `202`（未寄信）；以隨機 `challengeId` verify → 401；不可由回應區分 |
| G-T-16 | 驗證成功後是否存在可重用憑證／延長機制 | 無；每個管理動作皆需新 OTP＋新令牌 |
| G-T-17 | 訪客匯出：令牌簽發第 4 次；下載令牌重放；就緒 72 小時後下載 | `409 PRIVACY_EXPORT_LINK_EXHAUSTED`；`410 PRIVACY_EXPORT_EXPIRED`；`410 PRIVACY_EXPORT_EXPIRED` |
| G-T-18 | 訪客刪除：冷靜期內撤回 → 再申請 | `200` → `202`（重新計算 7 日） |
| G-T-19 | 訪客刪除：`cooling_off_until` 之後撤回；與屆滿並行撤回 | `409 ERASURE_WITHDRAW_WINDOW_EXPIRED`；恰一方成功 |
| G-T-20 | 冷靜期內 DA 對訪客刪除請求送決策 | `409 INVALID_STATE_TRANSITION`；僅供檢視 |

---

## 四、【必納 1】品保與資安部 MEDIUM-01 — 多租戶強制 PostgreSQL `FORCE ROW LEVEL SECURITY`

### 4.1 設計原則

1. **三層隔離（縱深防禦）**：①應用層授權（五層判斷：認證 → 租戶 → 組織 → 權限 → 資源狀態；其中「組織」層由 §4.6 `actorScope` 強制規則落地，並以 §4.7 IDOR 矩陣驗證）；②資料層複合外鍵與 `(tenant_id, id)` 取件；③**PostgreSQL RLS：所有租戶隔離表同時 `ENABLE ROW LEVEL SECURITY` 與 `FORCE ROW LEVEL SECURITY`**，即使應用漏帶條件或以表擁有者身分執行，也無法跨租戶讀寫。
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
| 格式驗證 | 寫入前以 UUID 解析並比對白名單；不符即 404／`TENANT_CONTEXT_MISSING` |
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

### 4.6 組織層（分區 Zone／扶青社 Club）查詢強制規則（MEDIUM-01，2026-12-13 董事長定案）

> **問題**：§4.1～§4.5 之 RLS 隔離的是「地區租戶」；同一租戶內，A 社管理員不得讀寫 B 社資料屬**應用層授權**責任，不能只靠前端或 RLS。本節規範 `actorScope` 強制注入與跨社讀寫隔離，並以 §4.7 負向測試驗證。

**4.6.1 `actorScope` 強制規則**

| # | 規則 | 說明 |
| :-: | :--- | :--- |
| 1 | **`actorScope` 只能由伺服端推導** | `ScopeResolver` 於每個請求由已驗證主體（`sid／sv` 通過後）與**即時計算之 `role_assignments`**（`valid_from <= now() < valid_to AND revoked_at IS NULL`）推導；**嚴禁**取自請求參數、標頭、JWT 自訂 claim 或前端傳入之 `club_id`／`zone_id`；結果僅限單一請求內快取，不得跨請求快取，撤權後下一請求即生效 |
| 2 | **值物件** | `ActorScope { level: DISTRICT｜ZONE｜CLUB｜SELF; tenantId; accountId; scopeOrgPaths（由 `scope_org_id` 之 `org_path` 前綴展開，含轄下社與委員會）; perPermission: Map<權限碼, scopeOrgPaths> }`；多重角色以**權限碼為單位**取聯集（例：同人於 A 社為 CA、於 Z2 為 ZO，`event.edit` 與 `membership.read` 範圍可不同） |
| 3 | **Controller 層** | 路徑／查詢／本文中的 `clubId`、`zoneId`、`hostOrgId` 僅是「篩選條件」或「目標指定」，**不得直接傳入 Repository**；必先與 `actorScope` 求交集或驗證包含於範圍內 |
| 4 | **Service 層** | 所有租戶業務 Service 之公開方法首參為 `ActorScope`（不可為 null）；以 ArchUnit 強制 |
| 5 | **Repository 層** | 租戶業務 Repository 一律繼承 `ScopedRepository<T>`：所有查詢方法簽名須含 `ScopeSpec`，統一注入 `club_org_id IN (:scopeOrgIds)` 或 `org_path LIKE :prefix`；不得對 Service 暴露裸 `findById(UUID)`（僅 `findByIdScoped(id, scope)`）；原生 SQL 必含 scope 述詞，並由 `ScopePredicateLinter` 單元測試掃描 |
| 6 | **寫入隔離** | `UPDATE／DELETE／狀態轉移` 一律條件式 `WHERE id = :id AND tenant_id = :t AND <scope 述詞>`，影響 0 筆 → `404 NOT_FOUND`；新建資源之 `host_org_id／club_org_id` 必須 ∈ `actorScope` 對應權限範圍，且更新 DTO **不含** `tenant_id／club_org_id` 欄位（白名單映射，防 mass assignment） |
| 7 | **批次、匯入、匯出** | 全有或全無：任一元素超出 scope → 整批 `403 AUTH_SCOPE_FORBIDDEN`，不得部分處理；非同步作業建立時凍結 `scope_snapshot`，**下載或查詢結果時重新驗證**擁有者與當下 scope |
| 8 | **錯誤碼規則（防列舉）** | 以資源 ID 取單一資源且超出 scope → `404 NOT_FOUND`（與「不存在」之狀態碼、標頭、本文結構、延遲不可區分）；明示 scope 之集合端點（路徑 `{clubId}` 或查詢 `clubId／zoneId`）超出範圍 → `403 AUTH_SCOPE_FORBIDDEN`；範圍內但無該權限 → `403 FORBIDDEN` |
| 9 | **ArchUnit／CI 規則** | ①Controller 不得依賴 Repository；②租戶業務 Service 公開方法首參須為 `ActorScope`；③`ScopedRepository` 之外不得有租戶業務表之查詢；④`@RequestParam／@PathVariable／@RequestBody` 中之組織 ID 不得流入 Repository 呼叫（以資料流規則或命名白名單檢查）；違反即擋 PR |
| 10 | **縱深防禦（Stage 4 評估，非 Phase 1 必做）** | 對最敏感表（`memberships`、`payments`）評估把 `app.current_scope_org_paths` 注入 RLS 政策作第二層；是否採用由 Stage 4 PoC 與 QA／SECURITY 決定，不影響本節應用層強制規則之必要性 |

**4.6.2 `actorScope.level` 與角色（依 PRD §2.3 權限矩陣；若凍結版 PRD 與本表衝突，以 PRD 為準並回修本表）**

| level | 典型角色 | 可及範圍 |
| :--- | :--- | :--- |
| `DISTRICT` | DA、DO（及 PA 僅限平台端點，**無**租戶個資權） | 本租戶全部組織 |
| `ZONE` | ZO（及以分區為 `scope_org_id` 之授權） | 該分區及轄下社、委員會（`org_path` 前綴） |
| `CLUB` | CA、CO、EO（以其 `scope_org_id` 為準） | 該社及其委員會 |
| `SELF` | 一般社友、已登入非社友 | 僅本人資料（`/api/v1/me/**`、本人報名） |

**4.6.3 跨社讀寫隔離矩陣（Phase 1；✔＝範圍內且具該權限、✘＝一律拒絕、◐＝受限）**

| 資源／動作 | DISTRICT | ZONE | CLUB | SELF／社友 | 匿名公開 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 公開活動（`PUBLIC`、已發布）讀取 | ✔ | ✔ | ✔ | ✔ | ◐ 僅公開投影白名單欄位（走 `/api/public/**`） |
| `MEMBERS`／`CLUB` 可見度活動讀取 | ✔ | ✔ | ◐ 本社範圍＋會員資格 | ◐ 依會籍資格過濾 | ✘ |
| 活動建立／更新／發布／取消／結案（**寫**） | ✔ | ◐ 分區與轄下社主辦之活動 | ◐ 僅主辦組織在本社範圍之活動 | ✘ | ✘ |
| 報名名冊讀取（含他社社友之報名） | ✔ | ◐ 主辦組織在分區內 | ◐ **僅主辦組織在本社範圍**（報名者所屬社之幹部**不得**憑社友身分讀取他社活動名冊） | ◐ 僅本人報名 | ✘ |
| 付款確認／退款狀態／簽到（**寫**） | ✔ | ◐ 同上 | ◐ 同上 | ✘ | ✘ |
| 社友個資（名錄、聯絡欄位）讀取 | ✔（預設遮罩，顯示寫稽核） | ◐ 轄下社、預設遮罩 | ◐ 本社 | ◐ 僅本人 | ✘ |
| 會籍審核、退社／OB（**寫**） | ✔ | ✘（依 PRD 權限） | ◐ 本社（CA） | ✘ | ✘ |
| 匯出（`member-exports`、`registrations/export`） | ✔ | ◐ scope 內 | ◐ scope 內 | ✘ | ✘ |
| 組織維護／幹部任派 | ✔ | ◐ 範圍內 | ◐ 範圍內（依權限） | ✘ | ✘ |
| 地區稽核日誌 | ✔（DA） | ✘ | ✘ | ✘ | ✘ |

- **跨社報名（他社社友報名本社活動）屬合法跨社互動**：授權依「活動主辦組織」判定，不依「報名者所屬社」；Phase 2 共同主辦（Q9＝B）須另定名冊可見範圍後才開放跨社共管。
- 任何「✘」格於 §4.7 皆有對應負向案例；矩陣新增資源或端點時，**必須同步新增矩陣列與測試案例**。

### 4.7 同租戶跨社 IDOR 負向測試矩陣（MEDIUM-01；CI 必過門檻）

**測試基礎**：Testcontainers PostgreSQL 17（TLS，§4.5 同基礎）；合成租戶甲（T1）：分區 Z1（含社 A、社 B）、分區 Z2（含社 C）；合成帳號：`ADM-A`（A 社管理員）、`ADM-B`、`OFC-A`（A 社幹部）、`ZO-1`（Z1 分區幹部）、`ZO-2`、`DA-T1`、`MEM-A1`（A 社社友）、`MEM-B1`；B 社資源：社友 `M-B1`、入社申請 `APP-B1`、活動 `EV-B`（`DRAFT／PUBLISHED／MEMBERS／CLUB` 各一）、報名 `REG-B1`、付款 `PAY-B1`、匯出作業 `EXP-B1`。「動作」涵蓋 GET、PUT／PATCH、DELETE（若端點存在）與狀態轉移 POST；日後新增任何 PATCH／DELETE 端點須納入本矩陣。

| 案例 | 發起者 → 目標 | 動作（路徑省略 `/api/admin/v1/tenants/{tenantCode}`） | 預期 |
| :--- | :--- | :--- | :--- |
| IDOR-M-01 | ADM-A → 社 B 社友 | `GET /memberships`（無篩選） | `200`，**結果 0 筆社 B**（僅社 A） |
| IDOR-M-02 | ADM-A → 社 B | `GET /memberships?clubId=<B>` | `403 AUTH_SCOPE_FORBIDDEN` |
| IDOR-M-03 | ADM-A → `M-B1` | `GET /memberships/{M-B1}/history` | `404 NOT_FOUND` |
| IDOR-M-04 | ADM-A → `M-B1` | `POST /memberships/{M-B1}/end` | `404`；`M-B1` 狀態與歷程不變 |
| IDOR-M-05 | ADM-A → `APP-B1` | `POST /membership-applications/{APP-B1}/approve／reject／return` | `404`；申請狀態不變 |
| IDOR-E-01 | ADM-A → `EV-B` | `GET /events/{EV-B}`（含 `DRAFT`、`MEMBERS`、`CLUB`） | `404` |
| IDOR-E-02 | ADM-A → `EV-B` | `PUT /events/{EV-B}` | `404`；`version` 與內容不變 |
| IDOR-E-03 | ADM-A → `EV-B` | `POST /events/{EV-B}/publish／cancel／close／copy` | `404` |
| IDOR-E-04 | ADM-A → 社 B | `POST /events` 本文 `hostOrgId=<B>`；`PUT` 本社活動將 `hostOrgId` 改為 B | `403 AUTH_SCOPE_FORBIDDEN`；無新資源、無搬移 |
| IDOR-R-01 | ADM-A → `EV-B` 名冊 | `GET /events/{EV-B}/registrations`（含 A 社社友報名 `EV-B` 之報名） | `404`（授權依主辦組織） |
| IDOR-R-02 | ADM-A → `EV-B` | `GET /events/{EV-B}/registrations/export` | `404`；**未建立任何匯出作業** |
| IDOR-R-03 | ADM-A → `REG-B1` | `PUT /registrations/{REG-B1}/attendance` | `404`；簽到狀態不變 |
| IDOR-P-01 | ADM-A → `PAY-B1` | `POST /registrations/{REG-B1}/payment-confirmations` | `404`；`payments` 與 `payment_events` 不變 |
| IDOR-P-02 | ADM-A → `REG-B1` | `PUT /registrations/{REG-B1}/refund-status` | `404` |
| IDOR-X-01 | ADM-A → 社 B | `POST /member-exports` 本文 `clubId=<B>` | `403 AUTH_SCOPE_FORBIDDEN`；無作業建立 |
| IDOR-X-02 | ADM-A → `EXP-B1`（ADM-B 建立） | 查詢狀態與下載 | `404`；無檔案位元組外洩 |
| IDOR-X-03 | ADM-A（自有匯出作業，之後被撤權或調離） | 下載 | 下載時重新驗證 scope → `403／404` |
| IDOR-Z-01 | ZO-1（Z1）→ 社 C（Z2） | `GET /memberships?clubId=<C>`；以 ID 取 C 社社友／活動 | 前者 `403`；後者 `404` |
| IDOR-Z-02 | ZO-1 → 社 A、社 B（轄下） | 依 §4.6.3 允許之動作 | `200`（正向對照）；超出權限動作 `403 FORBIDDEN` |
| IDOR-S-01 | MEM-A1（SELF）→ 他人 | `GET /me/registrations`、以他人報名 ID 取消／回報 | 僅回本人資料；他人 ID `404` |
| IDOR-S-02 | MEM-A1 → 管理端點 | 任一 `/api/admin/v1/**` | `403 FORBIDDEN` |
| IDOR-N-01 | 任一 404 案例 | 與以隨機不存在 UUID 呼叫比較 | 狀態碼、錯誤碼、標頭集合、本文結構一致（排除 `traceId／timestamp`），延遲差在容許範圍 |
| IDOR-N-02 | 批次含「社 A 合法＋社 B 越權」混合 ID | 批次端點 | 整批 `403`；**無任何部分寫入** |
| IDOR-N-03 | 注入 `X-Club-Id`、`?scope=`、本文 `actorScope／tenantId／clubId` | 任一端點 | 一律忽略，結果與未注入相同 |
| IDOR-N-04 | 角色於中途撤銷（`valid_to`／`revoked_at`） | 撤銷後立即再呼叫 | 下一請求即 `403／404`（無過期 scope 快取） |
| IDOR-N-05 | 全部拒絕事件 | 稽核檢查 | 每筆拒絕皆寫稽核（`actor_pseudonym`、端點、資源類型、結果）；日誌不含他社個資 |

**CI 必過門檻**

1. 以 `@IdorMatrix` 標記之測試於 Testcontainers 以 `rmp_app` 連線執行，列為**必要狀態檢查**；任一失敗即擋 PR（授權後納入 CI）。
2. **覆蓋完整性測試**：由 OpenAPI 列舉所有 `/api/admin/v1/**` 與 `/api/v1/**` 之含資源 ID 或組織參數的操作，每個操作須對應至少一個 `@IdorCase` 案例；缺漏即失敗（新增端點未補案例不得合併）。
3. **金絲雀測試**：以測試專用設定暫時移除某 Repository 之 scope 述詞，對應 IDOR 案例**必須轉紅**，證明測試有效。
4. 與 §4.5（RLS）、§7.6（IP 還原）、§3.7.8（訪客）矩陣同列為 Stage 4 閘門；品保與資安部複驗 `ScopedRepository`／ArchUnit 規則與本矩陣之完整性。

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
| `privacy_export_jobs` | 帳號層（本人 RLS） | `account_id`、`status`（QUEUED／RUNNING／READY／EXPIRED／FAILED）、`object_key_ciphertext`、`package_sha256`、`package_size_bytes`、`ready_at`、`file_expires_at`（就緒後 **72 小時**，方案 A 統一基準）、`issued_count`／`max_issuances`（下載令牌簽發上限 **3 次**） |
| `privacy_export_download_tickets` | 帳號層（本人 RLS） | `export_job_id`、`account_id`、`ticket_hash`（SHA-256）、`expires_at`（簽發後 **15 分鐘**）、`consumed_at`（**下載即失效**）、`ip_pseudonym`；僅存雜湊，不存令牌明文 |
| `privacy_erasure_requests` | 帳號層（本人 RLS） | `account_id`、`status`（SUBMITTED／VERIFYING／**COOLING_OFF**／UNDER_REVIEW／PROCESSING／COMPLETED／REJECTED／**WITHDRAWN**）、`requested_at`、`verified_at`、`cooling_off_until`（7 日）、`withdrawn_at`、`withdraw_reason`、`completed_at`、`rejection_reason`、`due_at`；DB `CHECK` 約束與 §3.3 一致 |
| `privacy_erasure_tenant_reviews` | 租戶層（租戶 RLS） | 每個有關聯資料之租戶一筆：`erasure_request_id`、`decision`、`retention_basis`（保留事由代碼）、`reviewed_by`、`reviewed_at` |

**流程與邊界**

| 權利 | 設計 |
| :--- | :--- |
| 匯出（本人自助申請，MEDIUM-05） | 詳見 §5.3：`POST /api/v1/me/privacy/export-requests`（重新驗證＋冪等鍵）→ 非同步作業，工作者逐租戶以 `SELF` 上下文彙整**僅本人**資料（帳號、基本資料、會籍歷程、職務、報名／付款／出席、同意紀錄）→ JSON＋CSV 封裝，AES-256-GCM 加密存物件儲存並計算 SHA-256 → 就緒後**檔案保留 72 小時**，期間本人最多**簽發 3 次** **15 分鐘單次下載令牌**；**不得夾帶他人個資**；訪客以 Email OTP 驗證後適用同一基準（§3.7.7） |
| 刪除／去識別化（本人自助申請，MEDIUM-04） | 申請 → 重新驗證 → `COOLING_OFF` **7 日冷靜期**（可自助撤回 `WITHDRAWN`）→ 冷靜期滿自動轉 `UNDER_REVIEW`，各關聯租戶 DA 審查保留事由（`privacy_erasure_tenant_reviews`；冷靜期內僅供檢視）→ `PROCESSING`（不可撤回）→ 完成通知 → 稽核。執行內容：①帳號狀態 `ERASED`、撤銷全部工作階段；②**加密撤銷（crypto-shredding）**：個資欄位以帳號級資料金鑰加密，刪除時銷毀該金鑰，使備份內密文亦不可還原；③可識別欄位覆寫為 null／「已去識別化使用者」；④保留結構關聯（ID、年度事實、統計）；⑤清除盲索引以釋放 Email |
| 去識別化與稽核留存界線 | 歷屆職務：保留組織與年度事實，個人顯示「已去識別化使用者」；報名／付款／出席：保留對帳必要欄位（狀態、時間、金額欄位），個人欄位去識別化；**稽核日誌不刪除、不覆寫**，本即僅存化名；備份：依輪替週期淘汰，並維護「去識別化請求清單」於還原後重放 |
| 處理時限 | GDPR 一般為一個月內回應；`due_at` 預設申請日＋30 日並以待辦提醒 DA（D-18 由董事長／法務確認） |
| PA 限制 | 平台管理者不得代查、代匯出租戶內個資；匯出／刪除全程稽核 |
| 更正與限制處理 | Phase 1 預留更正入口（`PATCH /api/v1/me`）與同意版本欄位；限制處理與異議列 Phase 2 |

### 5.3 本人自助 GDPR API 契約與設計部（PR #91）對齊（MEDIUM-04／05；v1.2 依方案 A 統一基準，關閉 R-M-01／R-M-04）

**5.3.1 與設計部 PR #91（Head `59bc064`：S-15、S-16、S-17～S-20、D-11、D-12）之逐項對照**

| 項目 | 設計部 PR #91 | 本規格 v1.2 | 結論 |
| :--- | :--- | :--- | :--- |
| 刪除狀態機 | `SUBMITTED → VERIFYING → COOLING_OFF → UNDER_REVIEW → PROCESSING → COMPLETED／REJECTED`；撤回終態 `WITHDRAWN`（S-15「全文件唯一口徑」） | 同（§2.4、§3.3 `CHECK`） | 一致 |
| 冷靜期 | `COOLING_OFF` 可撤回，設計稿以 7 日示意、由設定帶入 | **7 日**（`cooling_off_until`，參數 `app.privacy.erasure-cooling-off-days`，Phase 1 固定 7；董事長方案 A 定案） | 一致（本規格定案天數） |
| 可撤回狀態 | 僅「驗證中」與「冷靜期」（`SUBMITTED` 亦可撤回） | `SUBMITTED／VERIFYING／COOLING_OFF（cooling_off_until 前）` | 一致 |
| 審查後撤回 | `UNDER_REVIEW`、`PROCESSING` 不可撤回；ST-CONFLICT「此請求已進入審查，無法撤回」 | `409 ERASURE_WITHDRAW_WINDOW_EXPIRED` | 一致（錯誤碼對應） |
| 撤回與屆滿並行 | 以伺服端時間為準 | 條件式 `UPDATE`＋資料庫 `now()`，恰一方成功 | 一致 |
| DA 檢視 | S-16「冷靜期中」僅供檢視，不可審查／執行 | 審查單於 `COOLING_OFF` 建立但決策回 `409 INVALID_STATE_TRANSITION` | 一致 |
| 匯出（本人） | 本人自助、不經管理者；**15 分鐘單次**下載連結；每次取得連結須重新驗證與稽核 | 同；簽發前 `AUTH_STEP_UP_REQUIRED`（10 分鐘內重新驗證）；稽核 | 一致 |
| 匯出檔保留／重簽 | 設計 A-07 待架構定案 | **72 小時；最多簽發 3 次**（董事長方案 A） | 本規格定案；設計部同步對齊 |
| 訪客報名 | S-02 免登入雙路徑；報名時不含 OTP | 報名免 OTP（§3.7.3） | 一致 |
| 訪客管理 | S-17 Email OTP 進入「我的訪客報名」、S-18 取消、S-19 匯款回報、S-20 刪除 | 一律 OTP → **15 分鐘單次令牌**；補查詢清單（§3.7.4） | 見下「需設計部同步」 |
| 訪客匯出 | S-17 A-06：Phase 1 不提供 | **提供**（§3.7.7；與會員同一基準） | 需設計部同步 |

> **需設計部於其文件同步之差異（ARCHITECT 不代改設計部文件；列 B-09）**：
> 1. S-17 之「延長驗證」按鈕、「已驗證 · 剩 14:32」工作階段徽章、S-20「已於本次驗證有效期內者免再次輸入」、S-17 確認信「一次性管理連結」——與「單次令牌、每個動作一次驗證、確認信不含管理連結」不符，須移除或改為逐動作驗證流程。
> 2. S-02 結果頁之「報名編號」須移除（報名回應不含編號以防列舉，編號改由確認信提供）；結果頁文案改以 `outcome` 呈現。
> 3. S-17「資料權利」分頁須新增訪客「申請匯出」與「取得一次性下載連結」（`GDPR_EXPORT`／`GDPR_EXPORT_DOWNLOAD`），A-06 改為「Phase 1 提供」。
> 4. S-15 匯出列「檔案保留至 12/27」須改為自就緒起 72 小時，並顯示「剩餘取得連結次數（最多 3 次）」；A-07 對齊本規格。
> 5. 冷靜期天數 A-04 定為 7 日；撤回後可重新申請並重新計算冷靜期。

**5.3.2 匯出（MEDIUM-05；R-M-04 統一基準：15 分鐘單次下載＋檔案 72 小時＋最多重簽 3 次）**

| 步驟 | 端點與規則 |
| :-: | :--- |
| 1 申請 | `POST /api/v1/me/privacy/export-requests`｜JWT＋重新驗證（10 分鐘內）＋`Idempotency-Key`｜每帳號同時僅 1 筆進行中、每日 3 次 → `202` `{ "exportId" }`；稽核 `PRIVACY_EXPORT_REQUESTED` |
| 2 查詢 | `GET /api/v1/me/privacy/exports/{exportId}`（或 `GET /api/v1/me/privacy/export` 取最近一次）｜本人 RLS｜`READY` 回 `sha256`、`sizeBytes`、`fileExpiresAt`（`ready_at`＋72 小時）、`remainingDownloads`（3 − `issued_count`）；`QUEUED／RUNNING` 僅回狀態 |
| 3 簽發令牌 | `POST /api/v1/me/privacy/exports/{exportId}/download-links`｜JWT＋重新驗證＋冪等鍵＋限流｜檢查：屬本人、`READY`、`now() < file_expires_at`、`issued_count < max_issuances`（條件式 `UPDATE … SET issued_count = issued_count + 1 WHERE issued_count < max_issuances`）→ `201` `{ "ticket": "<opaque-256bit>", "expiresAt": "…（+15 分鐘）", "remainingDownloads" }`；令牌僅存 SHA-256；稽核 `PRIVACY_EXPORT_LINK_ISSUED` |
| 4 下載 | `GET /api/v1/me/privacy/exports/{exportId}/download`｜JWT＋標頭 `X-Export-Ticket`（**不放 URL**）＋限流｜驗證：令牌雜湊存在、`account_id` 等於 JWT 本人、未過期、`consumed_at IS NULL`；**傳輸前以條件式更新原子消耗令牌**；回 `200 application/zip`、`Content-Disposition: attachment`、`Cache-Control: no-store`、`X-Content-SHA256: <hex>`；稽核 `PRIVACY_EXPORT_DOWNLOADED`／`PRIVACY_EXPORT_DOWNLOAD_DENIED` |
| 失敗語意 | 非本人、令牌不存在 → `404 NOT_FOUND`；令牌過期／已使用、檔案逾 72 小時 → `410 PRIVACY_EXPORT_EXPIRED`；簽發次數用盡 → `409 PRIVACY_EXPORT_LINK_EXHAUSTED`；未就緒 → `409 PRIVACY_EXPORT_NOT_READY`；重新驗證逾時 → `401 AUTH_STEP_UP_REQUIRED`；限流 → `429 RATE_LIMITED` |

- **數字基準（會員與訪客一致，全文唯一）**：每枚下載令牌 **15 分鐘**、**單次**；匯出檔自 `READY` 起保留 **72 小時**；令牌**最多簽發 3 次**（失敗之傳輸需重新簽發並占用 1 次額度）；逾保留期須重新申請匯出。
- **SHA-256 校驗**：封裝完成時計算套件 SHA-256 存 `package_sha256`；下載回應標頭與狀態端點皆回同一雜湊，供使用者離線比對完整性。
- **綁定本人**：下載需**同時**具備本人有效 JWT 與令牌（256-bit 高熵不可預測，僅存雜湊）；他人持令牌無法下載。
- **限流**：簽發每帳號每小時 5 次；下載每帳號每小時 10 次、同 IP 每小時 20 次（`ClientIpResolver`，§7.6）。
- **管理端匯出（`member-exports`、`registrations/export`）** 採同一令牌機制（15 分鐘、單次、綁定建立者），並於下載時重新驗證 `actorScope`（§4.6.1 #7）。

**5.3.3 刪除申請、冷靜期與撤回（MEDIUM-04；R-M-01）**

| 端點 | 規則 |
| :--- | :--- |
| `POST /api/v1/me/privacy/erasure-requests` | JWT＋重新驗證＋冪等鍵；已有進行中請求（`SUBMITTED／VERIFYING／COOLING_OFF／UNDER_REVIEW／PROCESSING`）→ `409 PRIVACY_REQUEST_IN_PROGRESS`；同交易走 `SUBMITTED → VERIFYING → COOLING_OFF`，`cooling_off_until = now() + 7 日`，並建立各租戶審查單（僅供檢視）→ `202` `{ "requestId", "status": "COOLING_OFF", "coolingOffUntil" }`；`due_at`＝申請日＋30 日（含冷靜期，D-18）；寄受理通知（僅狀態，不含連結） |
| `GET /api/v1/me/privacy/erasure-requests/{requestId}` | 本人 RLS；回 `status`、`coolingOffUntil`、`withdrawable`（`SUBMITTED／VERIFYING`，或 `COOLING_OFF` 且 `now() < cooling_off_until` 為 true）、時間戳、拒絕事由 |
| **`POST /api/v1/me/privacy/erasure-requests/{requestId}/withdraw`** | JWT＋冪等鍵；本文 `{"reason":"<optional-max-200>"}`；**條件式更新**：`UPDATE rmp.privacy_erasure_requests SET status='WITHDRAWN', withdrawn_at=now(), withdraw_reason=:r, updated_at=now() WHERE id=:id AND account_id=rmp.app_current_account() AND (status IN ('SUBMITTED','VERIFYING') OR (status='COOLING_OFF' AND cooling_off_until > now()))`；影響 1 筆 → `200`（審查單標 `VOID`、寄撤回確認通知、稽核 `PRIVACY_ERASURE_WITHDRAWN`）；影響 0 筆 → 再查：非本人或不存在 `404 NOT_FOUND`；`COOLING_OFF` 已屆滿或狀態為 `UNDER_REVIEW／PROCESSING／COMPLETED／REJECTED` → `409 ERASURE_WITHDRAW_WINDOW_EXPIRED`；已 `WITHDRAWN` 重送 → `200` 冪等回放 |

- **冷靜期屆滿轉審查**：排程（每分鐘；逐請求 `SELF` 上下文）以 `UPDATE … SET status='UNDER_REVIEW' WHERE status='COOLING_OFF' AND cooling_off_until <= now()` 冪等轉換，並解鎖 DA 審查單；撤回以資料庫 `now()` 為準，**即使排程尚未執行，屆滿後之撤回亦回 `409 ERASURE_WITHDRAW_WINDOW_EXPIRED`**。
- **審查單**：建立於進入 `COOLING_OFF` 時，冷靜期內 DA 僅可檢視；撤回標 `VOID`；`UNDER_REVIEW` 後始可決策。
- **撤回後**：帳號全程未被停用（刪除僅於 `PROCESSING` 執行）；可重新申請並重新計算冷靜期。
- **通知**：送出、撤回、冷靜期結束、審查結果皆寄 Email（僅狀態與化名識別碼，**不含可直接撤回或刪除之連結**）。
- DB 約束：`status` `CHECK` 含 `COOLING_OFF`／`WITHDRAWN`；`CHECK ((status='WITHDRAWN') = (withdrawn_at IS NOT NULL))`；狀態機見 §2.4。

**5.3.4 驗收案例（納入 CI）**

| 編號 | 情境 | 預期 |
| :--- | :--- | :--- |
| P-T-01 | 下載令牌使用兩次 | 第二次 `410 PRIVACY_EXPORT_EXPIRED`；僅一次位元組輸出 |
| P-T-02 | 令牌簽發 15 分鐘後使用 | `410`；稽核 `DOWNLOAD_DENIED` |
| P-T-03 | 他人 JWT＋本人令牌；本人 JWT＋他人令牌 | `404 NOT_FOUND`，不洩漏檔案存在；令牌不被消耗 |
| P-T-04 | 第 4 次簽發；匯出檔就緒滿 72 小時後簽發／下載 | `409 PRIVACY_EXPORT_LINK_EXHAUSTED`；`410 PRIVACY_EXPORT_EXPIRED` |
| P-T-05 | 下載後比對 `X-Content-SHA256` 與實際檔案 | 一致 |
| P-T-06 | 並行 2 次下載同一令牌 | 僅 1 個成功 |
| P-T-07 | 匯出內容掃描 | 僅本人資料；無他人個資 |
| P-T-08 | `COOLING_OFF` 內撤回 → 再撤回 → 再申請 | `200` → `200`（冪等）→ `202`（`cooling_off_until` 重新計算為 7 日）；審查單 `VOID` |
| P-T-09 | `cooling_off_until` 之後（排程前後各測）撤回；`UNDER_REVIEW`／`PROCESSING` 時撤回 | 皆 `409 ERASURE_WITHDRAW_WINDOW_EXPIRED` |
| P-T-10 | 撤回與冷靜期屆滿轉 `UNDER_REVIEW` 並行 | 恰一方成功；最終狀態一致 |
| P-T-11 | 他人帳號撤回本人請求 | `404 NOT_FOUND` |
| P-T-12 | 冷靜期內 DA 對審查單送決策 | `409 INVALID_STATE_TRANSITION` |
| P-T-13 | 全文數字掃描 | 匯出：15 分鐘、72 小時、3 次；冷靜期：7 日；無其他版本字樣 |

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
| 訪客報名（免 Email OTP） | IP＋活動／Email 盲索引＋活動 | 每小時 10 次／每 Email 每活動每日 3 次＋驗證碼；確認信每 Email 每活動 24 小時最多 1 封；同租戶每 Email 進行中報名上限 5 筆 |
| 會籍申請 | 帳號 | 每日 5 筆（沿用 WF-01 參考值，租戶可調） |
| 一般已登入 API | 帳號 | 每分鐘 120 次 |
| 公開查詢 | IP | 每分鐘 60 次 |
| 訪客驗證請求（OTP 寄送） | Email 盲索引／報名編號／IP | 每小時 5／5／10 次＋驗證碼；單一 challenge 重寄 ≥ 60 秒、最多 3 次 |
| 訪客 OTP 驗證 | challenge | 5 次錯誤即鎖定；同 Email 盲索引暫停 15 分鐘 |
| 訪客報名清單查詢 | IP／Email 盲索引 | 每分鐘 10 次／每小時 10 次（每令牌僅一次） |
| 訪客取消、匯款回報 | 報名編號／IP | 每小時 5／10 次；匯款回報每筆最多 3 次 |
| 訪客 GDPR 請求（匯出／刪除／撤回／下載令牌） | Email 盲索引／IP | 每日 3 次／每小時 10 次；下載令牌每請求最多簽發 3 次 |
| 本人匯出令牌簽發／下載 | 帳號／IP | 簽發每小時 5 次；下載每帳號每小時 10 次、每 IP 每小時 20 次 |
| 租戶級 OTP 寄信總量 | 租戶 | 每日上限（預設 500 封，超過告警並暫停訪客驗證請求，防郵件炸彈與成本濫用） |

### 7.6 `ClientIpResolver` 與受信代理清單（MEDIUM-03，2026-12-13 董事長定案）

> **問題**：反向代理後方 `getRemoteAddr()` 恆為代理位址 → 全站共用同一限流桶（一人可耗盡全站額度）；反之若無條件信任 `X-Forwarded-For`（XFF）→ 攻擊者可偽造來源繞過限流與登入鎖定。本節為 `xk-base-security`（L1）`ClientIpResolver` 之規格來源（§1.6）。

**7.6.1 組態與單一入口**

| 項目 | 規則 |
| :--- | :--- |
| `app.security.trusted-proxies` | 受信代理 **CIDR 清單**（IPv4／IPv6）；**僅經環境變數（`APP_SECURITY_TRUSTED_PROXIES`，逗號分隔）或部署組態注入**，**預設為空＝不信任任何 `X-Forwarded-For`／`Forwarded`**；Git 內範本僅以 `<proxy-cidr>` 佔位，不得提交實值 |
| 啟動驗證 | CIDR 格式錯誤 → fail-fast；拒絕 `0.0.0.0/0`、`::/0` 等「全信任」設定（例外須 ADR）；啟動日誌僅輸出受信條目**數量**，不輸出內容 |
| 內建轉發處理 | `server.forward-headers-strategy=none`；停用容器／框架內建 RemoteIp 處理，避免與 resolver 雙重解析 |
| 單一入口 | 全系統取得來源 IP 僅能經 `ClientIpResolver`；ArchUnit 禁止其他類別呼叫 `getRemoteAddr()` 或讀取 `X-Forwarded-For／Forwarded／X-Real-IP`；登入鎖定、限流、稽核化名、訪客 OTP、令牌簽發皆須使用其輸出 |
| 支援標頭 | 僅 `X-Forwarded-For`（多行標頭依序串接）；`Forwarded`、`X-Real-IP`、`CF-Connecting-IP` 等一律忽略（需要時另以 ADR 擴充） |

**7.6.2 還原規則（演算法描述；不含實作程式碼）**

1. `peer` ＝ 正規化後之 `remoteAddr`。
2. **若 `peer` 不在受信清單 → 直接採用 `peer`，忽略所有轉發標頭**（防 XFF 偽造）。
3. 若 `peer` 在受信清單 → 將 XFF 串接後以逗號切分為 hop 列（上限 20 hop 且總長 ≤ 2 KB，超過視為異常）。
4. **由右向左**逐一檢視：每個 hop 解析為 IP（去除埠與 `[]`、IPv6 正規化、IPv4-mapped 轉 IPv4；主機名稱、`unknown`、空字串、非法值視為異常）；若該 hop 屬受信清單 → 剝離並繼續向左；**第一個非受信 IP 即為真實客戶端 IP**。
5. 所有 hop 皆受信（內部呼叫）→ 採用 `peer`。
6. **異常（無法解析、過長）→ fail-safe 採用 `peer`**，累計指標 `rmp_client_ip_anomaly_total`、寫稽核並告警；此類請求使用專屬「異常桶」（鍵前綴 `anomaly:`），不擠占正常使用者額度。
7. **輸出與鍵值**：IPv6 之限流鍵以 /64 聚合；稽核與日誌僅記 HMAC 化名，不記原始 IP。

| 情境（IP 皆為文件保留位址之合成值） | remoteAddr | X-Forwarded-For | 受信清單 | 還原結果 |
| :--- | :--- | :--- | :--- | :--- |
| 預設（清單空） | 203.0.113.10 | 198.51.100.7 | （空） | 203.0.113.10（忽略 XFF） |
| 單層受信代理 | 10.0.0.5 | 198.51.100.7 | 10.0.0.0/24 | 198.51.100.7 |
| **XFF 左側偽造** | 10.0.0.5 | 192.0.2.99, 198.51.100.7 | 10.0.0.0/24 | 198.51.100.7（偽造值位於左側，被忽略） |
| 多層受信鏈 | 10.0.0.5 | 198.51.100.7, 10.0.0.9 | 10.0.0.0/24 | 198.51.100.7 |
| 非受信來源帶 XFF | 203.0.113.10 | 192.0.2.99 | 10.0.0.0/24 | 203.0.113.10 |
| 全部受信 | 10.0.0.5 | 10.0.0.8 | 10.0.0.0/24 | 10.0.0.5 |
| 異常 hop | 10.0.0.5 | not-an-ip | 10.0.0.0/24 | 10.0.0.5＋異常計數與告警 |
| IPv6 | fd00::5 | 2001:db8:abcd:12::7 | fd00::/64 | 2001:db8:abcd:12::7（限流鍵 /64） |

**7.6.3 部署要求（防偽造與防共用桶）**

1. 反向代理必須將其所見之對端 IP **附加於 XFF 最右側**（或覆寫整個 XFF），不得原樣轉送用戶端自帶之 XFF 當作可信值。
2. 應用埠僅對反向代理開放（網路 ACL／安全群組）；直連來源因不在受信清單，其 XFF 一律被忽略。
3. 受信 CIDR 由維運依實際代理或託管平台範圍設定，試點環境於 D-15 實測確認；清單異動屬部署組態變更，須記錄並覆核。
4. **偵測全站共用桶**：監控 `rmp_ratelimit_top_key_share`（單一限流鍵占請求比例）；於 UAT／PROD 若單一鍵占比 > 30% 且該鍵屬私網或受信範圍 → 告警（代表受信清單遺漏或代理未傳遞 XFF）。

**7.6.4 整合測試驗收案例（Stage 4 必測，CI 必過）**

| 編號 | 情境 | 預期 |
| :--- | :--- | :--- |
| IP-T-01 | 清單為空，同一 `remoteAddr` 連送不同偽造 XFF 超過登入限流額度 | 第 11 次起 `429 RATE_LIMITED`；偽造 XFF **無法繞過** |
| IP-T-02 | 受信代理，兩個不同真實 IP（XFF 最右非受信）各自發送 | 各自獨立桶：A 耗盡額度後 B 仍可通過（證明**無全站共用桶**） |
| IP-T-03 | 受信代理，XFF 左側偽造＋右側真實 | 以最右非受信 IP 計；偽造值不影響桶與稽核 |
| IP-T-04 | 非受信來源帶 XFF／`Forwarded` | 忽略，採 `remoteAddr` |
| IP-T-05 | 多層受信鏈（多個受信 hop） | 逐層剝離，得第一個非受信 IP |
| IP-T-06 | 異常 hop、空值、超過 20 hop、超長標頭 | fail-safe 採 `peer`；異常計數＋告警；使用異常桶；不拋例外、不耗盡記憶體 |
| IP-T-07 | IPv6 與 IPv4-mapped 位址 | 正規化一致；IPv6 以 /64 聚合限流 |
| IP-T-08 | 組態：空、單／多 CIDR、非法 CIDR、`0.0.0.0/0` | 非法與全信任 → **啟動失敗**；其餘依規則 |
| IP-T-09 | 稽核與日誌掃描 | 僅化名，無原始 IP、無 XFF 原文 |
| IP-T-10 | 全部限流點（登入鎖定、公開查詢、訪客 OTP、匯出令牌簽發／下載） | 皆使用 resolver 輸出（ArchUnit＋行為測試） |
| IP-T-11 | 多行 XFF 標頭與逗號混用 | 串接後與單行等價 |

---

## 八、【必納 3】N-5 資安鐵律 — Greenfield 從零建倉

### 8.1 鐵律條文

1. **新專案倉從零建立**：以空白倉初始化，依 §0.2 八目錄與公司最新標準自行建立骨架。
2. **嚴禁複製、搬移或引用**任何舊倉（盤點摘要所列三個舊倉）之：程式碼、設定檔（含各環境設定檔）、SQL 與資料傾印、種子／測試腳本、建置與部署封裝檔、Git 歷史（禁止 fork、禁止以舊倉為 template、禁止 subtree／子模組）。
3. **嚴禁沿用舊帳密與示範帳密**：舊倉、雲端簡述文件或簡報中出現之任何登入帳號、密碼、金鑰、Token 均視為已洩漏，不得出現在新倉、文件、測試或種子中；新倉所有帳密由新環境重新產生並置於 Secret Manager。
4. **需求參考僅限已去識別化文件**：舊規則只能透過本總部庫已核定之 PRD 與盤點摘要（文字規則）引用，不得回頭讀取舊倉內容作為實作來源。
5. **全新識別**：新倉使用全新名稱（D-12：`xk2022/xk-app-rmp`，Private，2026-12-13 已建立）、全新 JWT 簽章金鑰、全新 PII 主金鑰、全新資料庫與角色。
6. **L1 公司底座引用不違反本鐵律**：僅限 `xk-base`／`xk-upms`／`xk-adm`／`xk-ops-template` 之固定 Commit SHA（§1.6.3），不含任何 RMP 舊倉內容；引入前由 `SECURITY_AGENT` 對各 SHA 做秘密掃描與相似度檢查，並記錄來源倉與 SHA。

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

> **2026-12-13 董事長核定定案**：D-01～D-28 全數依 ARCHITECT 推薦預設值定案（其中 D-10、D-11、D-12、D-17 依最新拍板與 v1.1 修訂調整，見各列）。日後如需改選，須經 ADR 與規格書升版。D-01～D-10 為 PRD 既有題（Q6–Q10、N-1～N-5），D-11 起為 Stage 3 技術題。

| 題號 | 議題 | **2026-12-13 董事長核定定案** | 若改選之影響（備查） |
| :--- | :--- | :--- | :--- |
| D-01（Q6） | 多租戶隔離策略 | **定案 A**：共用 PG＋共用 Schema＋`tenant_id`＋複合外鍵＋**ENABLE＋FORCE RLS**（MEDIUM-01），並於同租戶內加上 §4.6 組織層 `actorScope` 強制規則與 §4.7 IDOR 矩陣 | B（每租戶 Schema）：遷移逐 Schema、連線路由複雜；C（每租戶 DB）：連線池、備份、監控成本隨租戶線性成長；RLS 矩陣需改寫 |
| D-02（Q7） | 會籍規則 | **A**：全平台單一有效扶青會籍、所屬社審核；預留 `membership_type` | B：唯一約束改（租戶、人）；C：需主社別與權限疊加；D：兩階段審核狀態機＋複審角色 |
| D-03（Q8） | 候任幹部權限 | **B**：候任可管理下一年度草稿，7/1 正式生效 | A：移除候任草稿權限（較簡單）；C：與卸任失效原則衝突；D：租戶規則引擎，測試組合大增 |
| D-04（Q9） | 跨地區共同主辦 | **Phase 1＝A 能力**（單一主辦＋他地區帳號可報名），模型預留 `event_host_relations`，**B 之共同管理延 Phase 2** | Phase 1 即採 B：需活動級跨租戶授權與名冊可見範圍，RLS 增跨租戶政策，範圍與風險上升 |
| D-05（Q10） | 付費活動名額 | **B**：保留名額至付款期限，逾期釋放＋候補；預設保留 72 小時（租戶可調） | A：未付款長期占位；C：以已付款計名額，競態更複雜；D：活動級政策組合，測試量倍增 |
| D-06（N-1） | 扶青地圖定位 | **A**：Phase 2；Phase 1 僅 §9.1 預留 | B／C：Phase 1 新增商家實體、公開聯絡資料、地圖供應商與付費曝光，範圍與隱私風險擴大 |
| D-07（N-2） | 三段式轉社 | **A**：Phase 2；Phase 1 以退社＋重新申請替代，預留狀態機與歷程 | B：Phase 1 需跨租戶受控交易函式與雙方核准流程 |
| D-08（N-3） | 註冊門檻 | **A**：自助註冊＋Email 驗證＋幹部審核；推薦碼 Phase 2 評估 | B：需推薦碼發放、驗證、稽核與防濫用 |
| D-09（N-4） | 年度確認 | **A**：Phase 1 納入，7 月寬限／8/1 待確認，日期即時推導 | B：移除後名冊年度正確性下降，地圖曝光連動失去依據 |
| D-10（N-5） | 舊倉與雲端資產治理 | **定案**：董事長親辦或指派 `SECURITY_AGENT` 處置；**阻擋 PROD 上線、不阻擋設計**；新專案倉已從零建立（`https://github.com/xk2022/xk-app-rmp`，Private），**維持 N-5 從零建倉、零舊碼、零舊帳密鐵律** | 不處置：方案 B 風險持續 |
| D-11 | 共用模組（BASE／UPMS／ADM）引用策略 | **改定案（取代原「預設自建」）**：以扶青 RMP 為第 3 案實戰驗證，**同步抽出 L1 公司底座**——`xk-base` 8 模組（`xk-bom`、`contract`、`web`、`persistence`、`datasource-tls`、`security`、`pii`、`audit`；含語意字串錯誤碼、DB TLS、Security、PII、Audit）、`xk-upms` 3 模組（`core`／`starter`＋選配 `xk-upms-tenant` 啟用 PostgreSQL `FORCE ROW LEVEL SECURITY`）、`xk-adm`（`@xk-system/*` 前端基礎套件 F0–F7）＋`xk-ops-template`；初期**原始碼快照鎖定 Commit SHA** 快速驗證，跑穩後升 GitHub Packages＋Maven BOM／npm（§1.6） | 全部自建：初期工時較高但耦合最低、無共用資產沉澱；直接引入未對齊版本：相依衝突與升級成本 |
| D-12 | 新專案倉名稱與可見性 | **定案並已建立**：`xk2022/xk-app-rmp`、**Private**（`https://github.com/xk2022/xk-app-rmp`；依 `XK-DOC-0049`；不沿用舊倉名）；骨架與本檔移入依 §1.6.5 順序 2 | 改名僅影響文件索引；設 Public 須另做揭露審查 |
| D-13 | 正式網域與 DNS | 試點採公司既有網域下之子網域（名稱待定）；自訂網域 Phase 2 | 獨立網域屬採購，須董事長核准 |
| D-14 | SMTP 服務 | 具 SPF／DKIM／DMARC 之交易信服務；開發／UAT 用沙盒 | 自架 SMTP：送達率與維運風險高 |
| D-15 | 試點環境與 PG 17 TLS | 於 XK 既有免費試點環境實測 PG 17.x、`verify-full`＋`channelBinding=require`、RSA／ECDSA 憑證與容量；不符即改用可驗證 TLS 之環境 | 放寬 TLS：違反公司 DB TLS 公版，不建議 |
| D-16 | RPO／RTO 與備份 | RPO 24 小時、RTO 8 小時；每日加密備份、每季還原演練 | RPO 1 小時：需 WAL 連續歸檔與更高成本 |
| D-17 | 資料留存期限 | 稽核日誌 3 年；付款與報名紀錄 5 年（去識別化後保留）；未驗證帳號 30 日清除；被拒申請 1 年；**匯出檔 72 小時（方案 A 統一基準，與令牌 15 分鐘單次、最多簽發 3 次同一組數字）**；刪除請求紀錄 5 年；訪客 OTP challenge 與動作令牌紀錄 30 日後清除（稽核事件依稽核期限） | 縮短：稽核與爭議舉證能力下降；延長：最小保存原則風險上升（需法務意見） |
| D-18 | 個資請求處理時限 | 受理後 30 日內完成（**含 7 日 `COOLING_OFF` 冷靜期**；`due_at`＝申請日＋30 日，待辦提醒 DA） | 縮短增加 DA 負擔；延長可能不符 GDPR |
| D-19 | Phase 1 第二語系 | `en`（僅驗證切換機制） | 改其他語系：僅影響翻譯資源 |
| D-20 | 工作階段策略 | 10 分鐘 Access JWT（ES256）＋輪替式 Refresh Token（14 日、閒置 7 日失效）＋`sid/sv` 即時撤銷 | 改純伺服端 Session：需 Session 儲存與全面 CSRF 防護；延長 JWT 效期：風險窗口增加 |
| D-21 | Rate Limiting 參數 | 依 §7.5 預設值（v1.1 已補訪客驗證、OTP、取消／匯款回報、GDPR、匯出令牌之限流）；限流鍵一律取自 `ClientIpResolver`（§7.6） | 放寬：濫用風險；收緊：誤擋正常使用者 |
| D-22 | 防機器人驗證供應商 | Cloudflare Turnstile（金鑰佔位） | 改其他供應商：僅影響介接層 |
| D-23 | 前端套件組合 | React Router、TanStack Query、react-i18next、React Hook Form＋Zod；UI 元件庫待 UI/UX 定案 | 改選：影響開發切片，不影響 API 契約 |
| D-24 | KMS／Secret Manager | 採託管環境 Secret Manager；PII 主金鑰與 JWT 金鑰分離、可輪替 | 以環境變數直存金鑰：輪替與稽核不足，不建議 PROD |
| D-25 | 個資匯出物件儲存 | 私有加密物件儲存＋**15 分鐘一次性下載令牌**（§5.3；取代原「限時簽名連結」） | 存資料庫：體積與備份膨脹 |
| D-26 | Redis 導入時機 | Phase 1 不導入；多實例時導入 | Phase 1 即導入：多一元件之維運與 TLS 設定 |
| D-27 | PA 限時代查（客服支援） | Phase 2 評估；Phase 1 PA 無租戶個資讀取權 | Phase 1 納入：需限時授權、雙人覆核與完整稽核 |
| D-28 | 合成資料容量驗收 | 依 PRD §1.3（2 地區、30 社、3,000 人、500 報名）建立合成資料產生器 | 調整容量：影響效能測試基準 |

---

## 十二、阻塞項與 Stage 4 前置

| 編號 | 阻塞／前置 | 負責 | 影響 |
| :--- | :--- | :--- | :--- |
| B-01 | ~~董事長一次拍板 §十一~~ **已完成（2026-12-13 核定 D-01～D-28）** | 董事長 | 已關閉；PRD 升版凍結仍待 GM（B-03） |
| B-02 | `SECURITY_AGENT` 架構安檢（含 MEDIUM-01 FORCE RLS 落實確認）、`QA_AGENT` 複驗 v1.1 新增之 §4.6／§4.7（組織層與 IDOR 矩陣）、§3.7（訪客）、§5.3（GDPR 撤回與一次性下載）、§7.6（IP 還原）及 §4.5 測試矩陣 | SECURITY／QA | 本規格書過關門檻；ARCHITECT 不自審、不自留 PASS |
| B-03 | GM 對齊凍結版 PRD 審查（PRD 目前仍為 DRAFT） | GM | 交付 DEVELOPER 拆卡 |
| B-04 | 試點環境 PG 17.x DB TLS 與容量實測（D-15） | 維運／架構 | PROD 可行性 |
| B-05 | N-5 舊資產治理處置（D-10） | 董事長／SECURITY | 阻擋 PROD 上線 |
| B-06 | 補建 `engineering/frontend_react_vite.md` 技能切片 | GM 指派 | DEVELOPER 前端交底 |
| B-07 | 新專案倉 `xk-app-rmp` 已建立（Private）；**本檔移入新倉 `docs/architecture/`、八目錄骨架初始化**須另經管理授權，且須先完成 §8.2 零殘留檢核 | GM／董事長／SECURITY | R2 落點合規 |
| B-08 | L1 對位差異 AD-1～AD-4（ID 策略、JWT 演算法、路徑分區、稽核表結構）之 ADR 定稿與品保／資安覆核（§1.6.4） | ARCHITECT／QA／SECURITY | 阻擋 Stage 4 開工，不阻擋本規格 |
| B-09 | **設計部文件同步（與 PR #91 之剩餘差異，§5.3.1）**：①移除 S-17「延長驗證」、工作階段徽章、「驗證期內免再次輸入」與確認信管理連結，改為逐動作單次令牌；②S-02 結果頁移除報名編號；③S-17 資料權利新增訪客匯出；④S-15 匯出保留改 72 小時＋重簽 3 次；⑤冷靜期定為 7 日 | 設計部（UI/UX）經 GM 派工 | 設計與架構 100% 一致；阻擋兩 PR 重新複驗 |
| B-10 | 受信代理 CIDR 與反代 XFF 行為於試點環境實測（§7.6.3、D-15） | 維運／ARCHITECT | 避免全站共用限流桶 |

---

## 十三、資安內建與 Stage 3 交接檢核（交 `SECURITY` 與 `GM` 簽核）

> ARCHITECT 僅勾選「草稿已涵蓋」之項目，**不代表覆核通過**；覆核狀態由 SECURITY／QA／GM 填寫。

- [x] 前端自動選型（React + Vite + TypeScript SPA）與後端 `Java 21 + Spring Boot 4.2.x + PostgreSQL 17.x` 已於草稿定案（待拍板項見 §十一）。
- [x] 三張 Mermaid 藍圖（`erDiagram`、`stateDiagram-v2`、`sequenceDiagram`）皆已產出，另附系統與部署邊界圖及 Phase 2 轉社狀態圖；v1.1 再增 GDPR 刪除申請狀態圖（§2.4）與訪客驗證時序圖（§2.5）。
- [x] 所有資料表皆包含 `id`、`created_at`、`updated_at`、`is_deleted` 與高頻查詢複合索引（§3.1、§3.4）。
- [x] API 已落實統一回傳格式＋ProblemDetail、`public`／`v1`／`admin` 路徑隔離、Spring Security + JWT（可即時撤銷）與公開表單限流＋驗證碼（§1.3、§3.5、§3.6）。
- [x] MEDIUM-01：租戶表 `ENABLE`＋`FORCE ROW LEVEL SECURITY`、非 superuser／非 `BYPASSRLS` 角色分離、`SET LOCAL` 上下文注入、防跨租戶驗證矩陣（§四）。
- [x] DB TLS：`sslmode=verify-full`、`channelBinding=require`、RSA／ECDSA 禁 Ed25519、`hostssl`、`SCRAM-SHA-256`、禁回退明文（§1.4）。
- [x] i18n／GDPR 預留與資料表邊界（§五）；N-5 零舊碼建倉鐵律與檢核清單（§八）；Phase 2 BizMap／轉社預留（§九）。
- [x] 嚴格遵循 `XK-DOC-0023` 方案 B（零憑證、零帳密、零真實個資、零特定雇主或客戶資料）。
- [x] **v1.1 MEDIUM-01**：組織層 `actorScope` 強制規則、跨社讀寫隔離矩陣（§4.6）與同租戶跨社 IDOR 負向測試矩陣／CI 門檻（§4.7）。
- [x] **v1.1 MEDIUM-02**：保留 Phase 1 免登入訪客報名；訪客取消、匯款回報、GDPR 驗證匯出／刪除之 API 契約、令牌雜湊表與限流（§3.7、§3.3、§7.5）。
- [x] **v1.1 MEDIUM-03**：`ClientIpResolver`、受信代理清單、XFF 防偽造與整合測試案例（§7.6）。
- [x] **v1.1 MEDIUM-04／05**：刪除撤回端點與 `WITHDRAWN`（DB `CHECK`、§2.4 狀態圖）、本人自助申請與 15 分鐘一次性下載令牌；v1.2 與設計部 PR #91 逐項對照（§5.3.1）。
- [x] **v1.2 R-M-01～R-M-04（方案 A 統一基準）**：`COOLING_OFF` 7 日冷靜期與撤回窗口（§2.4、§3.3、§5.3.3）；訪客報名前免 OTP、後續管理統一 15 分鐘單次令牌、補訪客清單與訪客匯出（§3.7）；匯出 15 分鐘單次＋72 小時＋最多重簽 3 次（§5.3.2）；已對照 PR #91 Head `59bc064`（§5.3.1）。
- [x] **v1.1 D-01～D-28 定案**與 L1 公司底座銜接（§十一、§1.6）；錯誤碼改採語意字串碼（§3.5）。
- [ ] **資安部 `SECURITY_AGENT` 架構安檢狀態**：`待複驗`（含 MEDIUM-01～05 與 R-M-01～R-M-04 關閉確認；訪客未驗證 Email 報名之殘餘風險接受項，§3.7.1 原則 3）
- [ ] **品保 `QA_AGENT` 測試矩陣覆核狀態**：`待複驗`（§4.5、§4.7、§3.7.8、§5.3.4、§7.6.4）
- [ ] **總經理 `策衡 Marcus｜XK SYSTEM 總經理` 對齊凍結版 PRD 審查狀態**：`待審`（PRD 尚未凍結）

---

## 修訂紀錄

| 版本 | 日期 | 變更 | 作者 |
| :--- | :--- | :--- | :--- |
| v0.1 | 2026-12-13 | 初稿：依總部庫 `main@3597276` 與 Stage 3 公版產出；納入 MEDIUM-01 FORCE RLS、DB TLS、i18n／GDPR 預留、N-5 零舊碼建倉鐵律、Phase 2 BizMap／轉社預留、Mermaid 藍圖、DB Schema、API 契約與董事長一次拍板清單（D-01～D-28） | ARCHITECT_AGENT |
| v1.1 | 2026-12-13 | **2026-12-13 董事長定案（關閉 QA/SECURITY MEDIUM-01～05）**：①MEDIUM-01 組織層 `actorScope` 強制規則與同租戶跨社 IDOR 負向測試矩陣（§4.6、§4.7）；②MEDIUM-02 訪客報名方案 B，補訪客取消／匯款回報／GDPR 驗證刪除與匯出契約、驗證令牌表與限流（§3.7）；③MEDIUM-03 `ClientIpResolver` 與受信代理清單、XFF 防偽造測試（§7.6）；④MEDIUM-04／05 GDPR 方案 A：撤回端點、`WITHDRAWN`、15 分鐘一次性下載令牌，與設計部 PR #88 對齊（§2.4、§5.3）；⑤D-01～D-28 核定定案、新倉 `xk-app-rmp`（Private）、銜接 L1 公司底座（§1.6）；錯誤碼改語意字串碼 | ARCHITECT_AGENT |
| v1.2 | 2026-12-13 | **董事長方案 A 統一基準，關閉 QA/SECURITY R-M-01～R-M-04，對齊設計部 PR #91（Head `59bc064`）**：①R-M-01 補回 `COOLING_OFF` 7 日冷靜期（`cooling_off_until`、`CHECK`、狀態機、API、Mermaid 狀態圖；冷靜期滿進 `UNDER_REVIEW` 後撤回回 `409 ERASURE_WITHDRAW_WINDOW_EXPIRED`）；②R-M-02 訪客報名前不設 Email OTP，後續管理統一為 Email OTP＋15 分鐘單次雜湊令牌，移除 `REGISTER` 用途與工作階段式憑證；③R-M-03 補訪客報名查詢清單端點（`GUEST_LIST`）與訪客驗證後自助匯出；④R-M-04 匯出統一 15 分鐘單次下載＋檔案 72 小時＋最多重簽 3 次，移除其他版本字樣；§5.3.1 改以 PR #91 為對照基準，並列設計部待同步項（B-09） | ARCHITECT_AGENT |
