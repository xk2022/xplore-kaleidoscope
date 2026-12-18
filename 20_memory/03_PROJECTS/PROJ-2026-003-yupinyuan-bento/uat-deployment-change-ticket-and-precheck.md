# 御品園便當（XKS-2026-0003）UAT 部署變更單草稿 v3.1、方案 A 免費雲端相容性預檢、上線前置整備盤點與實機驗證執行計畫

> **【草稿待董事長核准後執行】｜【嚴禁對外寄送】**
> 本檔（v3.1 歷史審批草稿）僅供董事長與總經理審閱，**原稿留存總部庫封存（不搬移至專案倉）**；後續去敏 UAT 部署變更與實機預檢紀錄（零憑證／零個資／零底價，依 `XK-DOC-0023` 方案 B）改依 `XK-DOC-0077` 方案 A 維護於專案倉 `docs/uat/` 或 `docs/evidence/`。所有實際部署、帳號／資源建立、金鑰產生、Access 設定、資料匯入、實機驗證及任何對外（客戶）交接，一律 **【待董事長核准後執行】**。
> 版本：v1（d625127，Compose）→ v2（d625127，方案 A 預檢）→ v3（release/uat@fd4d9f7，SEC-EX 核准後；納入 2026-12-13 存取限制決議 `t649s2733`）→ **v3.1（release/uat@b3083c8，SEC-EX 綁定 Head 更新至 `c240f9e`（`t663s2792` 方案 A）；關閉 D-08）**。

## 1. 文件標頭與簽核欄

| 欄位 | 內容 |
|---|---|
| 文件狀態 | **【草稿待董事長核准後執行】**／**【嚴禁對外寄送】**；執行結果 **NOT RUN**（未部署、未建立任何雲端資源、未設定 Access／DNS／憑證、未產生金鑰、未建立帳號、未匯入資料） |
| 專案編號 | `XKS-2026-0003`（御品園便當｜港式燒臘線上點餐與團訂系統） |
| 專案倉（唯讀引用） | `xk2022/xk-app-yupinyuan-ordering`（本檔未改動該倉） |
| 目標分支／基線 SHA | `release/uat` ＠ **`b3083c8c072c08d6c361ff86a5e61804ff1a173a`**（2026-12-13 Asia/Taipei 唯讀檢出核對，工作樹乾淨；前一基線 `fd4d9f72caf673735b568a18e924636bdcbe3fd8`） |
| 晉升鏈（全 SHA，皆為標準雙父 merge） | **本輪**：`sit@4e6cc541dbb483393c88d7dd4173f239f06c4334` ➔ `release/sit@8a0e76ef9bd5ea0ffe5c1146f54775f9ee43c836` ➔ `uat@9207f7b7456616742e14a9963deef0b877f09c9b` ➔ `release/uat@b3083c8c072c08d6c361ff86a5e61804ff1a173a`（merge 說明含 `CHAIRMAN-APPROVED t663s2792; SEC-EX-YPY-UAT-001 updated to c240f9e`）。前輪：`aa0703a28d82647066bce4c9fce95b9443fbaf12` ➔ `release/sit@122f2c8f56b5a0e78fe80d387921294a687babe9` ➔ `uat@eb713fdc7f8a9915b52fe6fee328c56c5ba2c0a9` ➔ `release/uat@fd4d9f72caf673735b568a18e924636bdcbe3fd8` |
| SEC-EX 綁定 Head | `release/dev` **`c240f9e68f26477ec7d68afa6e7b364d964f28c6`**（PR #21 `D-08`；增量 GATE 2：**QA PASS；SECURITY CONDITIONAL PASS；BLOCKER 0／HIGH 0／MEDIUM 0**，LOW 3 不阻擋）；董事長 `t663s2792` 方案 A 核准綁定 Head 由 `357e018` 更新至此 |
| 內容同一性 | `c240f9e／4e6cc54／8a0e76e／9207f7b／b3083c8` 之 git tree 皆為 `0b3281a735bf92efc26e07186f8dd7081d262397`（OPS 唯讀核對）→ QA 對 `c240f9e` 之增量 GATE 2 內容證據適用於本基線。前一基線 `fd4d9f7` 與 `357e018` 之 tree 為 `07f69d06bb4ba122f2b6a950d0bbffef254cc52b` |
| 與前一基線差異 | `fd4d9f7..b3083c8`：8 檔、+401／−16（＝PR #21 `D-08`）：`UatCatalogRunner` 擴充、新增 `UatOrders／UatGroupOrders／security/UatSeed`、測試 2 檔、Runbook 方案 A 步驟 5、`docs/evidence/pr-d08-uat-seed-gate1.md`。前端、Flyway `V1–V6`、`application.yml`、`check-release.py`、`ReleaseGuard` 本體、`docs/security/sca-exceptions.md` **未變動**（OPS 唯讀 `git diff` 核對）。前輪 `d625127..fd4d9f7`：36 檔、+9,372／−3,584（PR #20） |
| 變更類型 | UAT 首次部署（方案 A 免費雲端、隔離環境、僅合成資料、零真實交易、LINE／LIFF 不串接） |
| 依據 | 董事長 5 項定案；方案 A 託管定案；**`SEC-EX-YPY-UAT-001` 已簽（`t647s2718` 方案 A）**；**UAT 存取限制已拍板（`t649s2733` 方案 A）**；**SEC-EX 綁定 Head 更新至 `c240f9e` 已核准（`t663s2792` 方案 A）** |
| 起草角色／時間 | XK 維運商務部（OPS_AGENT）；v3：2026-12-13；v3.1：2026-12-13（Asia/Taipei） |
| 資安聲明 | XK-DOC-0023 方案 B：零憑證、零個資、零真實密鑰／金鑰／IP／帳密／Email、零華威／遠雄資料；本檔僅列變數名稱、格式與規則 |

### 1.1 董事長簽核欄（A–N；空白待填）

| 代號 | 簽核事項 | 狀態 |
|:-:|---|---|
| A | 審閱本變更單 v3.1 | ☐ |
| B | 方案 A 託管（Cloudflare Workers／Pages＋Render Free＋Neon Free）執行範圍 | 已定案；執行 ☐ |
| C | 對外網址形式（無自有 Zone 時使用 `workers.dev／pages.dev／onrender.com`；自購網域＝產生費用，須另核准）見 D-06 | ☐ |
| D | 相容性預檢 v3 結論（§7） | ☐ |
| E | `MEDIUM-03` 關閉確認（QA 判定可關閉） | ☐ |
| F | `MEDIUM-05` 關閉確認（QA 判定可關閉） | ☐ |
| G | 部署前最終確認（§6 PRE 閘門＋M-01 證據後再呈） | ☐ |
| **H** | **部署核准：`CHAIRMAN-APPROVED b3083c8`**（`t647s2718`、`t663s2792` 僅核准晉升與 SEC-EX 簽署／綁定更新，**不等同部署核准**；本欄留空待董事長實際部署簽核） | ☐ |
| I | 部署時間窗口 | ☐ |
| J | 首位 OWNER bootstrap 授權（密碼由保管庫注入，不入檔） | ☐ |
| K | 合成資料：D-08 已關閉（種子 3 分類／12 品項／200 一般訂單／20 團訂）；啟用 `UAT_SEED_ENABLED` 之執行授權 | ☐ |
| L | 客戶交付（網址／受邀名單由董事長親自處理，OPS 不對外聯繫） | ☐ |
| M | SEC-EX 生效日／到期日填入（首次部署核准日起算 30 日） | ☐ |
| N | 確認 Neon／Render／Cloudflare 主控台登入與 Access 啟用（§10.1） | ☐ |

