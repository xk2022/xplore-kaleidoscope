# Little Me（XKS-2026-0002）UAT 部署變更單草稿與 DNS／TLS／環境變數執行前檢核表（v3.2）

> **【草稿待董事長核准後執行】｜【嚴禁對外寄送】**
> 本檔為內部受控草稿，僅供董事長審閱；所有實際部署、DNS／憑證設定、帳號建立、演練、平台資源建立及對外（店主）交付步驟，一律 **【待董事長核准後執行】**。

| 欄位 | 內容 |
|---|---|
| 文件狀態 | 【草稿待董事長核准後執行】／【嚴禁對外寄送】 |
| 專案編號 | `XKS-2026-0002`（Little Me 品牌官網＋B2C 購物商城＋營運後台） |
| 總部庫專案資料夾 | `20_memory/03_PROJECTS/PROJ-2026-002-little-me/`（三倉分流：變更單／審批單／例外簽核僅留總部庫，嚴禁寫入專案倉 `xk2022/xk-app-littleme`） |
| 專案倉 | `https://github.com/xk2022/xk-app-littleme` |
| 目標分支 | `release/uat`（2026-12-13 唯讀核對：Head 為 `7df1f3ae37d49ce4a597785253dd7fcab7165d8e`） |
| **UAT 基線 SHA（v3.2 新）** | **`7df1f3ae37d49ce4a597785253dd7fcab7165d8e`**（tree `4c18304182782710af360292997775d342dfe404`，與 `release/dev@c46a6cda1024bf18fe7e5dde634aa279a2177ca9` 完全相同，已以 `git` 唯讀核對） |
| 前一基線（v3／v3.1） | `b2564cd73e78e8ac5462c3d1686139b684c02e74`（tree `67583105ab26ef634ae4b32b0eb0de22a92e83f4`，等同 `aa7f8bf`） |
| `SEC-EX` 綁定 Head（v3.2） | `c46a6cda1024bf18fe7e5dde634aa279a2177ca9`（PR #31 `infrastructure/Dockerfile.render`，GATE 2 PASS：0 BLOCKER／0 HIGH／0 MEDIUM） |
| 前基線（已被取代） | `de55f529ff0e0ffec8a1ed82c7f178691b7b2d6b`（v1／v2 所用；董事長定案 3 原核准對象） |
| 晉升鏈（標準雙父 `--merge`，由總經理推進） | 本次：`sit@a3bb4b555bd0e1b8a0609dbc3cb388e82147b546` ➔ `release/sit@8d29950fa5acc43a2c07ce1d393fce3bae24756d` ➔ `uat@d1d0d4c0b5963e61da07b56d6037994ab22d62fb` ➔ `release/uat@7df1f3ae37d49ce4a597785253dd7fcab7165d8e` |
| 前次晉升鏈 | `sit@f044775c54f11d7dcc19110117bc7bcc9e0fd70f` ➔ `release/sit@6658399f8c090af78c3bd957571d3f8ff9f8158b` ➔ `uat@3dc137a1e9dd4a212bc5a2b5c0ea6db3eb7b72d1` ➔ `release/uat@b2564cd73e78e8ac5462c3d1686139b684c02e74` |
| 董事長後續裁決（2026-12-13） | `t649s2729` 方案 C：Cloudflare 命名與舊資源處置（關閉 D-07／D-12）；`t649s2733` 方案 A：UAT 存取限制採免費版 Cloudflare Zero Trust Access＋`noindex`（關閉 D-05／E4）。詳見 §十二 |
| 資安例外 | `SEC-EX-LM-UAT-001`：**CHAIRMAN-APPROVED**（2026-12-13，卡片 `t636s2672` 方案 A；原對應 `aa7f8bf`，含重新風險接受 `SCA-EX-001` 控制 3）；**綁定 Head 更新至 `c46a6cd`：CHAIRMAN-APPROVED**（2026-12-13，卡片 `t652s2751` 方案 A）。存檔：同資料夾 `SEC-EX-LM-UAT-001.md` |
| 變更類型 | UAT 首次部署（隔離環境、僅合成資料、零真實交易） |
| 起草角色 | XK 維運商務部（OPS_AGENT） |
| 起草時間 | v1 2026-12-13 上午；v2 同日；**v3 2026-12-13 午後；v3.1 2026-12-13 下午（Asia/Taipei）補入兩項董事長裁決；v3.2 2026-12-13 下午補入 `t652s2751` 方案 A 並對齊 `7df1f3a`** |
| 資安聲明 | XK-DOC-0023 方案 B：零憑證、零個資、零真實密鑰／金鑰／IP／帳密／連線字串；本檔僅列環境變數名稱、格式與規則、非機密資源名稱 |
| 執行結果 | NOT RUN |
| 版本 | **v3.2**：基線更新為 `release/uat@7df1f3a`；`SEC-EX` 綁定 Head 更新為 `c46a6cd`；關閉 OPEN-1 與 D-09（OPEN 項目 0）。**v3.1**：補入 `t649s2729` 方案 C 與 `t649s2733` 方案 A 裁決，更新相關列、阻塞項、相容性判定與裁決清單（新增 §十二）。**v3**：基線由 `de55f52` 更新為 `release/uat@b2564cd`；納入已核准之 `SEC-EX-LM-UAT-001`；§六重判 v2 之 8 項 BLOCKER；新增 §八免費雲端實機連通與 Preflight 整備盤點、§九實機驗證執行計畫（M-01／M-03／`preflight.sh`）、§十董事長登入／輸入／裁決清單 |

### 董事長簽核欄（空白待填；v3.2 改以 `7df1f3a` 為簽核對象）

> 注意：原 `CHAIRMAN-APPROVED de55f52`（定案 3）之對象為 `de55f52`。基線已再晉升至 `7df1f3a`（含 PR #31 `Dockerfile.render`、`c46a6cd`；前一基線 `b2564cd`），**變更單須以新基線 `7df1f3a` 取得實際部署之核准紀錄**。

| 簽核項目 | 填寫 |
|---|---|
| 核准紀錄 | `CHAIRMAN-APPROVED 7df1f3a`：＿＿＿＿＿＿＿＿ |
| 核准時間（Asia/Taipei） | ＿＿＿＿＿＿＿＿ |
| 核准部署範圍（環境／模式／時間窗） | ＿＿＿＿＿＿＿＿ |
| `SEC-EX-LM-UAT-001` 生效日／到期日（草稿建議 30 日或驗收結案日，先到者） | ＿＿＿＿＿＿＿＿ |
| M-01（Neon 實測）結果核可 | ＿＿＿＿＿＿＿＿ |
| M-03（代理網段）結果核可，或書面接受共桶限流（E6） | ＿＿＿＿＿＿＿＿ |
| 預檢通過後「再確認部署」紀錄 | ＿＿＿＿＿＿＿＿ |
| 隔離 PILOT 單次演練（UAT-09）核准紀錄 | ＿＿＿＿＿＿＿＿ |
| 逾期釋放排程單獨演練核准紀錄 | ＿＿＿＿＿＿＿＿ |
| 店主交付（測試連結＋26 項確認清單）核准紀錄 | ＿＿＿＿＿＿＿＿ |

---

## 一、董事長定案摘要表（7 項定案＋2026-12-13 新指示）

| # | 議題 | 董事長定案 | 本單落實位置 |
|:-:|---|---|---|
| 1 | 託管位置 | 現有零額外費用雲端方案或自管測試機（零費用驗證為主） | §2.2、§3.1、§五 |
| 2 | 網址與 TLS | 掛專屬 UAT 子網域並設 DNS 與 TLS 憑證 | §3.2、§十 D-07（後由 `t649s2729` 方案 C 改採免費平台新名稱，見 §十二） |
| 3 | 變更單基準 | 原核准以 `de55f52` 建立 UAT 部署變更單；**預檢通過並再確認後才部署**。v3.2 基線已晉升至 `7df1f3a`，須重新核准 | §2.1、§2.6、簽核欄 |
| 4 | 結帳模式 | UAT 先跑 `DEMO`；核款流程（`UAT-09`）另開隔離 `PILOT` 演練一次 | §2.3 |
| 5 | 逾期自動釋放排程 | UAT 維持關閉（`false`）；測逾期情境時再單獨演練 | §2.4 |
| 6 | 測試帳號 | 首次離線初始化建獨立 UAT OWNER 後即關閉開關，再由後台建 UAT STAFF（帳密存受控 Drive，不入 Git） | §2.5 |
| 7 | 店主確認順序 | UAT 先用示意預設值驗收；環境就緒後由董事長親自轉交測試連結與 26 項確認清單給店主 | §2.7 |
| 補 1 | 託管方式（2026-12-13「依照原方式部署 littleme」） | 前台商城 Cloudflare Workers、後台 Cloudflare Pages、後端 Render Free、資料庫 Neon Free | §2.2、§六、§八 |
| 補 2 | 資安例外（2026-12-13 `t636s2672` 方案 A） | 核准簽署 `SEC-EX-LM-UAT-001`（含 `SCA-EX-001` 控制 3 重新風險接受），並由總經理晉升 `release/uat@b2564cd` | §七、`SEC-EX-LM-UAT-001.md` |
| 補 3 | Cloudflare 命名與舊資源處置（2026-12-13 `t649s2729` 方案 C） | 採用免費 `*.workers.dev`／`*.pages.dev` 新名稱（`littleme-storefront-uat`、`littleme-admin-uat`）並行部署比對；12/10 舊資源（`xk-little-me-uat-shop`、`xk-little-me-uat-admin`）**暫時保留不刪**。關閉 D-07／D-12 | §十二、§3.2、§六 N-01 |
| 補 4 | UAT 存取限制（2026-12-13 `t649s2733` 方案 A） | 採用免費版 **Cloudflare Zero Trust Access**（限董事長與指定客戶 Email OTP 登入）＋禁止搜尋引擎收錄（`noindex`）。關閉 D-05／E4 | §十二、§六 C-24 |
| 補 5 | `SEC-EX` 綁定 Head 更新（2026-12-13 `t652s2751` 方案 A） | 核准 `SEC-EX-LM-UAT-001` 綁定 Head 由 `aa7f8bf` 更新至 **`c46a6cd`**（PR #31 `infrastructure/Dockerfile.render` 已過 GATE 2：0 BLOCKER／0 HIGH／0 MEDIUM），並由總經理晉升 `release/uat@7df1f3a` | §十三、`SEC-EX-LM-UAT-001.md` §9 |

---

## 二、UAT 部署變更單草稿

### 2.1 變更範圍與目標基線

