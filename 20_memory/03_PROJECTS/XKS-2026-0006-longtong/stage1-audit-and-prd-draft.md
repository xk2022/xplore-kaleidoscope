---
title: Stage 1 完整盤點與結構化 PRD 初稿 — 隆通（貨運系統線＋官網線）
project: XKS-2026-0006-longtong (XKS-2026-0006)
doc_id: S1-3
status: draft
spec_status: DRAFT（未凍結）
version: v0.1
created_at: 2026-12-12
work_order: XKS-2026-0006 Stage 1（總經理 2026-12-12 交辦 SALES_AGENT）
location: xplore-kaleidoscope/20_memory/03_PROJECTS/XKS-2026-0006-longtong/
visibility: internal
---

# Stage 1 完整盤點與結構化 PRD 初稿 — 隆通（貨運系統線＋官網線）（XKS-2026-0006）

> 【草稿】【內部文件｜嚴禁對外寄送】【待董事長核准後執行】
> **規格狀態：`DRAFT`（初稿待審）**。本檔**不宣告凍結**；凍結須依序取得第五節 `ARCHITECT_AGENT` 技術可行性簽核與 XK SYSTEM 總經理（GM）凍結確認，凍結後變更一律走 Change Request（CR）。

- **工單／專案**：`XKS-2026-0006` ／ `XKS-2026-0006-longtong`（是否另配 `PROJ-` 編號 `[待董事長確認]`）
- **來源**：董事長 2026-12-12 裁示隆通「從頭執行 Stage 1（Discovery & PRD）」，由 XK SYSTEM 總經理正式交辦 SALES_AGENT 主責。
- **依據**：`company-brain-docs`（`02_ORGANIZATION/prompts/SALES_AGENT.md`、`03_SKILLS/sales_marketing/discovery_and_prd.md`、`website_audit.md`、`07_TEMPLATES/PROJECT_BRIEF_AND_PRD.md`、`00_CHARTER/SECURITY_AND_PRIVACY.md`）；`xplore-kaleidoscope` 立項文件（`XKS-2026-0006.yaml`、`project-initiation-assessment.md`、`reconciliation-and-security-checklist.md`）；三倉唯讀盤點（`xk-app-logistics` `dev` @ `863ab60`、`xk-delivery-longtong` `main` @ `5a72af0`、`xk-lp-longtong-logistics` `main` @ `a9cbb6f`）。結構範本：`PROJ-2026-002-little-me`、`PROJ-2026-003-yupinyuan-bento` Stage 1。
- **同批文件**：`stage1-intake-6plus3-form.md`（S1-1）、`stage1-website-audit-report.md`（S1-2）。
- **角色**：主責 `SALES_AGENT`；技術可行性簽核 `ARCHITECT_AGENT`（第五節）；凍結 `GM`；最終核准董事長陳祿元。
- **版本／日期**：v0.1｜2026-12-12（Asia/Taipei）
- **資料誠實聲明**：**尚未取得客戶親填 6+3 表單、尚未進行正式需求訪談**。本檔只以倉庫事實與已入庫立項文件為準；無實據者一律標 `[待客戶提供]`／`[待董事長確認]`，不臆測。
- **方案 B 紅線自檢**：僅含公開商號／公司名稱與合成資料範例；**無**自然人姓名（客戶端）、電話、Email、地址、統編、身分證號、銀行帳號、帳密、憑證、Token；**無**報價、單價、毛利、合約金額、付款條件或交期承諾；無華威／遠雄資料。

---

## 一、完整盤點摘要與專案目標

### 1.1 盤點摘要

| 面向 | 貨運系統線 | 官網線 |
| :-- | :-- | :-- |
| 客戶名稱（公開） | 隆通貨運（正式全名 `[待官方登記查核]`） | 隆通物流實業社 |
| 主倉 | `xk2022/xk-app-logistics`（private；R7 已套用） | `xk2022/xk-lp-longtong-logistics`（private；R7 已套用） |
| 輔助倉 | `xk2022/xk-delivery-longtong`（商務／治理／驗收文件；不含原始碼） | 中央 Showcase Hub 公開快照 |
| 技術棧 | React／TypeScript／Vite、Java 21、Spring Boot 4.1.3（本案例外）、PostgreSQL 17.12、Flyway V1～V18 | Next.js 16 靜態匯出、Tailwind CSS 4 |
| 工程完成度 | UPMS／ADM／CRM／TOM／FMS／TMS 已實作；M4 工程能力已交付；2026-12-09 隆通最小 UAT 切片（PR #40）已併入 `dev`，隔離測試 `PASS_LOCAL` | 一頁式批次需求整理展示頁完成；48 項 Playwright 驗收；無後端 |
| 主要缺口 | 無 UAT 網址與帳號；`NOT L3_PASS`；LG-Q01～Q10 政策未書面核准；兩倉時程基線不一致；CI 綁 `main` | 業務定位待確認；無正式聯絡管道；刻意 `noindex`；登記資料顯示之處置待裁示 |
| 詳細健檢 | `stage1-website-audit-report.md` §4、§5 | 同檔 §2、§3 |