## 2. 決議摘要與中風險狀態

### 2.1 董事長決議對照

| # | 決議 | 日期 | 本單落點 |
|:-:|---|---|---|
| 1–5 | 5 項定案（MEDIUM-02 口徑、雙子網域、合成資料、測試帳號、實機補測與客戶平行確認） | 2026-12-13 | §3、§5 |
| 6 | 託管鎖定方案 A 免費雲端 | 2026-12-13 | §3.3、§7 |
| 7 | `SEC-EX-YPY-UAT-001` 簽署（30 日、僅合成資料、正式站零降級、書面接受 M-02 共桶限流） | 2026-12-13 `t647s2718` | `SEC-EX-YPY-UAT-001.md` §0 |
| 8 | 晉升 `release/uat@fd4d9f7` | 2026-12-13 | §1、§3.2 |
| 10 | SEC-EX 綁定 Head 由 `357e018` 更新至 `c240f9e`（PR #21 D-08），同步 D-2 合成資料筆數說明；晉升 `release/uat@b3083c8` | 2026-12-13 `t663s2792` 方案 A | §1、§5.3、§10.3 D-08 |
| 11 | D-08 合成資料方案 | `t651s2743` 方案 B；`t663s2792` 方案 A | §10.3 D-08（已關閉） |
| **9** | **UAT 存取限制：採免費 Cloudflare Zero Trust Access（僅董事長與指定客戶 Email OTP）＋阻擋搜尋引擎索引（noindex）** | **2026-12-13 `t649s2733` 方案 A** | **§3.5 G8、§5.5、§9、§10.3 D-02** |

### 2.2 `MEDIUM-01～05`、QA 發現與 SEC-EX 項目狀態（@b3083c8）

| 項目 | 狀態 | 說明／證據 |
|---|---|---|
| MEDIUM-01 OWASP Dependency-Check | **未關閉** | 未執行 OWASP Dependency-Check 本身；QA GATE 2 以 CycloneDX（135 元件）＋osv-scanner（No issues）＋npm audit（前後台各 0 advisories）作替代證據（QA 報告 §7）。是否視為等效關閉見 D-09；實機補測另跑 |
| MEDIUM-02 | **已關閉**（董事長口徑） | 決議 1 |
| MEDIUM-03 STAFF 建立／停用 API | **程式面可關閉**（QA 實跑反向舉證，報告 §2「驗證通過（可關閉）」） | `AdminStaffController.java:29,53-54`（OWNER＋`p_manage_staff`）；API A16b／A16c；Runbook 以 OPS-JWT-01 改號解編號衝突；待董事長確認（簽核欄 E） |
| MEDIUM-04 雙出口 A/B 限流複驗與 UAT-804 | **未關閉** | 需實機雙出口；MockMvc 層已 PASS；PaaS 共桶下 A/B 僅能驗「共桶行為」（見 M-02）；UAT-804 OWASP 須實測 |
| MEDIUM-05 ClientIpResolver | **程式面可關閉**（QA 報告 §「MEDIUM-05」可關閉） | `ClientIpResolver.java:22-28`：PaaS 預設 `TRUSTED_GATEWAY_CIDRS=""`（不信任任何代理）；平台代理鏈實測歸 M-02 |
| QA M-01（SCA-EX-001 #4 vs 公網 Neon） | **已核准待實證** | SEC-EX §6-1 Neon 實證（見 §9 V1）。注意：與 Little Me 工作單之 M-01（SAN／pooler 實測）、M-03（proxy CIDR）**編號不同，勿混用** |
| QA M-02（共桶限流） | **董事長已書面接受** | 若 Render 最後一跳 CIDR 可證實則可選擇性啟用，否則維持留空 |
| L-01～L-05、I-01～I-03 | 開放，列 N-xx | L-01 TLS1.3 旗標（N-07）、L-02 Dockerfile 強化（P-10）、L-03 入口標頭（N-04）、L-04 無自動到期（N-06）、L-05／I-xx 見 QA 報告 |

## 3. UAT 部署變更單草稿

### 3.1 變更範圍
僅 UAT：Cloudflare Workers（前台 `frontend/storefront`，worker 名 `yupinyuan-storefront-uat`，`wrangler.jsonc:2`）、Cloudflare Pages（後台 `frontend/admin`）、Render Free（後端 `infrastructure/Dockerfile.render`）、Neon Free（PostgreSQL 17.x 隔離庫，僅直連端點）。**不含**正式站、LINE／LIFF、真實資料、付費方案、自購網域。正式站維持原 Compose 私網流程。

### 3.2 目標基線
`release/uat@b3083c8c072c08d6c361ff86a5e61804ff1a173a`（見 §1 晉升鏈）。PaaS 無 `RELEASE_TAG／image ID`：以 Render 部署紀錄之 commit SHA、Workers version ID、Pages deployment ID 留證，且須核對 `git rev-parse HEAD＝b3083c8c…`（P-29）。

### 3.3 架構（方案 A，跨站直連＋CORS 白名單）

```text
訪客／受邀測試者（Cloudflare Access：Email OTP，僅董事長與指定客戶）
   ├─ 前台  Workers（OpenNext，SSR）──SSR 伺服器端取數──┐
   ├─ 後台  Pages（Vite SPA）                              │ HTTPS（Bearer，無 Cookie）
   └─ 瀏覽器 fetch（NEXT_PUBLIC_API_BASE_URL／VITE_API_ORIGIN，CORS 白名單，不帶憑證）
                                                           ▼
                              Render Free（Docker，UID 10001，bind 0.0.0.0:PORT）
                                                           │ JDBC verify-full＋channelBinding=require（直連端點）
                                                           ▼
                                    Neon Free PostgreSQL 17.x（ep-*.neon.tech，禁 pooler）
```

- 與 v2 差異：**不再使用同源代理**（原 Runbook gateway／Pages _redirects 方案），改為程式內建跨站設計：瀏覽器直連後端、`CORS_ALLOWED_ORIGINS` 精確 HTTPS origin 白名單（`SecurityConfig.java:38-67`、`frontend/storefront/src/api/live.ts:13`、`frontend/admin/src/api.ts:78`、`vite.config.ts:6-8`）。此為對「同源代理」口徑之設計變更，**請董事長一併確認（D-10）**。
- **Access 範圍**：Cloudflare Access 僅保護前台 Workers 與後台 Pages 之頁面；Render API（`onrender.com`）不在 Access 內，仍以 Bearer＋CORS＋ReleaseGuard 防護（殘餘風險併 SEC-EX E3）。

### 3.4 Flyway V1–V6 規則（沿用，V1–V6 於 b3083c8 未變動）