| 項目 | 內容 |
|---|---|
| 變更單／環境／時間窗 | UAT 首次部署（免費雲端方案 B）／隔離 UAT 環境／時間窗：＿＿＿＿（待董事長核定） |
| 候選 Head | `release/uat` @ `7df1f3ae37d49ce4a597785253dd7fcab7165d8e`（內容樹等同 `c46a6cda1024bf18fe7e5dde634aa279a2177ca9`；前一候選 `b2564cd`） |
| 產物摘要（後端 jar／商城 `.open-next` Worker 產物／後台 `dist` 三件套 SHA-256） | 待 DEVELOPER 自同一乾淨提交建置後填入：＿＿／＿＿／＿＿ |
| 模式／排程 | `DEMO`（`LITTLEME_CHECKOUT_MODE=DEMO`、`NEXT_PUBLIC_SHOP_MODE=DEMO`）；逾期釋放排程 `false`；`LITTLEME_UAT_FREE_CLOUD=true`（僅 DEMO／PILOT，FORMAL 即拒啟動） |
| 備份點／回退版／停止條件 | 首次部署：部署前建立空庫基線快照；無合格舊版時以維護頁與凍結寫入為退路（見 §2.8）；方案 B 回退見 runbook `L54` |
| 執行與覆核角色 | 執行：OPS／DEVELOPER／DBA（待指派）；覆核：獨立 QA／SECURITY |
| 獨立 GATE 2 狀態 | `aa7f8bf` 已有 QA **CONDITIONAL PASS**／SECURITY **CONDITIONAL PASS**（品保複驗報告 2026-12-13；條件＝M-01、M-03 實測與 `SEC-EX` 簽署）。`b2564cd` 為純 merge、tree 相同；PR #31（`c46a6cd`）：GATE 2 **PASS**（0 BLOCKER／0 HIGH／0 MEDIUM）；`7df1f3a` 為純 merge、tree 與 `c46a6cd` 相同；**部署前仍須對 `7df1f3a` 之 Head／tree 一致性留痕** |
| 董事長核准紀錄及時間 | 受控單記 `CHAIRMAN-APPROVED 7df1f3a` 與本次部署範圍（見簽核欄） |
| 結果 | NOT RUN |

範圍：於隔離 UAT 環境部署後端（Render Free）、商城（Cloudflare Workers）、後台（Cloudflare Pages）三件套，套用 Flyway V1–V7 至 Neon Free 專屬 UAT 庫，匯入 UAT 合成種子資料，完成存活／就緒檢查與 UAT 驗收準備。**不含**正式環境、真實交易、真實金流、對外寄送或任何產生費用之動作。

### 2.2 託管位置（定案 1 ＋「依照原方式部署 littleme」＋ `SEC-EX-LM-UAT-001`）

| 元件 | 12/10 原免費託管方式 | 雲端現況（2026-12-13 唯讀盤點） | 基線 `7df1f3a` 對應產物 |
|---|---|---|---|
| 前台商城 | Cloudflare Workers | 帳號已有舊 Worker `xk-little-me-uat-shop`（最後修改 2026-12-11 09:07 Asia/Taipei），原網址 `https://xk-little-me-uat-shop.system-xk2022.workers.dev`（探測回 401，為舊閘道）。**新倉 `wrangler.jsonc` 名稱為 `littleme-storefront-uat`，與舊名不同**（見 §六 N-01） | Next.js 16.5.1＋OpenNext Cloudflare 1.21.0＋Wrangler 4.173.1（`frontend/storefront`） |
| 後台 | Cloudflare Pages | 帳號已有 Pages 專案 `xk-little-me-uat-admin`（production 分支 `main`，最近部署 2026-12-11 09:30 Asia/Taipei、成功；無自訂網域），網址 `https://xk-little-me-uat-admin.pages.dev`（探測回 401，為舊閘道） | Vite 7 SPA 靜態檔 `frontend/admin/dist/` |
| 後端 API | Render Free（0.1 CPU／512 MB） | 無 Render 帳號／服務清單可讀（無 CLI／token／connector）；舊 API 位址 `littleme-api-uat.onrender.com` 探測 20 秒無回應（無法分辨冷啟動或已不存在） | Spring Boot 4.2.0 可執行 jar（JDK 21）；**新倉已有 `infrastructure/Dockerfile.render`**（PR #31，GATE 2 PASS；§六 C-11 已關閉） |
| 資料庫 | Neon Free（外部獨立 PostgreSQL 17.x） | 無 Neon 帳號／專案清單可讀（無 CLI／token／connector） | 單一 JDBC URL 同時供 Flyway／JPA／預檢（`DatabaseTls.java`） |

- 延續定案 1「零費用驗證為主」：不得新增付費資源、不得升級付費方案、不得產生費用；任何付費需求即停（`SEC-EX` 提前失效條件 ⑦）。各平台免費額度與剩餘時數本次**未查核**。
- 公網路徑之治理依據：`SEC-EX-LM-UAT-001`（已核准）。**僅限 UAT；正式站零降級、零沿用**。
- 所有實際部署、平台資源建立、DNS／憑證／入口設定：【待董事長核准後執行】。


### 2.3 環境模式：DEMO ＋ 隔離 PILOT 單次演練（定案 4）

| 階段 | 模式 | 說明 | 核准 |
|---|---|---|---|
| UAT 主驗收 | `DEMO` | `LITTLEME_CHECKOUT_MODE=DEMO` 與 `NEXT_PUBLIC_SHOP_MODE=DEMO` 同值；顯示 DEMO 提示，建單為 `TEST_ONLY`，仍可寫 UAT 測試庫 | 【待董事長核准後執行】 |
| 核款流程 `UAT-09` | `PILOT` | 另開**隔離** PILOT 演練環境／資料庫，**僅演練一次**；PILOT 與 FORMAL 同為 UNPAID 起、人工核款轉 PAID；禁真金流、禁真實匯款 | 【待董事長核准後執行】 |

- PILOT 演練不得與 DEMO 主驗收共用資料庫或資料；演練前後記錄模式、時間、筆數與結果，演練結束後依受控程序清理或封存。
- 前後端模式旗標須一致；前端旗標無交易授權效果，以 `LITTLEME_CHECKOUT_MODE` 為交易權威。
- `FORMAL` 模式不在本單範圍。

### 2.4 逾期自動釋放排程：維持關閉（定案 5）

- `LITTLEME_OVERDUE_RELEASE_ENABLED=false` 於 UAT 全程維持關閉。
- `LITTLEME_OVERDUE_RELEASE_CRON` 仍須明填（範本預設 `0 */10 * * * *`，Spring 六欄含秒），部署前核對時區；開關為 `false` 時不執行。
- 測試逾期情境時，另案申請**單獨演練**，先核對期限、時區及唯一執行者，經董事長核准後方可暫時啟用，演練後立即恢復 `false`。【待董事長核准後執行】

### 2.5 測試帳號初始化流程（定案 6）

1. 確認 `LITTLEME_BOOTSTRAP_OWNER_ENABLED` 預設為 `false`。
2. 首次**離線**初始化時，經核准暫時開啟 `LITTLEME_BOOTSTRAP_OWNER_ENABLED`，並以受控機密掛載提供條件必填之 `LITTLEME_BOOTSTRAP_OWNER_EMAIL`、`LITTLEME_BOOTSTRAP_OWNER_PASSWORD`、`LITTLEME_BOOTSTRAP_OWNER_DISPLAY_NAME`，建立**獨立 UAT OWNER**（不得沿用任何舊倉或其他環境帳號）。【待董事長核准後執行】
3. 建立完成後**立即**移除三項 Bootstrap 機密並將 `LITTLEME_BOOTSTRAP_OWNER_ENABLED` 關閉為 `false`；`preflight.sh` 第 19 行（b2564cd）要求 Bootstrap 必須為 `false`，否則預檢失敗。
4. 以 UAT OWNER 登入後台建立 **UAT STAFF**，驗證 STAFF 無設定與退款權限（`UAT-08`）。【待董事長核准後執行】
5. UAT OWNER／STAFF 帳密僅存公司**受控 Google Drive**，嚴禁寫入 Git、工單、PR、日誌或本檔。

### 2.6 執行閘門步驟（專案倉 `docs/deployment/runbook.md` 方案 B `L44–58` ＋ 核准後執行順序 `L30–36`）

> 下列步驟全部為規劃，**本次未執行任何一步**。

| 閘門 | 步驟 | 通過條件 | 狀態 |
|:-:|---|---|:-:|
| G0 | 董事長核准本變更單，記 `CHAIRMAN-APPROVED 7df1f3a`，並填 `SEC-EX` 生效／到期日 | 簽核欄完成 | 待辦 |
| G1 | 獨立 QA／SECURITY 對 `7df1f3a` 留痕（Head 與 `c46a6cd` tree 一致、條件項追蹤） | QA、SECURITY 各自留痕（與部署核准分開） | 待辦 |
| G2 | DEVELOPER 自 `7df1f3a` 乾淨提交建置三件套：後端 `mvn clean verify`、商城 `npm ci && npm run build:worker && npm run check:worker`（dry-run）、後台 `npm ci && npm run build`；記錄產物雜湊 | 建置全綠、雜湊留存 | 【待董事長核准後執行】 |
| G3 | **M-01** Neon 實連驗證（§九.1）：PG 17.x、直連端點、憑證鏈／SAN／通道綁定、非 TLS 被拒、最小權限角色 | §九.1 全部通過；任一失敗即停止，不放寬 | 【待董事長核准後執行】 |
| G4 | 注入環境變數（§3.3：19 必填＋3 選填，`LITTLEME_UAT_FREE_CLOUD=true`、`SERVER_ADDRESS=0.0.0.0`、`SERVER_PORT=$PORT`），於後端映像內執行 `bash infrastructure/deployment/preflight.sh <jar>`（runbook 方案 B 第 4 點） | 退出碼 0 且輸出 `Preflight OK` | 【待董事長核准後執行】 |
| G5 | **預檢通過後回報董事長，取得「再確認」後才進入部署**（定案 3） | 簽核欄「再確認部署」完成 | 待辦 |
| G6 | 單一實例啟動後端；核對 Flyway validate-on-migrate、clean-disabled、Hibernate validate；查 `flyway_schema_history`（runbook `L34`） | V1–V7 各一次成功、無缺號或失敗，checksum 一致；禁 repair／clean | 【待董事長核准後執行】 |
| G7 | `GET /api/v1/public/health` 200／OK／UP；就緒另驗 DB/TLS、遷移、`GET /api/v1/public/products` 200、後台未登入受保護 API 401；CORS 白名單 OPTIONS／實際請求／非白名單 403（runbook 方案 B 第 4 點） | 全部通過；任一步失敗不導流 | 【待董事長核准後執行】 |
| G8 | **M-03** 代理網段驗證（§九.2）與 A／B 交錯 429 驗收；填入 `TRUSTED_PROXY_CIDRS` 或書面接受共桶（E6） | §九.2 通過或董事長書面接受 | 【待董事長核准後執行】 |
| G9 | 帳號初始化（§2.5）與 UAT 合成種子資料匯入（§3.5） | 帳號建立且 Bootstrap 已關閉；種子僅合成資料 | 【待董事長核准後執行】 |
| G10 | Cloudflare Workers／Pages 發布（僅另行核准後）；Cloudflare 入口補 HSTS／CSP 等標頭與存取限制（E4）；複驗商城 SSR、瀏覽器 API、後台登入、跨域分頁標頭（runbook 方案 B 第 5–6 點） | 全部通過 | 【待董事長核准後執行】 |
| G11 | QA 依驗收包留證；僅於核准範圍開放 UAT 流量（runbook `L36`）；SECURITY 於部署後複核 §五（SEC-EX §5） | 記錄切換時刻、實測、未決事項及覆核 | 【待董事長核准後執行】 |


