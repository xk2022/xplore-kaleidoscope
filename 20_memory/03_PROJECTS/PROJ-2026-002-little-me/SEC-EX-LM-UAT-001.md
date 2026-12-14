# SEC-EX-LM-UAT-001｜Little Me UAT 免費雲端資安例外與補償控制書（董事長已核准簽署版｜總部庫存檔）

> **【嚴禁對外寄送】｜總部庫專屬（三倉分流：本檔不得進入專案倉 `xk2022/xk-app-littleme`）**
> **簽核狀態：CHAIRMAN-APPROVED**（董事長 2026-12-13，卡片 `t636s2672` **方案 A**）：核准簽署 `SEC-EX-LM-UAT-001`（對應程式 Head `aa7f8bf3d1b2b04086bfc4b570457b80ed12c0e9`），**含重新風險接受 `SCA-EX-001` 補償控制 3**（僅限 UAT 公網 Neon 路徑，正式站不適用）。
> 核准紀錄依據：XK SYSTEM 總經理 2026-12-13 派工轉達董事長核准；以及專案倉 `release/uat@b2564cd73e78e8ac5462c3d1686139b684c02e74` 晉升 merge commit 訊息（`CHAIRMAN-APPROVED t636s2672; SEC-EX-LM-UAT-001 signed`）。本檔不重新創設核准，僅存檔紀錄。
> 內容來源：XK 品保與資安部（QA_AGENT＋SECURITY_AGENT）草稿 `/tmp/qa-littleme-release-dev-aa7f8bf/SEC-EX-LM-UAT-001-draft.md`（2026-12-13，Head `aa7f8bf`；QA 原檔未更動，仍位於 `/tmp`）。下列 §1–§6 為該草稿原文，OPS 僅補本檔表頭與 §7、§8（簽核紀錄與生效後作業）。
> 名詞釐清：卡片「方案 A」為董事長核准選項；草稿所稱「方案 B」為專案倉 runbook 之免費雲端部署方案（Cloudflare Workers／Pages＋Render Free＋Neon Free），兩者不同。
> 零憑證、零個資、零真實連線字串（XK-DOC-0023 方案 B）。

> **綁定 Head 更新：CHAIRMAN-APPROVED**（董事長 2026-12-13，卡片 `t652s2751` **方案 A**）：核准 `SEC-EX-LM-UAT-001` 綁定 Head 由 `aa7f8bf` 更新至 **`c46a6cd`**（PR #31 `infrastructure/Dockerfile.render` 已過 GATE 2：0 BLOCKER／0 HIGH／0 MEDIUM）；總經理已完成標準雙父 `--merge` 推進至 **`release/uat@7df1f3a`**。詳見 §9。

| 欄位 | 內容 |
|---|---|
| 例外編號 | `SEC-EX-LM-UAT-001`（前版 `UAT-EX-002` 已併入） |
| 對應程式 Head | `aa7f8bf3d1b2b04086bfc4b570457b80ed12c0e9`（tree `67583105ab26ef634ae4b32b0eb0de22a92e83f4`） |
| 已晉升之 UAT 基線 | `release/uat@b2564cd73e78e8ac5462c3d1686139b684c02e74`（tree 與 `aa7f8bf` 相同，已以 `git` 唯讀核對） |
| 核准日期 | 2026-12-13（Asia/Taipei） |
| 生效條件 | 董事長書面核准（已完成）＋ §5 部署前實證完成（**未完成前不得開公網入口**） |
| 有效期（草稿建議值） | 自生效日起 30 日或 UAT 驗收結案日，以先到者為準；**生效日與到期日待董事長／總經理於首次部署核准時填入**（見 §8） |
| 草稿 §6 E1–E7 | 見 §8 逐項狀態 |

---

## 1. 例外編號、範圍、有效期與正式站零降級