| # | 規則 | 依據 |
|:-:|---|---|
| 1 | Flyway 隨應用啟動執行（單一資料源＝直連 Neon；ReleaseGuard 禁 pooler 與 `SPRING_FLYWAY_URL／SPRING_DATASOURCE_URL` 覆寫） | `ReleaseGuard`、`check-release.py:35-39` |
| 2 | Hibernate `ddl-auto: validate`，嚴禁 `update` | `application.yml` |
| 3 | `validate-on-migrate: true`、`clean-disabled: true` | `application.yml` |
| 4 | 啟動後查 `flyway_schema_history`：V1–V6 各一次成功、無缺號、checksum 一致；禁 `repair／clean／手改 migration` | Runbook SQL |
| 5 | 超賣檢查：`daily_quotas.reserved_qty + consumed_qty > quota_qty` 須為 0 | Runbook SQL |
| 6 | DB 帳號為專用非 superuser／無 createrole，最小權限 | SEC-EX §6-1 |
| 7 | 回滾遇 schema 不相容：禁改寫 migration 或倒退 schema，優先前向修復或重建新庫（合成資料可重建） | Runbook 降版 |

### 3.5 分階段執行閘門（G0～G9；全部【待董事長核准後執行】）

| 閘門 | 內容 | 通過條件 | 核准 |
|:-:|---|---|---|
| G0 | 變更單與基線確認 | 簽核欄 A、D、E、F、G 完成；**H＝`CHAIRMAN-APPROVED b3083c8`**；`b3083c8` 與 `c240f9e` tree 同一性已由 OPS 唯讀核對（建議 SECURITY 一行確認） | 【待董事長核准後執行】 |
| G1 | 董事長登入建立／確認 Neon、Render、Cloudflare **Free** 資源（不綁付款方式，不升級） | §10.1 全勾；任何要求付款方式之畫面即停止 | 【待董事長核准後執行】 |
| G2 | 受控產生機密：JWT RS256 金鑰對、2 個 PII 金鑰、DB 密碼、Neon CA（ISRG Root）檔；僅進 Render Secret／Secret Files 與 Drive／保管庫索引 | 不入 Git／聊天／工作區 | 【待董事長核准後執行】 |
| G3 | Neon 實證（SEC-EX §6-1；§9 V1）：直連、SAN、通道綁定、明文被拒、最小權限 | 全過；SAN 為萬用字元時停止並走 D-03 | 【待董事長核准後執行】 |
| G4 | Render 部署後端（CORS 留空＝不授權跨域；ReleaseGuard 通過；Flyway V1–V6；health） | §9 V2、V3 | 【待董事長核准後執行】 |
| G5 | 首位 OWNER bootstrap＋可選 seed（單實例維護窗口，僅限全新隔離庫）→ 核對 3 分類／12 品項／200 一般訂單／20 團訂 → 移除 bootstrap／seed 變數並受控重啟 | 筆數符合；重啟後數量不變；變數已移除 | 【待董事長核准後執行】 |
| G6 | 建置 Workers／Pages（build-time 變數填入 Render 實際 HTTPS origin），部署前後台 | §9 V4 | 【待董事長核准後執行】 |
| **G7** | 填入 `CORS_ALLOWED_ORIGINS`（前後台兩個精確 HTTPS origin）→ 受控重啟 → CORS／M-02 驗證 | OPTIONS＋實際請求、非白名單 403、匿名後台 401 | 【待董事長核准後執行】 |
| **G8** | **啟用 Cloudflare Zero Trust Access（`t649s2733`）**：為前台 Workers 與後台 Pages 各建 Access 應用，政策僅允許董事長與指定客戶 Email OTP；noindex 驗證 | 未登入者一律被導向 Access 登入；非名單 Email 無法通過；`robots.txt／meta noindex／X-Robots-Tag` 驗證（§5.5）。**未完成 G8 前，不得將任何網址交給客戶，且不得視 UAT 對外開放** | 【待董事長核准後執行】 |
| G9 | UAT 內部驗收與實機補測（§5.4、§9）；客戶平行確認由董事長親自進行 | 驗收清單通過、SECURITY 複核證據 | 【待董事長核准後執行】 |

建議順序：G8 **可提前於 G6 後立即啟用**（先上鎖再驗證），以縮短前台公網裸露時間；排序以董事長核准為準。

### 3.6 回退／回滾與退場

| 項目 | 方式 |
|---|---|
| Render | 回滾至前一次成功部署（Free 僅保留最近兩次，以主控台實際為準）；失敗即停流（暫停 Service） |
| Cloudflare | Workers version／Pages deployment 回復至前一版；緊急時停用 Access 應用之外**不得**放寬（緊急只能下架，不得改為公開） |
| DB | 禁 `repair／clean／改 migration`；合成資料可整庫重建；Neon 還原能力以實際方案為準（待確認） |
| 停流條件 | 任一 TLS 紅線失敗、ReleaseGuard 拒絕、發現真實資料、CORS／Access 驗證失敗、超賣、M-01 SAN 為萬用字元（待裁決） |
| 退場 | UAT 結束或 SEC-EX 到期：刪除 Render Service、Neon 專案、Workers／Pages、Access 應用與名單；輪替全部機密；留證回報；到期日於行事曆設 T-7 提醒（L-04） |

## 4. DNS／TLS／資料庫安全清單（方案 A）

### 4.1 網址與 DNS
- Cloudflare 帳號 `system-xk2022` **無任何 Zone**（唯讀 API 核對）：不使用自有網域、**不需設定 DNS**；前台 `https://yupinyuan-storefront-uat.<workers.dev 子網域>`（名稱依 `wrangler.jsonc:2`，尚未建立）、後台 `*.pages.dev`、後端 `*.onrender.com`。TLS 憑證由平台代管。
- 若董事長要求自訂雙子網域（例：前台／後台各一）須另購或轉入網域並加入 Zone＝**費用與 DNS 變更，須另核准**（D-06）。屆時 HSTS／標頭可於 Zone 以 Transform Rule 設定（L-03）。

### 4.2 TLS 與標頭
| 項目 | 規則 |
|---|---|
| 瀏覽器 → Cloudflare／Render | 平台代管憑證，HTTPS 強制；HTTP 不提供業務內容 |
| HSTS／CSP 等標頭 | 現程式無 `_headers／middleware／next headers`（唯讀核對）；列 N-04；建議工程卡在 Next `headers()`、Pages `_headers` 補齊 |
| 後端 TLS 版本 | TLS 1.3 旗標未強制（L-01／N-07）；以 Render 平台為準 |

