# SEC-EX-YPY-UAT-001｜御品園便當 UAT 免費雲端公網資安例外與補償控制書（【董事長已核准簽署｜待首次部署核准後生效】）

> **【董事長已核准簽署｜待首次部署核准後生效】｜【嚴禁對外寄送】**（部署與對外動作仍須另行核准；本檔屬公司資安風險接受與簽核紀錄，依資安分流原則**永久留存總部庫**、不依 `XK-DOC-0077` 搬移至專案倉，專案倉僅以編號 `SEC-EX-YPY-UAT-001` 單向參照）
> 狀態：**CHAIRMAN-APPROVED**（董事長 2026-12-13 於卡片 `t647s2718` 選擇方案 A 簽署；並於 `t663s2792` 方案 A 核准將綁定 Head 由 `357e018` 更新至 `c240f9e`，對應 `release/uat@b3083c8`）。本檔＝QA／SECURITY 草稿全文（逐字、未刪改，見下方「QA 草稿原文」）＋董事長簽核紀錄＋OPS 生效後作業限制。
> 起草者（原文）：XK 品保與資安部｜OPS 彙整：XK 維運商務部（OPS_AGENT）｜彙整日期：2026-12-13（Asia/Taipei，UTC+8）

## 0. 董事長簽核紀錄（CHAIRMAN-APPROVED）

| 欄位 | 內容 |
|---|---|
| 簽核紀錄 | **CHAIRMAN-APPROVED `t647s2718`**（2026-12-13，Asia/Taipei；方案 A） |
| 核准範圍 | 僅御品園便當（`XKS-2026-0003`）**UAT** 免費雲端（Cloudflare Workers／Pages＋Render Free＋Neon Free）之 DB 公網連線、入口代理與跨域白名單例外；同時對 `SCA-EX-001` 控制 #4（僅私網）於本 UAT 公網 Neon 路徑重新風險接受 |
| 有效期 | **30 日**；**起算日（生效日）與到期日於「首次部署核准」當日填入**（見 §0.2），目前尚未起算 |
| 資料限制 | **僅合成資料**（QA 原文 §5 D-1～D-5）；零真實個資、零客戶資料、零華威／遠雄資料 |
| 正式站 | **零降級**：正式站不適用本例外；正式上線前全面撤銷本例外並留證（QA 原文 §8-4） |
| M-02 書面接受 | **董事長書面接受 M-02**：Render／Cloudflare 最後一跳 CIDR 無法證實時，UAT 採**共桶限流**（稽核 IP 失真、`TRUSTED_GATEWAY_CIDRS=""` 不信任任何代理） |
| 程式基線 | `xk2022/xk-app-yupinyuan-ordering` `release/uat` **`b3083c8c072c08d6c361ff86a5e61804ff1a173a`**（現行；前一基線 `fd4d9f72caf673735b568a18e924636bdcbe3fd8`，見 §0.0.1） |
| 晉升鏈（全 SHA） | `aa0703a28d82647066bce4c9fce95b9443fbaf12`（release/dev 併入 `357e018`）➔ `release/sit@122f2c8f56b5a0e78fe80d387921294a687babe9` ➔ `uat@eb713fdc7f8a9915b52fe6fee328c56c5ba2c0a9` ➔ `release/uat@fd4d9f72caf673735b568a18e924636bdcbe3fd8`（標準雙父 merge，提交說明含 `CHAIRMAN-APPROVED t647s2718; SEC-EX-YPY-UAT-001 signed`） |
| 與 QA 複驗 Head 關係 | QA GATE 2 複驗對象 `357e0188739f026074096f42e803a274bf0203af`（PR #20 `84d795478b53e3487db51b5f2a8fe550060fce58`）；OPS 唯讀核對：**`fd4d9f7` 與 `357e018`／`aa0703a`／`122f2c8`／`eb713fd` 的 git tree 皆為 `07f69d06bb4ba122f2b6a950d0bbffef254cc52b`**（內容位元組級相同；僅 merge 拓撲不同）。QA 原文 §8-3 要求「Head 變動須重新複驗」——建議 SECURITY 對 `fd4d9f7` 出具一行確認（tree 同一性），由總經理轉呈 |

### 0.0.1 綁定 Head 更新紀錄（CHAIRMAN-APPROVED `t663s2792` 方案 A，2026-12-13）