### 2.7 店主確認順序（定案 7）

1. UAT 先以**示意預設值**（店主確認清單第六節對照表）進行內部驗收。
2. 環境就緒並完成內部檢查後，由**董事長親自**轉交 UAT 測試連結與 26 項店主確認清單（專案倉 `docs/shop-owner-confirmation-checklist.md`，共 26 題）給店主。【待董事長核准後執行】
3. OPS 與其他助理**嚴禁**直接對外寄送或聯繫店主；測試連結與帳密交付方式由董事長決定，帳密僅經受控管道。
4. `UAT-13`（政策法遵）涉及之政策與揭露內容，須待店主回填與核定後處理，不得自行補值。

### 2.8 回退／回滾條件與演練（依 `docs/deployment/rollback.md`）

**停止條件**
- 預檢、DB 握手、Flyway 驗證、健康或就緒失敗：切換前立即中止，並查是否已提交遷移。
- 切換後持續 5xx、無法查單／結帳、重複扣庫、金額差異、權限錯誤、資料外洩或模式不符：立即摘流並凍結，通知 DBA、DEVELOPER、QA；資安問題由 SECURITY 接管。證據不得含明文個資、查單碼、權杖或連線字串。

**回退方式**
- 首次 UAT 部署無合格舊版：以**維護頁與凍結寫入**為退路。
- 資料相容：於隔離副本證實舊版可驗證當前 schema 後，切回整套已核准產物、路由及設定。
- 不相容、部分遷移或資料損壞：禁手改 V1–V7、刪歷史、盲目 repair 或直接覆蓋原庫；需還原時依備份手冊建立新庫與媒體副本。
- 回滾失敗：維持維護頁，不反覆切換，升級董事長裁決。
- 方案 B 回退（runbook `L54`，b2564cd）：停流、移除旗標／CORS／代理清單、恢復私網、重建前端、重跑預檢；Render Free 僅可回最近兩次部署且不回復 DB。
- 任何回退切換均須董事長當次核准。【待董事長核准後執行】

**演練**：備份、圖片還原、回滾演練目前皆 **NOT RUN**；須於 UAT 隔離環境以合成資料演練並留證，作為 `UAT-15` 解除阻擋之依據。【待董事長核准後執行】

---

## 三、DNS／TLS 憑證／隔離資料庫與環境變數執行前檢核表

### 3.1 託管與隔離（`b2564cd` 方案 B 對照）

| # | 檢核項 | 要求（含方案 B 替代） | 狀態 |
|:-:|---|---|:-:|
| 1 | 託管方案 | Cloudflare Workers（商城）＋Pages（後台）＋Render Free（後端）＋Neon Free（DB）；零新增費用；各方案確認仍免費、關閉自動發布（runbook 方案 B 前言） | ☐ 待董事長登入確認（§十） |
| 2 | DB 網路 | 原要求私網／同機；**方案 B 以 `SEC-EX` 核准公網 Neon 直連端點**；仍須 `verify-full`、`channelBinding=require`、可讀 CA、精確 DNS SAN、PG 17（`DatabaseTls.java` L23–25、L70–94） | ☐ M-01 待實測 |
| 3 | 執行身分 | 非 root；唯讀產物與機密掛載（Render Secret Files 掛載 CA／JWT PEM） | ☐ 待實測 |
| 4 | 對外入口 | 原要求僅 TLS 代理對外、後台限制來源；方案 B：Render 平台 TLS 入口＋Cloudflare 入口標頭／存取限制；**Render Free 公網入口無法關閉、無 IP 允許清單（E3 殘餘風險）** | ☐ E4 待裁決 |
| 5 | 節點數 | 限流在記憶體，單一實例；Render Free 休眠／重啟重置（SEC-EX P5 已接受） | ☐ |
| 6 | 工具鏈 | JDK 21、Spring Boot 4.2.0、Maven 3.9.x、Node.js 24、npm 11、OpenSSL 3、PostgreSQL 17.x | ☐ |

### 3.2 UAT 網址、DNS 與 TLS（定案 2 ＋ 12/13 指示）

| # | 檢核項 | 要求 | 狀態 |
|:-:|---|---|:-:|
| 1 | 商城 UAT 網址 | 定案 2 為專屬 UAT 子網域；12/13 指示沿用原免費平台網址。Cloudflare 帳號**無任何 Zone（無自訂網域）**，專屬子網域須先有受管網域（需另購或另有 DNS 權限）。零費用路徑＝`workers.dev` | ☑ 已裁決（`t649s2729` 方案 C）：採新名稱 `littleme-storefront-uat.system-xk2022.workers.dev`；尚未建立 |
| 2 | 後台 UAT 網址 | 同上；`xk-little-me-uat-admin.pages.dev` 專案已存在 | ☑ 已裁決（`t649s2729` 方案 C）：採新名稱 `littleme-admin-uat.pages.dev`；尚未建立 |
| 3 | DNS 設定權限 | 沿用 `workers.dev`／`pages.dev` 無需自設 DNS；改掛專屬子網域須確認 DNS 權限歸屬 | ☐ |
| 4 | 對外 TLS 憑證 | `workers.dev`／`pages.dev`／`onrender.com` 平台管理式 TLS；部署後核對期限、鏈與 SAN | ☐ |
| 5 | DB 主機 | Neon 直連 DNS 主機名稱（非 IP 字面值；`DatabaseTls` 拒 IP）；記錄於控制環境，不入 Git | ☐ M-01 |
| 6 | DB 伺服器憑證 | RSA／ECDSA、SHA-2；禁 Ed25519；葉憑證精確 DNS SAN。Neon 官方文件載明其伺服器憑證採 ECDSA P-384、鏈止於 ISRG Root X2（來源：`neon.com/docs/connect/connect-securely`，2026-12-13 讀取）→ 演算法預期相容；**精確 SAN 是否含完整主機名未驗（M-01 核心風險）** | ☐ M-01 |
| 7 | DB CA 檔 | 公開根憑證（ISRG Root X2／X1）PEM，以 Render Secret File 唯讀掛載；URL `sslrootcert` 為無空白絕對路徑（`DatabaseTls.java` L25） | ☐ |
| 8 | 路由 | **方案 B 以 CORS 取代同源代理**：商城 `NEXT_PUBLIC_API_BASE_URL=https://<render-host>/api`，後台 `NEXT_PUBLIC_ADMIN_API_BASE=https://<render-host>`，後端 `CORS_ALLOWED_ORIGINS` 僅列精確商城與後台 origin | ☐ 待 G7 實測 |

### 3.3 隔離資料庫與環境變數（19 項必填＋3 項選填＋條件式 Bootstrap）

依 `docs/deployment/configuration-reference.md`（`b2564cd`）：前 19 欄於部署預檢皆須明填，末 3 欄選填；於受控執行器分別注入；前端建置僅取所屬 `NEXT_PUBLIC_*`；禁止把設定傳入前端、映像檔、命令列、Git、工單或日誌。**本表不填任何真實值。**

| # | 變數 | 分級 | 格式／規則 | UAT 預定值（僅非機密規則） | 狀態 |
|:-:|---|---|---|---|:-:|
| 1 | `LITTLEME_DB_URL` | 機密 | `jdbc:postgresql://<neon-direct-host>:5432/<database>?sslmode=verify-full&channelBinding=require&sslrootcert=/<abs-path>/db-ca.pem`；禁帳密、IP、額外／重複參數 | Neon UAT 專屬庫（直連端點；pooler 僅作 M-01 附加測試） | ☐ |
| 2 | `LITTLEME_DB_USERNAME` | 機密 | 環境獨立、限定應用 schema 權限，勿授 superuser | UAT 專用受限角色 | ☐ |
| 3 | `LITTLEME_DB_PASSWORD` | 機密 | 獨立隨機密碼，SCRAM | 平台 Secret 提供 | ☐ |
| 4 | `NEXT_PUBLIC_API_BASE_URL` | 公開 | HTTPS origin 加 `/api`，無尾斜線；`DeploymentCheck.checkOrigin` 要求路徑恰為 `/api` | `https://<render-host>/api` | ☐ |
| 5 | `NEXT_PUBLIC_SITE_URL` | 公開 | 商城 HTTPS origin | `https://<store-host>` | ☐ |
| 6 | `NEXT_PUBLIC_SHOP_MODE` | 公開 | 與後端 `LITTLEME_CHECKOUT_MODE` 同值 | `DEMO` | ☐ |
| 7 | `NEXT_PUBLIC_STOREFRONT_SOURCE` | 公開 | 必填 `api` | `api` | ☐ |
| 8 | `NEXT_PUBLIC_ADMIN_API_BASE` | 公開 | HTTPS origin，不加 `/api` | `https://<render-host>` | ☐ |
| 9 | `LITTLEME_CHECKOUT_MODE` | 內部 | `DEMO`／`PILOT`（方案 B 嚴禁 `FORMAL`） | `DEMO`（PILOT 僅隔離單次演練） | ☐ |
| 10 | `LITTLEME_OVERDUE_RELEASE_ENABLED` | 內部 | 預設 `false` | `false` | ☐ |
| 11 | `LITTLEME_OVERDUE_RELEASE_CRON` | 內部 | Spring 六欄含秒，核對時區 | `0 */10 * * * *` | ☐ |
| 12 | `LITTLEME_PII_ENCRYPTION_KEY` | 機密 | AES-256-GCM，隨機 32 bytes Base64 | UAT 專用新產 | ☐ |
| 13 | `LITTLEME_PII_BLIND_INDEX_KEY` | 機密 | HMAC-SHA256，獨立隨機 ≥32 bytes Base64，不同於上欄 | UAT 專用新產 | ☐ |
| 14 | `LITTLEME_PII_KEY_VERSION` | 內部 | 1–8 英數 | `v1` | ☐ |
| 15 | `LITTLEME_JWT_PRIVATE_KEY_PATH` | 機密 | 受控唯讀 PKCS#8 RSA PEM 路徑，≥2048 bits | Render Secret File 路徑 | ☐ |
| 16 | `LITTLEME_JWT_PUBLIC_KEY_PATH` | 內部 | 配對 X.509 SPKI PEM 路徑 | Render Secret File 路徑 | ☐ |
| 17 | `SERVER_ADDRESS` | 內部 | 預設 `127.0.0.1`；**方案 B 且旗標 true 才允許 `0.0.0.0`**（`DatabaseTls.java` L42） | `0.0.0.0` | ☐ |
| 18 | `SERVER_PORT` | 內部 | 須等於 Render 指定 `PORT`：啟動程序先 `export SERVER_PORT="${PORT:?}"`（runbook 方案 B 第 2 點） | `$PORT` | ☐ |
| 19 | `APP_NAME` | 內部 | 應用辨識，勿含機密 | `littleme` | ☐ |
| 20 | `LITTLEME_UAT_FREE_CLOUD` | 內部（選填） | 預設 `false`；僅小寫 `true`／`false`；FORMAL 開啟即拒啟動 | `true`（僅 UAT；`preflight.sh` L12 跳過空值檢查） | ☐ |
| 21 | `CORS_ALLOWED_ORIGINS` | 內部（選填） | 逗號分隔精確 HTTPS origin；禁萬用字元、路徑、帳密；限 DEMO／PILOT | 商城與後台各一個精確 origin（不得填整個 `pages.dev`／`workers.dev` 或預覽網域） | ☐ |
| 22 | `TRUSTED_PROXY_CIDRS` | 內部（選填） | 逗號分隔 CIDR，前綴 1–32／1–128；空白＝只用 `remoteAddr` | **M-03 驗證後才填；僅填專用窄網段**；未驗證則留空並書面接受共桶 | ☐ |