### 4.3 資料庫安全（紅線 R1–R10 對應 SEC-EX §2）
| 紅線 | 程式面 | 實證 |
|---|---|---|
| `sslmode=verify-full&channelBinding=require&sslhostnameverifier=…DatabaseHostnameVerifier` 固定於 JDBC URL，不可由環境變數關閉 | `application.yml:6`；`check-release.py:28` 斷言 | M-01 |
| 憑證演算法 RSA／EC、SHA-2 簽章、主機名比對 | `DatabaseHostnameVerifier` | M-01（Neon ECDSA P-384、ISRG Root X2 鏈，文件載明，須實測） |
| 僅直連端點；禁 `-pooler.`、port 5432 | `ReleaseGuard`；`check-release.py --paas` 已負向測試（見 §8.1） | M-01 |
| SCRAM-SHA-256＋channel binding；明文被拒 | pgJDBC 42.7.15（SCA-EX-001） | M-01 |
| `pg_stat_ssl` | **Neon 於 Proxy 終止 TLS，伺服器端查詢不適用**（P-05） | 改以客戶端強制參數＋實連成功＋明文被拒為證 |
| 最小權限角色 | Runbook | M-01 |
| SAN 萬用字元 | QA 原文要求精確 SAN；程式採 pgJDBC 主機名驗證器（單層萬用字元行為須實測） | **N-02／D-03：實測為萬用 SAN 時須 SECURITY 裁決，OPS 不自行放寬** |

## 5. 環境變數、帳號、合成資料與驗證清單

### 5.1 Render 後端環境變數（僅列名稱與規則，零真實值）

| 變數 | 規則 |
|---|---|
| `DEPLOY_STAGE` | 恰為 `uat` |
| `SPRING_PROFILES_ACTIVE` | **恰為** `uat`（混合 profile 即拒） |
| `APP_MODE` | `uat` 或未設；`FORMAL` 必須被預檢拒絕 |
| `UAT_PAAS_ENABLED` | `true` |
| `SERVER_ADDRESS` | `0.0.0.0`；`PORT` 由平台給定（Dockerfile `--server.port` 讀取） |
| `DB_HOST／POSTGRES_PORT／POSTGRES_DB／POSTGRES_USER／POSTGRES_PASSWORD` | `DB_HOST`＝Neon `ep-*.neon.tech` 直連，禁 `-pooler.`；port `5432`；密碼由保管庫注入 |
| `PGSSLROOTCERT` | Render Secret Files 絕對路徑（`/etc/secrets/…`），UID 10001 須可讀 |
| `JWT_PRIVATE_KEY_PATH／JWT_PUBLIC_KEY_PATH` | Secret Files 絕對路徑（RS256 PEM） |
| `PII_ENCRYPTION_KEY／PII_BLIND_INDEX_KEY` | 受控注入，不入檔 |
| `CORS_ALLOWED_ORIGINS` | **G7 前留空**；之後僅兩個精確 HTTPS origin，逗號分隔，無路徑／尾斜線／萬用字元／埠 |
| `TRUSTED_GATEWAY_CIDRS` | 明設空字串（M-02 共桶）；無法證實最後一跳前不得填 |
| `TRUSTED_CLIENT_IP_HEADER` | 預設 `X-Real-IP`（僅在 CIDR 受信時生效） |
| 僅首次單實例維護窗口 | `BOOTSTRAP_OWNER_ENABLED／…USERNAME／…PASSWORD／…DISPLAY_NAME`、`UAT_SEED_ENABLED`；驗證後**全部移除**並受控重啟 |
| **禁止出現** | `SPRING_DATASOURCE_URL／SPRING_FLYWAY_URL／SPRING_DATASOURCE_HIKARI_JDBC_URL`、`XK_DEMO_SEED=true`、`SERVER_FORWARD_HEADERS_STRATEGY≠none` |

**Cloudflare 建置變數**：Workers（storefront）`NEXT_PUBLIC_API_MODE=live、NEXT_PUBLIC_STAGE=uat、NEXT_PUBLIC_API_ORIGIN＝NEXT_PUBLIC_API_BASE_URL＝Render HTTPS origin（兩者須相同、無路徑，`next.config.mjs:1-9`）`；Pages（admin）`VITE_API_MODE=live、VITE_STAGE=uat、VITE_API_ORIGIN＝Render HTTPS origin`。原 Compose 的 12 項必填 `.env` 僅適用正式站。**建置須在 Render 取得實際網址之後**（P-18 循環依賴）。

### 5.2 測試帳號流程（定案 4）
1. G5：以 `BOOTSTRAP_OWNER_*` 環境變數於首次單實例啟動建立首位 OWNER（已有啟用 OWNER 則跳過）；密碼由保管庫注入，不入檔、不入聊天。
2. 以 OWNER 透過 A16b（`POST /api/v1/admin/staff`）建立 `uat-staff`（固定 STAFF）；離職／停權以 A16c；操作對象為 OWNER 時停止，保留最後一位 OWNER。
3. 驗證後移除 bootstrap 變數、受控重啟。

### 5.3 合成資料（定案 4；v3.1 依 `b3083c8` 程式碼更新）
| 資料 | 規格（定案） | b3083c8 現況（OPS 唯讀核對） |
|---|---|---|
| 分類／品項 | 3 分類、約 12 品項、2 組選項 | `UatCatalogRunner` 建立 **3 分類**（合成燒臘／海味／蔬食）＋**12 品項**（「合成…飯」，80 元起每項 +5；第 11 項售完、第 12 項下架）。**選項群組未由種子建立**（定案「2 組選項」如驗收需要，另由後台手動補，非 D-08 範圍） |
| 供應量 | 未來 14 天供應量 | 每品項 **14 天**（上架 50；售完／下架為 0） |
| 訂單／團訂 | 約 200 筆訂單覆蓋所有狀態；約 20 筆團訂 | `UatOrders` **200 筆一般訂單**、`UatGroupOrders` **20 筆團訂**，輪替涵蓋各狀態（GATE 1 證據：一般訂單 8 種狀態、團訂 9 種狀態） |
| 顧客資料 | 合成姓名、`0900-000-0xx`、`example.com` | 合成顧客名「合成顧客N」、虛構測試手機序列 `09000000xx`（AES-GCM 密文＋HMAC 盲索引，GATE 1 逐筆驗證） |
| 禁止 | 真實商號／統編／地址／照片／Logo／手機／Email／LINE ID、華威／遠雄資料 | 未引入（QA 增量 GATE 2） |
- 啟用：`@UatSeed`（`@Profile("uat")`＋`UAT_PAAS_ENABLED`＋`UAT_SEED_ENABLED` 皆 true＋`ReleaseGuard.isUat`），須有啟用中 OWNER；已有分類、品項、一般訂單或團訂即整批跳過（含舊版單品目錄，不補灌、不清庫）。
- v3 所列「seed 僅 1 分類＋1 品項」缺口（N-01）已由 PR #21 補齊；**D-08 已關閉**（`t651s2743` 方案 B、`t663s2792` 方案 A）。
- 真實菜單與素材待客戶提供，僅能客戶授權後由後台輸入，不入 Git。結束後清除合成資料與截圖，留去識別證據；發現真實資料即觸發提前失效（SEC-EX D-5）。
- 種子執行仍【待董事長核准後執行】（G5）。

