---
title: Stage 1 完整盤點與結構化 PRD 初稿 — 隆通（貨運系統線＋官網線）
project: XKS-2026-0006-longtong (XKS-2026-0006)
doc_id: S1-3
status: draft
spec_status: DRAFT（未凍結）
version: v0.2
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
- **版本／日期**：v0.2｜2026-12-12（Asia/Taipei）；v0.2 為 Stage 1 補齊（跨 8 倉＋雙 Drive 盤點，董事長核准方案 A）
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

### 1.1.1 2022–2026 歷史沿革（v0.2 補齊）

> 本節依 2026-12-12 跨 8 倉 GitHub 與雙 Google Drive 唯讀盤點整理。僅記錄時間與事件，**不列任何金額、收款或付款條件**；含個資之合約、帳務與名冊類檔案未開啟，僅記索引。沿革僅供背景理解，**不構成任何範圍、交期或商務承諾**。

| 時間（台北） | 事件 | 去識別化出處（僅索引，不貼原文、不列金額） |
| :-- | :-- | :-- |
| 2022-01 | 建立系統專案資料夾（公司 Drive「20220101＿隆通國際物流有限公司」） | 公司 Drive 主資料夾；README 資料夾結構說明 |
| 2022-04 | 早期估價紀錄 | personal Drive「XKTruck隆通貨運／隆通貨運」Sheet 分頁「估價202204」；公司 Drive `00_ADMIN/報價/ADMIN_估價單_2022`（未開啟，僅記檔名） |
| 2022-05 | 工研院為「太陽國際貨櫃運輸」撰寫之 TMS 建議書，後與隆通資料夾共用存放（**間接線索，見 D1**） | 公司 Drive `00_ADMIN/報價/`；personal Drive「XKTruck隆通貨運」；`xk-delivery-longtong` `07_references/` LG-REF-001 |
| 2022-11 | 「隆通貨運 CTMS 系統」四階段報價（平台架構→司機回報→帳務→客製化），採月費制；當時客戶期望功能含打卡出勤、單據回傳、GPS、帳務、保養、輪胎耗損等 | personal Drive「XKTruck隆通貨運／隆通貨運」Sheet 分頁「202211報價」 |
| 2023-06 | 工作計畫書 v0.9（委託方記為「隆通國際物流有限公司」）與貨櫃運輸系統規格書、使用者細部規格書；範圍含會員權限、物流貨櫃、帳務會計、資料、客戶、司機；載有資安需求 | 公司 Drive `01_PLAN/工作計畫書＿隆通國際物流有限公司`、`02_DEV/` 規格書類 |
| 2023-08 | 合約備份版次 | 公司 Drive `00_ADMIN/合約/`（含個資，未開啟，僅記版次） |
| 2024-03 | 報價單一份 | 公司 Drive 根層「報價單」（未開啟，僅記檔名） |
| 2024-11～12 | 合約 3 個版次；xkBase 共用模組 | 公司 Drive `00_ADMIN/合約/`（含個資，未開啟）；`_xkBase - 共用模組` |
| 2025-01 | 以 xkBase／xkTruck 重啟；近況紀錄載有客戶「新創公司送會計師事務所協辦中」（**間接線索，見 D1**） | personal Drive 文件「20250106」（含團隊私名與內部試算，不轉錄）；`xkbase-app` |
| 2025-02 | 一年期專案時程規劃 | 公司 Drive `01_PLAN/時程與里程碑/PLAN_專案時程_20250210` |
| 2025-04／07 | 訂單管理規格書（進出口欄位）、車輛管理規格書（車頭／板車多對多綁定、維修禁派） | 公司 Drive `02_DEV/[規格書]訂單管理.docx`、`[規格書]車輛管理.docx` |
| 2025-10 | `xk-truck-platform`（舊軌後端）建立 | `xk2022/xk-truck-platform` |
| 2025-12 | 規劃於 NAS 以 Docker 部署 MVP；**NAS 部署未成**（多週標示未完成，曾規劃 MIS 協助） | 公司 Drive `02_DEV/` 12 月上線計畫、`03_DELIVERY/12月交付` |
| 2026-01 | 上線紀錄建置產物；**舊系統畫面確認包**（UPMS／TOM／FMS 等畫面）；附 **2 份改進提案均未回填**，客戶是否回饋畫面查無紀錄 | 公司 Drive `03_DELIVERY/上線紀錄/20260108/`、`03_DELIVERY/驗收文件/DELIVERY_CRUD畫面確認包_20260109～/` |
| 2026-02 | 2025 舊約交付日（對帳檢核表已列為逾期） | `reconciliation-and-security-checklist.md` §1.2 |
| 2026-10～11 | 新規格倉 `codex-xk-logistic`；ADR-0007 M01 決定全新啟用、舊資料不匯入；**2026-11 改以 `xk-app-logistics` 重建** | `xk2022/codex-xk-logistic`；`xk2022/xk-app-logistics` |
| 2026-11～12 | 2026-11-30 商業交付文件（CM-003／CM-003B）；2026-12-09 隆通最小 UAT 切片併入 `dev`；2026-12-12 正式立案 XKS-2026-0006 | `xk-delivery-longtong`；`xk-app-logistics` `docs/98_decisions/2026-12-09-longtong-min-mvp.md`；`XKS-2026-0006.yaml` |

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
| 名稱使用 | 「隆通貨運」／「隆通國際物流有限公司」，正式主體待查核；不得用於官網線。<br>**D1 補充線索（2026-12-12 擴大盤點新增；皆屬未證實之間接線索，待董事長與官方商工登記確認，絕不臆測）**：(a) **2025 新設公司線索**——2025-01 專案近況紀錄載有客戶「新創公司送會計師事務所協辦中」，系統線簽約公司當時可能尚在設立或協辦中（出處：personal Drive 文件「20250106」，僅記索引）；(b) **太陽國際間接線索之一**——工研院為太陽國際撰寫之 TMS 建議書，同時存放於隆通報價資料夾與 personal Drive「XKTruck隆通貨運」資料夾；(c) **太陽國際間接線索之二**——2025-01 紀錄之系統線客戶端窗口與太陽國際 LP 倉所記 Web66 聯絡人有姓名相同之線索（姓名不入 Git）。上述線索**僅能說明可能存在關係，不能判定簽約主體、設立事實或兩線業主關係**，一律 `[待董事長確認]`。 | 「隆通物流實業社」；不得用於系統線；不得引用他案（太陽國際物流）窗口或素材 |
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