**條件式 Bootstrap 變數（僅首次離線初始化短暫使用，見 §2.5）**

| 變數 | 分級 | 規則 | 狀態 |
|---|---|---|:-:|
| `LITTLEME_BOOTSTRAP_OWNER_ENABLED` | 內部 | 預設 `false`；僅核准的離線首次初始化可開，結束即關閉（`preflight.sh` L19 要求為 `false`） | ☐ |
| `LITTLEME_BOOTSTRAP_OWNER_EMAIL` | 機密 | 開啟時條件必填；結束即移除 | ☐ |
| `LITTLEME_BOOTSTRAP_OWNER_PASSWORD` | 機密 | 開啟時條件必填；結束即移除 | ☐ |
| `LITTLEME_BOOTSTRAP_OWNER_DISPLAY_NAME` | 機密 | 開啟時條件必填；結束即移除 | ☐ |

其他選項（非必填）：`LITTLEME_JWT_ISSUER`（預設 littleme）、`LITTLEME_JWT_ADMIN_ACCESS_TTL`／`LITTLEME_JWT_ADMIN_REFRESH_TTL`／`LITTLEME_JWT_MEMBER_ACCESS_TTL`（PT15M／PT8H／PT30M）。固定 `server.forward-headers-strategy=none`，不可由平台覆寫。

### 3.4 `preflight.sh` 預檢條件（`infrastructure/deployment/preflight.sh`，`b2564cd`，共 20 行）

| 行號 | 檢查 | 失敗結果 |
|:-:|---|---|
| L3–4 | 關閉 shell 追蹤（`set +x`）、`set -euo pipefail` | — |
| L5–8 | 須恰一個參數，且為存在可讀之 Spring Boot jar | 退出碼 2，印出用法 |
| L9–18 | 逐行讀取同目錄 `.env.example` 之變數名；**L11–13 略過 `LITTLEME_UAT_FREE_CLOUD`、`CORS_ALLOWED_ORIGINS`、`TRUSTED_PROXY_CIDRS`**；其餘 19 項任一未設定或為空即失敗 | 退出碼 1，印 `Missing: <名稱>`（不輸出值） |
| L19 | `LITTLEME_BOOTSTRAP_OWNER_ENABLED` 須為 `false`（未設定視為 `false`） | 退出碼 1，印 `Bootstrap must be off` |
| L20 | 以 `DeploymentCheck` 依序檢查：`API / mode / port`（`DeploymentCheck.java` L16）→ **`network policy`**（L29：旗標、監聽位址、CORS、可信代理 CIDR 格式）→ **`DB URL`**（L34：JDBC 範本、DNS 主機位址、CA 可讀）→ `PII`（L36）→ `JWT`（L39）→ `cron`（L42）→ `PostgreSQL 17 TLS`（L44：實連、`pg_stat_ssl`、主版本 17）；不執行 Flyway；失敗禁降級重試 | 非零退出（輸出僅階段名稱，不含值） |

通過條件：**退出碼 0 且輸出 `Preflight OK`**。腳本須與 `.env.example` 同置。預檢結果須回報董事長並取得再確認（G5）。不部署之硬拒絕測試 `tests/e2e/preflight.sh`（13 案例）已由開發者與品保於本地重現 13/13。


### 3.5 UAT 合成種子資料

依 `docs/uat/test-scenarios.md` L3，須備妥：合成會員、OWNER／STAFF（由 §2.5 流程建立）、現貨多色多碼商品、售完商品、預購批號、授權測試圖、測試運費規則。
- 僅合成資料；禁正式副本、真實交易、真實收寄；舊倉 UAT 種子不得複製（`docs/developer-handoff-checklist.md` L66）。
- 匯入方式與腳本來源：待 DEVELOPER 提供／確認。
- 狀態：**待備妥**。


### 3.6 須董事長提供之網域與主機資訊（v3）

1. ~~Cloudflare Worker 與 Pages 之採用名稱~~：已裁決（`t649s2729` 方案 C）採新名稱 `littleme-storefront-uat`／`littleme-admin-uat`；舊資源暫時保留不刪。
2. ~~商城與後台最終 UAT 網址形式~~：已裁決採免費 `*.workers.dev`／`*.pages.dev` 新名稱並行部署比對（專屬子網域暫不採用）。
3. Neon：登入後確認 Free 專案（PG 17.x 明選）、region、直連與 pooler 主機名稱（僅主機名稱，不含帳密）。
4. Render：登入後確認 workspace 為 Free、無付款方式觸發、服務名稱／region；Secret Files 掛載路徑。
5. DNS 管理權限歸屬與操作人（若改掛專屬子網域）。
6. UAT 部署時間窗；存取限制已裁決採 Cloudflare Zero Trust Access（`t649s2733` 方案 A），尚須提供允許登入之 Email 清單（經受控管道，不入本檔）。
7. 受控 Google Drive 存放 UAT 帳密與金鑰之資料夾與權限範圍（僅索引）。

---


---

## 四、`xk-app-littleme` `docs/deployment/runbook.md` 基線與文件更新建議（v3）

> 僅為建議，**本次不改動專案倉**；交由工程開發部（DEVELOPER_AGENT）於下次文件 PR 修正，並經獨立 QA／SECURITY 覆核。`7df1f3a` 與 `c46a6cd` 之 tree 完全相同（純 merge）；PR #31 已修改 runbook（4 檔之一）。以下「現況」欄除另註外為 v3 對 `b2564cd` 之紀錄，v3.2 註記見各列。

| # | 位置 | 現況 | 建議 |
|:-:|---|---|---|
| 1 | `docs/deployment/runbook.md` L3 | v3.2 現況（`7df1f3a`）：已改為「基線 `dev@b6f414ee34725a257ad529609ccd53edfd6f8432`（PR #30，免費雲端方案 B 與 HIGH-01 `ClientIpResolver`）。本卡未部署。」，已非 `0d37682`，但仍非 UAT 候選基線 | 建議改註 UAT 候選基線 `release/uat@7df1f3ae37d49ce4a597785253dd7fcab7165d8e`（tree `4c183041…`）並註明晉升鏈；保留「每次以 `git rev-parse HEAD` 核對獲准候選 SHA、樹與三份產物雜湊」 |
| 2 | 同檔 L13 變更單表格 | 「待填／未核准」 | 引用總部庫變更單路徑，核准紀錄不寫入專案倉（三倉分流） |
| 3 | 同檔 L44–46（方案 B 前言） | 「**未取得涵蓋公網 DB 的另案風險核准前，禁止實際啟用公網 UAT**」 | `SEC-EX-LM-UAT-001` 已核准，建議改為引用該例外編號與其啟用條件（§五部署前實證、M-01／M-03），仍保留「僅 UAT、正式站不適用」；不得貼入簽核內文 |
| 4 | 同檔 L8、L32 | 私網／僅 TLS 代理對外之要求仍為正式站標準 | 於方案 B 段明示：該兩點於 UAT 由 `SEC-EX` 例外取代，正式站維持原文 |
| 5 | 同檔 L28 | 「UAT 預設 DEMO…另核准隔離 PILOT…啟用逾期釋放另核准」 | 補註董事長定案：UAT 先 DEMO，`UAT-09` 另開隔離 PILOT 演練一次；逾期釋放 UAT 維持 `false` |
| 6 | 同檔方案 B「Render Free Web Service 建置」段 | **v3.2 已解決**：PR #31 新增 `infrastructure/Dockerfile.render`，runbook 已載明 Dockerfile Path `./infrastructure/Dockerfile.render`、Context `.`、非 root `10001:10001` | 無需再補件（GATE 2 PASS） |
| 7 | `docs/security/sca-exceptions.md` L22（控制 3） | 原文未變：「資料庫僅在私有網段或同機連線，不暴露公網」 | 加註「UAT 公網路徑另見 `SEC-EX-LM-UAT-001`（董事長 2026-12-13 核准，僅 UAT）」，正式站條文不變 |
| 8 | `frontend/storefront/wrangler.jsonc` | `name`／`services` 為 `littleme-storefront-uat` | **v3.1 已裁決**（`t649s2729` 方案 C）採新名稱，與倉內設定一致，無需改名 |
| 9 | `docs/evidence/pr9-gate1.md` L3 | 歷史證據記載 `0d37682…` | 保留原文、加註 UAT 候選基線已更新，不覆寫歷史 |
| 10 | `ClientIpResolver.java` L55–60（CIDR 解析） | 僅拒 `/0`，`/1` 等過寬前綴被接受（品保 L-02） | 後續卡設最小前綴（IPv4≥/8、IPv6≥/32）並於 runbook 明列；OPS 在此之前僅填專用窄網段 |
| 11 | `next.config.ts`（僅 `redirects`） | 無 CSP／HSTS／Referrer-Policy／`poweredByHeader:false`（品保 L-03） | UAT 由 Cloudflare 入口補標頭；FORMAL 前納入程式 |

---

## 五、現行阻塞項（v3）