### 5.4 實機補測與客戶平行確認清單（定案 5）
| # | 項目 | 內容 | 責屬 | 核准 |
|:-:|---|---|---|---|
| 1 | UAT 內部驗收 | `uat-acceptance-checklist.md UAT-101～904`＋§四；前後台「測試環境」標示 | QA | 【待董事長核准後執行】 |
| 2 | UAT-804 | OWASP Top 10（SQLi／XSS／CSRF）實測並附輸出 | SECURITY／QA | 【待董事長核准後執行】 |
| 3 | MEDIUM-01 | OWASP Dependency-Check 實跑或經 D-09 認定等效 | SECURITY | 【待董事長核准後執行】 |
| 4 | MEDIUM-04 | 於 PaaS 共桶下驗證限流行為與 429／`Retry-After`（A/B 雙出口僅能驗共桶，見 M-02） | QA | 【待董事長核准後執行】 |
| 5 | Q-ARCH-3 團訂規則 | 暫佔、逾時、反提案確認；**Render 休眠＝排程不跑**，見 P-15 | **董事長親自**向客戶確認 | 【待董事長核准後執行】 |
| 6 | Q-ARCH-6 付款方式 | 付款字典 | **董事長親自**向客戶確認 | 【待董事長核准後執行】 |
| 7 | 真實菜單素材 | 授權與提供 | **董事長親自**向客戶確認 | 【待董事長核准後執行】 |
- OPS 與其他助理**嚴禁**直接對外聯繫或寄送客戶；測試連結、Access 名單由董事長決定與通知。

### 5.5 UAT 存取限制與搜尋引擎阻擋（決議 9，`t649s2733` 方案 A；已拍板，設定仍待核准）
| 項目 | 規則 |
|---|---|
| 方案 | 免費 **Cloudflare Zero Trust Access**，驗證方式 **Email 一次性代碼（OTP）**；政策＝僅允許「董事長」與「董事長指定之客戶」Email，其餘一律拒絕 |
| 範圍 | 前台 Workers、後台 Pages（Access 應用各一）；Render API 不在範圍，沿用 Bearer＋CORS＋ReleaseGuard |
| 名單與 PII | **名單 Email 不寫入本檔／任何 Git／聊天／工作區**；僅留 Drive／保管庫索引，由董事長於 Cloudflare 主控台直接輸入 |
| 費用 | 必須維持 Free 方案；啟用 Zero Trust 若要求付款方式或超出免費額度（免費方案使用者數上限以 Cloudflare 當期文件為準）→ **停止**，不得產生費用 |
| 會話 | 會話時長由董事長於政策設定（建議短時效）；UAT 結束即刪除應用與名單 |
| noindex（程式現況） | 後台 `frontend/admin/index.html:6` 已有 `<meta name="robots" content="noindex, nofollow">`；前台 `src/app/robots.ts` 為 `userAgent: "*" disallow: "/"`、`src/seo.ts:7` 頁面 `robots: {index:false, follow:false}` |
| noindex（缺口） | 無 HTTP 回應標頭 `X-Robots-Tag: noindex, nofollow`（無 `_headers／next headers／middleware`）→ N-04b；建議工程卡：Next `headers()` 與 Pages `public/_headers` 加入該標頭（低風險、不改業務邏輯）。Access 啟用後，未登入的爬蟲僅會取得 Access 登入頁，已提供第一層阻擋 |
| 驗證 | `curl -I` 檢查回應標頭、`robots.txt` 內容、未登入存取被導向 Access、非名單 Email 不收到／無法通過 OTP（僅用合成測試信箱，結果留去識別證據） |
| 狀態 | 決策＝**董事長已拍板**；實際建立 Access 應用與名單＝**【待董事長核准後執行】**（G8） |

## 6. 部署前置閘門與阻塞項（非程式 BLOCKER）

程式面相容性預檢（§7）**無 BLOCKER**；下列為進入部署前必須完成的非程式閘門：

| ID | 閘門 | 現況 | 責任 |
|---|---|---|---|
| PRE-1 | 董事長部署核准 `CHAIRMAN-APPROVED b3083c8`（簽核欄 H） | 未取得 | 董事長 |
| PRE-2 | Neon／Render／Cloudflare 帳號登入與資源建立（§10.1）；Zero Trust 啟用（G8） | Cloudflare 僅 API 唯讀可用；Neon、Render 無工具、無憑證 | 董事長 |
| PRE-3 | 機密受控產生（G2） | 未做 | OPS＋董事長 |
| PRE-4 | M-01 Neon 實證（G3） | 未做 | OPS／SECURITY |
| PRE-5 | `MEDIUM-03／05` 關閉確認、SECURITY 對 `b3083c8`／`c240f9e` tree 同一性確認 | 待呈 | 總經理／SECURITY |
| PRE-6 | SEC-EX 生效日／到期日填入（簽核欄 M） | 待首次部署核准日 | OPS |
| PRE-7 | 合成資料匯入方式決策（D-08） | **已關閉**（PR #21；`t651s2743` 方案 B、`t663s2792` 方案 A） | 董事長 |
| PRE-8 | 變更單 §10.3 其餘決策（D-01、D-03～D-07、D-09～D-12；D-08 已關閉） | 待決 | 董事長／SECURITY |

## 7. 方案 A 免費雲端相容性預檢 v3.1（`release/uat@b3083c8`）

### 7.1 v2 的 8 項 BLOCKER 處置結論

| v2 BLOCKER | v3 結論 | 依據 |
|---|---|---|
| P-03 公網 Neon vs SCA-EX-001 #4 | **解除（規範面）→ 轉 CONDITIONAL** | SEC-EX 簽署；仍須 M-01 實證與文件標註 |
| P-13 Render 公網暴露 | **轉 CONDITIONAL** | 殘餘風險 E3；Access 限前後台（決議 9） |
| P-16 無 Shell | **解除** | env 驅動 bootstrap／seed、A16b／A16c；seed 規模已由 PR #21 補齊 |
| P-17 Workers 轉接 | **解除（程式面）** | OpenNext＋wrangler；真實 Workers 部署尚未測 |
| P-19 前台同源代理 | **解除（設計變更）** | 跨站直連＋CORS；D-10 |
| P-21 後台同源代理 | **解除（設計變更）** | `VITE_API_ORIGIN` |
| P-22 CORS | **解除** | 精確白名單 |
| P-24／P-25 真實 IP／限流 | **轉 CONDITIONAL** | 預設不信任代理；M-02 書面接受 |

### 7.2 預檢總表（v3）