**擴大盤點補列（v0.2，明確排除；如客戶日後提出，須另案評估並走 CR）**

| # | 明確不包含項目 | 說明 | 出處 |
| :-: | :-- | :-- | :-- |
| S-OUT-01 | 打卡出勤 | 2022-11 CTMS 時期客戶期望功能之一，本期不做 | personal Drive「隆通貨運」Sheet（2022 分頁） |
| S-OUT-02 | GPS（含車載定位／回報設備） | 2022 年即規劃由客戶自備設備；本期無任何第三方串接 | 同上；`xk-app-logistics` `docs/01_product/mvp-roadmap.md` |
| S-OUT-03 | 帳務（請款、放款、會計報表） | 同既有「財務／帳務」排除；合約待核對 `[待董事長確認]` | 同上；LG-Q08 |
| S-OUT-04 | 保養 | 2022 年期望功能；本期不做 | 同上 |
| S-OUT-05 | 輪胎耗損（依點對點公里數計算） | 2022 年期望功能；本期不做 | 同上 |
| S-OUT-06 | 客戶端 App／客戶入口（CUSTOMER） | 本期不含客戶入口；客戶入口另列後續階段評估 | `xk-app-logistics` `docs/01_product/mvp-roadmap.md` |
| S-OUT-07 | 舊資料匯入（歷史客戶、訂單、照片） | **`ADR-0007 M01`：全新啟用，舊客戶、訂單、照片不匯入**；正式主檔由客戶自建 | `codex-xk-logistic` `docs/L3_LEGACY_AND_TECHNOLOGY.md`／ADR-0007 |

**角色精簡說明**：舊系統（2025 軌）假資料與權限設定原定義 **5 種角色**：`SYS_ADMIN`、`COMPANY_ADMIN`、`DISPATCH`、`DRIVER`、`CUSTOMER`（出處：公司 Drive `02_DEV/xkTruck 假資料建置`）。新版 `xk-app-logistics` **精簡為 3 種角色**：管理員（ADMIN）、調度員（DISPATCHER）、司機（DRIVER），**不含客戶入口**（CUSTOMER）。角色數量與權限如需調整，須客戶訪談確認 `[待客戶提供]`。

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