| 欄位 | 內容 |
|---|---|
| 例外編號 | **SEC-EX-LM-UAT-001**（Little Me UAT 免費雲端 DB 公網連線、入口代理與跨域白名單例外） |
| 關聯既有例外 | `SCA-EX-001`（pgJDBC 42.7.15 內嵌 SCRAM 3.2，董事長 2026-12-12 卡 `t504s2036` 核准）——其**補償控制 3（僅私網或同機）於本 UAT 公網路徑不成立**，須本例外一併重新風險接受（見 §6 E2） |
| 申請範圍 | 僅 Little Me（XKS-2026-0002）**UAT 環境**；方案 B＝Cloudflare Workers（商城 `frontend/storefront`）＋Cloudflare Pages（後台 `frontend/admin`）＋Render Free（後端）＋Neon Free（PostgreSQL 17.x 隔離庫） |
| 實際程式旗標（已於 `aa7f8bf` 實測） | `LITTLEME_UAT_FREE_CLOUD`（`littleme.security.uat-free-cloud`，預設 `false`，僅小寫 `true`／`false`）；`CORS_ALLOWED_ORIGINS`（`littleme.security.cors-allowed-origins`，預設空）；`TRUSTED_PROXY_CIDRS`（`littleme.security.trusted-proxy-cidrs`，預設空）；`SERVER_ADDRESS=0.0.0.0`（僅旗標為 `true` 時允許）；固定 `server.forward-headers-strategy=none` |
| 環境限定條件（全部成立始適用） | ① `LITTLEME_UAT_FREE_CLOUD=true`；② `LITTLEME_CHECKOUT_MODE` 與 `NEXT_PUBLIC_SHOP_MODE` 皆為 **DEMO 或 PILOT（嚴禁 FORMAL）**；③ 資料庫為 UAT 專屬 Neon 專案；④ 僅合成資料；⑤ `NEXT_PUBLIC_STOREFRONT_SOURCE=api`（預檢強制） |
| Fail-Closed（已實測） | 旗標預設關閉。**FORMAL＋旗標→啟動拒絕**（`僅限非正式模式`）；**無旗標＋公網 DB→拒絕**（`DB 位址不允許`）；無旗標＋`0.0.0.0`→拒絕；旗標 `TRUE`／`1` 等非法值→拒絕。證據：報告 §2.2、`logs/probe-db.txt` |
| 起始 | 董事長書面核准（簽署紀錄須含 Head `aa7f8bf3d1b2b04086bfc4b570457b80ed12c0e9` 或其後經複驗之新 SHA）＋ §5 部署前實證完成 |
| 有效期 | 自生效日起 **30 日**或 **UAT 驗收結案日**，以先到者為準（建議值，由董事長核定）；到期須撤銷旗標並回收；**程式內無自動到期機制（報告 L-01）**，須以行事曆＋雙人覆核執行，不得默示展延 |
| 提前失效／回收條件（任一觸發即失效） | ① 任何真實個資、真實訂單、真實金流或華威／遠雄資料進入 UAT；② 任一 TLS 紅線（§2.1）被放寬或實測失敗；③ UAT 切換至 FORMAL 或用於真實交易；④ pgJDBC 釋出含 SCRAM ≥3.2.1／≥3.3 之正式版，`SCA-EX-001` 14 天升版 SLA 觸發；⑤ 候選 SHA 以外之未審程式碼進入 UAT；⑥ 憑證或連線密鑰疑似外洩；⑦ 需付費方案（任何付費需求即停） |
| 回收作業 | 移除 `LITTLEME_UAT_FREE_CLOUD`、`CORS_ALLOWED_ORIGINS`、`TRUSTED_PROXY_CIDRS` 並恢復 `SERVER_ADDRESS` 私網／回環 → 刪除／停用 Neon UAT 資料庫與角色 → 撤銷 UAT 金鑰（JWT、PII、DB 密碼）→ 清除 Cloudflare／Render 之 UAT 機密 → SECURITY 留存去識別化回收證據；回退依 `docs/deployment/runbook.md` 方案 B 第 7 點（禁止以切換交易模式代替回退） |
| **正式站紅線** | **FORMAL／Production 零降級、零沿用**：`FORMAL` 開旗標即拒啟動（已實測）；正式站不得引用本例外任何條款；`DatabaseTls` 私網限制與 `SCA-EX-001` 補償控制 3 於正式站維持原樣；正式上線前本例外須**全面撤銷**並移除例外旗標與 CORS／代理清單 |