| ID | 面向 | 檢核項 | v2 | **v3** | 證據／條件 |
|---|---|---|:-:|:-:|---|
| P-01 | DB TLS | `verify-full＋channelBinding=require＋DatabaseHostnameVerifier` 固定於 JDBC URL，無法由環境變數關閉 | PASS | **PASS** | `application.yml:6`；`check-release.py:28` |
| P-02 | DB TLS | Neon 憑證（ECDSA P-384）符合 SCA-EX-001 與驗證器允許之 RSA／EC、SHA-2 | PASS | **PASS** | `DatabaseHostnameVerifier`；M-01 實測確認 |
| P-03 | DB 網路 | SCA-EX-001 控制 #4（僅私網）與公網 Neon 衝突 | BLOCKER | **CONDITIONAL** | 規範面已由 SEC-EX-YPY-UAT-001＋`t647s2718` 核准（E1／E2）；`docs/security/sca-exceptions.md` 未更新（N-05）；須 M-01 實證 |
| P-04 | DB TLS | CA 來源：Render Secret Files 掛載 ISRG Root，經 `PGSSLROOTCERT` 傳入 | CONDITIONAL | **CONDITIONAL** | `Dockerfile.render:9` 啟動前 `test -r`（不可讀即退出）；UID 10001 可讀性須實測 |
| P-05 | DB 驗證 | `pg_stat_ssl` 於 Neon 不適用 | CONDITIONAL | **CONDITIONAL** | 改以客戶端強制參數＋實連＋明文被拒為證（§4.3） |
| P-06 | DB 帳號 | 最小權限、非 superuser | CONDITIONAL | **CONDITIONAL** | M-01 實測 `\du` 權限（僅查角色屬性，不輸出密碼） |
| P-07 | DB 端點 | Flyway 需直連（pooler＝PgBouncer transaction mode） | CONDITIONAL | **PASS** | `ReleaseGuard.java:39-40` 禁 `-pooler.`、port≠5432；`check-release.py:35-39` 負向測試；僅單一資料源 |
| P-08 | DB 版本／額度 | PG 17.x 與 Free 額度、自動暫停 | CONDITIONAL | **CONDITIONAL** | 建立時選 17.x；Neon 暫停喚醒對 Hikari／Flyway 影響於 V3 驗證 |
| P-09 | Render | 綁定位址與 `PORT` | CONDITIONAL | **PASS** | `Dockerfile.render:9` 讀 `PORT`；`ReleaseGuard.java:41` 要求 `server.address=0.0.0.0` |
| P-10 | Render | Dockerfile 與映像 | CONDITIONAL | **CONDITIONAL** | 新增 `Dockerfile.render:1-9` 多階段建置、UID 10001；仍有 L-02（映像未釘 digest、無 HEALTHCHECK／JVM 記憶體旗標）；box 無 docker，未建置、未掃 CVE |
| P-11 | Render | Profile 限制 | CONDITIONAL | **PASS** | `Dockerfile.render:9`、`ReleaseGuard.java:10-12`：恰為 `uat` |
| P-12 | Render | RS256 PEM／CA 檔案 | CONDITIONAL | **CONDITIONAL** | Secret Files 權限與 UID 10001 可讀性須實測 |
| P-13 | Render | 後端公網暴露（onrender.com） | BLOCKER | **CONDITIONAL** | SEC-EX E3／E4（E4 已拍板 Access 限前後台，API 殘餘風險併 E3）；Bearer＋CORS 白名單＋ReleaseGuard fail-closed |
| P-14 | Render | 512 MB／休眠／冷啟動 | CONDITIONAL | **CONDITIONAL** | 實測啟動時間與記憶體（V3）；休眠後首請求約 1 分鐘 |
| P-15 | Render | 團訂暫佔釋放排程於休眠期間不跑 | CONDITIONAL | **CONDITIONAL** | 喚醒後補跑；UAT 驗收須明載（Q-ARCH-3） |
| P-16 | Render | 無 Shell 之 bootstrap／seed／STAFF 管理 | BLOCKER | **PASS** | `StaffBootstrapRunner`（env 驅動）、`UatCatalogRunner`、`AdminStaffController.java:53-54`（A16b／A16c）；QA 實跑反證；seed 規模已由 PR #21 補齊 |
| P-17 | Cloudflare 前台 | Workers 轉接（OpenNext） | BLOCKER | **PASS** | `wrangler.jsonc`、`open-next.config.ts`、`package.json` `build:worker`；QA 僅 dry-run，真實 Workers 部署未測 |
| P-18 | Cloudflare 前台 | SSR 取數來源 | CONDITIONAL | **CONDITIONAL** | `next.config.mjs:1-6` 強制 HTTPS 且與瀏覽器 origin 一致；建置須在 Render 網址產生後（循環依賴） |
| P-19 | Cloudflare 前台 | 瀏覽器同源代理 | BLOCKER | **PASS** | 改為跨站直連：`src/api/live.ts:13`、`next.config.mjs:8-9`（有 BASE_URL 即不啟用 rewrites）；D-10 確認設計變更 |
| P-20 | Cloudflare 後台 | Vite 靜態 SPA 放 Pages | PASS | **PASS** | `frontend/admin/package.json`；Pages 無 404.html 時預設 SPA 回退（須瀏覽器深連結驗證，L-03） |
| P-21 | Cloudflare 後台 | 後台同源代理 | BLOCKER | **PASS** | `src/api.ts:78-79` `VITE_API_ORIGIN`＋`credentials: "omit"`；`vite.config.ts:6-8` |
| P-22 | CORS | 後端 CORS 白名單 | BLOCKER | **PASS** | `SecurityConfig.java:38-67`：精確 HTTPS origin、預設空＝不授權；非 UAT 設定即被 ReleaseGuard 拒（`ReleaseGuard.java:24`） |
| P-23 | 認證 | Bearer、無 Cookie | PASS | **PASS** | `api.ts:79` `credentials: omit` |
| P-24 | ClientIpResolver | PaaS 最後一跳不在可信 CIDR | BLOCKER | **CONDITIONAL** | `ClientIpResolver.java:24-27,31,45`：PaaS 預設空 CIDR＝不信任任何標頭；僅允許 `X-Real-IP／CF-Connecting-IP`；M-02 已書面接受共桶 |
| P-25 | ClientIpResolver | 共桶限流影響 MEDIUM-04 A/B 與稽核 IP | （併 P-24） | **CONDITIONAL** | 同上；記憶體限流於休眠重置 |
| P-26 | MEDIUM-05 | IP 字面值解析與位元組比對 | CONDITIONAL | **PASS** | QA GATE 2 實跑反證可關閉；平台代理鏈實測歸 M-02 |
| P-27 | 預檢腳本 | PaaS 預檢 | CONDITIONAL | **CONDITIONAL** | 新增 `check-release.py --paas`（`:48-51`）；OPS 本次以合成占位值實跑：PASS 與 FORMAL／pooler 負向（exit 1）；正式部署前須以真實非敏感設定再跑；非 --paas 模式仍需 docker compose（box 無 docker） |
| P-28 | Compose 假設 | 固定子網、gateway、8080／8081／8090、依賴 bind mount | CONDITIONAL | **PASS** | 方案 A 不使用；`Dockerfile.render` 獨立於 Compose；正式站沿用 |
| P-29 | 發布程序 | `RELEASE_TAG／image ID` 不適用 | CONDITIONAL | **CONDITIONAL** | 改以 commit SHA／deploy ID／version ID 留證（§3.2） |
| P-30 | 監控 | gateway 8090 監控別名不適用 | CONDITIONAL | **CONDITIONAL** | Render health `/api/v1/public/health`（Runbook 方案 A 步驟 4）＋前後台 HTTPS 檢查 |
| P-31 | 回退 | Compose 回選舊 tag 不適用 | CONDITIONAL | **CONDITIONAL** | §3.6：Render／Cloudflare 回滾 |
| P-32 | 環境標示 | 前後台「測試環境」標示 | CONDITIONAL | **CONDITIONAL** | Cloudflare 建置須帶 `NEXT_PUBLIC_STAGE=uat／VITE_STAGE=uat` |
| N-01 | 合成資料 | UAT seed：3 分類／12 品項／14 天供應量／200 一般訂單／20 團訂（PR #21） | — | **PASS** | `UatCatalogRunner.java:31-32,53-80`、`UatOrders.java:51`、`UatGroupOrders.java:52`、`security/UatSeed.java`；QA 增量 GATE 2 0 BLOCKER／0 HIGH／0 MEDIUM；D-08 已關閉 |
| N-02 | DB TLS | QA 要求精確 SAN、萬用 SAN 即停；程式採 pgJDBC 風格主機名驗證，萬用字元行為須實測 | — | **CONDITIONAL** | M-01；D-03（不得由 OPS 放寬） |
| N-03 | Cloudflare 前台 | Workers Free 每請求 CPU 10 ms；SSR 動態頁常見 10–20 ms（Cloudflare 官方限制頁，2026-12-13 核對） | — | **CONDITIONAL** | V4 實測；超限則 SSR 頁錯誤——**不得以升級付費解決**，需董事長決策（D-07）；Worker 大小限制 64 MiB，QA dry-run 約 994 KiB gzip |
| N-04 | 標頭 | 無 HSTS／CSP 等標頭設定（L-03）；無 `_headers／next headers／middleware` | — | **CONDITIONAL** | 建議工程卡；Access 啟用後降低曝險 |
| N-04b | noindex | 已有 meta／robots.txt 阻擋索引，缺 `X-Robots-Tag` 回應標頭（決議 9） | — | **CONDITIONAL** | `admin/index.html:6`、`storefront/src/app/robots.ts`、`src/seo.ts:7`；建議工程卡補標頭；V5 驗證 |
| N-05 | 文件 | `docs/security/sca-exceptions.md` 控制 #4 文字未於專案倉標註 UAT 例外 | — | **CONDITIONAL** | d625127..b3083c8 差異未含該檔；建議文件 PR（由工程部／SECURITY；本單不改專案倉） |
| N-06 | 到期管控 | SEC-EX 30 日無自動到期檢查（L-04） | — | **CONDITIONAL** | OPS 行事曆 T-7／T-0 提醒＋人工撤銷程序 |
| N-07 | TLS | 未強制 TLS 1.3 旗標（L-01／E7） | — | **CONDITIONAL** | D-04 |
| N-08 | Cloudflare 帳號 | 無衝突資源：帳號內僅 Little Me 之 Worker 與 Pages，無御品園資源、無 Zone | — | **PASS** | §8.2 唯讀核對 |