## 五、規格凍結簽核（`ARCHITECT_AGENT` 技術可行性簽核）

> **本節由 `ARCHITECT_AGENT` 填寫（2026-12-12，Asia/Taipei），SALES_AGENT 不得代填。目前狀態：ARCHITECT 判定 `PASS（附條件）`；規格仍為 DRAFT，尚待 `SECURITY_AGENT`／`QA_AGENT` 檢核、GM 凍結確認與董事長核准，本節不代表已凍結。**

**審查基準（唯讀核對，未修改任何受檢倉庫）**：PR #73 Head `8806869`（本節填寫前）；`xk-app-logistics` `dev` @ `863ab60`（`backend/pom.xml`、`application.yaml`、`infrastructure/railway/*`、`infrastructure/cloud/*`、`.github/workflows/release-ci.yml`、`UatIsolatedSyntheticGate`、`MvpUatFlowIT`、`docs/09_testing/longtong-mvp-l3-evidence.md`、`docs/10_deployment/railway-uat.md`）；`xk-lp-longtong-logistics` `main` @ `a9cbb6f`；規範 `ARCHITECT_AGENT.md`、`ENGINEERING_STANDARDS.md`、`XK-DOC-0045／0046／0048`、`SECURITY_AND_PRIVACY.md`（`XK-DOC-0023` 方案 B）。**未實機部署、未連線任何資料庫、未執行任何測試**；下列「通過」均指文件與原始碼層級之可行性，不等同 L3／L4。

### 5.1 待架構部確認事項（架構部意見）