| # | 阻塞項 | 現況（2026-12-13） | 解除條件 |
|:-:|---|---|---|
| B1 | 託管資源就緒（Neon／Render） | Cloudflare 帳號可讀（見 §八）；Neon、Render 無任何可用連線或憑證，需董事長登入 | 董事長依 §十 清單登入／建立（零費用）並提供非機密資源名稱 |
| B2 | UAT 網址形式 | **已裁決**（`t649s2729` 方案 C）：免費新名稱 `littleme-storefront-uat`／`littleme-admin-uat` 並行部署比對 | 執行時建立新資源並完成比對（【待董事長核准後執行】） |
| B3 | 獨立 GATE 2 | `aa7f8bf`：QA／SECURITY **CONDITIONAL PASS**；PR #31 `c46a6cd`：GATE 2 PASS；`7df1f3a` tree 與 `c46a6cd` 相同。條件＝M-01、M-03 實測 | 完成 §九 實測並由 SECURITY 於部署後複核；部署前對 `7df1f3a` 留痕 |
| B4 | `UAT-13` 阻擋 | BLOCKED：政策與揭露未核定 | 取得核定政策文件並消除 `/policy` 佔位 |
| B5 | `UAT-15` 阻擋 | BLOCKED：未核准部署及演練 | 本變更單核准、完成部署，並完成告警、DB／圖片還原與回滾演練 |
| B6 | UAT 合成種子資料 | 待備妥；匯入方式待 DEVELOPER 確認 | 備妥合成資料（`SEC-EX` D-2 規格）並確認匯入方式 |
| B7 | 預檢與再確認 | 未執行 | `Preflight OK` 後由董事長再確認 |
| B8 | **M-01** Neon 實連 | 未驗證（無 Neon 資源）；SAN 為精確／萬用未知 | §九.1 |
| B9 | **M-03** 代理網段 | 未驗證（無 Render 服務） | §九.2 或董事長書面接受共桶（E6） |
| B10 | **OPEN-1** 無 Dockerfile／映像 | **已關閉**：`infrastructure/Dockerfile.render` 已隨 PR #31 進入 `7df1f3a`（GATE 2 PASS：0 BLOCKER／0 HIGH／0 MEDIUM）；映像尚未實際建置 | 無（映像建置與 Render 服務設定屬部署前作業，【待董事長核准後執行】） |
| B11 | **E4** UAT 存取限制 | **已裁決**（`t649s2733` 方案 A）：免費版 Cloudflare Zero Trust Access（Email OTP）＋`noindex`；設定尚未建立，後端 API 直連路徑之涵蓋方式待確認（§十二.3） | 建立 Access 應用與政策、設定 `noindex` 並驗證未登入被拒（【待董事長核准後執行】） |
| B12 | 變更單新基線核准 | 簽核欄 `CHAIRMAN-APPROVED 7df1f3a` 空白 | 董事長簽核 |

---

## 六、相容性核對表 v3（12/10 免費架構 vs `release/uat@b2564cd` runbook／preflight）

> 唯讀靜態核對（2026-12-13，Asia/Taipei）；未連線任何 Neon／Render，未部署，未執行 `preflight.sh`。程式證據取自 `b2564cd` 檔案行號；PR #30／品保報告證據取自專案倉 `docs/evidence/uat-free-cloud-compat-gate1.md` 與 `/tmp/qa-littleme-release-dev-aa7f8bf/gate2-reverify-aa7f8bf-report.md`。平台限制引用 Neon 官方文件（2026-12-13 讀取）及舊倉 `docs/cloud/*` 查核紀錄，**平台現況未重新驗證**。
> 判定：**PASS**＝符合；**PASS（程式）**＝程式與測試已符合，尚缺實機證據；**CONDITIONAL**＝須實測／補件／裁決；**OPEN**＝倉內缺件或未裁決。

### 6.1 v2 之 8 項 BLOCKER 逐項重判

| # | 核對項 | v2 判定 | v3 判定 | 變更說明與證據 |
|:-:|---|:-:|:-:|---|
| C-02 | Neon 公網端點 vs 私網限定 | BLOCKER | **PASS（程式）／CONDITIONAL（M-01）** | `DatabaseTls.java` L91–94 `allowsDatabase`：旗標為 true 時，除 any-local／link-local／multicast 外之位址允許；旗標須 DEMO／PILOT（L47–51），FORMAL 拒啟動。治理面已由 `SEC-EX-LM-UAT-001`（已核准）接受。**仍須 Neon 實測 M-01** |
| C-09 | Render Free 公網直曝 | BLOCKER | **CONDITIONAL（已接受之殘餘風險）** | runbook 方案 B 前言與 `SEC-EX` §6 E3：Render Free 無法關閉公網入口／無 IP 允許清單；以 CORS 白名單、Bearer 授權、`denyAll`（`SecurityConfig.java` 既有）與 Cloudflare 入口控制補償。**E4 存取限制未裁決** |
| C-10 | 監聽位址 `0.0.0.0`／`PORT` | BLOCKER | **PASS（程式）** | `DatabaseTls.java` L42：旗標 true 才允許 `0.0.0.0`，其餘僅回環／RFC1918／ULA；L33–40 旗標非法值拒絕。`SERVER_PORT` 對齊 `PORT` 見 runbook 方案 B 第 2 點。實機待驗 |
| C-17 | 商城技術棧（Next.js SSR） | BLOCKER | **CONDITIONAL** | `frontend/storefront/package.json`：`@opennextjs/cloudflare 1.21.0`、`wrangler 4.173.1`、`build:worker`／`check:worker` 腳本；品保乾淨環境 `build:worker`＋dry-run exit 0。**Workers Free 方案之 CPU 時間／腳本大小／請求額度是否足以執行 Next SSR 未驗（以 Cloudflare 官方當日文件為準，本次未查）** |
| C-18 | Workers 轉接器與設定 | BLOCKER | **PASS（程式）** | 新增 `open-next.config.ts`（3 行）、`wrangler.jsonc`（`nodejs_compat`、`global_fetch_strictly_public`、`ASSETS`、`WORKER_SELF_REFERENCE`）；無 secrets／vars（品保 §5）。實機待驗 |
| C-19 | 商城同源 `/api/` 代理 | BLOCKER | **CONDITIONAL（設計偏離，已由 SEC-EX 接受）** | 方案 B 改以跨域 CORS：`NEXT_PUBLIC_API_BASE_URL=https://<render-host>/api`（runbook 方案 B 第 5 點）。偏離 runbook L27 同源代理要求；`SEC-EX` §3.1 K1–K5 為補償控制 |
| C-20 | 商城跨域與 CORS | BLOCKER | **PASS（程式）** | `SecurityConfig.java` L46–62：僅 `/api/v1/**`，精確 HTTPS origin、`allowCredentials=false`（L56）、方法 GET／POST／PUT／DELETE、標頭 Authorization／Content-Type／Accept；FORMAL 誤填拒絕；`CloudIngressTest` 3/3。實機 OPTIONS 待 G7 |
| C-22 | 後台同源代理 | BLOCKER | **CONDITIONAL（同 C-19）** | 後台 `NEXT_PUBLIC_ADMIN_API_BASE=https://<render-host>`（不加 `/api`，runbook 方案 B 第 6 點），跨域 Bearer、`credentials:"omit"`（`admin/src/lib/api/client.ts` L195） |

**結論：v2 之 8 項 BLOCKER 於 `b2564cd` 全數降級（0 項程式面 BLOCKER）；其中 C-02／C-09 轉為治理已接受＋須實測，C-10／C-18／C-20 程式面已解，C-17／C-19／C-22 為 CONDITIONAL。剩餘風險集中於 M-01、M-03 與 Workers Free 額度實測。**

### 6.2 其餘項目（v2 CONDITIONAL／PASS 之延續與新增）

| # | 核對項 | v3 判定 | 證據與說明 |
|:-:|---|:-:|---|
| C-01 | PG 17.x | CONDITIONAL | `DeploymentCheck.java` L44 起檢 `server_version_num/10000=17`；Neon 新專案預設版本須在建立時**明選 PG 17**（舊倉查核記載預設為 18，Neon 官方當日是否變動未重驗） |
| C-03 | `verify-full`＋`channelBinding=require`＋`sslrootcert` | CONDITIONAL（M-01） | `DatabaseTls.java` L23–25 固定範本；Neon 官方文件載明其 Console／CLI／API 提供之連線字串（含 pooled 與 direct）皆含 `channel_binding=require`（JDBC 參數名為 `channelBinding`）。**實連未驗；不得因失敗而放寬** |
| C-04 | 憑證 RSA／ECDSA、精確 SAN | CONDITIONAL（M-01 核心） | Neon 官方：ECDSA P-384、鏈止於 ISRG Root X2 → 通過 `ServerIdentity` 演算法檢查（L112–116 要 RSA／EC 與 SHA-2 with RSA／ECDSA）可能性高；**L119–121 要求 SAN 與連線主機精確相等，若僅有萬用 SAN 即拒連**（品保 M-01）；SAN 內容須以 `openssl s_client` 取證 |
| C-05 | CA 檔掛載 | CONDITIONAL | `sslrootcert` 須絕對路徑檔（L25、L85–88）；以 Render Secret File 掛載 ISRG 公開根憑證；掛載路徑與權限待實機確認 |
| C-06 | 非 superuser 角色 | CONDITIONAL | `configuration-reference.md`：勿授 superuser；Neon 預設 owner 角色權限較高，須另建受限應用角色（Flyway 仍需自有 schema DDL 權限）。待 Neon 登入後確認 |
| C-07 | Flyway 與端點 | CONDITIONAL | 單一 `LITTLEME_DB_URL` 供 Flyway／JPA／預檢共用（`DatabaseTls.dataSource` L53–68）。Neon 官方：需單一連續工作階段之作業（如遷移）宜用 direct；故 UAT 預設 **direct** 端點，pooler 僅作 M-01 附加驗證 |
| C-08 | Neon 暫停與備份 | CONDITIONAL | Neon Free 閒置約 5 分鐘暫停、喚醒延遲（舊倉查核）；回溯窗口有限、無排程備份，與 `backup-and-restore.md` L3 要求有落差，須 DBA 另定演練；喚醒延遲可能造成預檢逾時 |
| C-11 / OPEN-1 | 建置與映像 | **已關閉（v3.2）** | `7df1f3a` 已含 `infrastructure/Dockerfile.render`（多階段：Maven 3.9.11／Temurin 21 建置 → Temurin 21 JRE；非 root `10001:10001`；jar 0444）與根目錄 `.dockerignore`；PR #31 GATE 2 PASS。映像尚未實際建置，Render 線上建置未驗 |
| C-12 | 512 MB 記憶體 | CONDITIONAL | Render Free 0.1 CPU／512 MB；Spring Boot 4.2＋Flyway＋Hikari 之啟動與負載須實測（`SEC-EX` 未涵蓋）；Hikari 池大小預設值對 Neon Free 連線上限之影響併測 |
| C-13 | JWT PEM 唯讀掛載 | CONDITIONAL | `JwtKeyConfig.java` L30–31、L45：路徑讀取、PKCS#8／SPKI、≥2048 bits 且成對，否則啟動失敗；以 Render Secret Files 掛載 |
| C-14 | Render 15 分鐘休眠冷啟動 | CONDITIONAL | 喚醒約 1–3 分鐘；不得以 keepalive 規避（舊倉查核）；影響驗收體驗非資安 |
| C-15 | 來源 IP／限流（HIGH-01／M-03） | **PASS（程式）／CONDITIONAL（M-03）** | `ClientIpResolver.java`：僅直連對端屬 `TRUSTED_PROXY_CIDRS` 才讀單一 `X-Forwarded-For`（≤1024 字元）；右至左取第一個非受信跳；忽略 `X-Real-IP`、`CF-Connecting-IP`；`IpLiteral` 不觸發 DNS（避免御品園 MEDIUM-05）；`ClientIpResolverTest` 21/21。**真實 Render／Cloudflare 網段未驗** |
| C-16 | 回滾 | CONDITIONAL | runbook 方案 B 第 7 點（L54）：停流、移除旗標／CORS／代理清單、恢復私網、重建前端、重跑預檢；Render Free 僅可回最近兩次部署且不回復 DB |
| C-21 | 後台 Vite SPA 託管於 Pages | PASS | `frontend/admin` Vite 7 SPA；須設 SPA fallback 與 API 分流（runbook L26）；`dist` 靜態 |
| C-23 | 跨域與 Cookie | PASS（程式） | 後端無狀態 Bearer、不用 Cookie（`SecurityConfig.java` L80 STATELESS）；`allowCredentials=false`（L56） |
| C-24 | 後台限制來源／存取限制 | **已裁決（E4，`t649s2733` 方案 A）／待設定** | runbook L8 要求後台限制來源；新倉無參與者閘道；Pages 預設公開。建議 Cloudflare Access／來源限制（SEC-EX E4），待董事長裁決 |
| N-01 | Worker／Pages 名稱與 URL | **已裁決（`t649s2729` 方案 C）** | `wrangler.jsonc` `name`＝`littleme-storefront-uat`，帳號內舊 Worker＝`xk-little-me-uat-shop`。直接部署新倉將產生**新** `workers.dev` 網址（`littleme-storefront-uat.system-xk2022.workers.dev`），與「原網址」不同；沿用舊名須工程 PR 改名與自我綁定。Pages 專案 `xk-little-me-uat-admin` 既存，部署新後台會覆蓋 12/10 舊 UAT 內容（含舊閘道 Worker／secrets，須另案清理） |
| N-02 | L-01 例外無自動到期 | CONDITIONAL | 旗標無內建到期機制；30 日有效期以行事曆＋雙人覆核回收（`SEC-EX` §1） |
| N-03 | L-03 入口安全標頭 | CONDITIONAL | Cloudflare 入口補 HSTS（≥1 年）、CSP、`X-Content-Type-Options`、Referrer-Policy，移除 `X-Powered-By`；本次未實測回應標頭 |
| N-04 | Cloudflare 預覽網域 | PASS（設計） | CORS 為精確字串比對，Pages 預覽部署之雜湊子網域不會被允許；僅 production 網域可呼叫 API |
| N-05 | 圖片持久化 | CONDITIONAL | Render Free 無持久碟；UAT 僅唯讀合成圖（舊倉查核），圖片還原演練無法依 `backup-and-restore.md` 完成，須註記於 `UAT-15` |