### 1.2 商業背景與核心目標（Project Brief）

**貨運系統線**
- **客戶痛點**（倉庫文件，待訪談簽認）：調度依賴紙本／LINE／Excel 與電話，多貨櫃多段任務派車易衝突、撤改無紀錄，司機進度與證據無法即時核對（`xk-app-logistics` `docs/01_product/prd.md`；`xk-delivery-longtong` `01_commercial/cm-003b-confirmation.md` 之業務描述部分）。
- **核心目標**：以單一貨運公司日常調度為起點，建立「受理→派車派人→司機回報→管理確認→結案」可查詢、可追溯的業務閉環；**本階段首要目標為 12/28 起以純合成資料完成最小路徑 UAT**（見第四節 4.4）。
- **目標使用者**：管理員（ADMIN）、調度員（DISPATCHER）、司機（DRIVER，手機瀏覽器）。
- **服務代碼**：`R02` Java 企業系統（`APP`）。
- **KPI 候選**：建單時間、派工衝突率、準時率、照片完整率、結案時間；**基準與目標 `[待客戶提供]`**。

**官網線**
- **客戶痛點**：`[待客戶提供]`（現有展示頁為 XK 自主規劃）。
- **核心目標**：`[待客戶提供]`；訪談五題（核心目標、多語系、後台頻率、第三方串接、素材準備度）見第六節。
- **目標受眾**：展示頁假設為「品牌營運、通路採購與單批委外之倉儲人員」（LP `README.md`），**待客戶確認**。
- **服務代碼**：`R01` 網站建置（`LP`）。

---

## 二、雙軌分流聲明

| 項目 | 貨運系統線 | 官網線 |
| :-- | :-- | :-- |
| 契約與財務 | 獨立簽約、獨立報價、獨立收款 | 獨立簽約、獨立報價、獨立收款 |
| 金額關係 | **兩線不得互相抵充、合併或共用付款期**（本檔不載任何金額） | 同左 |
| 名稱使用 | 「隆通貨運」／「隆通國際物流有限公司」，正式主體待查核；不得用於官網線 | 「隆通物流實業社」；不得用於系統線；不得引用他案（太陽國際物流）窗口或素材 |
| 交付倉 | `xk-app-logistics`（唯一）；文件 `xk-delivery-longtong` | `xk-lp-longtong-logistics` |
| 分支（XK-DOC-0046） | `APP`：`main`／`dev`／`sit`／`uat`／`release/*` 皆已存在 | `LP`：`main`＋`dev`（`dev` 待補建） |
| 交付節奏 | 優先：12/28 合成資料 UAT 開跑；後續 UAT 簽核、上線依立項評估檔基線 `[待董事長確認]` | 次要：立項評估檔建議零決策窗（2027-02-01～02-19）後開工 `[待董事長確認]` |
| 主責 | DEVELOPER／QA 執行，ARCHITECT 簽核 | SALES 需求、DESIGN／DEVELOPER 執行 |

**依賴關係**
1. **兩線無技術依賴**：官網線不連系統線 API、不共用資料庫；系統線不等待官網線。
2. **共同前置（商務）**：兩線是否同一業主、簽約主體與窗口須先由董事長確認，避免名稱混用。
3. **資源排程**：官網線不得占用 12/28～UAT 簽核期間之系統線工程資源。
4. **未來可選銜接**（Out-of-Scope）：官網「聯絡我們」導向客戶自有管道；不導入系統線登入或客戶入口。

---

## 三、開發範圍界定（Scope Definition — 防 Scope Creep）

### 3.1 貨運系統線