## 2. DB TLS 不可退讓紅線（Neon Free 亦須全部滿足，缺一即 FAIL）

| # | 紅線 | 程式依據（`aa7f8bf`） | 本次複驗結果 | 啟用前仍須 |
|---|---|---|---|---|
| R1 | `sslmode=verify-full` | `DatabaseTls.java:23-25` 正規式唯一範本 | ✅ `require／prefer／disable／verify-ca／缺省`＋旗標→全拒（preflight DB URL、`java -jar` 啟動失敗 exit 1） | — |
| R2 | `channelBinding=require`（SCRAM-SHA-256-PLUS） | 同上；`DeploymentCheck.java:44-49` | ✅ `prefer／disable／缺省`→全拒 | **Neon 直連端點實連驗證**；經 Pooler 致通道綁定不可用→不得降級，改直連或停止（M-01） |
| R3 | 伺服器端 `hostssl`（拒非 TLS） | `runbook.md` 要求；測試腳本以 `hostssl … scram-sha-256` 之 PG 17.12 驗證 | ✅ 本地實證；Neon 託管 `pg_hba` 本方無法檢視 | 以「非 TLS 連線被拒」實測留證，否則列殘餘風險（E3） |
| R4 | 認證 `SCRAM-SHA-256` | 同上 | ✅ 本地 PG 17.12＋`channelBinding=require` 實連 | 確認 Neon 認證機制 |
| R5 | 伺服器憑證鏈限 RSA／ECDSA、SHA-2，**禁 Ed25519**，**精確 DNS SAN**，驗證有效期 | `DatabaseTls.ServerIdentity`（:102-125） | ✅ `DatabaseTlsTest` 27/27（含 RSA／ECDSA、拒 Ed25519、錯誤 SAN） | 以 `openssl s_client` 檢視 Neon 鏈與 SAN；**僅萬用 SAN 即停止，不得放寬**（M-01） |
| R6 | 禁止回退明文／弱驗證 | URL 範本拒任何額外參數 | ✅ `sslfactory=NonValidatingFactory`、`sslmode=allow` 夾帶→拒 | — |
| R7 | PostgreSQL 主版本 17 | `DeploymentCheck.checkDatabase`（`pg_stat_ssl`＋版本） | ✅ 本地 17.12 | Neon 專案須為 PG 17.x |
| R8 | CA 信任錨為可讀實體檔，禁 `sslrootcert=system`／停用驗證 | `DatabaseTls.validate` :85-88 | ✅ 缺 `sslrootcert` 或不可讀→拒 | Render 須能掛載唯讀 CA 檔（Secret File）；否則停止，不得改驗證模式 |
| R9 | 驅動版本鎖定 42.7.15＋`PostgresqlDriverSecurityRegressionTest` | `SCA-EX-001` 控制 1、4 | ✅ `mvn clean verify` 248/248 | Maven Central 版本複查（本日 `latest=release=42.7.15`） |

**公網例外只放寬**：①DB 主機解析位址範圍（仍拒 any-local／link-local／multicast，且不接受 IP 字面值主機）；②監聽位址 `0.0.0.0`。**TLS 驗證本身不放寬。**

## 3. CORS、入口代理與前端轉接補償控制

### 3.1 CORS（`SecurityConfig.java:47-64、73`；已實測）
| # | 控制 | 複驗結果 |
|---|---|---|
| K1 | 僅明列 UAT 精確 HTTPS origin（商城、後台各一），逗號分隔，無路徑／尾斜線／帳密／萬用字元；預設空＝不允許任何跨域；FORMAL 誤填→拒啟動 | ✅ `CloudIngressTest`、預設跨域 403 測試、`cors("*","DEMO")` 與 FORMAL 均拋例外；preflight `wildcard-cors` exit 1 |
| K2 | 禁 `*`、禁反射 Origin、禁 `null`、禁共用網域／子網域萬用（如整個 `pages.dev`、`workers.dev`） | ✅ 精確字串比對；`checkOrigin` 拒無 host／含萬用字元 |
| K3 | `allowCredentials=false`（Bearer 無 Cookie）；若改 Cookie 認證須另案核准並補 CSRF／Origin 檢查 | ✅ 實測回應無 `Access-Control-Allow-Credentials` |
| K4 | 方法僅 GET／POST／PUT／DELETE；標頭僅 Authorization／Content-Type／Accept；僅 `/api/v1/**` | ✅ 與前後台實際用法相容 |
| K5 | 不改變授權：匿名後台 401、`.anyRequest().denyAll()` 保留 | ✅ `SecurityConfig.java:82-89` 未變；匿名後台 GET 實測 401 |