**統計（v3.1，共 41 項）：BLOCKER 0 項、CONDITIONAL 25 項、PASS 16 項。**（v3：BLOCKER 0、CONDITIONAL 26、PASS 15；N-01 由 CONDITIONAL 轉 PASS。）（v2：BLOCKER 8、CONDITIONAL 17、PASS 4，共 29 項；v3 新增 N-01～N-08。）程式面無 BLOCKER；進入部署仍受 §6 PRE 閘門約束。

### 7.3 建議工程部小卡（不由本單執行、不改專案倉）
1. ~~UAT 合成資料匯入器（N-01）~~：已由 PR #21 完成，D-08 關閉，不再需要。
2. **入口標頭與 noindex 標頭**（N-04／N-04b）：Next `headers()`、Pages `_headers` 加入 HSTS／CSP／`X-Robots-Tag: noindex, nofollow`。
3. **TLS 1.3 旗標與 Dockerfile 強化**（N-07／L-02，視 E7）。
4. **文件**：`docs/security/sca-exceptions.md` 標註 UAT 例外（N-05）、Runbook 方案 A 與同源代理說明一致性。
（原 v2「MEDIUM-03／MEDIUM-05 收尾小卡」已由 PR #20 完成，不再需要。）

## 8. 免費雲端上線前置整備盤點（2026-12-13，唯讀；僅記「有／無」，零憑證輸出）

### 8.1 Box（本機）
| 項目 | 狀態 | 備註 |
|---|---|---|
| `java 21.0.13／mvn 3.9.9／node 24.22.3／npm／python 3.13.5／openssl 3.5.10／psql 17.12／pg_isready／curl／jq／git／gh` | **READY** | psql 17 可供 Neon 實連驗證（V1）；專案倉已唯讀檢出於 `/workspace/ypy-uat-readiness/repo`（b3083c8，工作樹乾淨）；storefront／admin 尚未 `npm ci` |
| `docker／wrangler／neonctl／render CLI／cloudflared／trivy` | **MISSING** | 無法於 box 建置 `Dockerfile.render` 或掃映像（由 Render 建置；CVE 掃描缺口）；wrangler 為專案 devDependency，需 `npm ci` 後經 `npx` 使用 |
| `CLOUDFLARE_API_TOKEN` 環境變數 | **PRESENT**（僅查存在，未讀值） | 經 Cloudflare 連接器僅做唯讀 GET |
| `CLOUDFLARE_ACCOUNT_ID／NEON_API_KEY／RENDER_API_KEY／PGPASSWORD／PGSSLROOTCERT／DATABASE_URL、~/.pgpass、~/.pg_service.conf、neonctl／render 設定` | **MISSING** | Neon、Render 無任何憑證，亦無連接器 |
| `check-release.py --paas` | **READY（已實跑）** | 合成占位值：自測「2 組 UAT 設定接受、15 組無效設定拒絕」；UAT 值 exit 0；`APP_MODE=FORMAL` exit 1；pooler 主機 exit 1；工作樹無變動 |

### 8.2 Cloudflare（帳號 `system-xk2022`；連接器唯讀 GET，未輸出 Email／Token）
| 項目 | 狀態 |
|---|---|
| Workers 指令碼 | 僅 `xk-little-me-uat-shop`（Little Me，非御品園）；**無御品園 Worker** |
| Pages 專案 | 僅 `xk-little-me-uat-admin`；**無御品園 Pages** |
| Zones（自訂網域） | **0 個** → 無自訂網域、無 DNS 可設 |
| workers.dev 子網域 | 已存在（`system-xk2022`）→ 前台網址可為 `yupinyuan-storefront-uat.system-xk2022.workers.dev`（未建立） |
| Zero Trust Access | **未核對**（連接器唯讀範圍外；啟用狀態與免費額度由董事長於主控台確認，§10.1） |
| 結論 | 御品園資源**全部 MISSING**，需 G6／G8 建立；無命名衝突 |

### 8.3 Render
無連接器、無 CLI、無憑證 → **全部 MISSING／無法核對**：帳號登入、Free Web Service（Docker，Dockerfile 路徑 `infrastructure/Dockerfile.render`、context＝倉根）、連結 GitHub 倉（需授權專案倉唯讀）、Secret Files、環境變數、health check path、自動部署設定（**建議關閉 auto-deploy，僅手動部署核准 SHA**）。

### 8.4 Neon
無連接器、無 CLI、無憑證 → **全部 MISSING／無法核對**：帳號、Free 專案（PG 17.x、區域）、直連端點（非 pooler）、專用最小權限角色、額度與暫停行為、還原能力（待確認）。