| # | 確認事項 | 背景 | 架構部意見 |
| :-: | :-- | :-- | :-- |
| A-01 | 12/28 最小路徑（4.4 U1～U7）於 `dev` @ `863ab60` 之技術可行性與 L3 前置缺口 | `NOT L3_PASS` | **可行（附條件）**。`dev` 已有 UPMS（`AuthController`、`UpmsSecurityConfiguration`）、ADM／CRM／FMS／TOM／TMS 控制器、`tms/driver` 與 `V18__driver_execution.sql`，`UatIsolatedSyntheticGate` 已實作；`MvpUatFlowIT`（真實 HTTPS＋Session＋CSRF＋PostgreSQL 17.12 Testcontainers）涵蓋 U1～U7 之 **API 層**，前端 Vitest 1,250 項通過（`longtong-mvp-l3-evidence.md`）。缺口：①僅 1 支 API 層 IT，**無最小路徑 UI E2E／實體手機驗證**（4.4 之「隔離測試通過」不應解讀為 UI 已驗）；②U8 未部署；③完整 `mvnw verify`、E2E、獨立覆核、備份還原皆未執行；④ADMIN 初始化需互動式 console（`OfflineAccounts`），見 C-04。→ 條件 C-03、C-04。 |
| A-02 | Railway 免費方案（2 服務、512 MB、`-Xmx300m`）作為隔離 UAT 之可行性與風險；替代方案 | 未實測 | **風險：高；可行性：須預演後才能確認**。`start.sh` 設 `-Xms64m -Xmx300m -MaxMetaspaceSize=128m -ReservedCodeCacheSize=64m`，三者上限合計 492 MiB，尚未計入 Tomcat 執行緒堆疊（最多 20 條）、直接記憶體、JVM 原生與同容器 nginx；理論峰值可逾 512 MiB。容器層級 OOM-kill 為 SIGKILL，`-XX:+ExitOnOutOfMemoryError` 無法攔截。另 Session Registry 與登入限流為單 instance 記憶體實作（`backend/README.md`），重啟即全員登出，`numReplicas` 必須維持 1。建議：以 `docker run --memory=512m --memory-swap=512m` 預演最小路徑與重啟，量測穩態 RSS；視結果降 `-Xmx`（約 256m）、加 `-Xss512k`、`-XX:MaxDirectMemorySize`、改 SerialGC、限縮 nginx worker；仍不穩則升級付費規格或改走 repo 已備之 `infrastructure/cloud`（Render＋Neon）。→ 條件 C-02、C-06。 |
| A-03 | 合成派工啟用條件（環境旗標＋資料庫名稱）之隔離充分性 | 誤用同名庫風險 | **對「誤開」足夠，對「蓄意／誤配」不足；UAT 期可接受**。`UatIsolatedSyntheticGate.open()` 需 `xk.uat.synthetic=isolated` **且** `current_database()=xk_logistics_uat`，另限司機編號 `UAT-SYN-` 前綴、車種 `UAT_SYN_TRUCK`、不得有拖板；`DispatchEligibilityPolicy` 預設 fail-closed。弱點：兩因子皆同一操作者可控之組態，且合成性靠命名慣例。建議：①正式／STG／PRD 之部署清單明列禁止設定 `XK_UAT_SYNTHETIC`；②UAT 庫與帳號專用，禁匯入真實客戶資料；③進入正式派工前（S-IN-09 之後）以 profile／建置排除該閘門，並以測試斷言正式 artifact 不含有效合成路徑。→ Stage 3 追蹤 T-04。 |
| A-04 | Spring Boot 4.1.3 例外保留至驗收、維運期升 4.2.x 之可行性 | 例外決議編號待確認 | **PASS（附條件）**。`backend/pom.xml` parent 為 `spring-boot-starter-parent 4.1.3`、`java.version 21`；Boot BOM 管理 JDBC 42.7.14、Flyway 12.4.0、Hibernate 7.4.15（`m1-versions.md`）。與公司標準 4.2.x（2026-12-12 董事長裁示固定）之差距屬同一 4.x 主線之小版本，驗收後升版技術上可行。條件：例外正式決議編號仍 `[待確認]`，須由 GM 於 UAT 前補登，期限限於驗收（UAT 簽核 2027-01-15）；升版須獨立 PR＋全量 `verify`／E2E 回歸，不得混入 UAT 修補。4.1.x 之 OSS 支援終止日本次未查證，列 T-07。→ 條件 C-05。 |
| A-05 | CI 綁 `main` 與 XK-DOC-0046 V9 衝突之處置時機（UAT 前／後） | 發布風險 | **事實更新後：UAT 前不需另修，但須利用現有 release 路徑取得 CI 證據**。`dev` 上之 workflow 已是 `release-ci.yml`（僅 PR→`release/*` 觸發；含 Frontend、Backend verify、Dependency／secret、Compose＋Playwright smoke、Release gate；需 repo 變數 `INFRA002_RELEASE_CI_READY=true`，本次未查證）；`main` 仍是舊 `ci.yml`（綁 `main`）。故「CI 仍綁 main」僅對 `main` 成立，待 `dev`→`main` 或 PR #37 處理。另 `sit`／`uat`／`release/*` 目前皆停在 `8815751`（= `main`），尚未晉升 `dev` 之 30 個提交；PR→`dev`／`sit`／`uat` 無自動檢核。→ 條件 C-03。 |
| A-06 | S-IN-09 後續工作包（拖板、推薦、例外、照片、釋放、結案）拆卡順序與 LG-Q 依賴 | 政策未核准 | **PASS（建議順序，不代拆卡）**。DB 與引擎骨架已在（`V11` evidence、`V12` exceptions、`V13` completion、`V14` closure、`V15` approval engine）；`DispatchEligibilityPolicy`、`UnavailableDriverPhotoStorage` 均 fail-closed，符合「未核准維持關閉」。建議依賴順序：LG-POL-001～003（拖板占用→規則推薦→主管例外）→ LG-POL-004（照片，依賴 A-07 儲存定案）→ LG-POL-005～007（異常補件→ADMIN 確認釋放→結案）；每項須以 LG-Q 書面核准為開工閘門，由 DEVELOPER_AGENT 依 Stage 3 規格書拆卡。 |
| A-07 | 照片儲存 Provider 與三年保存之容量評估（LG-PRD-003B 情境值） | 非實測 | **待 Stage 3 定案（不阻斷 12/28）**。目前無任何儲存 Provider（`UnavailableDriverPhotoStorage`）。容器本機檔案不得視為持久儲存；須選私有物件儲存（私有 bucket、傳輸與靜態加密、短效簽名連結、保存／刪除政策）並以實測容量／成本校正情境值後才可開放 LG-POL-004。→ T-03。 |
| A-08 | STG／PRD 主機選型前置（NAS 換密完成前不得列候選） | 資安檢核表 §2.3 | **同意前置條件；本次不列任何 STG／PRD 候選**。依 `app-deployment-standard`，STG 須為符合商業用途條款之平台或獨立容器、PRD 為 VPS Docker／受管 DB；選型須同時以 DB TLS 基準（`verify-full`＋`channelBinding=require`＋RSA／ECDSA 憑證）為篩選條件。→ T-03。 |
| A-09 | 官網線基礎方案維持純前端靜態匯出之可行性；舊預設網址清理 | 低風險 | **PASS**。`xk-lp-longtong-logistics`（private，預設分支 `main`）為 Next.js ^16.4.6／React ^19.3.1／Tailwind ^4.3.5，`next.config.ts` 於 `pagesExport` 時 `output: "export"`，`backend/` 僅 `.gitkeep`、無後端，與基礎方案範圍一致；符合 XK-DOC-0045 官網選型（Next.js 靜態匯出）。`LP` 類型依 XK-DOC-0048 §2.1 不適用目錄可於 README 標 N/A。舊預設網址清理與 `dev` 補建屬 DEVELOPER 開工前事項（本次未獨立核對分支列表）。 |
| A-10 | 4.3 欄位規格與 `first-slice-fields.csv`／OpenAPI 一致性 | — | **部分核對，餘列追蹤**。4.3 之合成值（`UAT-SYN-CUST`、`UAT-SYN-D1`、`UAT-SYN-001`、`UAT-SYN-HAUL`、`UAT_SYN_TRUCK`、國內運輸草稿）與 `docs/07_ui-ux/longtong-uat-guide.md`、`MvpUatFlowIT` 及 `UatIsolatedSyntheticGate` 常數一致；`first-slice-fields.csv` 為訂單欄位定義表，本次**未逐欄**比對 OpenAPI，列 T-05。 |