### 3.2 受信代理與限流（HIGH-01；`ClientIpResolver`／`IpLiteral`）
| # | 控制 | 複驗結果 |
|---|---|---|
| P1 | 僅直連對端屬 `TRUSTED_PROXY_CIDRS` 才讀單一 `X-Forwarded-For`（≤1024 字元），由右向左取第一個非受信跳；缺漏／重複／任一跳無效→回退 `remoteAddr`；忽略 `X-Real-IP`、`CF-Connecting-IP` | ✅ 品保探測 15 情境（報告 §3.3） |
| P2 | 空設定 fail-closed；`/0`、無前綴、尾逗號、非字面值 CIDR→拒啟動 | ✅；⚠️ `/1` 等過寬前綴仍被接受（L-02）→**由 OPS 僅填專用窄網段** |
| P3 | 解析純字面值，**不觸發 DNS**（避免御品園 MEDIUM-05） | ✅ DNS 陷阱探測 0 次；對照組證明陷阱有效 |
| P4 | 實際網段與逐跳行為由 OPS 驗證後才填；無法證實→留空並**書面接受共桶限流**（20 次錯誤登入／15 分鎖全站會員登入） | ⏳ 未驗證（M-03） |
| P5 | 限流為單機記憶體，Render Free 休眠／重啟重置；UAT 接受並記錄 | 殘餘 |

### 3.3 Next.js on Cloudflare Workers／Pages
- `wrangler.jsonc` 無 secrets／vars／帳號資訊；`global_fetch_strictly_public` 開啟；`.open-next`、`.wrangler` 已 gitignore；產物掃描無密鑰、無 source map、僅合成網域（報告 §5）。
- `NEXT_PUBLIC_*` 為**公開**值，禁止放置任何機密；`NEXT_PUBLIC_STOREFRONT_SOURCE` 非 `api` 時安全回退 demo。
- **補償**：入口層（Cloudflare）補 HSTS（`max-age≥31536000`）、CSP（`default-src 'self'`、`object-src 'none'`、`frame-ancestors 'none'`、`base-uri 'self'`、`connect-src` 僅 UAT API 網域）、`X-Content-Type-Options`、Referrer-Policy，並移除 `X-Powered-By`（L-03；本次未實測回應標頭）。
- 建議 Cloudflare Access／來源限制保護 UAT 站（E4），降低公網暴露面。

## 4. 合成資料與 Demo 模式管控
| # | 控制 |
|---|---|
| D-1 | UAT **僅合成測試資料**；嚴禁真實客戶、會員、訂單、地址、電話、Email、金流、銀行帳號、統編或華威／遠雄資料進入（含測試人員輸入）；頁面明示「測試環境，請勿輸入真實資料」 |
| D-2 | 合成規格：Email `example.test／example.invalid`；手機 `0900-000-00x`；姓名「測試…」；不得匯入正式副本 |
| D-3 | 結帳模式維持 **DEMO**（付款 `TEST_ONLY`）；PILOT 僅另案核准之核款測試；**嚴禁 FORMAL**（程式已拒） |
| D-4 | `LITTLEME_BOOTSTRAP_OWNER_ENABLED=false`、排程預設關閉；不得使用預設／弱帳密；DB 密碼、JWT 金鑰、PII 金鑰僅平台 Secret，不入 Git／日誌／工單／命令列 |
| D-5 | 「Demo 模式預設關閉」語意：本部門理解為前端本機示意資料來源關閉（`STOREFRONT_SOURCE=api`），**非**關閉結帳 DEMO 安全預設；若董事長意指其他，請明示（E5） |
| D-6 | 結束後清除合成資料與截圖，留存去識別證據；發現真實資料即觸發 §1 回收 |