#### 3.1.1 本次包含範圍（In-Scope）
| # | 範圍 | 說明 | 依據 |
| :-: | :-- | :-- | :-- |
| S-IN-01 | 登入與三角色權限 | ADMIN／DISPATCHER／DRIVER；同源 HTTPS、Session／CSRF；首位 ADMIN 互動初始化，無預設帳密 | UPMS |
| S-IN-02 | 字典／參數管理 | ADMIN 維護 `VEHICLE_TYPE` 等字典；未核准參數維持關閉 | ADM |
| S-IN-03 | 客戶主檔 | 客戶自行建立；不承諾批次移轉 | CRM、LG-PRD-001 |
| S-IN-04 | 車輛與司機主檔 | 新增／編輯／狀態；司機綁定 DRIVER 帳號 | FMS |
| S-IN-05 | 訂單草稿→正式受理 | 進口／出口／國內；多項目、多段任務、依賴、版本與重送 | TOM |
| S-IN-06 | 調度派工 | 派車派人、撤改、歷史；正式資格政策未核准前僅隔離合成條件可派 | TMS、2026-12-09 決策 |
| S-IN-07 | 司機手機本人任務與進度回報（不含照片） | 出發→運輸途中→已抵達；不完成、不釋放、不結案 | 同上 |
| S-IN-08 | 隔離合成資料 UAT 環境與一頁 UAT 指南 | `xk_logistics_uat` 隔離庫；Railway 候選（**建立與部署須另核准**） | `docs/10_deployment/railway-uat.md` |
| S-IN-09 | 方案 B 核准政策之後續工作包（UAT 最小路徑之後） | 拖板獨立占用、規則推薦＋人工確認、指定 ADMIN 例外、出發／抵達照片私有儲存、異常補件、ADMIN 確認後釋放、ADMIN 結案 | LG-POL-001～007；**各項於 LG-Q 書面核准後才開放，未核准維持 fail-closed** |

#### 3.1.2 本次不包含範圍（Out-of-Scope — 列為二期或另案）
- 財務／帳務（計費、請款、油單、代收代付）——原方案未含，合約待核對（LG-Q08）。
- 報表／BI——僅評估（LG-Q07），不自動納入。
- 保養維修、里程、駕駛日報、出勤管理、安全點檢完整模組（安全釋放條件依 LG-Q06）。
- 客戶入口、外包／委外轉單、外部貨況通知、多租戶、AI 輔助。
- GPS、OCR、電子發票等第三方串接。
- 舊系統 `xk-truck-platform` 資料遷移與併倉。
- 正式環境（PRD）採購、DNS、公開 STG——須另經董事長核准。
- **12/28 最小路徑內**：照片、拖板、推薦、例外、異常、釋放、結案一律不開放（見 4.4）。

### 3.2 官網線（初判，待客戶訪談確認）

#### 3.2.1 本次包含範圍（In-Scope，基礎方案初判）
- 沿用 `xk-lp-longtong-logistics` 一頁式架構（純前端、靜態匯出）。
- 依訪談結果調整首屏價值主張、服務說明、FAQ 與商號資訊區段（文案由客戶定稿）。
- 加入客戶確認之正式聯絡 CTA（電話／LINE／Email 連結，不建後端收件）與行動端 CTA。
- RWD 375／768／1440 px、全站 HTTPS、基礎 SEO（Title、Description、OG、sitemap）；轉正式網域時開放索引。
- 素材授權後替換 Logo 與實景照片。

#### 3.2.2 本次不包含範圍（Out-of-Scope）
- 真實後端收件、資料庫、CMS、會員、線上付款、報價系統。
- 客製網域設定與代管（立項評估檔列進階方案）。
- 多語系與人工翻譯（`[待客戶提供]` 是否需要）。
- 與貨運系統線之任何資料或帳號串接。

---

## 四、User Flow、核心功能與 12/28 合成資料 UAT 最小路徑

### 4.1 貨運系統線核心 User Flow（Mermaid）

