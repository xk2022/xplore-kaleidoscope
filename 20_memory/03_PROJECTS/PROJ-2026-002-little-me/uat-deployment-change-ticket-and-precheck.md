# Little Me（XKS-2026-0002）UAT 部署變更單草稿與 DNS／TLS／環境變數執行前檢核表

> **【草稿待董事長核准後執行】｜【嚴禁對外寄送】**
> 本檔為內部受控草稿，僅供董事長審閱；所有實際部署、DNS／憑證設定、帳號建立、演練及對外（店主）交付步驟，一律 **【待董事長核准後執行】**。

| 欄位 | 內容 |
|---|---|
| 文件狀態 | 【草稿待董事長核准後執行】／【嚴禁對外寄送】 |
| 專案編號 | \`XKS-2026-0002\`（Little Me 品牌官網＋B2C 購物商城＋營運後台） |
| 總部庫專案資料夾 | \`20_memory/03_PROJECTS/PROJ-2026-002-little-me/\`（三倉分流：變更單／審批單僅留總部庫，嚴禁寫入專案倉 \`xk2022/xk-app-littleme\`） |
| 專案倉 | \`https://github.com/xk2022/xk-app-littleme\` |
| 目標分支 | \`release/uat\`（Head 與 \`uat\` 同步於 \`de55f52\`，2026-12-13 上午（Asia/Taipei） 唯讀核對） |
| 基線 SHA | \`de55f529ff0e0ffec8a1ed82c7f178691b7b2d6b\`（\`dev\` 合入九卡 PR #29 部署就緒之 Merge Commit） |
| 變更類型 | UAT 首次部署（隔離環境、僅合成資料、零真實交易） |
| 起草角色 | XK 維運商務部（OPS_AGENT） |
| 起草時間 | 2026-12-13（Asia/Taipei） |
| 資安聲明 | XK-DOC-0023 方案 B：零憑證、零個資、零真實密鑰／金鑰／IP／帳密；本檔僅列環境變數名稱、格式與規則 |
| 執行結果 | NOT RUN |

### 董事長簽核欄（空白待填）

| 簽核項目 | 填寫 |
|---|---|
| 核准紀錄 | \`CHAIRMAN-APPROVED de55f52\`：＿＿＿＿＿＿＿＿ |
| 核准時間（Asia/Taipei） | ＿＿＿＿＿＿＿＿ |
| 核准部署範圍（環境／模式／時間窗） | ＿＿＿＿＿＿＿＿ |
| 預檢通過後「再確認部署」紀錄 | ＿＿＿＿＿＿＿＿ |
| 隔離 PILOT 單次演練（UAT-09）核准紀錄 | ＿＿＿＿＿＿＿＿ |
| 逾期釋放排程單獨演練核准紀錄 | ＿＿＿＿＿＿＿＿ |
| 店主交付（測試連結＋26 項確認清單）核准紀錄 | ＿＿＿＿＿＿＿＿ |

---

## 一、董事長 7 項定案摘要表

| # | 議題 | 董事長定案 | 本單落實位置 |
|:-:|---|---|---|
| 1 | 託管位置 | 現有零額外費用雲端方案或自管測試機（零費用驗證為主） | §2.2、§3.1、§5 |
| 2 | 網址與 TLS | 掛專屬 UAT 子網域並設 DNS 與 TLS 憑證 | §3.2 |
| 3 | 變更單基準 | 核准以 \`de55f52\`（完整 SHA \`de55f529ff0e0ffec8a1ed82c7f178691b7b2d6b\`）建立 UAT 部署變更單；**預檢通過並再確認後才部署** | §2.1、§2.6 |
| 4 | 結帳模式 | UAT 先跑 \`DEMO\` 模式；核款流程（\`UAT-09\`）另開隔離 \`PILOT\` 演練一次 | §2.3 |
| 5 | 逾期自動釋放排程 | UAT 維持關閉（\`false\`）；測逾期情境時再單獨演練 | §2.4 |
| 6 | 測試帳號 | 首次離線初始化建獨立 UAT OWNER 後即關閉開關，再由後台建 UAT STAFF（帳密存受控 Drive，不入 Git） | §2.5 |
| 7 | 店主確認順序 | UAT 先用示意預設值驗收；環境就緒後由董事長親自轉交測試連結與 26 項確認清單給店主 | §2.7 |

---

## 二、UAT 部署變更單草稿

### 2.1 變更範圍與目標基線

| 項目 | 內容 |
|---|---|
| 變更單／環境／時間窗 | UAT 首次部署／隔離 UAT 環境／時間窗：＿＿＿＿（待董事長核定） |
| 候選 Head | \`release/uat\` @ \`de55f529ff0e0ffec8a1ed82c7f178691b7b2d6b\` |
| 產物摘要（後端 jar／商城 \`.next\`／後台 \`dist\` 三件套 SHA-256） | 待 DEVELOPER 自同一乾淨提交建置後填入：＿＿／＿＿／＿＿ |
| 模式／排程 | \`DEMO\`（\`LITTLEME_CHECKOUT_MODE=DEMO\`、\`NEXT_PUBLIC_SHOP_MODE=DEMO\`）；逾期釋放排程 \`false\` |
| 備份點／回退版／停止條件 | 首次部署：部署前建立空庫基線快照；無合格舊版時以維護頁與凍結寫入為退路（見 §2.8） |
| 執行與覆核角色 | 執行：OPS／DEVELOPER／DBA（待指派）；覆核：獨立 QA／SECURITY（GATE 2） |
| 董事長核准紀錄及時間 | 受控單記 \`CHAIRMAN-APPROVED de55f52\` 與本次部署範圍（見上方簽核欄） |
| 結果 | NOT RUN |

範圍：於隔離 UAT 環境部署後端、商城、後台三件套，套用 Flyway V1–V7，匯入 UAT 合成種子資料，完成存活／就緒檢查與 UAT 驗收準備。**不含**正式環境、真實交易、真實金流、對外寄送或任何產生費用之動作。

### 2.2 託管位置（定案 1）

- 採「現有零額外費用雲端方案」或「自管測試機」，以零費用驗證為主；不得新增任何付費資源或產生費用。
- 選定方案須滿足 runbook 先決條件：隔離網段、私有 DB、非 root 執行身分、唯讀產物與機密掛載、僅 TLS 代理對外、後台限制來源、禁直接暴露應用與 DB。
- 若零費用方案無法滿足 DB TLS（PostgreSQL 17.x、\`sslmode=verify-full\`、\`channelBinding=require\`、私有 DNS）或上述隔離要求，**停止並回報董事長裁決**，不得降級設定。
- 最終選定：＿＿＿＿＿＿（待董事長指定）

### 2.3 環境模式：DEMO ＋ 隔離 PILOT 單次演練（定案 4）

| 階段 | 模式 | 說明 | 核准 |
|---|---|---|---|
| UAT 主驗收 | \`DEMO\` | \`LITTLEME_CHECKOUT_MODE=DEMO\` 與 \`NEXT_PUBLIC_SHOP_MODE=DEMO\` 同值；顯示 DEMO 提示，建單為 \`TEST_ONLY\`，仍可寫 UAT 測試庫 | 【待董事長核准後執行】 |
| 核款流程 \`UAT-09\` | \`PILOT\` | 另開**隔離** PILOT 演練環境／資料庫，**僅演練一次**；PILOT 與 FORMAL 同為 UNPAID 起、人工核款轉 PAID；禁真金流、禁真實匯款 | 【待董事長核准後執行】 |

- PILOT 演練不得與 DEMO 主驗收共用資料庫或資料；演練前後記錄模式、時間、筆數與結果，演練結束後依受控程序清理或封存。
- 前後端模式旗標須一致；前端旗標無交易授權效果，以 \`LITTLEME_CHECKOUT_MODE\` 為交易權威。
- \`FORMAL\` 模式不在本單範圍。

### 2.4 逾期自動釋放排程：維持關閉（定案 5）

- \`LITTLEME_OVERDUE_RELEASE_ENABLED=false\` 於 UAT 全程維持關閉。
- \`LITTLEME_OVERDUE_RELEASE_CRON\` 仍須明填（範本預設 \`0 */10 * * * *\`，Spring 六欄含秒），部署前核對時區；開關為 \`false\` 時不執行。
- 測試逾期情境時，另案申請**單獨演練**，先核對期限、時區及唯一執行者，經董事長核准後方可暫時啟用，演練後立即恢復 \`false\`。【待董事長核准後執行】

### 2.5 測試帳號初始化流程（定案 6）

1. 確認 \`LITTLEME_BOOTSTRAP_OWNER_ENABLED\` 預設為 \`false\`。
2. 首次**離線**初始化時，經核准暫時開啟 \`LITTLEME_BOOTSTRAP_OWNER_ENABLED\`，並以受控機密掛載提供條件必填之 \`LITTLEME_BOOTSTRAP_OWNER_EMAIL\`、\`LITTLEME_BOOTSTRAP_OWNER_PASSWORD\`、\`LITTLEME_BOOTSTRAP_OWNER_DISPLAY_NAME\`，建立**獨立 UAT OWNER**（不得沿用任何舊倉或其他環境帳號）。【待董事長核准後執行】
3. 建立完成後**立即**移除三項 Bootstrap 機密並將 \`LITTLEME_BOOTSTRAP_OWNER_ENABLED\` 關閉為 \`false\`；\`preflight.sh\` 第 16 行要求 Bootstrap 必須為 \`false\`，否則預檢失敗。
4. 以 UAT OWNER 登入後台建立 **UAT STAFF**，驗證 STAFF 無設定與退款權限（\`UAT-08\`）。【待董事長核准後執行】
5. UAT OWNER／STAFF 帳密僅存公司**受控 Google Drive**，嚴禁寫入 Git、工單、PR、日誌或本檔。

### 2.6 執行閘門步驟（依專案倉 \`docs/deployment/runbook.md\` 核准後執行順序）

> 下列步驟全部為規劃，**本次未執行任何一步**。

| 閘門 | 步驟 | 通過條件 | 狀態 |
|:-:|---|---|:-:|
| G0 | 董事長核准本變更單，記 \`CHAIRMAN-APPROVED de55f52\` | 簽核欄完成 | 待辦 |
| G1 | 獨立 QA／SECURITY GATE 2 對 \`de55f52\` 覆核 | QA、SECURITY 各自留痕（與部署核准分開） | 待辦 |
| G2 | DEVELOPER 自 \`de55f52\` 乾淨提交建置三件套（runbook §建置與路由，L19–24），記錄產物雜湊 | 建置全綠、雜湊留存 | 【待董事長核准後執行】 |
| G3 | DBA 完成備份／基線快照；私有 DNS、ACL、DB TLS（PG 17、hostssl、scram-sha-256）、憑證期限／鏈／SAN 檢查（runbook L32） | 可復原、私網限定 | 【待董事長核准後執行】 |
| G4 | 注入 19 項環境變數（§3.3），執行 \`bash infrastructure/deployment/preflight.sh backend/target/littleme-0.0.1-SNAPSHOT.jar\`（runbook L33） | 退出碼 0 且輸出 \`Preflight OK\` | 【待董事長核准後執行】 |
| G5 | **預檢通過後回報董事長，取得「再確認」後才進入部署**（定案 3） | 簽核欄「再確認部署」完成 | 待辦 |
| G6 | 保持入口關閉，單一執行個體啟動後端；核對 Flyway validate-on-migrate、clean-disabled、Hibernate validate；查 \`flyway_schema_history\`（runbook L34） | V1–V7 各一次成功、無缺號或失敗，checksum 一致；禁 repair／clean | 【待董事長核准後執行】 |
| G7 | \`GET /api/v1/public/health\` 200／OK／UP；就緒另驗 DB/TLS、遷移、\`GET /api/v1/public/products\` 200、後台未登入受保護 API 401；啟動商城與掛載後台；驗首頁、搜尋、後台登入與權限、憑證、安全標頭、日誌遮罩（runbook L35） | 全部通過；任一步失敗不導流 | 【待董事長核准後執行】 |
| G8 | 帳號初始化（§2.5）與 UAT 合成種子資料匯入（§3.5） | 帳號建立且 Bootstrap 已關閉；種子僅合成資料 | 【待董事長核准後執行】 |
| G9 | QA 依驗收包留證；僅於核准範圍開放 UAT 流量（限店主／內部驗收來源）（runbook L36） | 記錄切換時刻、實測、未決事項及覆核 | 【待董事長核准後執行】 |


### 2.7 店主確認順序（定案 7）

1. UAT 先以**示意預設值**（店主確認清單第六節對照表）進行內部驗收。
2. 環境就緒並完成內部檢查後，由**董事長親自**轉交 UAT 測試連結與 26 項店主確認清單（專案倉 \`docs/shop-owner-confirmation-checklist.md\`，共 26 題）給店主。【待董事長核准後執行】
3. OPS 與其他助理**嚴禁**直接對外寄送或聯繫店主；測試連結與帳密交付方式由董事長決定，帳密僅經受控管道。
4. \`UAT-13\`（政策法遵）涉及之政策與揭露內容，須待店主回填與核定後處理，不得自行補值。

### 2.8 回退／回滾條件與演練（依 \`docs/deployment/rollback.md\`）

**停止條件**
- 預檢、DB 握手、Flyway 驗證、健康或就緒失敗：切換前立即中止，並查是否已提交遷移。
- 切換後持續 5xx、無法查單／結帳、重複扣庫、金額差異、權限錯誤、資料外洩或模式不符：立即摘流並凍結，通知 DBA、DEVELOPER、QA；資安問題由 SECURITY 接管。證據不得含明文個資、查單碼、權杖或連線字串。

**回退方式**
- 首次 UAT 部署無合格舊版：以**維護頁與凍結寫入**為退路。
- 資料相容：於隔離副本證實舊版可驗證當前 schema 後，切回整套已核准產物、路由及設定。
- 不相容、部分遷移或資料損壞：禁手改 V1–V7、刪歷史、盲目 repair 或直接覆蓋原庫；需還原時依備份手冊建立新庫與媒體副本。
- 回滾失敗：維持維護頁，不反覆切換，升級董事長裁決。
- 任何回退切換均須董事長當次核准。【待董事長核准後執行】

**演練**：備份、圖片還原、回滾演練目前皆 **NOT RUN**；須於 UAT 隔離環境以合成資料演練並留證，作為 \`UAT-15\` 解除阻擋之依據。【待董事長核准後執行】

---

## 三、DNS／TLS 憑證／隔離資料庫與環境變數執行前檢核表

### 3.1 託管與隔離

| # | 檢核項 | 要求 | 狀態 |
|:-:|---|---|:-:|
| 1 | 託管方案 | 現有零額外費用雲端方案或自管測試機；零新增費用 | ☐ 待董事長選定 |
| 2 | 隔離網段 | 隔離網段；網路 ACL 只放行必要來源與埠；禁公網直達應用與 DB | ☐ |
| 3 | 執行身分 | 非 root；唯讀產物與機密掛載 | ☐ |
| 4 | 對外入口 | 僅 TLS 代理對外；後台限制來源 | ☐ |
| 5 | 節點數 | 現有限流在記憶體，限定單節點 | ☐ |
| 6 | 工具鏈 | JDK 21、Spring Boot 4.2.0、Maven 3.9.x、Node.js 24、npm 11、OpenSSL 3、PostgreSQL 17.x | ☐ |

### 3.2 專屬 UAT 子網域、DNS 與 TLS（定案 2）

| # | 檢核項 | 要求 | 狀態 |
|:-:|---|---|:-:|
| 1 | 商城 UAT 子網域 | 專屬 UAT 子網域（佔位：\`<store-host>\`），不使用正式網域 | ☐ 待董事長提供 |
| 2 | 後台 UAT 子網域 | 專屬 UAT 子網域（佔位：\`<admin-host>\`）；若與商城共用同一 origin 須明示 | ☐ 待董事長提供 |
| 3 | DNS 設定權限 | 該網域 DNS 管理權限歸屬與操作人 | ☐ 待董事長提供 |
| 4 | 對外 TLS 憑證 | UAT 子網域憑證：期限有效、憑證鏈完整、SAN 相符；自動續期方式 | ☐ |
| 5 | DB 私有 DNS | 私有 DNS 全部 A／AAAA 解析為 RFC1918、ULA 或本機回環；禁公網路由 | ☐ |
| 6 | DB 伺服器憑證 | RSA／EC 公鑰、SHA256／384／512 with RSA／ECDSA 簽章，禁 Ed25519；葉憑證精確 DNS SAN，不接受萬用字元或僅 CN | ☐ |
| 7 | DB CA | 受控掛載之 CA 檔，無空白可讀絕對路徑（英數及 \`_./-\`） | ☐ |
| 8 | 路由 | 商城、後台各自同源代理 \`/api/\` 至後端；無雙重前綴、HTML 代替 JSON 或混合內容 | ☐ |

### 3.3 隔離資料庫與 19 項必填環境變數（＋條件式 Bootstrap 變數）

依 \`docs/deployment/configuration-reference.md\`：19 欄於部署預檢**皆須明填**，即使程式有預設；於受控執行器分別注入；前端建置僅取所屬 \`NEXT_PUBLIC_*\`；禁止把設定傳入前端、映像檔、命令列、Git、工單或日誌。**本表不填任何真實值。**

| # | 變數 | 分級 | 格式／規則 | UAT 預定值（僅非機密規則） | 狀態 |
|:-:|---|---|---|---|:-:|
| 1 | \`LITTLEME_DB_URL\` | 機密 | \`jdbc:postgresql://<private-dns>:5432/<database>?sslmode=verify-full&channelBinding=require&sslrootcert=/run/secrets/db-ca.pem\`；禁夾帶帳密、禁 IP、禁額外／重複參數 | UAT 專用隔離庫 | ☐ |
| 2 | \`LITTLEME_DB_USERNAME\` | 機密 | 環境獨立、限定應用 schema 所需權限，勿授 superuser | UAT 專用角色 | ☐ |
| 3 | \`LITTLEME_DB_PASSWORD\` | 機密 | 獨立隨機密碼，SCRAM 配置 | 受控掛載提供 | ☐ |
| 4 | \`NEXT_PUBLIC_API_BASE_URL\` | 公開 | 商城 HTTPS origin 加 \`/api\`，無尾斜線 | \`https://<store-host>/api\` | ☐ |
| 5 | \`NEXT_PUBLIC_SITE_URL\` | 公開 | 商城 HTTPS origin | \`https://<store-host>\` | ☐ |
| 6 | \`NEXT_PUBLIC_SHOP_MODE\` | 公開 | 與後端同值 | \`DEMO\` | ☐ |
| 7 | \`NEXT_PUBLIC_STOREFRONT_SOURCE\` | 公開 | 部署驗收必填 \`api\` | \`api\` | ☐ |
| 8 | \`NEXT_PUBLIC_ADMIN_API_BASE\` | 公開 | HTTPS origin，不加 \`/api\` | \`https://<admin-host>\` | ☐ |
| 9 | \`LITTLEME_CHECKOUT_MODE\` | 內部 | \`DEMO\`／\`PILOT\`／\`FORMAL\`，交易權威 | \`DEMO\`（PILOT 僅隔離單次演練） | ☐ |
| 10 | \`LITTLEME_OVERDUE_RELEASE_ENABLED\` | 內部 | 核准後才可 \`true\`，限單一排程執行者 | \`false\` | ☐ |
| 11 | \`LITTLEME_OVERDUE_RELEASE_CRON\` | 內部 | Spring 六欄含秒，部署前核對時區 | 範本預設 \`0 */10 * * * *\` | ☐ |
| 12 | \`LITTLEME_PII_ENCRYPTION_KEY\` | 機密 | AES-256-GCM，隨機 32 bytes 經 Base64 | UAT 專用新產 | ☐ |
| 13 | \`LITTLEME_PII_BLIND_INDEX_KEY\` | 機密 | HMAC-SHA256，獨立隨機至少 32 bytes 經 Base64，不可與上欄相同 | UAT 專用新產 | ☐ |
| 14 | \`LITTLEME_PII_KEY_VERSION\` | 內部 | 1–8 英數，解密須對應原版本 | \`v1\` | ☐ |
| 15 | \`LITTLEME_JWT_PRIVATE_KEY_PATH\` | 機密 | 受控唯讀 PKCS#8 RSA PEM 私鑰路徑，至少 2048 bits | UAT 專用新產金鑰路徑 | ☐ |
| 16 | \`LITTLEME_JWT_PUBLIC_KEY_PATH\` | 內部 | 配對 X.509 SubjectPublicKeyInfo PEM 路徑 | UAT 專用 | ☐ |
| 17 | \`SERVER_ADDRESS\` | 內部 | 僅同機或受控私網介面 | \`127.0.0.1\`（預設） | ☐ |
| 18 | \`SERVER_PORT\` | 內部 | 1–65535，確認未占用及代理對應 | \`8080\`（預設） | ☐ |
| 19 | \`APP_NAME\` | 內部 | 應用辨識，勿含機密 | \`littleme\`（或加 UAT 辨識，待定） | ☐ |

**條件式 Bootstrap 變數（僅首次離線初始化短暫使用，見 §2.5）**

| 變數 | 分級 | 規則 | 狀態 |
|---|---|---|:-:|
| \`LITTLEME_BOOTSTRAP_OWNER_ENABLED\` | 內部 | 預設 \`false\`；僅核准的離線首次初始化可開，結束即關閉 | ☐ |
| \`LITTLEME_BOOTSTRAP_OWNER_EMAIL\` | 機密 | 開啟時條件必填；結束即移除 | ☐ |
| \`LITTLEME_BOOTSTRAP_OWNER_PASSWORD\` | 機密 | 開啟時條件必填；結束即移除 | ☐ |
| \`LITTLEME_BOOTSTRAP_OWNER_DISPLAY_NAME\` | 機密 | 開啟時條件必填；結束即移除 | ☐ |

其他選項（非必填，平時沿用 \`application.yml\`）：\`LITTLEME_JWT_ISSUER\`（預設 littleme）、\`LITTLEME_JWT_ADMIN_ACCESS_TTL\`／\`LITTLEME_JWT_ADMIN_REFRESH_TTL\`／\`LITTLEME_JWT_MEMBER_ACCESS_TTL\`（PT15M／PT8H／PT30M）。

### 3.4 \`preflight.sh\` 預檢條件（\`infrastructure/deployment/preflight.sh\`，\`de55f52\`）

| 行號 | 檢查 | 失敗結果 |
|:-:|---|---|
| L3–4 | 關閉 shell 追蹤（\`set +x\`）、\`set -euo pipefail\` | — |
| L5–8 | 須恰一個參數，且為存在可讀之 Spring Boot jar | 退出碼 2，印出用法 |
| L9–15 | 逐行讀取同目錄 \`.env.example\` 中符合 \`^[A-Z][A-Z0-9_]+\` 的 19 個變數名，任一未設定或為空即失敗 | 退出碼 1，印 \`Missing: <名稱>\`（不輸出值） |
| L16 | \`LITTLEME_BOOTSTRAP_OWNER_ENABLED\` 須為 \`false\`（未設定視為 \`false\`） | 退出碼 1，印 \`Bootstrap must be off\` |
| L17 | 以 \`DeploymentCheck\` 檢查設定、PII／JWT、cron，並以唯讀 \`pg_stat_ssl\` 與主版本查詢驗證 DB TLS 與 PG 17；不執行 Flyway；JDBC 強制 \`verify-full\` 與 \`channelBinding=require\`；失敗禁降級重試 | 非零退出 |

通過條件：**退出碼 0 且輸出 \`Preflight OK\`**。腳本須與 \`.env.example\` 同置，且不載入範本。預檢結果須回報董事長並取得再確認（G5）。

### 3.5 UAT 合成種子資料

依 \`docs/uat/test-scenarios.md\` L3，須備妥：合成會員、OWNER／STAFF（由 §2.5 流程建立）、現貨多色多碼商品、售完商品、預購批號、授權測試圖、測試運費規則。
- 僅合成資料；禁正式副本、真實交易、真實收寄；舊倉 UAT 種子不得複製（\`docs/developer-handoff-checklist.md\` L66）。
- 匯入方式與腳本來源：待 DEVELOPER 提供／確認。
- 狀態：**待備妥**。

### 3.6 須董事長提供之網域與主機資訊

1. 託管方案最終選定（現有零額外費用雲端方案名稱，或自管測試機代號）及其管理權限歸屬。
2. 商城 UAT 子網域名稱（\`<store-host>\`）。
3. 後台 UAT 子網域名稱（\`<admin-host>\`），或是否與商城共用同一 origin。
4. 該網域之 DNS 管理權限歸屬與 DNS 紀錄操作人。
5. 對外 TLS 憑證來源／簽發方式（零費用）與續期負責人。
6. UAT 隔離 PostgreSQL 17.x 位置與 DB 私有 DNS 名稱（僅代號，不入 Git 真實值）。
7. UAT 部署時間窗與可開放驗收之來源範圍。
8. 受控 Google Drive 存放 UAT 帳密之資料夾與權限範圍（僅索引）。

---

## 四、\`xk-app-littleme\` \`docs/deployment/runbook.md\` 基線更新建議

> 本節僅為建議，**本次不改動專案倉**；交由工程開發部（DEVELOPER_AGENT）於下次文件 PR 修正，並經獨立 QA／SECURITY 覆核。

| # | 位置（\`de55f52\` 版本） | 現況 | 建議 |
|:-:|---|---|---|
| 1 | \`docs/deployment/runbook.md\` 第 3 行 | 記載「基線 \`dev\` Head \`0d3768279d3bb954d1222d932d4320bf94736b89\`（#28，卡 #8b）。本卡未部署。」 | 更新為 UAT 候選基線 \`release/uat\` Head \`de55f529ff0e0ffec8a1ed82c7f178691b7b2d6b\`（\`dev\` 合入 PR #29 之 Merge Commit），並註明董事長已核准以此 SHA 建立 UAT 部署變更單、預檢通過並再確認後才部署；保留「每次重新以 \`git rev-parse HEAD\` 核對獲准候選 SHA、樹與三份產物雜湊」原則 |
| 2 | 同檔第 3 行 | 「本卡未部署」 | 改為反映現況之狀態描述（例如「UAT 部署變更單草稿審核中，尚未部署」），避免與變更單進度不一致 |
| 3 | 同檔第 13 行變更單表格 | 「待填／未核准」 | 可引用總部庫本變更單路徑，不在專案倉填寫核准紀錄（三倉分流） |
| 4 | 同檔第 28 行 | 「UAT 預設 DEMO，需核款測試時另核准隔離 PILOT」 | 補註董事長定案：UAT 先跑 DEMO，\`UAT-09\` 另開隔離 PILOT 演練一次 |
| 5 | 同檔第 28 行 | 「啟用逾期釋放另核准」 | 補註董事長定案：UAT 維持 \`false\`，測逾期情境時再單獨演練 |
| 6 | 相關文件 \`docs/evidence/pr9-gate1.md\` 第 3 行 | 同樣記載「\`dev\` 基準 \`0d37682…\`（#28）」 | 屬 PR #9 開發當時基準之歷史紀錄，建議保留原文並加註「UAT 候選基線已更新為 \`de55f52\`」，不宜直接覆寫歷史證據 |

---

## 五、現行阻塞項與須董事長提供資訊清單

### 5.1 現行阻塞項

| # | 阻塞項 | 現況 | 解除條件 |
|:-:|---|---|---|
| B1 | 託管主機／零費用平台選定 | 未選定 | 董事長指定現有零額外費用雲端方案或自管測試機，並確認滿足隔離與 DB TLS 要求 |
| B2 | UAT 子網域與 DNS 權限 | 未提供 | 董事長提供商城／後台 UAT 子網域、DNS 權限歸屬與 TLS 憑證方式 |
| B3 | 獨立 QA／SECURITY GATE 2 | 專案倉 PR #29 僅見 GM 留言，未見 QA／SECURITY GATE 2 留痕；\`pr9-gate1.md\` 記載「獨立 QA／SECURITY GATE 2 待辦」 | QA、SECURITY 對 \`de55f52\` 各自獨立覆核留痕 |
| B4 | \`UAT-13\` 阻擋 | BLOCKED：政策與揭露未核定 | 取得核定政策文件並消除 \`/policy\` 佔位（依店主回填） |
| B5 | \`UAT-15\` 阻擋 | BLOCKED：未核准部署及演練 | 本變更單核准、完成部署，並完成告警、DB／圖片還原與回滾演練 |
| B6 | UAT 合成種子資料備妥 | 待備妥；匯入方式待確認 | DEVELOPER 備妥合成資料並確認匯入方式 |
| B7 | 預檢與再確認 | 未執行 | 預檢 \`Preflight OK\` 後由董事長再確認部署 |

### 5.2 須董事長提供資訊

同 §3.6 第 1–8 項。

---

## 六、紅線聲明

- 本檔【草稿待董事長核准後執行】、【嚴禁對外寄送】。
- 未執行任何實際部署、DNS／憑證設定、帳號建立或演練；未合併任何 PR；未使用 Codex。
- 未寫入任何真實密鑰、金鑰、帳密、IP、個資或報價底價；客戶簽名檔不入庫。
- 本檔僅存總部庫 \`xk2022/xplore-kaleidoscope\`，不寫入專案倉 \`xk2022/xk-app-littleme\`。