## 5. 部署前實證（啟用條件，未完成不得開公網入口）
1. **Neon（M-01）**：PG 17.x 隔離庫＋**直連 DNS 端點**；`openssl s_client` 驗證 SAN（須含精確主機名，非僅萬用）、RSA／ECDSA、SHA-2 簽章；`preflight.sh` exit 0 且 `Preflight OK`；非 TLS 連線被拒實測；最小權限角色（無 superuser／createrole）。
2. **Render**：Java 21 映像＋唯讀 CA／JWT PEM；`SERVER_PORT` 對齊 `PORT`；日誌遮罩；入口關閉至驗證完成。
3. **代理（M-03）**：OPS 逐跳驗證 Render／Cloudflare 轉送行為與專用 CIDR；A／B 交錯登入（20／15 分）與查單（10／15 分）429 驗收；不記錄真實 IP。
4. **CORS**：前後台白名單 OPTIONS、實際請求、非白名單 403、匿名後台 401 實測。
5. **標頭**：Cloudflare 入口 HSTS／CSP 等實測（L-03）。
6. 以上證據由 SECURITY 於部署後複核（建議作為 UAT 開放前最後閘門），並留去識別化紀錄。

## 6. 需董事長拍板簽核項（本部門僅提出建議，不代為批准）
- **E1**：核准／駁回本例外（編號 `SEC-EX-LM-UAT-001`、30 日有效期、密鑰輪替週期建議 7 日及 UAT 結束時）。
- **E2**：`SCA-EX-001` 補償控制 3（僅私網）於 UAT 公網 Neon 路徑之**重新風險接受**，並明確「僅 UAT、正式站不適用」。
- **E3**：Neon Free 無法檢視 `pg_hba`、可能無 IP 允許清單、Render Free 無固定出口 IP 之殘餘風險是否接受。
- **E4**：UAT 存取限制（Cloudflare Access／Basic Auth／來源限制）與入口安全標頭責任歸屬。
- **E5**：「Demo 模式預設關閉」語意確認（D-5）。
- **E6**：HIGH-01 營運面——TRUSTED_PROXY_CIDRS 驗證不通過時，是否書面接受 UAT 共桶限流。
- **E7**：Neon 實連失敗（萬用 SAN／無通道綁定）時的處置：停止或改用其他符合紅線之合成託管，**不得放寬驗證**。

## 7. 生效後作業與限制（OPS 補註）

1. 本例外僅適用 Little Me UAT；**正式站零降級、零沿用**；正式上線前須全面撤銷並留證。
2. 任何 Head 變動（含 `release/uat` 再晉升、程式旗標邏輯變動、`SCA-EX-001` 升版 SLA 觸發）須重新複驗並重簽。
3. 實際啟用公網 UAT 前，須完成 §5 部署前實證（M-01、M-03 與 CORS／標頭）；其執行計畫見變更單 `uat-deployment-change-ticket-and-precheck.md` §九。
4. 所有實際部署、平台設定、密鑰產生、DNS／入口設定仍須董事長逐次核准：【待董事長核准後執行】。
5. 本檔未含任何金鑰、帳密、連線字串或個資；UAT 機密僅存各平台 Secret 與受控 Drive，不入 Git。

## 8. 簽核紀錄（依董事長 2026-12-13 `t636s2672` 方案 A）