| 欄位 | 內容 |
|---|---|
| 簽核紀錄 | **CHAIRMAN-APPROVED `t663s2792`**（2026-12-13，Asia/Taipei；方案 A）：核准本例外綁定 Head 由 `357e018` 更新至 **`c240f9e`**，並同步更新 D-2 合成資料筆數說明 |
| 新綁定 Head | `xk2022/xk-app-yupinyuan-ordering` `release/dev` **`c240f9e68f26477ec7d68afa6e7b364d964f28c6`**（PR #21 `D-08`：UAT 合成資料擴充） |
| 對應部署基線 | `release/uat` **`b3083c8c072c08d6c361ff86a5e61804ff1a173a`** |
| 晉升鏈（全 SHA，標準雙父 merge） | `sit@4e6cc541dbb483393c88d7dd4173f239f06c4334` ➔ `release/sit@8a0e76ef9bd5ea0ffe5c1146f54775f9ee43c836` ➔ `uat@9207f7b7456616742e14a9963deef0b877f09c9b` ➔ `release/uat@b3083c8c072c08d6c361ff86a5e61804ff1a173a` |
| 內容同一性 | OPS 唯讀核對：`c240f9e／4e6cc54／8a0e76e／9207f7b／b3083c8` 之 git tree 皆為 `0b3281a735bf92efc26e07186f8dd7081d262397`（內容相同，僅 merge 拓撲不同） |
| GATE 2 | QA／SECURITY 增量 GATE 2（`c240f9e`，對照 `357e018`）：**QA PASS；SECURITY CONDITIONAL PASS；BLOCKER 0／HIGH 0／MEDIUM 0**，LOW 3（註記／文件，不阻擋）。SECURITY 條件＝本例外綁定 Head 須更新，已由本紀錄完成 |
| 前次綁定 | `357e0188739f026074096f42e803a274bf0203af`（`release/uat@fd4d9f7`，tree `07f69d06…`）→ 由本紀錄取代 |
| `fd4d9f7..b3083c8` 差異 | 8 檔、+401／−16：`UatCatalogRunner`、新增 `UatOrders／UatGroupOrders／security/UatSeed`、測試 2 檔、Runbook 方案 A 步驟 5、`docs/evidence/pr-d08-uat-seed-gate1.md`；前端、Flyway V1–V6、`application.yml`、`check-release.py`、`ReleaseGuard` 本體、`sca-exceptions.md` 未變動 |
| 不變條件 | 30 日有效期（自首次部署核准日起算）、僅合成資料、正式站零降級、M-02 書面接受、TLS 紅線，均不變；**實際部署仍須另有 `CHAIRMAN-APPROVED b3083c8`（變更單簽核欄 H）** |

#### 0.0.2 D-2 合成資料筆數說明（更新後現行版本）

QA 原文 §5 D-2（下方逐字稿）所述「UAT 種子僅 `UatCatalogRunner` 之 1 分類＋1 餐點」為 `357e018` 當時狀態，**自本紀錄起以下列現行說明為準**（仍為純合成、僅 UAT、限全新隔離庫）：

| 項 | 現行說明（`c240f9e／b3083c8` 程式碼唯讀核對） |
|---|---|
| 目錄 | **3 分類**（合成燒臘／海味／蔬食）、**12 品項**（名稱皆以「合成」開頭；其中 1 項售完、1 項下架） |
| 供應量 | 每品項 **14 天**合成供應量（上架品項 50；售完／下架為 0） |
| 一般訂單 | **200 筆**，輪替涵蓋 `OrderStatus` 各狀態；合成顧客名「合成顧客N」、虛構測試手機序列 `09000000xx` |
| 團訂 | **20 筆**，輪替涵蓋 `GroupOrderStatus` 各狀態 |
| 啟用條件 | `@UatSeed`：`@Profile("uat")`＋`UAT_PAAS_ENABLED` 與 `UAT_SEED_ENABLED` 皆為 `true`＋`ReleaseGuard.isUat`；須有啟用中 OWNER |
| 冪等 | 已有分類、品項、一般訂單或團訂即**整批跳過**（含舊版單品目錄，不補灌、不清庫；QA LOW-01） |
| 限制 | 不開店、不啟用付款、不發通知；價格、付款代碼與時段皆為測試占位；**嚴禁真實資料與正式備份匯入** |
| 證據 | `docs/evidence/pr-d08-uat-seed-gate1.md`：分類／品項 3／12、一般訂單 200（8 種狀態）、團訂 20（9 種狀態）、通知 0；重啟兩次摘要一致 |

### 0.0.3 綁定 Head 更新紀錄（CHAIRMAN-APPROVED，董事長 2026-12-14 專案倉 PR #48／#49）