### 6.3 彙總

| 判定 | 數量 | 項目 |
|---|:-:|---|
| BLOCKER（程式面） | **0** | v2 之 8 項已全數降級 |
| OPEN | **0** | 無（C-11／OPEN-1 已由 PR #31 補齊；C-24、N-01 已由董事長裁決，待執行設定） |
| CONDITIONAL | 19 | C-01、C-03、C-04、C-05、C-06、C-07、C-08、C-09、C-12、C-13、C-14、C-15（M-03）、C-16、C-17、C-19、C-22、N-02、N-03、N-05 |
| PASS／PASS（程式） | 8 | C-02、C-10、C-11、C-18、C-20、C-21、C-23、N-04（C-15 程式面亦通過） |

---

## 七、`SEC-EX-LM-UAT-001` 狀態與 `de55f52` ➔ `b2564cd` 變更摘要

### 7.1 `SEC-EX-LM-UAT-001` 簽核狀態

| 項目 | 狀態 |
|---|---|
| 核准 | **CHAIRMAN-APPROVED**（董事長 2026-12-13，卡片 `t636s2672` 方案 A）：核准簽署，對應 `aa7f8bf3d1b2b04086bfc4b570457b80ed12c0e9`，含重新風險接受 `SCA-EX-001` 控制 3（僅 UAT 公網 Neon；正式站不適用） |
| 簽核記錄存檔 | 總部庫同資料夾 `SEC-EX-LM-UAT-001.md`（QA／SECURITY 草稿原文＋核准紀錄）；QA 之 `/tmp` 草稿**未更動** |
| 生效條件 | 董事長核准（已完成）＋部署前實證（M-01、M-03、CORS、標頭）完成；**未完成前不得開公網入口** |
| 逐項細則 | E1、E2 已核准；E3–E7（殘餘風險、存取限制、Demo 語意、共桶限流、Neon 失敗處置）核准訊息未逐項載明，列入 §十 待確認 |
| 有效期 | 草稿建議 30 日或驗收結案日；生效日／到期日於首次部署核准時填入簽核欄；程式無自動到期（L-01） |
| 提前失效 | 真實資料進入、TLS 紅線放寬或實測失敗、轉 FORMAL、SCA 升版 SLA 觸發、未審程式碼進入、金鑰疑似外洩、任何付費需求（SEC-EX §1） |
| 與「方案 A」稱呼 | 卡片之「方案 A」＝董事長核准選項；SEC-EX 內「方案 B」＝專案倉 runbook 之免費雲端部署方案 |

### 7.2 `de55f52` ➔ `b2564cd` 實際差異（`git diff --stat de55f52 b2564cd`，23 檔、+20848／−6591，內容樹＝PR #30 `3983537`／`6aa71e4`）

| 範圍 | 變更 | 對 v2 BLOCKER 之影響 |
|---|---|---|
| `DatabaseTls.java` | 新增旗標 `littleme.security.uat-free-cloud`（預設 false，僅小寫 true／false，FORMAL 拒啟動）；公網 DB 位址與 `0.0.0.0` 僅旗標 true 時允許；其餘 TLS 範本、SAN、演算法限制**不變** | C-02、C-10 |
| `DeploymentCheck.java` | 新增 `network policy`、`DB URL` 兩階段，預檢涵蓋旗標、CORS、可信代理 CIDR、DB URL | preflight |
| `SecurityConfig.java` | 新增 CORS 精確白名單（`/api/v1/**`）；授權規則不變 | C-20 |
| `ClientIpResolver.java`／`IpLiteral.java` | 新增受信代理 CIDR 與純字面值 IP 解析；固定 `forward-headers-strategy=none` | C-15（HIGH-01） |
| `application.yml`、`.env.example`、`preflight.sh` | 新增 3 個選填變數；`preflight.sh` L11–13 略過其空值 | 預檢 |
| `frontend/storefront` | 新增 OpenNext Cloudflare、Wrangler、`open-next.config.ts`、`wrangler.jsonc`、`build:worker／check:worker`；SBOM 更新 | C-17、C-18 |
| `docs/deployment/runbook.md`、`configuration-reference.md` | 新增方案 B 免費雲端段（L44–58）與 3 選填變數說明；**L3 基線字樣未更新** | §四 |
| `tests/e2e/preflight.sh` | 新增 13 案例不部署硬拒絕測試 | preflight 驗證 |
| 未變動 | Flyway V1–V7、`SECURITY` 授權規則、`docs/security/sca-exceptions.md`（控制 3 原文仍在 L22） | — |
| `aa7f8bf` ➔ `b2564cd` | 僅 3 個 merge commit，**tree 完全相同** | 無程式變動 |

---

## 八、免費雲端實機連通與 Preflight 整備盤點（唯讀，2026-12-13）

> 只讀取資源名稱與狀態；**未輸出、未寫入任何 token、密碼、金鑰或連線字串**。

### 8.1 Box（本機工具與授權）

| 項目 | 狀態 | 備註 |
|---|:-:|---|
| `java`（JDK 21.0.13）、`mvn`（3.9.9）、`node`（v24.22.3）、`npm` | READY | 可於乾淨 clone 建置後端與前端（Maven／npm 之外網可達性未測） |
| `openssl`（3.5.10）、`psql`（17.12）、`curl`、`jq`、`python3`、`git`、`gh` | READY | 足以執行 M-01 憑證取證與 `psql` 實連（唯讀查詢） |
| `wrangler` | ABSENT | 可由 `frontend/storefront` devDependency（4.173.1）`npm ci` 後經 `npx` 使用，不需全域安裝 |
| `docker`、`neonctl`、Render CLI、`cloudflared` | ABSENT | 無法在 box 建置映像或操作 Neon／Render（亦無對應 connector） |
| 環境變數 `CLOUDFLARE_API_TOKEN` | PRESENT | 僅確認存在，**未讀取數值**；本次僅經已授權之 Cloudflare 連線（`whoami`／唯讀 GET）盤點，未直接使用該 token |
| Neon／Render 之 token、`.pgpass`、`pg_service.conf`、DB 憑證檔 | ABSENT | 無任何 Neon／Render 授權可用 |
| 專案倉乾淨 clone `b2564cd` | READY | `/workspace/littleme-uat-change-ticket/app`（唯讀，工作樹無變更） |

### 8.2 Cloudflare（連線 `user-Cloudflare` 唯讀盤點）

| 項目 | 狀態 | 備註 |
|---|:-:|---|
| 連線身分 | READY | `whoami` 成功（顯示名稱空白，有 Email）；單一 standard 帳號 |
| `workers.dev` 子網域 | READY | `system-xk2022` |
| Worker `xk-little-me-uat-shop` | EXISTS（舊） | 最後修改 2026-12-11 09:07（Asia/Taipei）；網址探測 HTTP 401（舊 Basic 閘道）；與新倉 `wrangler.jsonc` 名稱 `littleme-storefront-uat` 不同（N-01） |
| Pages 專案 `xk-little-me-uat-admin` | EXISTS（舊） | production 分支 `main`，最近部署 2026-12-11 09:30（Asia/Taipei）成功；僅 `xk-little-me-uat-admin.pages.dev`，無自訂網域；網址探測 HTTP 401 |
| Zone／自訂網域 | **MISSING** | 帳號下無任何 Zone；專屬 UAT 子網域目前不可行 |
| Zero Trust／Access（E4） | 未查（已裁決採用，待設定） | 本次未讀取訂閱／方案；是否可用免費 Access 待董事長確認 |
| 本次寫入／發布 | NONE | 僅 GET；未建立／修改任何資源 |

### 8.3 Render Free

| 項目 | 狀態 | 備註 |
|---|:-:|---|
| 帳號／workspace／服務清單 | **MISSING**（無法讀取） | 無 CLI／token／connector；需董事長登入 |
| 舊 API `littleme-api-uat.onrender.com` | 無回應 | 探測 20 秒 HTTP 000，無法區分冷啟動、已刪除或封鎖 |
| 新服務所需 Dockerfile／映像 | READY（倉內定義） | `7df1f3a` 含 `infrastructure/Dockerfile.render`（PR #31，GATE 2 PASS）；映像尚未建置，box 無 `docker` |
| Secret Files（CA、JWT 金鑰對） | NOT CREATED | 金鑰尚未產生 |
| 免費額度（750 小時／月、5 GB 出站）剩餘 | 未查 | 舊倉查核為 12/05 資料，不可沿用 |

### 8.4 Neon Free