```mermaid
flowchart TD
    subgraph ADMIN[管理員 ADMIN]
        A1[互動初始化首位 ADMIN<br/>首次登入即改密] --> A2[建立 DISPATCHER／DRIVER 帳號<br/>臨時密碼當面交付]
        A2 --> A3[字典 VEHICLE_TYPE<br/>新增並啟用 UAT_SYN_TRUCK]
    end
    subgraph DISP[調度員 DISPATCHER]
        D1[建立合成客戶<br/>UAT-SYN-CUST] --> D2[建立合成司機 UAT-SYN-D1<br/>值班並綁定 DRIVER 帳號]
        D2 --> D3[建立合成車輛 UAT-SYN-001<br/>車種：合成貨車／不選拖板]
        D3 --> D4[訂單工作台：國內運輸草稿<br/>≥1 貨物項目、≥1 任務段]
        D4 --> D5{完整性檢核}
        D5 -- 未通過 --> D4
        D5 -- 通過 --> D6[正式受理<br/>狀態：已受理／待派車]
        D6 --> D7[調度工作台：指派車輛＋司機]
        D7 --> D8{伺服器檢核<br/>UAT-SYN- 司機＋UAT_SYN_TRUCK<br/>隔離環境旗標}
        D8 -- 拒絕 --> D7
    end
    subgraph DRV[司機 DRIVER（手機）]
        V1[本人運輸任務<br/>僅見自己的任務] --> V2[出發回報]
        V2 --> V3[回報運輸途中（不含照片）]
        V3 --> V4[回報已抵達（不含照片）<br/>停在已抵達／待完成]
    end
    A3 --> D1
    D8 -- 通過 SYNTHETIC_TEST_ONLY --> V1
    V4 --> X1([12/28 最小路徑結束])
    V4 -. 後續工作包（LG-Q 核准後） .-> L1[照片／異常補件]
    L1 -.-> L2[ADMIN 管理確認後釋放人車板]
    L2 -.-> L3([ADMIN 結案])
```

### 4.2 官網線 User Flow（Mermaid，現況＋初判改版）

```mermaid
flowchart TD
    Visit[訪客進入一頁式網站] --> Hero[首屏：價值主張]
    Hero --> Example[看一份分箱範例]
    Hero --> Form[建立批次需求單]
    Example --> Form
    Form --> Validate{欄位驗證}
    Validate -- 錯誤 --> Form
    Validate -- 通過 --> Summary[產生可複製摘要<br/>「已整理，尚未送達」]
    Summary --> Copy[複製摘要]
    Copy --> CTA{正式聯絡管道已確認？}
    CTA -- 否（現況） --> End1([流程止於複製，無送出])
    CTA -- 是（改版初判） --> Contact[電話／LINE／Email CTA<br/>帶著摘要聯絡]
    Contact --> End2([業務確認收件後才認列詢價])
```

### 4.3 核心功能與資料欄位規格（12/28 最小路徑所需，合成資料）

> 欄位定義以 `xk-app-logistics` `docs/05_database/first-slice-fields.csv` 與各模組 OpenAPI 為準；下表為 UAT 操作所需最小欄位。所有值皆為**合成資料**。

| 實體 | 必填欄位（UAT 合成值範例） | 規則 | 管理權限 |
| :-- | :-- | :-- | :-- |
| 帳號 | 帳號名稱（例：`uat-dispatcher-a`）、角色、臨時密碼（**不入 Git**） | 首次登入改密；不得有預設帳密 | ADMIN |
| 車種字典 | 代碼 `UAT_SYN_TRUCK`、名稱「合成貨車」、啟用 | 代碼不可改；否則無法派車 | ADMIN |
| 客戶 | 代碼 `UAT-SYN-CUST`、名稱「合成隆通客戶」 | 聯絡人一律用合成值（例：`測試聯絡人 A`／`0900-000-000`／`demo@example.com`） | ADMIN／DISPATCHER |
| 司機 | 編號 `UAT-SYN-D1`、姓名「測試司機 A」、出勤：值班、綁定 DRIVER 帳號 | 編號須 `UAT-SYN-` 開頭；證照欄位用合成值 | ADMIN／DISPATCHER |
| 車輛 | 車牌 `UAT-SYN-001`、車種「合成貨車」 | 不指派拖板 | ADMIN／DISPATCHER |
| 訂單草稿 | 類型 `LOCAL`（國內）、客戶、≥1 貨物項目（件數）、≥1 任務段（作業類型 `UAT-SYN-HAUL`、起訖名稱與地址用合成值如「合成起點 A／合成地址 A」） | 不設前置任務；版本衝突須重讀 | ADMIN／DISPATCHER |
| 派工 | 任務、車輛、司機 | 伺服器重檢；不符合成條件即拒絕 | DISPATCHER |
| 進度回報 | 出發／運輸途中／已抵達 | 僅本人任務；同一重送識別不重複寫入；DISPATCHER 不能代報 | DRIVER |

**非功能需求**：同源 HTTPS、Secure／HttpOnly Cookie、CSRF；DRIVER 頁手機優先（375 px 起）；API 失敗不得顯示假成功；隔離資料庫名稱 `xk_logistics_uat`；正式資料不得進入該庫。