| 項目 | 狀態 | 備註 |
|---|---|---|
| E1 核准本例外（`SEC-EX-LM-UAT-001`） | ✅ **已核准**（方案 A） | 有效期 30 日／密鑰輪替週期為草稿建議值，核准訊息未逐項載明，**生效日與到期日待首次部署核准時填入** |
| E2 `SCA-EX-001` 控制 3 重新風險接受（僅 UAT 公網 Neon、正式站不適用） | ✅ **已核准**（方案 A） | 專案倉 `docs/security/sca-exceptions.md` 於 `b2564cd` 未變動（控制 3 原文仍在 L22），建議由工程部後續文件 PR 加註引用本例外編號（不寫入簽核內容） |
| E3 Neon Free 無法檢視 `pg_hba`／無 IP 允許清單／Render Free 無固定出口 IP 之殘餘風險 | ⏳ 核准訊息未逐項載明 | 視為隨例外核准之殘餘風險；請董事長確認 |
| E4 UAT 存取限制與入口安全標頭責任 | ⏳ 未載明 | 建議 Cloudflare Access／Basic Auth／來源限制；待董事長裁決（變更單 §十 D-05） |
| E5 「Demo 模式預設關閉」語意（D-5） | ⏳ 未載明 | 品保理解為前端本機示意資料來源關閉（`STOREFRONT_SOURCE=api`）；待董事長確認 |
| E6 `TRUSTED_PROXY_CIDRS` 驗證不通過時是否書面接受共桶限流 | ⏳ 未載明 | 待 M-03 結果後裁決 |
| E7 Neon 實連失敗（萬用 SAN／無通道綁定）之處置 | ⏳ 未載明 | 草稿建議：停止或改用其他符合紅線之合成託管，**不得放寬驗證** |

| 角色 | 簽核 | 日期 |
|---|---|---|
| 董事長 | ☑ 核准（方案 A，卡片 `t636s2672`；細項 E3–E7 待逐項確認） | 2026-12-13 |
| XK SYSTEM 總經理（呈報、晉升 `release/uat@b2564cd`） | 已呈報並完成標準雙父 `--merge` 晉升 | 2026-12-13 |
| 品保與資安部（起草，未批准） | 草稿 Head `aa7f8bf` | 2026-12-13 |
| XK 維運商務部（總部庫存檔） | 存檔，未改動核准內容 | 2026-12-13 |

## 9. 綁定 Head 更新紀錄（董事長 2026-12-13 `t652s2751` 方案 A）

| 項目 | 內容 |
|---|---|
| 核准 | **CHAIRMAN-APPROVED**（2026-12-13，卡片 `t652s2751` 方案 A）：核准本例外綁定 Head 由 `aa7f8bf` 更新至 `c46a6cd` |
| 原綁定 Head | `aa7f8bf3d1b2b04086bfc4b570457b80ed12c0e9`（tree `67583105ab26ef634ae4b32b0eb0de22a92e83f4`） |
| 新綁定 Head | `c46a6cda1024bf18fe7e5dde634aa279a2177ca9`（`release/dev`，PR #31 `Dockerfile.render`；tree `4c18304182782710af360292997775d342dfe404`） |
| GATE 2 | PR #31 `infrastructure/Dockerfile.render`：**PASS**，0 BLOCKER／0 HIGH／0 MEDIUM（依董事長核准與總經理派工轉達；OPS 未另行複審） |
| 已晉升之 UAT 基線 | `release/uat@7df1f3ae37d49ce4a597785253dd7fcab7165d8e`（tree `4c18304182782710af360292997775d342dfe404`，與 `c46a6cd` **完全相同**，已以 `git` 唯讀核對） |
| 晉升鏈（標準雙父 `--merge`，由總經理推進） | `sit@a3bb4b555bd0e1b8a0609dbc3cb388e82147b546` ➔ `release/sit@8d29950fa5acc43a2c07ce1d393fce3bae24756d` ➔ `uat@d1d0d4c0b5963e61da07b56d6037994ab22d62fb` ➔ `release/uat@7df1f3ae37d49ce4a597785253dd7fcab7165d8e` |
| 變更內容（`b2564cd` ➔ `7df1f3a`） | 僅 4 檔：新增 `infrastructure/Dockerfile.render`、新增 `.dockerignore`、新增 `docs/evidence/pr-render-dockerfile-gate1.md`、修改 `docs/deployment/runbook.md`；**後端程式、Flyway、`infrastructure/deployment/preflight.sh` 未變動** |
| 不變事項 | 本例外之範圍、有效期、TLS 紅線、§5 部署前實證（M-01、M-03、CORS、標頭）與正式站零降級條款**均不變**；實際部署仍須董事長逐次核准：【待董事長核准後執行】 |
| 備註 | 容器入口改由 `infrastructure/Dockerfile.render` 之 `ENTRYPOINT` 執行啟動前檢查（含 `DeploymentCheck`），映像內不含 `preflight.sh` 與 `.env.example`；OPS 僅作文件核對，未建置映像、未部署 |