| 欄位 | 內容 |
|---|---|
| 簽核紀錄 | **CHAIRMAN-APPROVED `4983e49255fdc42aceb92e9a108156ee4cbe8a82`**（董事長 2026-12-14 10:52，Asia/Taipei；`xk2022/xk-app-yupinyuan-ordering` PR #48、#49 留言）：核准本例外綁定 Head 由舊版改綁涵蓋 `b9bc5d1`／`4983e49` |
| 前次綁定 | `c240f9e68f26477ec7d68afa6e7b364d964f28c6`（`release/dev`，PR #21 `D-08`，見 §0.0.1；tree `0b3281a735bf92efc26e07186f8dd7081d262397`）→ 由本紀錄取代 |
| 新綁定 Head（涵蓋） | `xk2022/xk-app-yupinyuan-ordering` `release/dev` **`b9bc5d17334694594b42cc454012cbebb2731e23`**；`release/sit` **`4983e49255fdc42aceb92e9a108156ee4cbe8a82`**；`release/uat` **`1e4b924c345d6de5fe7c9fded183efb682d4009e`** |
| 合併結果說明 | `1e4b924c345d6de5fe7c9fded183efb682d4009e` 為 PR #49（`uat@0d6180a888f7494db08db6da2fa3811b34a9b8cb` ➔ `release/uat`）之標準雙父 merge commit；PR #48、#49 核准留言原文未逐字列出 `1e4b924`，本次依 XK SYSTEM 總經理 2026-12-14 裁示（董事長 12/14 核准之改綁範圍）將其列為涵蓋範圍 |
| 對應部署基線 | `release/uat` **`1e4b924c345d6de5fe7c9fded183efb682d4009e`** |
| 晉升鏈（全 SHA，標準雙父 merge，由總經理推進） | `release/dev@b9bc5d17334694594b42cc454012cbebb2731e23`（PR #45）➔ `sit@c112885394bf9e65ecb1a727e558bc40caf6430d`（PR #46）➔ `release/sit@4983e49255fdc42aceb92e9a108156ee4cbe8a82`（PR #47）➔ `uat@0d6180a888f7494db08db6da2fa3811b34a9b8cb`（PR #48）➔ `release/uat@1e4b924c345d6de5fe7c9fded183efb682d4009e`（PR #49） |
| 內容同一性 | 工程開發部唯讀核對：`b9bc5d1／c112885／4983e49／0d6180a／1e4b924` 之 git tree 皆為 `2bf3bfe3c47ee3f398783b3a7488fbe1c10e4793`（內容相同，僅 merge 拓撲不同） |
| `c240f9e..1e4b924` 差異 | 32 檔、+11,147／−45；Flyway 遷移檔未變動；涵蓋期間各次晉升之中間改綁未另於本檔留存紀錄，本紀錄以前次留存之 `c240f9e` 為前次綁定 |
| 不變條件 | 30 日有效期（自首次部署核准日起算）、僅合成資料、正式站零降級、M-02 書面接受、TLS 紅線，均不變；實際部署仍須董事長逐次核准 |
| 備註 | 本紀錄僅新增；表頭、§0 其他小節與 QA 草稿原文均未改寫。工程開發部僅作文件核對，未合併、未部署 |

### 0.1 QA 原文 §7 拍板項（E1～E7）紀錄

OPS 僅依總經理轉述之董事長簽核內容記錄；**未逐項明示者標「待確認」，OPS 不代為視同核准**。

| 項 | 內容（摘要） | 簽核狀態（2026-12-13） | 備註 |
|---|---|---|---|
| E1 | 核准本例外、30 日、金鑰輪替 7 日及 UAT 結束時 | **已核准**（`t647s2718` 方案 A） | 30 日自首次部署核准日起算；輪替週期 7 日建議是否採用待確認 |
| E2 | `SCA-EX-001` 控制 #4 於 UAT 公網 Neon 之重新風險接受 | **已核准**（隨本例外；僅 UAT、僅合成資料、正式站不適用） | `docs/security/sca-exceptions.md` 於 b3083c8 仍未更新，建議另提文件 PR（見變更單 §7.2 N-05） |
| E3 | Neon Free 無 pg_hba 檢視／可能無 IP 允許清單、Render Free 無固定出口 IP 之殘餘風險 | 待確認（未逐項轉述） | 列變更單 §10.3 D-01 |
| E4 | UAT 存取限制（Cloudflare Access／來源限制／受邀測試者）與安全標頭責任 | **已拍板**（董事長 2026-12-13 卡片 `t649s2733` 方案 A）：採免費 **Cloudflare Zero Trust Access**，僅限董事長與指定客戶之 Email OTP 登入，並阻擋搜尋引擎索引（`noindex`）；**實際設定仍【待董事長核准後執行】**，名單 Email 不入檔（僅留 Drive／保管庫索引） | 範圍限前台 Workers／後台 Pages；Render API 為 Bearer＋CORS 白名單，不在 Access 範圍（殘餘風險併 E3）；細節見變更單 §10.3 D-02 |
| E5 | **M-02 共桶限流書面接受** | **已核准（書面接受）** | QA 報告以「草稿 E6」稱之，與原文 §7 編號 E5 不一致；以原文 §7 為準 |
| E6 | Neon 實連失敗（萬用 SAN／不支援通道綁定／無法 verify-full）處置：停止或改用其他合規託管，不得放寬 | 待確認（原文即為「停止」之硬紅線，OPS 依此執行） | 另見 D-03（萬用 SAN 口徑） |
| E7 | 是否要求工程部於啟用前補 TLS 1.3 旗標與 Dockerfile 強化（L-01／L-02） | 待確認（未逐項轉述） | 列 D-04 |

### 0.2 生效條件與待填欄（OPS 管控）