**四項審查重點結論**：①最小路徑**可行（附條件）**；②技術棧／DB TLS：SB 4.1.3 例外可接受，但 **Railway 候選連線為 `sslmode=require`、無 `channelBinding`**，與審查基準不符（C-01）；③512 MiB：**高風險，須預演**（C-02）；④雙軌與規範合規：見 5.4，**PR #73 三份文件合規**。

### 5.2 簽核欄位

| 簽核項目 | 角色 | 結果 | 日期 | 備註 |
| :-- | :-- | :-- | :-- | :-- |
| 技術可行性確認 | `ARCHITECT_AGENT` | ☐ `PASS`　☒ `PASS（附條件）`　☐ `待補充` | 2026-12-12 | 條件見 5.3：**C-01～C-04 為部署／開跑 UAT 之硬性前置**；C-05、C-06 須 GM／董事長裁示；T-01～T-08 於 Stage 3 追蹤。ARCHITECT 非本 PRD 作者，無自審。 |
| 資安與方案 B 檢核 | `SECURITY_AGENT`／`QA_AGENT` | ☐ `PASS`　☐ `待補充` | ＿＿＿＿ | ＿＿＿＿（建議納入 5.4 第 4 點） |
| GM 規格凍結確認 | XK SYSTEM 總經理（`GM`） | ☐ 已確認凍結（後續新增需求須走 CR）　☐ 退回 | ＿＿＿＿ | GM 不得自審 |
| 董事長核准 | 董事長陳祿元 | ☐ 核准　☐ 退回 | ＿＿＿＿ | 【待董事長核准後執行】 |

### 5.3 條件與追蹤事項

**UAT 部署／開跑前條件（未滿足不得部署、不得於 12/28 開跑；部署本身仍須董事長另准）**