### 4.4 12/28 合成資料 UAT 最小路徑

**定義**：2026-12-28 起，客戶 UAT 測試人員於**隔離環境、純合成資料**下，以三角色完成「登入→合成主檔→草稿→正式受理→派車派人→司機手機查看本人任務並回報進度（不含照片）」。依據：`xk-app-logistics` `docs/98_decisions/2026-12-09-longtong-min-mvp.md`、`docs/07_ui-ux/longtong-uat-guide.md`；日期屬立項評估檔建議基線 `[待董事長確認]`，**非對外承諾**。12/30 僅作「UAT 第一輪結果報告」。

| 步驟 | 角色 | 操作 | 驗收條件（Pass 標準） | 現況 |
| :-: | :-- | :-- | :-- | :-- |
| U1 | ADMIN | 互動初始化、改密、建立 DISPATCHER／DRIVER 帳號 | 三角色皆能登入；無預設帳密 | 隔離測試通過 |
| U2 | ADMIN | 新增 `UAT_SYN_TRUCK` 車種 | 字典啟用可選 | 隔離測試通過 |
| U3 | DISPATCHER | 建立合成客戶、司機、車輛 | 主檔可查詢、重讀一致 | 隔離測試通過 |
| U4 | DISPATCHER | 建立國內運輸草稿並正式受理 | 狀態顯示「已受理／待派車」；受理後唯讀 | 隔離測試通過 |
| U5 | DISPATCHER | 指派合成車輛與司機 | 合成條件成立才成功；不符代碼被拒絕並有明確訊息 | 隔離測試通過 |
| U6 | DRIVER（手機） | 查看本人任務 | 只看得到自己的任務 | 隔離測試通過 |
| U7 | DRIVER（手機） | 出發→運輸途中→已抵達（不含照片） | 階段停在已抵達；照片／完成／異常筆數為 0；重送不重複 | 隔離測試通過 |
| U8 | 全體 | 於公開 HTTPS UAT 網址實測 U1～U7 | 客戶測試人員可自行開啟並完成 | **未完成（未部署）** |

**前置依賴（12/28 前須完成；未完成即 UAT 不得開跑）**
1. 董事長核准建立 Railway（或其他）隔離 UAT 專案與資料庫；三組測試密碼僅存平台變數／受控 Drive。`[待董事長確認]`
2. 架構部確認 L3 前置：後端完整 verify、E2E、獨立覆核（目前 `NOT L3_PASS`）。
3. 確認 Railway 免費額度與 512 MB 記憶體下可穩定運行（`-Xmx300m` 為設定值，非容量驗收）。
4. 客戶端 UAT 負責人與三名測試人員 `[待客戶提供]`（LG-Q10）。
5. 部署版本固定於 `dev` 已併入之最小切片提交，並經 `sit`／`uat` 分支流程與發布核准（XK-DOC-0046）。
6. UAT 結果紀錄格式（逐步記錄 SHA、環境、預期、實測、驗收人）與客戶簽核檔存放於受控 Drive（簽名檔嚴禁入 Git）。

**明確排除於 12/28 最小路徑**：照片上傳與私有儲存、拖板占用、規則推薦、主管例外、異常補件、ADMIN 釋放、結案、財務、保養、報表、通知、客戶／外包入口、多租戶、AI、備份還原與正式安全驗收。

---

## 五、規格凍結簽核（預留 `ARCHITECT_AGENT` 技術可行性簽核）

> **本節由 `ARCHITECT_AGENT` 填寫，SALES_AGENT 不得代填。目前狀態：初稿待審（DRAFT），尚未凍結。**

### 5.1 待架構部確認事項