| 欄位 | 內容 |
|---|---|
| 生效條件 | ① 首次部署另有董事長核准（`CHAIRMAN-APPROVED b3083c8` 部署核准，變更單 §1.1-H）；② QA 原文 §6 部署前實證全部完成並由 SECURITY 複核；任一未成立，**不得開公網入口** |
| 生效日（Asia/Taipei） | **（待首次部署核准日填入）** |
| 到期日（生效日＋30 日） | **（待填）**——到期即自動視為失效；延長須重新簽核（QA 報告 L-04：程式無自動到期檢查，須由 OPS 於行事曆設置到期與 T-7 日提醒，並由董事長核准後方可延長） |
| 提前失效條件 | 發現真實資料、Head／旗標邏輯變動、`SCA-EX-001` 觸發升版、任一 TLS 紅線無法達成（QA 原文 §5 D-5 及 §8） |

### 0.3 OPS 生效後作業限制（不得放寬 QA 原文）

1. 部署順序：**先後端（CORS 留空＝不授權跨域）→ 完成 §6 實證 → 才填 `CORS_ALLOWED_ORIGINS` 並建置前後台**。
2. 一律使用 `DEPLOY_STAGE=uat`、`SPRING_PROFILES_ACTIVE=uat`（恰為）、`UAT_PAAS_ENABLED=true`；`APP_MODE=FORMAL` 預檢須失敗。
3. 不得為排障改用真實資料、放寬 `sslmode=verify-full／channelBinding=require／DatabaseHostnameVerifier`、改用 pooler 或信任代理標頭。
4. bootstrap／seed 變數（`BOOTSTRAP_OWNER_*`、`UAT_SEED_ENABLED`）僅首次單實例維護窗口使用，驗證後移除並受控重啟。
5. 簽核紀錄、金鑰、連線字串、帳密一律不入任何 Git 倉；本檔屬資安例外治理紀錄，永久留存總部庫（專案倉不複製正文）。

---

## 簽核欄（OPS 轉錄；QA 原文 §9 空白欄保留於下方原文）

| 角色 | 簽核 | 日期 |
|---|---|---|
| 董事長（陳祿元） | ☑ 核准（`t647s2718` 方案 A；30 日、僅合成資料、正式站零降級、書面接受 M-02）<br>☑ 核准綁定 Head 更新至 `c240f9e`（`t663s2792` 方案 A） | 2026-12-13 |
| XK SYSTEM 總經理（呈報） | 已晉升基線至 `release/uat@fd4d9f7`，其後至 `release/uat@b3083c8` | 2026-12-13 |
| 品保與資安部（起草，未批准） | 原文 Head `357e018`；建議補 `fd4d9f7` tree 同一性確認 | 2026-12-13 |
| 維運商務部（彙整） | 彙整紀錄，未代為簽核 | 2026-12-13 |

---

## QA 草稿原文（逐字，未刪改；以下「草稿／尚未生效」等字句為 QA 起草當時狀態，現行狀態以上方 §0 為準）

# SEC-EX-YPY-UAT-001｜御品園便當 UAT 免費雲端公網資安例外與補償控制書（【草稿｜待董事長核准】）

> **【草稿｜待董事長核准】｜XK 品保與資安部未批准任何中高風險例外**。本文件不構成核准、**尚未生效**，不改變任何 Gate 判定。
> 對應程式 Head：`xk2022/xk-app-yupinyuan-ordering` `release/dev` **`357e0188739f026074096f42e803a274bf0203af`**（含 PR #20 `84d795478b53e3487db51b5f2a8fe550060fce58`：免費雲端 4 項＋MEDIUM-03＋MEDIUM-05）。
> 起草者：XK 品保與資安部（QA_AGENT + SECURITY_AGENT）｜日期：2026-12-13（Asia/Taipei，UTC+8）｜結構比照 Little Me `SEC-EX-LM-UAT-001`。
> 完整複驗報告：`/tmp/qa-yupinyuan-357e018/gate2-reverify-357e018-report.md`。若 Head 變動（含再修補 PR），本草稿須重新對照新 SHA 複驗後重簽。

## 1. 例外編號、範圍、有效期與正式站零降級