| 編號 | 條件 | 依據與說明 |
| :-: | :-- | :-- |
| C-01 | **DB TLS 對齊**：Railway 路徑須達 `sslmode=verify-full`＋`channelBinding=require`、憑證 RSA／ECDSA（禁 Ed25519）、PostgreSQL 17.x | `railway-uat.md`／`railway/environment.example` 範例為 `sslmode=require`（不驗證伺服器憑證）且無 `channelBinding`；`infrastructure/cloud`（Neon）路徑雖鎖 `verify-full`（`verify-environment.sh`）亦無 `channelBinding`。Railway 受管 Postgres 之版本、憑證 CA 與金鑰型別於 repo 無記載。部署前須取得資料庫 CA 並完成 `verify-full` 連線、實測 `channelBinding=require`（SCRAM）、確認憑證金鑰型別與 PG 版本；任一不可達，須書面例外呈董事長或改用可達之平台。 |
| C-02 | **512 MiB 容量預演**：以 512 MiB 限制之容器跑最小路徑＋重啟，記錄穩態 RSS 與峰值，據以調整 JVM 參數 | 見 A-02；調整 `-Xmx` 須有新的容量決策紀錄（`start.sh` 註解已要求）。 |
| C-03 | **L3 前置證據**：①候選版經 `release/*` PR 觸發 `release-ci` 並取得 CI 結果（先確認 `INFRA002_RELEASE_CI_READY`）；②補最小路徑 UI 驗證（至少 DRIVER 375 px 實機或等效瀏覽器 E2E 紀錄）；③獨立覆核（非作者）；④備份／還原與回滾為 UAT 前或明確書面延後 | A-01、A-05；目前僅 `PASS_LOCAL`。 |
| C-04 | **ADMIN 初始化 runbook**：`start.sh` 拒收任何參數，而 `init` 需互動式 console；須事先決定並演練安全做法（不得在已佔用約 300 MiB 堆的 512 MiB 容器內再起第二個 JVM；臨時密碼不入 Git、不入日誌） | `OfflineAccounts`、`start.sh`、`railway-uat.md`「第一次帳號」。 |
| C-05 | **例外登錄（GM）**：補登 Spring Boot 4.1.3 例外正式決議編號與期限（至驗收止） | A-04；立項評估檔仍標 `[待確認]`。 |
| C-06 | **平台合規裁示（董事長）**：Railway 免費方案作為「客戶 UAT 入口」與公司 STG 標準（須符合商業用途條款）之相容性，以及額度與可用性（單 instance、重啟登出）可否接受 | `app-deployment-standard` 已將 Railway 移出 DEMO 預設；2026-12-09 決議僅為本案隔離 UAT 例外；Railway 條款與額度本次**未查證**。 |

**Stage 3 追蹤（《系統架構與資料庫設計規格書》須納入）**

| 編號 | 事項 |
| :-: | :-- |
| T-01 | 套用 `11_templates/stage3-architect-mandatory-architecture-template.md`，載明專案類型 `APP`（`xk-app-logistics`：XK-DOC-0048 八項首層目錄經核對皆已具備）與 `LP`（`xk-lp-longtong-logistics`：不適用項標 N/A），含三張 Mermaid 藍圖、API 契約、DB Schema（V1～V18）；技術規格依 R2 落專案倉 `docs/`，不含報價／毛利／合約。 |
| T-02 | **認證模型偏差登錄**：現為同源 Session＋CSRF（M2 決議 Q02 已採用），非公司預設之 JWT；API 前綴為 `/api/v1`、`/api/v2`，無 `/api/public/**`／`/api/admin/**` 分隔；僅登入有限流（`LoginThrottle`，單 instance 記憶體）。Stage 3 須明文登錄為既核決策與適用邊界（單 instance、無公開 API），多 instance 或正式上線前須改分散式 Session／限流並補全域 Rate Limiting；敏感欄位加密本次未審。 |
| T-03 | 照片私有儲存 Provider、保存／刪除政策與容量實測（A-07）；STG／PRD 主機選型（A-08），NAS 換密完成前不列候選。 |
| T-04 | 合成派工閘門於正式版之排除與測試斷言（A-03）。 |
| T-05 | `first-slice-fields.csv`／OpenAPI 與 4.3 欄位逐欄一致性核對（A-10）。 |
| T-06 | `dev`→`sit`→`uat`→`release/*` 晉升與 `main` 之 `ci.yml` 對齊（PR #37）；兩倉時程基線統一。 |
| T-07 | Spring Boot 4.1.x OSS 支援期查證與升 4.2.x 之回歸計畫（A-04）。 |
| T-08 | 備份還原與 RPO／RTO（LG-Q10）、容量與成本、監控與告警之架構設計。 |

### 5.4 雙軌分流與規範合規檢核（架構部視角）