## 10. 綁定 Head 更新紀錄（董事長 2026-12-14 CHAIRMAN-APPROVED，專案倉 PR #61／#62）

| 項目 | 內容 |
|---|---|
| 核准 | **CHAIRMAN-APPROVED** `4d820dac583cf2098358190d96168e49cd240595`（董事長 2026-12-14 10:50，Asia/Taipei；`xk2022/xk-app-littleme` PR #61、#62 留言）：核准 Little Me 本批 6 項（會員 10 碼、C5 文件、弱密碼黑名單 B1/B1b、C1、C2）進 UAT 並重新部署；本例外綁定 Head 由 `c46a6cd` 更新涵蓋 `e62ea00`／`4d820dac583cf2098358190d96168e49cd240595` |
| 原綁定 Head | `c46a6cda1024bf18fe7e5dde634aa279a2177ca9`（`release/dev`，PR #31 `Dockerfile.render`，見 §9；tree `4c18304182782710af360292997775d342dfe404`） |
| 新綁定 Head（涵蓋） | `release/dev` **`e62ea00151e98d9ab5ba3cae45e8dfa22b462235`**；`release/sit` **`4d820dac583cf2098358190d96168e49cd240595`**；`release/uat` **`f729ea14d8782b91bee44968467bff2e466d5ed1`** |
| 合併結果說明 | `f729ea14d8782b91bee44968467bff2e466d5ed1` 為 PR #62（`uat@7adbb1cec7b41d838776c96b612b47a70d70ce1b` ➔ `release/uat`）之標準雙父 merge commit；PR #61、#62 核准留言原文未逐字列出 `f729ea1`，本次依 XK SYSTEM 總經理 2026-12-14 裁示（董事長 12/14 核准之改綁範圍）將其列為涵蓋範圍 |
| GATE 2 | 依 PR #61、#62 留言：QA PASS／SECURITY PASS（`e62ea00`）；工程開發部未另行複審 |
| 已晉升之 UAT 基線 | `release/uat@f729ea14d8782b91bee44968467bff2e466d5ed1`（tree `262807a0aec7b7dd30ca5fb027eaa27227042024`，與 `e62ea00`、`4d820da` **完全相同**，已以 `git` 唯讀核對） |
| 晉升鏈（標準雙父 `--merge`，由總經理推進） | `release/dev@e62ea00151e98d9ab5ba3cae45e8dfa22b462235`（PR #58）➔ `sit@37a113dfd8295eb0a528e442d6c88d9c8869bf73`（PR #59）➔ `release/sit@4d820dac583cf2098358190d96168e49cd240595`（PR #60）➔ `uat@7adbb1cec7b41d838776c96b612b47a70d70ce1b`（PR #61）➔ `release/uat@f729ea14d8782b91bee44968467bff2e466d5ed1`（PR #62） |
| 變更內容（`c46a6cd` ➔ `f729ea1`） | 116 檔、+16,724／−159，含新增 Flyway `V8__media_storage_keys.sql`、`V9__admin_must_change_password.sql`；涵蓋期間各次晉升之中間改綁未另於本檔留存紀錄，本紀錄以前次留存之 `c46a6cd` 為原綁定 |
| 不變事項 | 本例外之範圍、有效期、TLS 紅線、§5 部署前實證（M-01、M-03、CORS、標頭）與正式站零降級條款**均不變**；實際部署仍須董事長逐次核准：【待董事長核准後執行】 |
| 備註 | 本紀錄僅新增；表頭、§1–§9 原文與歷史紀錄均未改寫。工程開發部僅作文件核對，未合併、未部署 |