### 8.5 READY／MISSING 總覽
| 層 | READY | MISSING |
|---|---|---|
| 程式碼／預檢 | b3083c8 唯讀檢出、QA GATE 2（`357e018`）與增量 GATE 2（`c240f9e`）證據、PaaS 預檢於 b3083c8 以合成占位值重跑 exit 0 | N-04／N-04b 標頭、N-05 文件 |
| Box | 驗證工具（psql／openssl／curl／node／java） | docker、wrangler（需 `npm ci`）、Neon／Render 憑證 |
| Cloudflare | 帳號與 workers.dev 子網域、唯讀連接器 | 御品園 Worker／Pages／Access 應用／Zone |
| Render | — | 帳號登入、Service、Secret Files、環境變數 |
| Neon | — | 帳號登入、專案、角色、實證 |
| 簽核 | SEC-EX 已簽、E4 存取限制已拍板 | 部署核准 H、生效日、D-xx 決策 |

## 9. 實機驗證執行計畫（全部【待董事長核准後執行】）

| # | 驗證 | 方法（僅合成資料；不輸出密碼／連線字串） | 通過標準 | 責屬 |
|:-:|---|---|---|---|
| V0 | 預檢 | 以真實非敏感設定跑 `python3 infrastructure/check-release.py --paas`；`APP_MODE=FORMAL` 重測 | exit 0／exit 1 | OPS |
| V1 | Neon M-01 | 以 box `openssl s_client` 驗 SAN、演算法、簽章；psql `sslmode=verify-full`＋通道綁定實連；明文連線被拒；角色屬性查（非 superuser／createrole） | SAN 含精確主機名（萬用 SAN→停止走 D-03）；其餘全過 | OPS／SECURITY |
| V2 | Render 啟動 | 部署核准 SHA；ReleaseGuard 通過；Flyway V1–V6；health；UID 10001 讀 Secret Files；冷啟動時間與記憶體 | 全過；失敗即停流 | OPS |
| V3 | 後端行為 | 超賣查詢＝0；STAFF A16b／A16c；限流 429＋`Retry-After`（共桶行為） | 符合 §5.4 | QA |
| V4 | 前後台 | 建置帶 `uat` 標示；CORS OPTIONS＋實際請求、非白名單 403、匿名後台 401；SPA 深連結；Workers CPU／錯誤率（N-03） | 全過 | QA／OPS |
| V5 | **存取限制與 noindex（決議 9）** | 未登入存取前後台→導向 Access；名單外 Email 不可通過；名單內 OTP 可登入（合成／董事長自測）；`curl -I` 檢 `X-Robots-Tag`（若已補）、`/robots.txt` ＝ `Disallow: /`、meta noindex | 全過；證據去識別 | OPS／SECURITY |
| V6 | M-02 | 若可證實 Render 最後一跳 CIDR 才評估啟用 `TRUSTED_*`，否則維持空；偽造 `X-Real-IP` 無效 | 維持共桶或通過 | SECURITY |
| V7 | 補測 | UAT-804、MEDIUM-01（D-09）、UAT-101～904 | 通過或記錄例外 | QA／SECURITY |
| V8 | 退場演練 | 刪除資源與名單、輪替機密清單 | 留證 | OPS |

## 10. 須董事長登入、提供與拍板清單

### 10.1 須董事長親自登入／操作（OPS 無權限）
1. **Neon**：登入建立 Free 專案（PG 17.x）、專用角色；不綁付款方式。
2. **Render**：登入建立 Free Web Service（Docker）；授權專案倉唯讀；設定 Secret Files 與環境變數（機密由董事長直接於主控台輸入或保管庫注入，不經聊天）。
3. **Cloudflare**：確認 Workers／Pages 專案建立；**啟用免費 Zero Trust**，建立 Access 應用與 Email OTP 政策，輸入董事長與指定客戶 Email（名單不回傳 OPS／不入檔）。
4. 確認三平台皆維持 Free，任何要求付款方式之畫面即停止。

### 10.2 須董事長提供（參數；不含機密）
- 指定客戶 Access 名單（僅經主控台，不入檔）、Access 會話時長偏好、Neon 區域、部署窗口、OWNER 帳號名稱與顯示名（密碼經保管庫）。

### 10.3 須拍板決策
| # | 決策 | 狀態 |
|---|---|---|
| D-01 | SEC-EX **E3**：Neon 無 pg_hba／IP 允許清單、Render 無固定出口 IP、**Render API 公網（不在 Access 範圍）** 殘餘風險接受 | 待董事長 |
| **D-02** | **SEC-EX E4／UAT 存取限制：Cloudflare Zero Trust Access（董事長＋指定客戶 Email OTP）＋noindex** | **已決議（`t649s2733` 方案 A，2026-12-13）**；實際設定【待董事長核准後執行】（G8）；缺口 N-04b 建議工程卡 |
| D-03 | SEC-EX **E6**／N-02：Neon 憑證為萬用 SAN 時之口徑（QA 原文＝停止；OPS 不放寬） | 待 SECURITY／董事長 |
| D-04 | SEC-EX **E7**：是否要求工程部補 TLS 1.3 旗標與 Dockerfile 強化 | 待董事長 |
| D-05 | 機密輪替週期（建議 7 日）與 SEC-EX 到期／T-7 人工提醒流程 | 待董事長 |
| D-06 | 網址：沿用 workers.dev／pages.dev／onrender.com（零成本）或另購網域（費用，須另核准） | 待董事長 |
| D-07 | Workers Free CPU 10 ms 若不足之處置（不得自動升級付費） | 待董事長 |
| D-08 | 合成資料：接受「seed 1+1＋後台手動」或開工程卡做匯入器 | **已關閉**（PR #21 `c240f9e` 種子擴充為 3 分類／12 品項／200 一般訂單／20 團訂，增量 GATE 2 PASS；董事長 `t651s2743` 方案 B、`t663s2792` 方案 A） |
| D-09 | MEDIUM-01 以 CycloneDX＋osv-scanner＋npm audit 視為等效關閉，或另跑 OWASP Dependency-Check | 待 SECURITY／董事長 |
| D-10 | 確認由同源代理改為跨站直連＋CORS 白名單之設計變更 | 待董事長 |
| D-11 | 確認關閉 MEDIUM-03、MEDIUM-05 | 待董事長 |
| D-12 | 部署核准 `CHAIRMAN-APPROVED b3083c8` 與時間窗口 | 待董事長 |

## 11. 紅線聲明
- 本檔為草稿：【草稿待董事長核准後執行】【嚴禁對外寄送】；未部署、未建立任何雲端資源、未設定 Access、未產生費用、未對外寄送、未合併／自審任何 PR、未使用 Codex、未改動專案倉。
- 零機密：未寫入任何憑證、金鑰、Token、連線字串、密碼、Email、IP、個資；Cloudflare 與 box 僅做唯讀存在性檢查。
- 零降級：不放寬 `verify-full／channelBinding／DatabaseHostnameVerifier／ReleaseGuard／CORS 白名單／代理信任`；正式站不適用 SEC-EX。
- 內部報價底價未寫入；報價、毛利、合約、審批僅留總部庫。
- 尊重 QA／SECURITY 獨立性：本檔之「PASS」僅為 OPS 相容性預檢結論，不替代 QA／SECURITY 驗收。