| 項目 | 狀態 | 備註 |
|---|:-:|---|
| 帳號／專案／分支／角色 | **MISSING**（無法讀取） | 無 CLI／token／connector；需董事長登入 |
| PG 17.x 專案、直連與 pooler 主機名稱 | NOT CREATED／UNKNOWN | M-01 前置 |
| 受限應用角色與資料庫 | NOT CREATED | 需 Neon 登入後建立 |
| 憑證／SAN 實際內容 | UNKNOWN | Neon 官方：ECDSA P-384、鏈止於 ISRG Root X2；SAN 形式須實測 |
| 免費額度（100 CU-hours、1 GB、5 GB 出站）狀態 | 未查 | |

### 8.5 其他前置

| 項目 | 狀態 |
|---|:-:|
| `SEC-EX-LM-UAT-001` 簽核 | READY（已核准） |
| `release/uat@7df1f3a` 晉升 | READY（已推送遠端，OPS 唯讀核對 `git ls-remote`） |
| 變更單新基線核准（`CHAIRMAN-APPROVED 7df1f3a`） | MISSING |
| UAT 合成種子資料與匯入方式 | MISSING |
| JWT 金鑰對、PII 兩把金鑰、DB 密碼（UAT 專用） | NOT GENERATED（須於受控環境產生，只存 Render Secret 與受控 Drive） |
| 實機驗證用 jar（`mvn clean package` 自 `b2564cd`） | NOT BUILT（可於 box 建置；非部署） |

---

## 九、實機驗證計畫（M-01／M-03／`preflight.sh`）【待董事長核准後執行】

> 本節為**計畫**：OPS 本次未連線任何 Neon／Render、未執行 `preflight.sh`。所有步驟於董事長登入並提供非機密資源名稱後，由受控環境執行；失敗時一律**停止並回報**，不得以放寬 `verify-full`、`channelBinding=require`、SAN 精確比對、憑證演算法或位址範圍作為修復。密碼與連線字串只由受控環境以環境變數注入，不貼入對話、不寫入檔案、日誌與 PR。

### 9.1 M-01：Neon 實連（SAN、通道綁定、直連／pooler）

| 步驟 | 操作（皆唯讀） | 通過標準 | 失敗處置 |
|:-:|---|---|---|
| M01-1 | 董事長於 Neon 建立 Free 專案（**明選 PG 17**）與僅供應用之受限角色／資料庫（非 superuser）；僅提供**主機名稱**（直連主機；pooler 主機另列） | 專案版本 17.x、方案 Free、無付費附加項 | 版本非 17 → 重建專案，不改程式 |
| M01-2 | 憑證取證（不需帳密）：`openssl s_client -starttls postgres -connect <主機>:5432 -servername <主機> -showcerts`，抽取葉憑證 Subject、SAN、簽章演算法、公鑰類型、鏈與根 | 葉憑證 SAN **含與連線主機完全相同之 DNS 名**；公鑰 RSA 或 EC；簽章 SHA-2 系；鏈根為 ISRG Root（X1 或 X2） | **SAN 僅有萬用字元（如 `*.region.aws.neon.tech`）→ `DatabaseTls` L119–121 會拒連；不得放寬，回報 SECURITY／DEVELOPER 另案處理** |
| M01-3 | 取得公開根憑證（ISRG Root X2／X1，自官方公開來源下載並核對指紋），放入受控環境之絕對路徑檔 | 檔案為 PEM、指紋與官方公布一致 | 指紋不符 → 停止 |
| M01-4 | `psql` 以 `sslmode=verify-full channel_binding=require sslrootcert=<絕對路徑>` 連**直連**主機，僅執行 `select version();`、`show server_version_num;`、`select current_user;` | 連線成功；`server_version_num` 17xxxx；非 superuser | 失敗 → 回報錯誤類別（不貼連線字串） |
| M01-5 | 重複 M01-4 對 **pooler** 主機（`-pooler`） | 與直連同樣成功（記錄結果，作為附加證據）；Flyway 仍以直連為準 | pooler 失敗不阻擋 UAT（以直連上線），但須記錄；不得因此降級 |
| M01-6 | 負向測試：`sslmode=require`／缺 `channel_binding`／錯誤主機名皆須**失敗**或被應用預檢拒絕 | 驗證應用範本未被繞過 | 任一意外成功 → 回報 SECURITY |
| M01-7 | 閒置 5 分鐘後再連，量測喚醒延遲 | 記錄延遲秒數；預檢逾時門檻是否足夠 | 若超時，建議工程於後續卡處理，不得放寬 TLS |
| M01-8 | 應用層：以相同 URL 範本（`LITTLEME_DB_URL` 符合 `DatabaseTls` L23–25 之嚴格格式）跑 `preflight.sh` 之 DB URL／連線兩階段 | `Preflight OK` | 見 §九.3 |

### 9.2 M-03：Render／Cloudflare 代理網段（`TRUSTED_PROXY_CIDRS`）

| 步驟 | 操作 | 通過標準 | 失敗處置 |
|:-:|---|---|---|
| M03-1 | 部署時先**留空** `TRUSTED_PROXY_CIDRS`（`ClientIpResolver` 退回對端位址） | 啟動成功 | — |
| M03-2 | A／B 兩個不同來源位址各打會員登入失敗：A 連 20 次 401 後第 21 次應 429；同時 B 若亦 429 → 證明所有流量被視為同一代理位址（共桶） | 取得「共桶」證據 | — |
| M03-3 | 依 Render 官方文件列示之入口／負載平衡器位址範圍（由董事長於 Render 儀表板或官方文件確認；位址不寫入本單，僅填入受控環境變數），填最窄網段至 `TRUSTED_PROXY_CIDRS` | 每個 CIDR 為專用、非過寬網段（避免 /8 以下）；格式通過預檢 | 範圍不明 → 不填，維持共桶並走 E6 書面接受 |
| M03-4 | 重跑 A／B：A 20 次 401 後第 21 次 429，B 仍 401；查單 A 10 次 404 後第 11 次 429，B 仍 404 | 兩組隔離通過；偽造 `X-Forwarded-For`／`X-Real-IP`／`CF-Connecting-IP` 不影響結果 | 不隔離 → 清空 CIDR，回到共桶並走 E6 |
| M03-5 | Cloudflare 路徑說明：瀏覽器直連 Render（CORS），故 Cloudflare 網段不在後端對端路徑；商城 SSR 於 Worker 內呼叫 API 時來源為 Cloudflare 出口，視為共用來源，**不得**把 Cloudflare 公開網段整段填入 | 列於驗證紀錄 | — |
| M03-6 | 結果回填本單 §三 `TRUSTED_PROXY_CIDRS` 列（僅「已填／空白」與驗證結果，不寫網段值以外之敏感內容；網段為公開基礎設施位址，但仍由董事長決定是否入庫） | — | — |

### 9.3 `preflight.sh` 驗證

| 階段 | 操作 | 通過標準 |
|:-:|---|---|
| P0 本機回歸（可於 box 進行，不部署、不連雲端） | 自 `b2564cd` 乾淨 clone 執行 `mvn clean package`，再 `bash tests/e2e/preflight.sh <pg17-bin> backend/target/littleme-*.jar`（需內嵌 PG 17 bin；box 目前只有 `psql`，無伺服器 bin，須先確認取得方式） | 13/13 案例通過；工作樹不污染（專案倉不得被修改，建議於工作副本之臨時目錄執行） |
| P1 受控環境（Render 啟動命令內） | 容器啟動：先 `export SERVER_PORT=${PORT:?}`，再執行 `infrastructure/deployment/preflight.sh`，輸出 `Preflight OK` 且 exit 0 後才 `exec java -jar` | 預檢輸出只含階段名稱，不含值；日誌遮罩已確認 |
| P2 失敗分流 | 依 §3.4 之階段對照表判讀；每種失敗皆為修正環境（非放寬規則）或回報工程 | 無「略過預檢」「改為警告」之作法 |
| P3 記錄 | 預檢輸出（僅 `Preflight OK`）、時間、操作人、`git rev-parse HEAD`、jar／映像雜湊 | 回填 §2.6 G6 |

**註**：`preflight.sh` L11–13 對 3 個選填變數（`LITTLEME_UAT_FREE_CLOUD`、`CORS_ALLOWED_ORIGINS`、`TRUSTED_PROXY_CIDRS`）空值略過；UAT 方案 B 應填前兩者，`TRUSTED_PROXY_CIDRS` 依 §九.2 結果。

---

## 十、須董事長登入／提供／裁決之清單（v3）

### 10.1 須董事長親自登入（OPS／GM 無任何 Neon／Render 授權）

| # | 平台 | 動作 | 產出（皆為非機密） |
|:-:|---|---|---|
| L-1 | Neon（免費） | 確認 Free 方案、無付款方式；建立 PG 17 專案與受限應用角色／資料庫 | 專案名稱、region、直連主機名稱、pooler 主機名稱 |
| L-2 | Render（免費） | 確認 workspace 為 Free、無付款方式；確認無舊服務殘留或指示處置舊 `littleme-api-uat`；建立 Web Service（Docker）草案但**不啟動公網流量** | 服務名稱、region、Secret Files 掛載路徑 |
| L-3 | Cloudflare | 確認 Workers／Pages 皆為 Free、無付費附加；啟用免費版 Zero Trust（不可升級付費方案）；建立新名稱 `littleme-storefront-uat`／`littleme-admin-uat`（【待董事長核准後執行】）。命名與舊資源處置已裁決，舊資源保留不刪 | 免費版 Zero Trust 是否可用之確認、Access 團隊網域名稱（非機密） |
| L-4 | 受控 Drive | 指定存放 UAT 帳密與金鑰之資料夾（僅索引） | 資料夾名稱與權限範圍 |

### 10.2 須提供之參數（缺少即阻塞）

| # | 參數 | 說明 |
|:-:|---|---|
| P-1 | `LITTLEME_DB_URL` 主機名稱與資料庫名 | 只提供主機名稱；URL 由受控環境依 `DatabaseTls` 嚴格範本組成 |
| P-2 | `LITTLEME_DB_USER`／`LITTLEME_DB_PASSWORD` | 於受控環境直接輸入，**不經對話** |
| P-3 | JWT 金鑰對（RSA≥2048，PKCS#8／SPKI PEM） | 受控環境產生，Render Secret Files 掛載，路徑變數再指向 |
| P-4 | PII 兩把金鑰、其他必填變數 | 見 §3.3 共 19 項；值皆於受控環境產生 |
| P-5 | `CORS_ALLOWED_ORIGINS` | 精確 HTTPS origin（商城、後台之 production 網址；名稱已定為 `littleme-storefront-uat`／`littleme-admin-uat`，仍待實際網址確認） |
| P-6 | `NEXT_PUBLIC_API_BASE_URL`（含 `/api`）、`NEXT_PUBLIC_ADMIN_API_BASE`（不含 `/api`） | 建置期變數；須在 Render 主機名稱確定後設定 |
| P-7 | `TRUSTED_PROXY_CIDRS` | 依 §九.2；範圍不明則留空並書面接受共桶 |
| P-8 | UAT 合成種子資料 | 規格與匯入方式 |
| P-9 | ~~自訂網域（若要專屬子網域）~~ | 已裁決採免費 `*.workers.dev`／`*.pages.dev`，暫不需要 |
| P-10 | Access 允許登入之 Email 清單（董事長＋指定客戶） | 經受控管道提供，**不寫入本檔、Git、PR**；並指定 Access 工作階段有效期 |