1. **雙軌分流**：系統線單倉 `xk-app-logistics`、官網線 `xk-lp-longtong-logistics`，兩倉無程式依賴；LP 無後端、無資料庫，與系統線無 API／帳號串接，與第二節聲明一致。
2. **XK-DOC-0046**：`xk-app-logistics` 為 private，`allow_merge_commit=true`、`allow_squash_merge=false`、`allow_rebase_merge=false`、`delete_branch_on_merge=false`（R7 已讀回）；`main`／`dev`／`sit`／`uat`／`release/uat` 皆存在，惟後三者尚未晉升 `dev`（見 A-05）。PR #73 單一工作分支提交，無 Squash／Rebase。
3. **XK-DOC-0048**：`APP` 八項首層目錄（`README.md`、`AGENTS.md`、`.github/workflows/`、`docs/`、`frontend/`、`backend/`、`infrastructure/`、`tests/e2e/`）於 `xk-app-logistics`、`xk-lp-longtong-logistics` 皆具備；LP 之空目錄為 `.gitkeep`。
4. **XK-DOC-0023 方案 B**：PR #73 三份檔案經自動掃描，未見電話、Email（僅 `demo@example.com` 合成值）、地址、統編、身分證、帳密／憑證／Token、報價或合約金額；「華威／遠雄」僅出現在紅線聲明。**範圍外發現（請 GM／SECURITY 裁示，本節不重列內容）**：`20_memory/02_TASKS/active/XKS-2026-0006.yaml`（已在 `main`）含公司統編與報價區間，其檔頭自述與 `SECURITY_AND_PRIVACY.md`「統編嚴禁入 Git」不一致；另 `xk-lp-longtong-logistics` 之既有個資／他案資料風險已列於 S1-2 §6（R-01、R-02）。
5. **禁用 Codex、不對外寄送**：本次審查未使用 Codex，未對外聯繫。

---

## 六、待確認清單（不臆測）

### 6.1 `[待董事長確認]`
1. **D1** 系統線簽約主體全名（三名稱官方登記查核）與兩線是否同一業主。<br>**D1 補充線索（2026-12-12 擴大盤點新增；皆屬未證實之間接線索，待董事長與官方商工登記確認，絕不臆測）**：(a) **2025 新設公司線索**——2025-01 專案近況紀錄載有客戶「新創公司送會計師事務所協辦中」，系統線簽約公司當時可能尚在設立或協辦中（出處：personal Drive 文件「20250106」，僅記索引）；(b) **太陽國際間接線索之一**——工研院為太陽國際撰寫之 TMS 建議書，同時存放於隆通報價資料夾與 personal Drive「XKTruck隆通貨運」資料夾；(c) **太陽國際間接線索之二**——2025-01 紀錄之系統線客戶端窗口與太陽國際 LP 倉所記 Web66 聯絡人有姓名相同之線索（姓名不入 Git）。上述線索**僅能說明可能存在關係，不能判定簽約主體、設立事實或兩線業主關係**，一律 `[待董事長確認]`。
2. **D2** 2025 舊約處置、已收款認列（本檔不列金額）。
3. **D3** 雙線窗口指派（個資僅存受控 Drive）。
4. **D4** 隔離 UAT 環境（Railway 或替代）建立與部署核准、測試帳號核發方式。
5. **D5** 立項評估檔時程基線（12/28 起各里程碑）之確認。
6. **D6** 官網展示頁與 LP 倉內登記資料、他案資料之去識別化處置（健檢報告 §6 R-01、R-02）。
7. **D7** `xk-delivery-longtong` 商業條件文件是否移回總部庫（R-03）；該倉 R7 對齊。
8. **D8** Spring Boot 4.1.3 例外決議編號；是否另配 `PROJ-` 編號。
9. **D9** `[待董事長確認]` 廣海策略軌真實性：`XKS-2026-0007` 提及「隆通專案轉廣海自有產品」之說法是否屬實，以及 NAS 權屬（三方均查無書面）；影響系統線歸屬與智慧財產權歸屬。
10. **D10** `[待董事長確認]` 2025 舊系統倉庫（`xk-truck-platform`／`xkbase-app`）之終止或封存處置；其中 `xkbase-app` 公開倉處置由架構部同步跟進。