| 欄位 | 內容 |
|---|---|
| 例外編號 | **SEC-EX-YPY-UAT-001**（御品園便當 UAT 免費雲端：DB 公網連線、入口代理與跨域白名單例外） |
| 關聯既有例外 | **`SCA-EX-001`**（pgJDBC 42.7.15 內嵌 `com.ongres.scram` 3.2，`GHSA-p9jg-fcr6-3mhf／CVE-2026-53712` HIGH；董事長 2026-12-12 17:39 卡片 `t504s2051` 核准）。其**補償控制 #4「資料庫僅在私有網段或同機連線，不暴露公網」於本 UAT 公網 Neon 路徑不成立**，須本例外一併重新風險接受（見 `3） |
| 申請範圍 | 僅御品園便當（`XKS-2026-0003`）**UAT 環境**：Cloudflare Workers（前台 `frontend/storefront`）＋Cloudflare Pages（後台 `frontend/admin`）＋Render Free（後端，`infrastructure/Dockerfile.render`，UID 10001）＋Neon Free（PostgreSQL 17.x 隔離庫，**僅直連端點**） |
| 實際程式旗標（已於 `357e018` 實測） | `UAT_PAAS_ENABLED`（預設未設＝false）；`UAT_SEED_ENABLED`（預設 false，且須搭配 PAAS）；`BOOTSTRAP_OWNER_ENABLED`（預設 false）；`CORS_ALLOWED_ORIGINS`（預設空＝不授權跨域）；`TRUSTED_GATEWAY_CIDRS`（PaaS 預設空字串＝不信任任何代理）；`TRUSTED_CLIENT_IP_HEADER`（`X-Real-IP`／`CF-Connecting-IP` 二選一）；`SERVER_ADDRESS=0.0.0.0`（僅 PAAS＋UAT 允許）；固定 `server.forward-headers-strategy=none` |
| 環境限定條件（全部成立始適用） | ① `DEPLOY_STAGE=uat`；② `SPRING_PROFILES_ACTIVE` **恰為** `uat`（混合 profile 即拒）；③ `APP_MODE` 為 `uat` 或未設；④ `UAT_PAAS_ENABLED=true`；⑤ DB 為 UAT 專屬 Neon 專案之 `ep-*.neon.tech` **直連**主機（禁 `-pooler.`）、port 5432；⑥ 僅合成資料 |
| Fail-Closed（已於 `357e018` jar 實跑） | **正式／prod／FORMAL／混合 profile／缺 UAT 授權 → 啟動拒絕**（ReleaseGuard，於建立 DataSource、Flyway、任何 Runner 之前）。實測 21 例全 `exit=1`：`prod＋PAAS旗標`、`APP_MODE=FORMAL／prod`、`DEPLOY_STAGE=FORMAL`、`profile uat,prod`、`prod＋CORS／SEED／bootstrap／XK_DEMO_SEED`、`sslmode=require／disable／channelBinding=prefer／flyway url 覆寫`、`pooler／port 6543／bind 127.0.0.1／forward-headers native／非 Neon 公網主機`、`無 PAAS 旗標＋Neon 主機`。證據：報告 `5.2、`logs/guard-probe.log`。**白名單式判斷（僅 uat 放行），非「偵測 FORMAL 才拒」** |
| 起始 | 董事長書面核准（簽署紀錄須含 Head `357e0188739f026074096f42e803a274bf0203af` 或其後經複驗之新 SHA）＋ `5 部署前實證全部完成 |
| 有效期 | 自生效日起 **30 日**或 **UAT 驗收結案日**，以先到者為準（建議值，由董事長核定）；**到期自動失效**（核准書自載到期日，逾期不得沿用）。⚠️ **程式內無自動到期硬檢查（報告 L-04）**：實務到期＝撤除 `UAT_PAAS_ENABLED` 等旗標並回收雲端資源，須以行事曆＋雙人覆核執行，不得默示展延 |
| 提前失效／回收條件（任一觸發即失效） | ① 任何真實個資、真實訂單、真實金流或華威／遠雄資料進入 UAT；② 任一 TLS 紅線（`2）被放寬或實測失敗；③ UAT 切換至正式模式或用於真實交易；④ pgJDBC 釋出含 SCRAM ≥3.2.1／≥3.3 之正式版（`SCA-EX-001` 14 天升版 SLA 觸發；現況 Maven Central `latest=release=42.7.15`）；⑤ 候選 SHA 以外之未審程式碼進入 UAT；⑥ 憑證／連線密鑰疑似外洩；⑦ 需付費方案（任何付費需求即停） |
| 回收作業 | 移除 `UAT_PAAS_ENABLED／UAT_SEED_ENABLED／BOOTSTRAP_OWNER_ENABLED／CORS_ALLOWED_ORIGINS／TRUSTED_GATEWAY_CIDRS／TRUSTED_CLIENT_IP_HEADER` → 停流並刪除／停用 Neon UAT 資料庫與角色 → 撤銷 UAT 金鑰（JWT 私鑰依 runbook OPS-JWT-01 銷毀、PII 金鑰、DB 密碼）→ 清除 Cloudflare／Render 之 UAT 機密 → SECURITY 留存去識別化回收證據；回退依 `docs/deployment-runbook.md` 方案 A 第 7 點（**禁止以放寬代理／TLS 排障**） |
| **正式站紅線** | **正式站（FORMAL／prod）零降級、零沿用**：任何例外旗標於正式設定出現即**硬拒絕啟動**（上列實測）；正式站不得引用本例外任何條款；正式站維持原 Compose 私網流程、`SCA-EX-001` 控制 #4（私網）原樣；**正式上線前本例外須全面撤銷**並移除全部例外旗標與 CORS／代理清單。`Dockerfile.render` ENTRYPOINT 另設映像層雙重防線：非 `DEPLOY_STAGE=uat＋`SPRING_PROFILES_ACTIVE=uat＋`UAT_PAAS_ENABLED=true` 即 `exit 1`（實測 10 例） |

## 2. DB TLS 不可退讓紅線（Neon Free 亦須全部滿足，缺一即停止，不得降級）

| # | 紅線 | 程式依據（`357e018`） | 本次複驗結果 | 啟用前仍須 |
|---|---|---|---|---|
| R1 | `sslmode=verify-full` | `application.yml:6`；`ReleaseGuard.java:31-34` 要求 URL **完全等於**固定範本 | ✅ `require／disable／verify-ca 型覆寫`→ 啟動拒絕（N10、N11） | — |
| R2 | `channelBinding=require`（SCRAM-SHA-256-PLUS） | 同上 | ✅ `prefer` 覆寫→拒（N12） | **Neon 直連端點實連驗證**；經 pooler 無法通道綁定→**不得降級**，改直連或停止 |
| R3 | 伺服器端僅接受 TLS（拒明文） | runbook 步驟 1 | ⏳ Neon 託管 `pg_hba` 本部門無法檢視 | 以「明文連線被拒」實測留證，否則列殘餘風險（E3） |
| R4 | 認證 `SCRAM-SHA-256` | runbook 步驟 1 | ✅ 內嵌 PG 17.12 整合測試；Neon 待實連 | 確認 Neon 認證機制 |
| R5 | 伺服器葉憑證限 **RSA／ECDSA**、SHA-2 簽章（**禁 Ed25519**），主機名／SAN 驗證 | `DatabaseHostnameVerifier.java:18-29`（保留 `PGjdbcHostnameVerifier`＋公鑰與簽章演算法白名單） | ✅ `DatabaseHostnameVerifierTest` 6/6 | `openssl s_client` 檢視 Neon 鏈、SAN 含精確主機名、RSA／ECDSA、SHA-2；**僅萬用 SAN 或 Ed25519 即停止，不得放寬** |
| R6 | 禁止回退明文／弱驗證／覆寫 | `ReleaseGuard.java:33-37` 禁 `spring.datasource.hikari.jdbc-url／spring.flyway.url` 與額外參數 | ✅ N10–N12、N18 全拒 | — |
| R7 | PostgreSQL 主版本 17.x | pom 內嵌 17.12；Neon 專案須選 17 | ✅ 本機 17.12 | Neon 專案須為 PG 17.x |
| R8 | CA 信任錨為**絕對路徑可讀檔**，禁停用驗證 | `ReleaseGuard.java:43`（`sslrootcert` 須 `/` 開頭）；Dockerfile ENTRYPOINT `test -r` | ✅ E09／E10 不可讀→ `exit 1` | Render Secret File 掛載且 UID 10001 可讀；否則停止，不得改驗證模式 |
| R9 | 驅動鎖定 42.7.15＋迴歸測試 | `PostgresqlDriverVersionTest` 2/2 | ✅；`maven-metadata` 仍 42.7.15 | 每次 GATE 2 複查 Maven Central |
| R10 | TLS 版本 | **程式未強制 TLS 1.3**（報告 L-01） | ⚠️ 殘餘 | 建議 `JAVA_TOOL_OPTIONS=-Djdk.tls.client.protocols=TLSv1.3`；Neon 實連以 `pg_stat_ssl` 取證 |

**公網例外只放寬**：①DB 位址由私網改為 Neon **直連公網主機**（仍須 `ep-*.neon.tech`、非 pooler、5432）；②Render 容器監聽 `0.0.0.0`。**TLS 驗證、通道綁定、憑證演算法限制本身一律不放寬。**

## 3. `SCA-EX-001` 控制項對照與衝突說明

| `SCA-EX-001` 控制 | 本 UAT 公網路徑 | 結論 |
|---|---|---|
| #1 驅動固定 42.7.15＋迴歸測試 | 不變 | ✅ 成立 |
| #2 正式／晉升環境 `verify-full＋channelBinding=require` | 程式強制（ReleaseGuard） | ✅ 成立（UAT 亦適用） |
| #3 DB 憑證僅 RSA／ECDSA，不用 Ed25519 | Verifier 強制；Neon 鏈待實測 | ✅ 程式成立；⏳ 實證 |
| **#4 資料庫僅在私有網段或同機，不暴露公網** | **公網 Neon 直連＝不成立** | ❌ **衝突 → 本例外請董事長「僅 UAT、僅合成資料、30 日」重新風險接受；正式站不適用** |
| #5 登記於 `docs/security/sca-exceptions.md` | 須於核准後補登本例外（由工程部／總經理執行，本部門不改檔） | ⏳ |

**風險再評估**：CVE-2026-53712 需同時具備「TLS＋PLUS 通道綁定＋Ed25519 類特殊簽章伺服器憑證＋網路中間人位置」；公網路徑使「網路中間人位置」較私網更易達成，但因 ① 程式強制 RSA／ECDSA 葉憑證（Ed25519 直接拒連）② 強制 `verify-full`＋CA 信任錨＋精確主機名 ③ `channelBinding=require`（降級即連線失敗，不靜默）④ UAT 僅合成資料，**殘餘風險評估為低～中，且限 UAT**。

## 4. 補償控制

### 4.1 CORS（`SecurityConfig.java:38-54、59-67`）— 已實測
| # | 控制 | 複驗結果 |
|---|---|---|
| K1 | 僅明列 UAT **精確 HTTPS origin**（前台、後台各一，逗號分隔）；拒路徑／尾斜線／埠／帳密／萬用字元／http；預設空＝不授權；非 UAT 設定值→拒啟動 | ✅ `ReleaseGuardTest`、`UatStartupIntegrationTest.corsOnlyGrantsExactOrigins`、jar 實跑 N06 |
| K2 | 禁 `*`、禁反射 Origin、禁 `pages.dev／workers.dev` 整網域萬用 | ✅ 精確字串比對 |
| K3 | `allowCredentials=false`（Bearer、無 Cookie）；前後台 `fetch` 皆 `credentials:"omit"` | ✅ 回應無 `Access-Control-Allow-Credentials` |
| K4 | 方法 GET／POST／PUT／PATCH／DELETE；標頭僅 `Authorization／Content-Type／Idempotency-Key`；僅 `/api/v1/**` | ✅ |
| K5 | 不改變授權：匿名後台 401、`/api/v1/admin/staff**` 限 OWNER、`anyRequest().denyAll()` | ✅ |

### 4.2 受信代理與限流（MEDIUM-05；`ClientIpResolver`）
| # | 控制 | 複驗結果 |
|---|---|---|
| P1 | 僅直連對端屬 `TRUSTED_GATEWAY_CIDRS` 才讀**單一**白名單標頭（`X-Real-IP／CF-Connecting-IP`）；缺漏／重複／無效→回退 `remoteAddr`；`X-Forwarded-For` 永不讀取 | ✅ 品保探針 31/31 惡意值回退、重複標頭回退 |
| P2 | 空設定＝不信任任何代理（PaaS 預設）；`/0、/00、無前綴、非字面 CIDR`→拒啟動 | ✅ 15 種 CIDR 全拒；⚠️ `/1` 等過寬前綴仍可設定→**OPS 僅填專用窄網段** |
| P3 | 純字面值位元組解析，**零 DNS 查詢**；IPv4 每段 0–255、拒前導零 | ✅ DNS 陷阱探針 0 次查詢（對照組證明陷阱有效） |
| P4 | 實際 Render／Cloudflare 最後一跳 CIDR 與覆寫行為須 OPS 驗證後才填；無法證實→留空並**書面接受共桶限流**（M-02：全部使用者共用 proxy 對端 IP，登入／查單限流與稽核 IP 失真） | ⏳ 未驗證 |
| P5 | 限流為單機記憶體，Render Free 休眠／重啟重置；UAT 接受並記錄 | 殘餘 |

### 4.3 容器與平台（`infrastructure/Dockerfile.render`）
- 多階段建置、JRE 最小面、**非 root（`USER 10001:10001`）**、jar `0444` 唯讀、僅複製白名單 `backend/**`（`.dockerignore` 排除 .env／pem／crt／key）、不內嵌任何 secret／預設憑證；ENTRYPOINT 映像層 fail-closed（見 `1）。
- 建議補強（LOW，不阻擋）：基底映像釘 digest、`HEALTHCHECK`、`JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=…` 與 TLS 1.3 旗標由 Render env 注入；部署前於具 docker 環境執行映像建置＋CVE 掃描（本機無 docker，未實跑）。
- Cloudflare：`wrangler.jsonc` 無 secrets／vars；`global_fetch_strictly_public`；`NEXT_PUBLIC_*／VITE_*` 為**公開值**，禁放機密。**入口補償（L-03）**：Cloudflare 層補 HSTS（`max-age≥31536000`）、CSP（`default-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'self'; connect-src` 僅 UAT API origin）、`X-Content-Type-Options`、`Referrer-Policy`、`X-Frame-Options`；建議以 Cloudflare Access／來源限制保護 UAT 前後台（E4）。

### 4.4 帳號與稽核（MEDIUM-03；已實測）
OWNER 專屬 STAFF 建立／停用（`@PreAuthorize＋URL 規則`雙層）、建立僅得 STAFF 角色（大量賦值無效）、不可停用 OWNER／自己、停用即撤銷全部 Access／Refresh、密碼 12–128 字元含字母數字、重複帳號 409（含大小寫變體與併發）、稽核 `STAFF_CREATED／STAFF_STATUS_CHANGED`（不含密碼／雜湊）。UAT 首位 OWNER 僅在首次單實例維護窗口以 `BOOTSTRAP_OWNER_ENABLED=true` 由保管庫注入，**完成後立即移除變數並重啟**（runbook 方案 A 第 5 點）。

## 5. 合成資料與 Demo 管控
| # | 控制 |
|---|---|
| D-1 | UAT **僅合成測試資料**：嚴禁真實客戶、訂單、地址、電話、Email、金流、銀行帳號、統編、報價金額或華威／遠雄資料進入（含測試人員輸入）；頁面明示 UAT 標示（`NEXT_PUBLIC_STAGE=uat`／`VITE_STAGE=uat`） |
| D-2 | 合成規格：Email `example.test／example.invalid`；手機 `0900-000-00x`；姓名「測試…」；UAT 種子僅 `UatCatalogRunner` 之 1 分類＋1 餐點（「合成測試…」，價格 100，未開店、未建交易）；**嚴禁匯入正式備份**（runbook 已禁） |
| D-3 | 不啟用任何真實付款／外發通知；失敗立即停流 |
| D-4 | DB 密碼、JWT 金鑰（RS256 專用對）、PII 金鑰僅經 Render Secret Files／Secret 環境變數注入，不入 Git／日誌／工單／命令列；Gitleaks 全史＋HEAD 目錄於 `357e018` **0 命中** |
| D-5 | 結束後清除合成資料與截圖，留去識別證據；發現真實資料即觸發 `1 提前失效 |

## 6. 部署前實證（啟用條件；未完成不得開公網入口）
1. **Neon**：PG 17.x 隔離庫、**直連端點**（非 pooler）；`openssl s_client` 驗 SAN 含精確主機名、RSA／ECDSA、SHA-2；jar 實連 `pg_stat_ssl` 顯示 TLS＋SCRAM-PLUS；明文連線被拒實測；最小權限 DB 角色（無 superuser／createrole）；確認 free-tier 額度、關閉付費升級。
2. **Render**：用 `infrastructure/Dockerfile.render` 建置（具 docker 環境先跑映像 CVE 掃描）；Secret Files 掛載 CA／JWT 對，UID 10001 可讀；`python3 infrastructure/check-release.py --paas` exit 0，`APP_MODE=FORMAL` 重測須 exit 1；`/api/v1/public/health` 通；入口關閉至驗證完成。
3. **代理（M-02）**：OPS 逐跳驗證 Render（與 Cloudflare 若採用）轉送行為與專用 CIDR；A／B 交錯登入／查單 429 驗收；偽造標頭無效；無法證實則留空並書面接受共桶限流。
4. **CORS**：前後台白名單 OPTIONS＋實際請求、非白名單 403、匿名後台 401 實測。
5. **標頭／SPA**：Cloudflare 入口 HSTS／CSP 等實測；Pages SPA 深連結瀏覽器驗證。
6. 以上證據由 SECURITY 於部署後複核（作為 UAT 開放前最後閘門），並留去識別化紀錄。

## 7. 需董事長拍板簽核項（本部門僅提出建議，不代為批准）
- **E1**：核准／駁回本例外（`SEC-EX-YPY-UAT-001`、30 日有效期、金鑰輪替建議 7 日及 UAT 結束時）。
- **E2**：`SCA-EX-001` 控制 #4（僅私網）於 UAT 公網 Neon 路徑之**重新風險接受**，明確「僅 UAT、僅合成資料、正式站不適用」。
- **E3**：Neon Free 無法檢視 `pg_hba`、可能無 IP 允許清單、Render Free 無固定出口 IP 之殘餘風險是否接受。
- **E4**：UAT 存取限制（Cloudflare Access／來源限制／僅邀請測試者）與入口安全標頭責任歸屬。
- **E5**：M-02——最後一跳 CIDR 無法證實時，是否書面接受 UAT 共桶限流與稽核 IP 失真。
- **E6**：Neon 實連失敗（萬用 SAN／不支援通道綁定／無法 verify-full）時之處置：**停止或改用其他符合紅線之合成託管，不得放寬驗證**。
- **E7**：是否要求工程部於啟用前補 TLS 1.3 旗標與 Dockerfile 強化（L-01／L-02）。

## 8. 審批與退場紅線
1. **品保與資安部嚴禁自行批准中高風險例外**；本文件僅為草稿。
2. 本草稿連同 `release/dev@357e018` GATE 2 複驗結論，由 XK SYSTEM 總經理呈董事長簽署後方可生效；進 `uat／release/uat／main／release/prod` 另須董事長核准。
3. 生效後 Head 變動、旗標邏輯變動、或 `SCA-EX-001` 觸發升版，須重新複驗並重簽。
4. **正式上線前全面撤銷本例外**；撤銷須留證並回報總經理。
5. 本部門未改碼、未合併、未部署、未留言、未對外寄送、未使用 Codex。

## 9. 簽核欄（空白，待董事長）
| 角色 | 簽核 | 日期 |
|---|---|---|
| 董事長 | ☐ 核准　☐ 駁回　☐ 附條件核准 | |
| XK SYSTEM 總經理（呈報） | | |
| 品保與資安部（起草，未批准） | 【草稿｜待董事長核准】Head `357e018` | 2026-12-13 |