### 10.3 須董事長裁決（延續 v2 D-01～D-08，v3 更新）

> 僅列選項；OPS 不採取任何降級作法。

| # | 事項 | v3 狀態 | 待裁決內容 | 董事長裁決 |
|:-:|---|:-:|---|---|
| D-01 | Neon 公網 vs 私網限定（控制 3） | **已核准（SEC-EX）** | 無；僅待 M-01 實測 | 已核准 2026-12-13 |
| D-02 | Render Free 公網暴露與監聽 | **已接受殘餘風險（E3）** | 確認 E3 逐項（SEC-EX §8 E3–E7 待確認） | ＿＿ |
| D-03 | Next.js SSR 部署於 Workers | 程式面完成 | 授權於部署前實測 Workers Free 額度（CPU 時間／大小）；不足時之備案 | ＿＿ |
| D-04 | 跨域 CORS 取代同源代理 | 程式面完成 | 確認採跨域設計（與 runbook L27 偏離）之接受 | ＿＿ |
| D-05（E4） | UAT 存取限制 | **已關閉** | 免費版 Cloudflare Zero Trust Access（限董事長與指定客戶 Email OTP 登入）＋`noindex` | **`t649s2733` 方案 A（2026-12-13）** |
| D-06 | 實測責任 | 已定義 | 指派 DEVELOPER／DBA 執行 §九並回填 | ＿＿ |
| D-07 | UAT 網址形式 | **已關閉** | 採免費 `*.workers.dev`／`*.pages.dev` 新名稱 `littleme-storefront-uat`、`littleme-admin-uat` 並行部署比對 | **`t649s2729` 方案 C（2026-12-13）** |
| D-08 | 替代路徑 | 降級為備案 | 若 M-01 因 SAN 失敗，是否改採自管 PG 17（私網）之備案 | ＿＿ |
| D-09 | Dockerfile／映像 | **已關閉** | 工程部已補 `infrastructure/Dockerfile.render`（PR #31），GATE 2 PASS | **PR #31 已完成並經 `t652s2751` 方案 A 核准推進** |
| D-10 | SEC-EX E3–E7 逐項確認 | **新增** | 確認 E3–E7、有效期起算日 | ＿＿ |
| D-11 | 變更單新基線核准 | **新增** | 於簽核欄簽 `CHAIRMAN-APPROVED 7df1f3a` | ＿＿ |
| D-12 | 舊 12/10 UAT 資源處置 | **已關閉** | 舊資源（`xk-little-me-uat-shop`、`xk-little-me-uat-admin`）暫時保留不刪 | **`t649s2729` 方案 C（2026-12-13）** |

---

## 十一、紅線聲明

- 本檔【草稿待董事長核准後執行】、【嚴禁對外寄送】。
- 未執行任何實際部署、DNS／憑證設定、帳號建立或演練；未連線 Neon、Render；Cloudflare 僅經已授權連線唯讀 GET，未寫入；未合併任何 PR；未使用 Codex。
- 未建議或執行任何資安設定降級；任何實測失敗一律停止回報。
- 未寫入任何金鑰、帳密、token、連線字串、個資或報價底價；環境變數 token 僅確認「存在」；客戶簽名檔不入庫。
- 未觸發任何付費方案；未改動專案倉 `xk-app-littleme`（僅唯讀 clone）。
- 本檔與 `SEC-EX-LM-UAT-001.md` 僅存總部庫 `xk2022/xplore-kaleidoscope`，不寫入專案倉。

---

## 十二、董事長後續裁決補記（2026-12-13，v3.1）

> 本節僅記錄董事長裁決與待辦；所有建立資源、Access 設定、部署步驟仍 **【待董事長核准後執行】**。本檔不記錄任何 Email 位址或個資。

### 12.1 `t649s2729` 方案 C：Cloudflare 命名與舊資源處置（關閉 D-07／D-12）

| 項目 | 裁決內容 |
|---|---|
| 商城 | 採用免費 `*.workers.dev` 新名稱 `littleme-storefront-uat`（與新倉 `wrangler.jsonc` 之 `name` 一致，無需改名） |
| 後台 | 採用免費 `*.pages.dev` 新名稱 `littleme-admin-uat`（新建 Pages 專案；不再覆蓋 12/10 舊後台） |
| 部署方式 | 新舊資源**並行部署比對**；比對方式、通過標準與責任人待排定 |
| 舊資源 | 12/10 舊 `xk-little-me-uat-shop`、`xk-little-me-uat-admin` **暫時保留不刪** |
| 後續影響 | `CORS_ALLOWED_ORIGINS` 僅列新商城與新後台之精確 origin；舊網址不得加入白名單。舊閘道機密之最終處置待另案（本次未授權刪除） |

### 12.2 `t649s2733` 方案 A：UAT 存取限制（關閉 D-05／E4）

| 項目 | 裁決內容 |
|---|---|
| 方式 | 免費版 **Cloudflare Zero Trust Access**，限董事長與指定客戶以 **Email OTP** 登入 |
| 收錄 | 禁止搜尋引擎收錄（`noindex`，建議以回應標頭 `X-Robots-Tag: noindex` 與 `robots.txt` 併行） |
| 狀態 | 裁決已記錄；尚未建立任何 Access 應用、政策或標頭設定；免費版 Zero Trust 是否可用本次未查核 |
| 待提供 | 允許登入之 Email 清單（經受控管道，不入庫）；Access 工作階段有效期 |

### 12.3 待確認事項（由上述裁決衍生，非重新開啟裁決）

1. **後端 API 直連路徑**：方案 B 下瀏覽器跨域直連 Render（`onrender.com`），該路徑不經 Cloudflare，Access 無法直接保護；後端 API 由 Bearer 授權、CORS 與限流保護。須由 SECURITY 確認此涵蓋範圍是否符合 E4 裁決意圖。
2. **Pages 預覽部署網址**：Access 政策須涵蓋 `*.pages.dev` 預覽子網域，避免預覽網址繞過登入。
3. **Access 與 CORS／跨域呼叫**：前端經 Access 後，瀏覽器對 API 之跨域請求不受 Access 影響；商城 SSR 於 Worker 內呼叫 API 亦不經使用者登入，須確認 SSR 取得資料之路徑不被 Access 擋下或洩漏。
4. **Access 免費額度與使用者數**：以 Cloudflare 官方當日文件為準，本次未查核；任何付費需求即停。

### 12.4 更新後仍待董事長處理之事項

| 類別 | 項目 |
|---|---|
| 待裁決 | D-02（E3 殘餘風險逐項確認）、D-03（Workers Free 額度實測授權）、D-04（跨域 CORS 設計接受）、D-06（實測責任指派）、D-08（M-01 失敗時之備案，僅在觸發時）、D-10（SEC-EX E3–E7 逐項確認與有效期起算）、D-11（變更單新基線 `CHAIRMAN-APPROVED 7df1f3a` 簽核） |
| 已關閉 | D-01（SEC-EX 已核准）、D-09（PR #31 `Dockerfile.render`，`t652s2751` 方案 A）、D-05（`t649s2733` 方案 A）、D-07 與 D-12（`t649s2729` 方案 C） |
| 待登入 | Neon、Render、Cloudflare（含啟用免費版 Zero Trust） |
| 待提供 | §10.2 P-1～P-8、P-10（Access 允許清單與有效期） |
| 待實測 | M-01、M-03、`preflight.sh`（§九） |

---

---

## 十三、董事長核准補記（2026-12-13 `t652s2751` 方案 A，v3.2）

| 項目 | 內容 |
|---|---|
| 核准 | **CHAIRMAN-APPROVED**（2026-12-13，卡片 `t652s2751` 方案 A）：核准 `SEC-EX-LM-UAT-001` 綁定 Head 由 `aa7f8bf` 更新至 **`c46a6cd`** |
| 新綁定 Head | `c46a6cda1024bf18fe7e5dde634aa279a2177ca9`（`release/dev`；PR #31 `infrastructure/Dockerfile.render`） |
| GATE 2 | PR #31：**PASS**，0 BLOCKER／0 HIGH／0 MEDIUM（依董事長核准與總經理派工轉達） |
| 新 UAT 基線 | `release/uat`7df1f3ae37d49ce4a597785253dd7fcab7165d8e`（tree `4c18304182782710af360292997775d342dfe404`，與 `c46a6cd` 完全相同，`git` 唯讀核對；遠端 `origin/release/uat` 亦為 `7df1f3a`） |
| 晉升鏈 | `sit`a3bb4b555bd0e1b8a0609dbc3cb388e82147b546` ➔ `release/sit`8d29950fa5acc43a2c07ce1d393fce3bae24756d` ➔ `uat`d1d0d4c0b5963e61da07b56d6037994ab22d62fb` ➔ `release/uat`7df1f3ae37d49ce4a597785253dd7fcab7165d8e`（標準雙父 `--merge`） |
| Dockerfile 路徑 | `infrastructure/Dockerfile.render`（另有根目錄 `.dockerignore`） |
| `b2564cd` ➔ `7df1f3a` 差異 | 4 檔：新增 `infrastructure/Dockerfile.render`、`.dockerignore`、`docs/evidence/pr-render-dockerfile-gate1.md`；修改 `docs/deployment/runbook.md`。後端程式、Flyway、`infrastructure/deployment/preflight.sh` 未變動 |
| 關閉項目 | **OPEN-1**（缺 Dockerfile）已關閉，§六 OPEN 項目 **0**；**D-09** 已關閉（B10 同步關閉） |
| 文件層觀察（非阻斷） | ① 容器 `ENTRYPOINT` 於啟動時自行執行啟動前檢查並呼叫 `DeploymentCheck`，映像內不含 `preflight.sh` 與 `.env.example`（`.dockerignore` 排除）；§九.3 P1 所述「容器啟動命令內執行 `preflight.sh`」須與 runbook 方案 B 第 4 點（容器每次啟動先檢查必要值並呼叫同一個 `DeploymentCheck`）對齊，由 DEVELOPER／QA 確認兩者檢查範圍一致。② runbook 方案 B 第 1 點新增「（或另核准的 Supabase）」字樣；本單與 `SEC-EX` 之資料庫範圍仍為 Neon Free，若擬改用 Supabase 須另案核准。③ `docs/evidence/pr-render-dockerfile-gate1.md` 為開發者 GATE 1 自驗紀錄，記載「待 QA／SECURITY 獨立 GATE 2 審查」；GATE 2 結果以董事長核准所載為準 |
| 不變事項 | `SEC-EX` 範圍、有效期、TLS 紅線與 §5 部署前實證（M-01、M-03、CORS、標頭）不變；**實際部署之 `CHAIRMAN-APPROVED 7df1f3a` 簽核仍空白待填**；所有部署步驟【待董事長核准後執行】 |