### 6.2 `[待客戶提供]`（**經董事長核准後方可聯繫客戶**）
1. 客戶 UAT 負責人與三角色測試人員。
2. LG-Q01～Q10 書面核准（駕照適格、推薦權重、例外白名單與核准人、照片格式／保存／刪除、安全確認與異常責任、報表需求、主機與 RPO/RTO）。
3. 現況 KPI 基準值與目標值。
4. 正式主檔由客戶自建之時程與窗口。
5. 官網線訪談五題：核心目標（形象／詢價／SEO）、多語系、後台更新頻率、第三方串接（LINE、GA4）、素材準備度。
6. 官網線實際承作服務、服務區域、正式聯絡管道、Logo、實景照片與授權、網域。

### 6.3 系統線客戶訪談題（吸收 `cm-003` §5；**經董事長核准後方可聯繫客戶**，草稿【待董事長核准後執行】）

> 來源：`xplore-kaleidoscope` `doc/05_projects/cm-003-logistics-commercial-delivery.md` §5「客戶訪談待確認」。已去除商務／金額相關題目，商務條件一律由 OPS 計算並經董事長核准，本檔不列。

| # | 訪談題 | 對應既有缺口 |
| :-: | :-- | :-- |
| I-01 | 公司與決策者（正式主體與決策窗口；個資僅存受控 Drive） | D1、D3 |
| I-02 | 車隊／司機／調度人數 | 車隊規模（目前僅負責人口述） |
| I-03 | 每日訂單量 | 同上 |
| I-04 | 進口／出口／國內運輸案例 | C2 |
| I-05 | 貨櫃與多段任務依賴 | C2 |
| I-06 | 派車／改派／撤派作業方式 | C2 |
| I-07 | 車種／駕照／載重／工時／檢驗適格條件及例外處理 | C2（LG-Q01～Q03） |
| I-08 | 照片規則、保存與授權 | C2（LG-Q04、Q05） |
| I-09 | 事故及補件責任 | C2（LG-Q06） |
| I-10 | 完成與結案權限 | C2（LG-POL-007） |
| I-11 | 現有 Excel／ERP 使用情形 | C4 |
| I-12 | 既有資料移轉需求（現行決議：ADR-0007 M01 舊資料不匯入，須向客戶確認） | C4 |
| I-13 | 財務需求（僅確認是否有需求；不自動納入範圍） | LG-Q08 |
| I-14 | 網域 | 6+3 §8 |
| I-15 | 期望上線時間（僅記錄客戶期望，**不構成交期承諾**） | D5 |
| I-16 | 維護責任 | Stage 2（OPS） |
| I-17 | 請客戶提供**匿名案例**，並指定業務與安全核准者 | C1、C2 |
| I-18 | 確認原則：不得將工程合成規則當作法規或正式政策 | C2 |

---

## 七、後續流程與紅線

- **下一步**：GM 覆核本 PR → 安排 `ARCHITECT_AGENT` 第五節審查 → 呈董事長裁示第六節 → 經董事長核准後由 SALES 擬訪談／確認草稿【待董事長核准後執行】→ 客戶答覆後更新 v0.2 → GM 凍結。
- **R2 分流**：PRD 凍結後，技術規格部分依 `XK-DEC-0009` R2 移入 `xk-app-logistics` `docs/`；商務與 6+3 紀錄留總部庫。
- 全程零對外聯繫、零報價、零交期承諾；不使用 Codex；不送華威／遠雄資料。
- Git：僅經工作分支 → PR，標準雙父節點 `--merge`（禁 Squash／Rebase、保留分支），SALES_AGENT 不自行合併 `main`。

---

## 修訂紀錄

| 版本 | 日期 | 修訂者 | 內容 |
| :-- | :-- | :-- | :-- |
| v0.1 | 2026-12-12 | SALES_AGENT | Stage 1 初稿 |
| v0.2 | 2026-12-12 | SALES_AGENT | 依董事長核准方案 A 與跨 8 倉＋雙 Drive 盤點補齊：2022–2026 歷史沿革、D1 間接線索、Out-of-Scope 明確補列與角色精簡、吸收 `cm-003` §5 訪談題、新增 D9／D10。規格仍為 DRAFT，未凍結。 |