| # | 確認事項 | 背景 | 架構部意見 |
| :-: | :-- | :-- | :-- |
| A-01 | 12/28 最小路徑（4.4 U1～U7）於 `dev` @ `863ab60` 之技術可行性與 L3 前置缺口 | `NOT L3_PASS` | ＿＿＿＿ |
| A-02 | Railway 免費方案（2 服務、512 MB、`-Xmx300m`）作為隔離 UAT 之可行性與風險；替代方案 | 未實測 | ＿＿＿＿ |
| A-03 | 合成派工啟用條件（環境旗標＋資料庫名稱）之隔離充分性 | 誤用同名庫風險 | ＿＿＿＿ |
| A-04 | Spring Boot 4.1.3 例外保留至驗收、維運期升 4.2.x 之可行性 | 例外決議編號待確認 | ＿＿＿＿ |
| A-05 | CI 綁 `main` 與 XK-DOC-0046 V9 衝突之處置時機（UAT 前／後） | 發布風險 | ＿＿＿＿ |
| A-06 | S-IN-09 後續工作包（拖板、推薦、例外、照片、釋放、結案）拆卡順序與 LG-Q 依賴 | 政策未核准 | ＿＿＿＿ |
| A-07 | 照片儲存 Provider 與三年保存之容量評估（LG-PRD-003B 情境值） | 非實測 | ＿＿＿＿ |
| A-08 | STG／PRD 主機選型前置（NAS 換密完成前不得列候選） | 資安檢核表 §2.3 | ＿＿＿＿ |
| A-09 | 官網線基礎方案維持純前端靜態匯出之可行性；舊預設網址清理 | 低風險 | ＿＿＿＿ |
| A-10 | 4.3 欄位規格與 `first-slice-fields.csv`／OpenAPI 一致性 | — | ＿＿＿＿ |

### 5.2 簽核欄位

| 簽核項目 | 角色 | 結果 | 日期 | 備註 |
| :-- | :-- | :-- | :-- | :-- |
| 技術可行性確認 | `ARCHITECT_AGENT` | ☐ `PASS`　☐ `PASS（附條件）`　☐ `待補充` | ＿＿＿＿ | ＿＿＿＿ |
| 資安與方案 B 檢核 | `SECURITY_AGENT`／`QA_AGENT` | ☐ `PASS`　☐ `待補充` | ＿＿＿＿ | ＿＿＿＿ |
| GM 規格凍結確認 | XK SYSTEM 總經理（`GM`） | ☐ 已確認凍結（後續新增需求須走 CR）　☐ 退回 | ＿＿＿＿ | GM 不得自審 |
| 董事長核准 | 董事長陳祿元 | ☐ 核准　☐ 退回 | ＿＿＿＿ | 【待董事長核准後執行】 |

---

## 六、待確認清單（不臆測）

### 6.1 `[待董事長確認]`
1. 系統線簽約主體全名（三名稱官方登記查核）與兩線是否同一業主。
2. 2025 舊約處置、已收款認列（本檔不列金額）。
3. 雙線窗口指派（個資僅存受控 Drive）。
4. 隔離 UAT 環境（Railway 或替代）建立與部署核准、測試帳號核發方式。
5. 立項評估檔時程基線（12/28 起各里程碑）之確認。
6. 官網展示頁與 LP 倉內登記資料、他案資料之去識別化處置（健檢報告 §6 R-01、R-02）。
7. `xk-delivery-longtong` 商業條件文件是否移回總部庫（R-03）；該倉 R7 對齊。
8. Spring Boot 4.1.3 例外決議編號；是否另配 `PROJ-` 編號。

### 6.2 `[待客戶提供]`（**經董事長核准後方可聯繫客戶**）
1. 客戶 UAT 負責人與三角色測試人員。
2. LG-Q01～Q10 書面核准（駕照適格、推薦權重、例外白名單與核准人、照片格式／保存／刪除、安全確認與異常責任、報表需求、主機與 RPO/RTO）。
3. 現況 KPI 基準值與目標值。
4. 正式主檔由客戶自建之時程與窗口。
5. 官網線訪談五題：核心目標（形象／詢價／SEO）、多語系、後台更新頻率、第三方串接（LINE、GA4）、素材準備度。
6. 官網線實際承作服務、服務區域、正式聯絡管道、Logo、實景照片與授權、網域。

---

## 七、後續流程與紅線

- **下一步**：GM 覆核本 PR → 安排 `ARCHITECT_AGENT` 第五節審查 → 呈董事長裁示第六節 → 經董事長核准後由 SALES 擬訪談／確認草稿【待董事長核准後執行】→ 客戶答覆後更新 v0.2 → GM 凍結。
- **R2 分流**：PRD 凍結後，技術規格部分依 `XK-DEC-0009` R2 移入 `xk-app-logistics` `docs/`；商務與 6+3 紀錄留總部庫。
- 全程零對外聯繫、零報價、零交期承諾；不使用 Codex；不送華威／遠雄資料。
- Git：僅經工作分支 → PR，標準雙父節點 `--merge`（禁 Squash／Rebase、保留分支），SALES_AGENT 不自行合併 `main`。
