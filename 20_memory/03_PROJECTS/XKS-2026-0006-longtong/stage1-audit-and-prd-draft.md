---
title: Stage 1 完整盤點與結構化 PRD 初稿 — 隆通（貨運系統線＋官網線）
project: XKS-2026-0006-longtong (XKS-2026-0006)
doc_id: S1-3
status: draft
spec_status: DRAFT（未凍結）
version: v2.0
created_at: 2026-12-12
updated_at: 2026-12-12
spec_basis: 工研院 2022《[工研院][太陽]系統建置專案建議書》三大塊模組（公司 Drive 檔 ID 191BLdZ83ioKcOESHkj5FdVGbGRsas9nE，唯讀對照，不轉錄金額）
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
- **版本／日期**：v2.0｜2026-12-12（Asia/Taipei）；v2.0 為董事長正式指示之**全配規格三期重整**（本版為後續架構簽核、Stage 2 視覺簡報與維運商務部重新報價之**唯一需求依據**）；v0.2 為 Stage 1 補齊（跨 8 倉＋雙 Drive 盤點，董事長核准方案 A），內容已完整承接。
- **v2.0 規格基準**：公司 Drive《[工研院][太陽]系統建置專案建議書》（2022-05-27，9 頁；檔 ID `191BLdZ83ioKcOESHkj5FdVGbGRsas9nE`）第 2～5 頁之服務應用情境與「三.系統功能」模組清單；對照 `xk-delivery-longtong` `07_references/itri-tms-proposal-2022-analysis.md`（LG-REF-001）。**原檔經費、時程、人員資訊一律不轉錄**。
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
- **目標使用者**：Phase 1～2 為管理員（ADMIN）、調度員（DISPATCHER）、司機（DRIVER，手機瀏覽器）；Phase 3 增加客戶（CUSTOMER）與委外合作夥伴（PARTNER，暫定名稱），並落實帳號資料隔離。
- **v2.0 全配目標**：依工研院 2022 建議書「平台化、智慧化、透明化、行動化、數據化」方向，分三期由最小調度閉環擴充至帳務／報表、客戶與委外協作、GPS 與 OCR；**各期開工皆以前期驗收與書面核准為閘門，本檔不承諾任何交期**。
- **服務代碼**：`R02` Java 企業系統（`APP`）。
- **KPI 候選**：建單時間、派工衝突率、準時率、照片完整率、結案時間；**基準與目標 `[待客戶提供]`**。

**官網線**
- **客戶痛點**：`[待客戶提供]`（現有展示頁為 XK 自主規劃）。
- **核心目標**：`[待客戶提供]`；訪談五題（核心目標、多語系、後台頻率、第三方串接、素材準備度）見第六節。
- **目標受眾**：展示頁假設為「品牌營運、通路採購與單批委外之倉儲人員」（LP `README.md`），**待客戶確認**。
- **服務代碼**：`R01` 網站建置（`LP`）。

### 1.3 v2.0 全配規格範圍聲明

1. **全配基準**：貨運系統線需求以工研院 2022 建議書三大塊為全配基準——**1.0 主平台 14 項**（原檔編號 1.0～1.13，含 1.12 帳務資源管理、1.13 帳務設定兩項客製化功能）、**2.0 客戶與委外合作平台 4 項**（原檔標題「2.0 客戶平台」，第 4 頁情境涵蓋貨主與委外運輸公司）、**3.0 司機行動端 5 項**（原檔標題「3.0 司機 APP」），合計 23 項，逐項見 §3.0。派工單所稱「22 項」與原檔計數差異列 D11。
2. **描述來源誠實聲明**：原檔第 5 頁僅列模組名稱；§3.0 功能描述依原檔第 2～4 頁情境（任務指派與資源調度、應收應付計算、多趟次／加點、績效與獲利貢獻、駕駛日報表、單據影像辨識、油單、代收代付、安全點檢、板架狀態、轉單回覆、貨況與異常通知、帳款核對請款）、2025 舊規格書索引（訂單管理、車輛管理）與 `xk-app-logistics` 現況整理。**凡原檔未載之細部規則一律 `[待客戶訪談確認]`，不臆測**。
3. **適用性**：原檔為太陽國際撰寫（業主關係見 D1），以其模組作為隆通全配基準之適用範圍 `[待董事長確認]`（D12）。
4. **分期原則**：Phase 1＝現行 `xk-app-logistics` 最小調度閉環 MVP（12/28 合成資料 UAT 最小路徑）；Phase 2＝進階調度與簽收＋帳務與報表；Phase 3＝客戶與委外合作平台＋GPS 串接＋OCR／BI 與客製化擴充。後一期以前一期驗收通過為前提。
5. **紅線**：本檔不含報價、單價、毛利、合約金額、付款條件與交期承諾；重新報價由維運商務部（OPS）依本版規格於第 3 波辦理並經董事長核准。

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
| v2.0 雙軌保留 | 全配三期（Phase 1／2／3）僅適用系統線 | 一頁式形象官網（`xk-lp-longtong-logistics`）**維持雙軌並行**：與系統線分開簽約、分開驗收、分開收款、不互相抵充；不納入系統線分期 |

**依賴關係**
1. **兩線無技術依賴**：官網線不連系統線 API、不共用資料庫；系統線不等待官網線。
2. **共同前置（商務）**：兩線是否同一業主、簽約主體與窗口須先由董事長確認，避免名稱混用。
3. **資源排程**：官網線不得占用 12/28～UAT 簽核期間之系統線工程資源。
4. **未來可選銜接**（Out-of-Scope）：官網「聯絡我們」導向客戶自有管道；不導入系統線登入或客戶入口。

---

## 三、開發範圍界定（Scope Definition — 防 Scope Creep）

### 3.0 v2.0 全配三大塊功能規格總表（貨運系統線）

> 角色代碼：ADM＝管理員（ADMIN）、DSP＝調度員（DISPATCHER）、DRV＝司機（DRIVER）、CUS＝客戶（CUSTOMER，Phase 3）、PTN＝委外合作夥伴（PARTNER，Phase 3，暫定名稱）。分期：P1／P2／P3；「P1→P2」表示 P1 基礎、P2 擴充。「現況」欄指 `xk-app-logistics` `dev` @ `863ab60` 之工程現況（v0.1 盤點），非驗收結論。角色權限為初稿，最終權限矩陣 `[待客戶訪談確認]`。

#### 3.0.1 1.0 主平台（14 項）

| 模組編號 | 原檔項目 | 功能描述（v2.0 初稿） | 角色權限 | 分期 | 現況 |
| :-- | :-- | :-- | :-- | :-: | :-- |
| M-1.0 | 1.0 登入 | 帳號密碼登入、首次登入改密、登出、Session 逾時；同源 HTTPS、Session／CSRF；無預設帳密；登入限流 | 全角色 | P1 | UPMS 已實作 |
| M-1.1 | 1.1 基本設定 | 字典（車種 `VEHICLE_TYPE` 等）與系統參數維護；未核准參數維持關閉 | ADM | P1 | ADM 已實作 |
| M-1.2 | 1.2 運輸資源管理 | P1：司機基礎主檔（編號、出勤狀態、綁定 DRIVER 帳號、證照欄位）；P2：拖板（板架）獨立主檔與狀態、自營／委外車隊供應商主檔 | ADM、DSP | P1→P2 | FMS 司機已實作；拖板主檔待擴充 |
| M-1.3 | 1.3 車輛管理 | P1：車輛基礎主檔（車牌、車種、狀態）；P2：車頭／板車多對多綁定與綁定歷程、拖板獨立占用（同時段不得重複占用）、維修中車輛禁派 | ADM、DSP | P1→P2 | FMS 已實作基礎；綁定／占用／禁派依 2025 車輛管理規格書與 LG-POL-001 擴充 |
| M-1.4 | 1.4 客戶資源管理（CRM） | 客戶主檔（客戶自建，不批次移轉）、聯絡人（合成值範例）、狀態 | ADM、DSP | P1 | CRM 已實作 |
| M-1.5 | 1.5 訂單資源管理 | 訂單所需主檔：P1 作業類型、起訖地點；P2 擴充櫃型、場站／碼頭等（細項 `[待客戶訪談確認]`） | ADM、DSP | P1→P2 | TOM 相關字典部分已實作 |
| M-1.6 | 1.6 訂單管理（TOM） | 進口／出口／國內訂單草稿→完整性檢核→正式受理；多項目、多段任務與前置依賴；版本、衝突重讀與重送 | ADM、DSP | P1 | TOM 已實作 |
| M-1.7 | 1.7 調派管理（TMS） | P1：派車派人（伺服器重檢）、隔離合成條件；P2：規則推薦＋人工確認、主管例外、多趟次／加點、撤改與完整歷史、委外轉單（派給 PTN 之前置） | DSP（P2 例外核准：ADM） | P1→P2 | TMS 工程能力已在；正式資格政策 fail-closed |
| M-1.8 | 1.8 報表 | P2：營運報表（訂單量、趟次、準時率）、績效報表（司機／委外）、獲利貢獻報表（以帳務資料計算）；可匯出；P3：進階 BI 獲利分析 | ADM（DSP 限營運） | P2→P3 | 未實作 |
| M-1.9 | 1.9 帳務作業 | 依訂單執行狀態與客戶核准規則計算：應收（服務費、代付）、應付（薪資、委外費）；請款／放款作業與紀錄；油單核銷；系統內計算與匯出，不串外部總帳／銀行（OOS-03） | ADM（財務檢視權限 `[待客戶訪談確認]`） | P2 | 未實作 |
| M-1.10 | 1.10 系統操作紀錄 | P1：沿用既有版本／派工歷史紀錄（實際覆蓋範圍 `[待架構部確認]`）；P2：關鍵異動（主檔、派工、帳務、權限）全面操作稽核與查詢 | ADM | P1→P2 | 部分（版本與歷史） |
| M-1.11 | 1.11 權限與使用者（UPMS） | P1～P2：三角色帳號建立、停用、臨時密碼；P3：擴充至五角色（CUS、PTN）與帳號資料隔離 | ADM | P1→P3 | UPMS 三角色已實作 |
| M-1.12 | 1.12 帳務資源管理（客製化） | 客製化帳務主檔（費率表、科目、請款對象等，細項 `[待客戶訪談確認]`） | ADM | P3 | 未實作 |
| M-1.13 | 1.13 帳務設定（客製化） | 客製化帳務計算規則與參數（計費條件、加點／多趟次計價規則等，不含任何金額於本檔） | ADM | P3 | 未實作 |

#### 3.0.2 2.0 客戶與委外合作平台（4 項）

| 模組編號 | 原檔項目 | 功能描述（v2.0 初稿） | 角色權限 | 分期 | 現況 |
| :-- | :-- | :-- | :-- | :-: | :-- |
| M-2.1 | 2.1 登入 | 客戶／委外獨立帳號登入；帳號由 ADM 開通、停用；僅見本身資料 | CUS、PTN | P3 | 未實作 |
| M-2.2 | 2.2 案件管理 | CUS：託運單建立與管理（送主平台受理）；PTN：委外轉單接收與確認／回覆 | CUS、PTN（受理：DSP） | P3 | 未實作 |
| M-2.3 | 2.3 案件追蹤 | 即時貨況回饋（依司機回報狀態）、異常即時通知（站內通知為基準，外部推播通道 `[待董事長確認]`） | CUS、PTN | P3 | 未實作 |
| M-2.4 | 2.4 帳務管理 | CUS：應付帳款核對；PTN：應收（委外費）核對與請款；依賴 M-1.9 | CUS、PTN（核可：ADM） | P3 | 未實作 |

#### 3.0.3 3.0 司機行動端（5 項）

| 模組編號 | 原檔項目 | 功能描述（v2.0 初稿） | 角色權限 | 分期 | 現況 |
| :-- | :-- | :-- | :-- | :-: | :-- |
| M-3.1 | 3.1 登入 | 手機瀏覽器登入（375 px 起），僅見本人任務；原生 App 上架與否 `[待董事長確認]`（D13） | DRV | P1 | 已實作（RWD） |
| M-3.2 | 3.2 案件執行回報 | P1：本人任務查看、出發／運輸途中／已抵達（不含照片）；P2：任務接受、線上日報表、板架狀態更新、異常回報與補件、ADMIN 確認釋放與結案；P3：委外司機轉單回覆 | DRV（確認／結案：ADM） | P1→P2 | P1 已實作；P2 骨架（V11～V15）fail-closed |
| M-3.3 | 3.3 出勤管理 | 上下班打卡、出勤紀錄查詢、補打卡申請與核准（規則 `[待客戶提供]`）；出勤狀態連動可派狀態 | DRV（核准：ADM／DSP） | P2 | 未實作（目前僅主檔「值班」狀態） |
| M-3.4 | 3.4 GPS 回報 | **GPS 硬體設備由客戶自備**（原檔註明設備須另備）；本系統僅負責訊號／API 介接、位置紀錄與軌跡顯示；廠商與協定 `[待客戶提供]` | DSP、ADM 檢視；CUS 限本身案件貨況（P3） | P3 | 未實作 |
| M-3.5 | 3.5 單據回傳 | P2：單據拍照上傳（私有儲存、短效連結、保存／刪除政策）、油單管理、代收代付紀錄、安全點檢表；P3：影像辨識（OCR）自動存檔，辨識結果經人工覆核 | DRV（覆核：ADM／DSP） | P2→P3 | 未實作（照片儲存 Provider 未核准） |

### 3.1 貨運系統線

#### 3.1.1 Phase 1 包含範圍（In-Scope｜最小調度閉環 MVP，承接 v0.1 基線）

> 對應模組：M-1.0、1.1、1.2（司機）、1.3（車輛基礎）、1.4、1.5（基礎）、1.6、1.7（基礎派工）、1.10（既有紀錄）、1.11（三角色）、3.1、3.2（基礎回報）。**不含照片、帳務、打卡、GPS、外部平台**。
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
| S-IN-09 | 方案 B 核准政策之後續工作包（UAT 最小路徑之後；**v2.0 歸入 Phase 2**，見 3.1.2） | 拖板獨立占用、規則推薦＋人工確認、指定 ADMIN 例外、出發／抵達照片私有儲存、異常補件、ADMIN 確認後釋放、ADMIN 結案 | LG-POL-001～007；**各項於 LG-Q 書面核准後才開放，未核准維持 fail-closed** |

**Phase 1 功能邊界（延後項目）**：照片上傳與私有儲存、拖板占用、車頭／板車綁定、維修禁派、規則推薦、主管例外、多趟次／加點、異常補件、ADMIN 釋放與結案 → Phase 2；帳務、報表、出勤打卡、油單、代收代付、安全點檢 → Phase 2；客戶與委外合作平台、GPS、OCR、進階 BI、客製化帳務 → Phase 3。

**Phase 1 驗收條件**
1. §4.4 U1～U7 於隔離環境、純合成資料逐步通過，U8 於公開 HTTPS UAT 網址由客戶測試人員自行完成。
2. 架構部條件 C-01～C-04 滿足（DB TLS、512 MiB 預演、L3 前置證據、ADMIN 初始化 runbook），並取得 L3 證據（完整 verify、最小路徑 UI E2E 或 375 px 實機紀錄、非作者獨立覆核）。
3. 每步驟紀錄 SHA、環境、預期、實測、驗收人；客戶簽核檔存受控 Drive（不入 Git）。

**Phase 1 假設前提與前置依賴**
1. 董事長核准建立隔離 UAT 環境（D4）與平台合規裁示（C-06）；GM 補登 Spring Boot 4.1.3 例外決議（C-05）。
2. 客戶指派 UAT 負責人與三角色測試人員（LG-Q10）。
3. 部署版本固定於 `dev` 已併入之最小切片，經 `sit`／`uat`／`release/*` 流程（XK-DOC-0046）。
4. 12/28 為立項評估檔建議基線 `[待董事長確認]`，**非對外承諾**。

#### 3.1.2 Phase 2 包含範圍（進階調度與簽收＋帳務與報表）

| # | 範圍 | 說明 | 對應模組 |
| :-: | :-- | :-- | :-- |
| P2-01 | 拖板獨立主檔與占用 | 拖板為獨立資源，同時段不得重複占用；占用衝突由伺服器攔截（LG-POL-001） | M-1.2、M-1.3 |
| P2-02 | 車頭／板車多對多綁定與歷程 | 綁定、解綁、換綁皆留歷程，可查詢任一時點之綁定關係（2025 車輛管理規格書） | M-1.3 |
| P2-03 | 維修中禁派 | 車輛狀態為維修中時派工被拒並有明確訊息 | M-1.3、M-1.7 |
| P2-04 | 規則推薦＋人工確認、主管例外 | 系統依客戶核准規則推薦人車板，由調度員確認；例外須指定 ADMIN 核准（LG-POL-002、003） | M-1.7 |
| P2-05 | 多趟次／加點、撤改與歷史 | 同一任務多趟次與加點領取；撤派、改派留完整歷史 | M-1.7 |
| P2-06 | 單據拍照回傳 | 出發／抵達照片與單據照片上傳至私有物件儲存（傳輸與靜態加密、短效簽名連結、保存／刪除政策）（LG-POL-004） | M-3.5 |
| P2-07 | 任務接受、線上日報表、板架狀態更新 | 司機接受任務、填報日報表、更新板架狀態 | M-3.2 |
| P2-08 | 異常回報、補件與結案 | 異常回報→補件→ADMIN 確認釋放人車板→ADMIN 結案（LG-POL-005～007） | M-3.2 |
| P2-09 | 出勤管理（打卡） | 上下班打卡、補打卡核准、出勤紀錄；出勤狀態連動可派狀態 | M-3.3 |
| P2-10 | 油單管理、代收代付紀錄、安全點檢表 | 司機端登錄與上傳；管理端查核；點檢未完成之處置規則 `[待客戶提供]` | M-3.5 |
| P2-11 | 帳務作業 | 應收服務費與代付、應付薪資與委外費、請款／放款紀錄、油單核銷；系統內計算與匯出 | M-1.9 |
| P2-12 | 報表 | 營運、績效、獲利貢獻報表；明細可勾稽、可匯出 | M-1.8 |
| P2-13 | 系統操作紀錄強化 | 主檔、派工、帳務、權限之關鍵異動全面稽核與查詢 | M-1.10 |
| P2-14 | 訂單資源擴充 | 櫃型、場站／碼頭等主檔（細項 `[待客戶訪談確認]`） | M-1.5 |

**Phase 2 功能邊界**：角色維持三角色；不含客戶／委外帳號、GPS、OCR、進階 BI、客製化帳務資源與設定（→ Phase 3）；帳務不串外部總帳／銀行撥款（OOS-03）；不含保養廠工單與輪胎耗損（OOS-05）。

**Phase 2 驗收條件**（皆以合成資料驗證）
1. 拖板重複占用、維修中車輛派工、未核准例外皆被伺服器拒絕，並有自動化測試斷言。
2. 車頭／板車綁定歷程可回溯任一時點；撤改派工歷史完整可查。
3. 照片與單據僅能經授權短效連結存取，保存／刪除政策依客戶核准規則運作並有測試紀錄。
4. 帳務計算結果與客戶書面核准之帳務規則書內合成範例逐筆一致；報表彙總可勾稽至明細。
5. 出勤、日報、油單、代收代付、點檢表之填報與查核流程，依客戶核准欄位樣式完成端到端驗證。
6. 關鍵異動皆有操作紀錄；L3 證據與獨立覆核同 Phase 1 標準。

**Phase 2 假設前提**
1. Phase 1 驗收通過。
2. 客戶書面核准：帳務規則（應收／應付計算邏輯、請款／放款流程、油單核銷）、油單／安全點檢表／日報表欄位樣式、LG-Q01～Q10、照片保存合規政策（涉個資法，上線前建議專業顧問確認，非法律意見）。
3. 架構部完成照片私有儲存 Provider 選型與容量實測（T-03）、STG／PRD 主機選型（A-08）。
4. 財務檢視權限與職責分工 `[待客戶訪談確認]`。

#### 3.1.3 Phase 3 包含範圍（客戶與委外合作平台＋GPS 串接＋OCR／BI 與客製化擴充）

| # | 範圍 | 說明 | 對應模組 |
| :-: | :-- | :-- | :-- |
| P3-01 | 五角色與帳號隔離 | 新增 CUS、PTN；客戶僅見本身案件與帳款，委外僅見轉給本身之案件與帳款 | M-1.11、M-2.1 |
| P3-02 | 客戶託運單與委外轉單 | 客戶建立託運單送主平台受理；委外接收、確認或回覆轉單 | M-2.2、M-1.7、M-3.2 |
| P3-03 | 案件追蹤與異常通知 | 即時貨況回饋、異常即時通知（站內為基準） | M-2.3 |
| P3-04 | 合作平台帳務管理 | 客戶應付核對、委外應收核對與請款 | M-2.4 |
| P3-05 | GPS 回報串接 | **GPS 硬體設備由客戶自備並提供介接規格**；本系統負責訊號／API 介接、位置紀錄、軌跡顯示 | M-3.4 |
| P3-06 | 單據 OCR 自動存檔 | 影像辨識後自動帶入欄位與存檔，須人工覆核確認後生效 | M-3.5 |
| P3-07 | 進階 BI 獲利分析 | 多維度獲利貢獻與趨勢分析 | M-1.8 |
| P3-08 | 客製化帳務資源管理與帳務設定 | 客製化帳務主檔與計算規則設定 | M-1.12、M-1.13 |

**Phase 3 功能邊界**：不含 GPS 車機硬體採購安裝（OOS-02）、外部總帳／銀行撥款串接（OOS-03）、監理機關 API（OOS-04）；外部推播通道（簡訊、LINE 等）與保養／輪胎模組僅能另案加購 `[待董事長確認]`。

**Phase 3 驗收條件**（皆以合成資料驗證）
1. 帳號隔離負向測試：客戶與委外帳號跨戶查詢、跨案件存取一律被拒，並有自動化測試斷言。
2. 託運單建立→受理→派工／轉單→委外確認→司機回報→客戶查得貨況之端到端流程通過。
3. GPS 以客戶提供之廠商測試介面或模擬訊號完成位置接收與軌跡顯示；訊號中斷時有明確狀態。
4. OCR 辨識結果未經人工覆核不得生效；辨識率依客戶書面核准之容忍度驗證。
5. 合作平台帳務數字與主平台帳務一致可勾稽。

**Phase 3 假設前提**
1. Phase 2 驗收通過（帳務資料為合作平台帳務與 BI 之前提）。
2. 客戶提供 GPS 廠商 API／協定規格與測試帳號（帳號不入 Git）。
3. 客戶書面核准委外／客戶帳號治理規則（開通、停用、可見範圍）、OCR 單據種類、辨識率容忍度與人工覆核責任。
4. 架構部完成多角色資料隔離、GPS 介接與 OCR 服務選型之技術簽核（§5.5）。

#### 3.1.4 永久不包含範圍（Out-of-Scope；與 Phase 2／3 明確區隔）

| # | 永久不包含項目 | 說明 |
| :-: | :-- | :-- |
| OOS-01 | `ADR-0007 M01` 歷史舊資料批次移轉匯入 | 全新啟用；舊客戶、訂單、照片不匯入，正式主檔由客戶自建 |
| OOS-02 | GPS 車機硬體採購與安裝 | 客戶自備；本系統僅於 Phase 3 負責介接與軌跡顯示 |
| OOS-03 | 外部 ERP／會計總帳／銀行金流自動撥款串接 | 帳務止於系統內計算、紀錄與匯出 |
| OOS-04 | 法定駕照／監理機關即時 API 自動檢核 | 駕照適格以客戶書面規則與人工維護資料為準（LG-Q01） |
| OOS-05 | 車輛保養廠工單、輪胎庫存耗損管理 | 除非客戶於 Phase 3 另案加購；Phase 2 僅含維修中禁派 |
| OOS-06 | 官網線之正式開發 | 屬獨立雙軌專案（§3.2），分開簽約、驗收、收款 |
| OOS-07 | 正式環境（PRD）採購、DNS、公開 STG | 須另經董事長核准，不隨任一 Phase 自動納入 |
| OOS-08 | 未列入工研院三大塊之項目：多租戶、AI 輔助、電子發票、外部推播通知供應商串接 | v2.0 不納入，如需要另案評估（D14） |

**v0.2 不做項目（S-OUT-01～07）之 v2.0 處置對照（承接 PR #78，避免自相矛盾）**

| v0.2 編號 | 項目 | v2.0 處置 | 出處（v0.2 盤點） |
| :-: | :-- | :-- | :-- |
| S-OUT-01 | 打卡出勤 | **移入 Phase 2**（P2-09／M-3.3） | personal Drive「隆通貨運」Sheet（2022 分頁） |
| S-OUT-02 | GPS（含車載定位／回報設備） | **軟體介接移入 Phase 3**（P3-05／M-3.4）；**硬體維持永久 Out-of-Scope（OOS-02）** | 同上；`xk-app-logistics` `docs/01_product/mvp-roadmap.md` |
| S-OUT-03 | 帳務（請款、放款、會計報表） | **移入 Phase 2**（P2-11、P2-12）；客製化帳務移入 Phase 3（P3-08）；外部總帳／銀行串接維持 OOS-03 | 同上；LG-Q08 |
| S-OUT-04 | 保養 | Phase 2 僅「維修中禁派」（P2-03）；保養廠工單**維持 OOS-05** | 同上 |
| S-OUT-05 | 輪胎耗損（依點對點公里數計算） | **維持 OOS-05**，除非 Phase 3 另案加購 | 同上 |
| S-OUT-06 | 客戶端 App／客戶入口（CUSTOMER） | **移入 Phase 3**（P3-01～P3-04） | `xk-app-logistics` `docs/01_product/mvp-roadmap.md` |
| S-OUT-07 | 舊資料匯入（歷史客戶、訂單、照片） | **維持 OOS-01（ADR-0007 M01）** | `codex-xk-logistic` `docs/L3_LEGACY_AND_TECHNOLOGY.md`／ADR-0007 |

> v0.1 原 3.1.2 不包含清單（財務／帳務、報表／BI、保養維修／里程／駕駛日報／出勤／安全點檢、客戶入口／外包轉單／外部貨況通知／多租戶／AI、GPS／OCR／電子發票、舊系統遷移、PRD 採購）於 v2.0 之處置：財務／帳務、報表、駕駛日報、出勤、安全點檢移入 Phase 2；客戶入口、外包轉單、貨況通知、GPS 介接、OCR、進階 BI 移入 Phase 3；保養（除維修禁派）、里程計算、多租戶、AI、電子發票、舊系統遷移、PRD 採購維持不包含（OOS-01～08）。**12/28 最小路徑內**照片、拖板、推薦、例外、異常、釋放、結案仍一律不開放（見 4.4）。

**角色規劃說明（v2.0 更新）**：舊系統（2025 軌）假資料與權限設定原定義 **5 種角色**：`SYS_ADMIN`、`COMPANY_ADMIN`、`DISPATCH`、`DRIVER`、`CUSTOMER`（出處：公司 Drive `02_DEV/xkTruck 假資料建置`）。新版 `xk-app-logistics` 於 **Phase 1～Phase 2 精簡為 3 種角色**：管理員（ADMIN）、調度員（DISPATCHER）、司機（DRIVER）；**Phase 3 擴充至 5 種角色**：加入客戶（CUSTOMER）與委外合作夥伴（PARTNER，暫定名稱），並落實帳號資料隔離。角色名稱與權限矩陣 `[待客戶訪談確認]`，資料隔離設計由架構部於 §5.5 簽核。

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

### 4.0 v2.0 全配三期核心 User Flow（Mermaid）

> 實線為 Phase 1；虛線框依分期標示 Phase 2／Phase 3。各期開放以前期驗收與書面核准為前提。

```mermaid
flowchart TD
    subgraph P3C[Phase 3｜客戶與委外合作平台]
        C1[客戶登入<br/>僅見本身案件] --> C2[建立託運單]
        C9[客戶查詢即時貨況<br/>接收異常通知]
        C10[客戶應付核對]
        O1[委外登入<br/>僅見轉給本身之案件] --> O2[接收轉單並確認]
        O3[委外應收核對與請款]
    end
    subgraph MAIN[主平台｜ADMIN／DISPATCHER]
        M1[基本設定／字典<br/>Phase 1] --> M2[客戶、司機、車輛主檔<br/>Phase 1]
        M2 --> M2b[拖板主檔、車頭板車綁定<br/>維修中禁派｜Phase 2]
        M3[訂單草稿 進口／出口／國內<br/>多段任務與依賴｜Phase 1] --> M4{完整性檢核}
        M4 -- 通過 --> M5[正式受理]
        M5 --> M6[派車派人｜Phase 1]
        M6 -. Phase 2 .-> M6b[規則推薦＋人工確認<br/>多趟次／加點、撤改歷史]
        M6 -. Phase 3 .-> M6c[委外轉單]
        M11[ADMIN 確認釋放與結案｜Phase 2]
        M12[帳務作業：應收／應付<br/>請款／放款、油單核銷｜Phase 2]
        M13[報表：營運／績效／獲利貢獻｜Phase 2<br/>進階 BI｜Phase 3]
        M14[客製化帳務資源與設定｜Phase 3]
    end
    subgraph DRV[司機行動端｜DRIVER 手機]
        V0[出勤打卡｜Phase 2] --> V1[查看本人任務｜Phase 1]
        V1 --> V2[出發→運輸途中→已抵達<br/>不含照片｜Phase 1]
        V2 -. Phase 2 .-> V3[單據拍照、日報表、板架狀態<br/>油單、代收代付、安全點檢]
        V3 -. Phase 2 .-> V4[異常回報與補件]
        V3 -. Phase 3 .-> V5[OCR 辨識<br/>人工覆核後存檔]
        G1[GPS 訊號介接與軌跡顯示<br/>硬體由客戶自備｜Phase 3]
    end
    C2 -. Phase 3 .-> M5
    M2 --> M3
    M6 --> V1
    M6c -.-> O2
    O2 -.-> V1
    V2 --> X1([Phase 1：12/28 最小路徑結束])
    V4 -.-> M11
    V3 -.-> M11
    M11 -.-> M12
    M12 -.-> M13
    M14 -.-> M12
    M12 -.-> C10
    M12 -.-> O3
    V2 -.-> C9
    G1 -.-> C9
```

### 4.1 貨運系統線 Phase 1 最小路徑 User Flow（Mermaid，v0.1 基線）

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

**明確排除於 12/28 最小路徑**（v2.0 註：以下除保養、多租戶、AI、正式安全驗收外，已依 §3.1.2／§3.1.3 歸入 Phase 2／Phase 3，並非永久不做）：照片上傳與私有儲存、拖板占用、規則推薦、主管例外、異常補件、ADMIN 釋放、結案、財務、保養、報表、通知、客戶／外包入口、多租戶、AI、備份還原與正式安全驗收。

---

## 五、規格凍結簽核（`ARCHITECT_AGENT` 技術可行性簽核）

> **SALES_AGENT v2.0 編注**：5.1～5.4 為 **v0.1（Phase 1 基線）** 之架構部審查紀錄，**原文完整保留、未作任何修改**；其結論僅適用 Phase 1。v2.0 全配三期規格之技術可行性簽核區塊見 **5.5（待 `ARCHITECT_AGENT` 補齊）**。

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

### 5.5 v2.0 全配三期規格 — 系統架構部技術可行性簽核區塊（ARCHITECT_AGENT 已填寫，2026-12-12）

> **本節由 `ARCHITECT_AGENT` 填寫（2026-12-12，Asia/Taipei），SALES_AGENT 僅預留欄位、未代填。** 審查標的：本檔 §1.3、§3.0、§3.1.1～§3.1.4、§4.0 及 6+3 表單〇之二（v2.0，PR #81 Head `7120f00`）。v2.0 規格仍為 DRAFT；**本節判定不代表已凍結**，尚待 `SECURITY_AGENT`／`QA_AGENT` 獨立覆核、GM 凍結確認與董事長核准。ARCHITECT 非本 PRD 作者，不自審、不自留 PASS 覆核留言。
>
> **整體判定：`PASS（附條件）`**——v2.0 三期分層（Phase 1 → 2 → 3）於架構上可行，且與 `xk-app-logistics` 既有模組邊界、不可變歷史表與冪等命令模式相容；但 Phase 2／3 之可行性建立在 §5.5.8 所列前置閘門（升版與 DB TLS 對齊、認證／隔離模型、儲存與非同步執行環境、客戶書面規則核准）之上，且 **Phase 1 之 C-01～C-06 全數沿用、無一解除**。

**審查基準與誠實聲明**：唯讀核對 `xk-app-logistics` `dev` @ `863ab60`（`backend/pom.xml`、Flyway V1～V18、`UpmsSecurityConfiguration`、`DriverPhotoStorage`／`DriverPhotoValidator`、`ProductionDispatchService`、`TmsMasterDataGuard`、`frontend/`）與 `docs/01_product/mvp-roadmap.md`。**未實機部署、未連線任何資料庫、未執行任何測試**；「可行」指文件與原始碼層級，不等同 L3／L4。PR #80 之 `stage1-arch-legacy-addendum.md`（路徑 `20_memory/03_PROJECTS/XKS-2026-0006-longtong/stage1-arch-legacy-addendum.md`，PR #80 尚未合併）僅以路徑引用（2023 密碼／鎖定規則對照、車頭板車排期評估、Spring Boot 演進脈絡、D4／D8 佐證），本節不重複其內容、不引入跨檔衝突。

**5.5.1 分期技術可行性**

| # | 確認事項 | SALES 提請重點 | 架構部意見 |
| :-: | :-- | :-- | :-- |
| B-01 | Phase 1 與 v0.1 基線一致性 | Phase 1 範圍是否與 5.1～5.4 審查標的一致、條件 C-01～C-06 是否沿用 | **PASS（附條件）**。§3.1.1 之 S-IN-01～S-IN-08 與 §4.4 U1～U7 與 A-01 審查標的一致；v2.0 僅把 v0.1 之 S-IN-09 改歸 Phase 2，不改動 12/28 最小路徑（照片、拖板、推薦、例外、釋放、結案維持 fail-closed）。**C-01～C-06 全數沿用**（DB TLS、512 MiB 預演、L3 前置證據、ADMIN 初始化 runbook、4.1.3 例外決議編號、平台合規裁示），Phase 1 仍為 `NOT L3_PASS`。提醒：`mvp-roadmap.md` 之「v2.0」為產品版本標籤，與本 PRD 文件版本 v2.0 不同義，Stage 3 文件須避免混用。 |
| B-02 | Phase 2 可行性與拆卡順序 | 拖板占用、綁定歷程、維修禁派、推薦／例外、多趟次、照片、日報、出勤、油單、點檢、帳務、報表之依賴順序（承 A-06） | **PASS（附條件；建議順序，不代拆卡）**。建議三個依賴群組：**(A) 資源與派工政策**：P2-01 拖板占用 → P2-02 綁定歷程 → P2-03 維修禁派補強 → P2-04 推薦＋例外 → P2-05 多趟次／加點；**(B) 單據與司機端**：照片儲存 Provider 定案（T-03）→ P2-06 → P2-07、P2-08 → P2-09 出勤、P2-10 油單／代收代付／點檢；**(C) 帳務與報表**：P2-13 操作紀錄強化**須先於或同步於** P2-11 帳務 → P2-12 報表。另建議於 (A)～(C) 之前設一個**非功能前置工作包 W0**（升 Spring Boot 4.2.x、DB TLS 對齊、CI 對齊，見 5.5.4），須以獨立 PR 完成並回歸。每一工作包以 LG-POL／LG-Q 書面核准為開工閘門，未核准維持 fail-closed。 |
| B-03 | Phase 3 可行性 | 合作平台、GPS 介接、OCR、BI、客製化帳務之技術前置 | **PASS（附條件；難度與前置顯著高於 Phase 2）**。須以 Phase 2 驗收（帳務資料為合作帳務與 BI 之基礎）為前提。建議順序：外部身分與資料隔離基礎（5.5.6-①）→ 託運單／委外轉單 → 案件追蹤 → 合作帳務；GPS、OCR、BI、客製化帳務各自為獨立閘門、可並行但互不為前提。外部入口上線前須通過 SECURITY 對隔離設計之簽核與 IDOR 負向測試（G3-01）。 |
| B-04 | 模組與現有程式對應 | §3.0「現況」欄是否正確；M-1.10 既有操作紀錄覆蓋範圍 | **大致正確，須補充 5 點（供 Stage 3 校正，不改 SALES 欄位）**：①**M-1.10**：`upms_audit`（V2）僅記帳號事件（`ACCOUNT_BOOTSTRAP／CREATE／UPDATE／RECOVER`）；其餘為各流程之事件表（`tms_dispatch_event`、`tms_execution_event`、`tms_driver_event`、異常／確認／結案事件，並有「禁止 UPDATE／DELETE」之觸發器）；ADM／CRM／FMS 主檔與字典僅有 `version` 與 `created_by／updated_by`，**無欄位級異動歷程** → 現況應為「部分：帳號稽核＋流程事件；主檔／字典／權限異動歷程未建」。②**M-1.3**：`fms_vehicle` 已有 `MAINTENANCE` 狀態，派工路徑已要求 `AVAILABLE`（`ProductionDispatchService`），且 `TmsMasterDataGuard` 阻擋占用中車輛改狀態，故「維修中禁派」**已有基礎**、Phase 2 重點在補測試與訊息；**拖板目前是車輛主檔的一列（占用表 `position=TRAILER`），尚無獨立主檔、無車頭／板車綁定表**。③**占用**：V9 之 `tms_resource_reservation` 為「現行占用」唯一索引（`released_at IS NULL`），非時段占用，無 `btree_gist`／`EXCLUDE`。④**M-3.1**：RWD 已實作，但前端**無 service worker、無 web manifest**（`frontend/public` 僅圖示），PWA 為新增工作而非現況。⑤**M-3.2／3.5**：V11～V18 已有照片、異常、結案、司機執行之表與 fail-closed 策略；照片驗證僅 PNG／JPEG、單張上限 5 MiB、邊長上限 4096 px、每里程碑 5 張，儲存 Provider 為 `UnavailableDriverPhotoStorage`。 |
| B-05 | 司機端形式 | 手機瀏覽器（RWD／PWA）或原生 App 之技術建議（D13） | **建議：Phase 1 維持 RWD；Phase 2 起以 RWD＋PWA 為預設基準；原生／封裝 App 列為 Phase 3 條件觸發之選配模組**。完整比較與觸發條件見 5.5.7。 |

**5.5.2 資料模型與多角色隔離**

| # | 確認事項 | SALES 提請重點 | 架構部意見 |
| :-: | :-- | :-- | :-- |
| B-06 | 車頭／板車多對多綁定與拖板占用資料模型 | 綁定歷程、時段占用衝突之資料結構與併發控制 | **PASS（附條件；規則待 I-19 與 LG-POL-001 核准）**。見 5.5.5-①：拖板獨立主檔、綁定歷程表以期間型別＋排除約束防重疊（PostgreSQL `EXCLUDE USING gist`，需 `btree_gist`），關閉綁定沿用現行「`released_at` 僅可一次性寫入」之觸發器慣例；若選定之受管 PostgreSQL 不允許該擴充，退路為交易內悲觀鎖＋延遲約束觸發器（與現行 V13／V17 風格一致）。**占用為即時占用或預排時段**由客戶訪談決定，兩者資料模型不同（前者沿用部分唯一索引，後者須時段排除約束）。 |
| B-07 | 帳務資料模型 | 應收／應付、請款／放款、油單核銷與訂單執行狀態之關聯；客製化帳務（M-1.12、1.13）之擴充點 | **PASS（附條件；規則書面核准前不得開工）**。見 5.5.5-⑤：以僅追加（append-only）之分錄表為事實來源，以訂單**結案事實**（`tom_order_closure`）作為計價觸發，避免對進行中資料計價；請款／放款／油單核銷為各自之狀態機＋事件表；M-1.12／1.13 之擴充點為**版本化參數表**（生效期間、版本不可改只可新增），非腳本。 |
| B-08 | 五角色與帳號資料隔離 | CUS／PTN 之資料列層級隔離、負向測試策略；認證模型（現為同源 Session，T-02）是否需調整 | **PASS（附條件；Phase 3 最高風險項）**。現況：`company_scope` 為常數 `SINGLE_COMPANY`（`tms_idempotency`、`tms_driver_command` 含 CHECK）、角色為粗粒度 `hasRole`、`/api/v2/**` 目前 `denyAll`、無資料列層級 scope。須新增組織維度（客戶組織／委外組織）、強制 scope 與縱深防禦，並依 5.5.4 決定外部身分之認證模型。細節見 5.5.6-①，閘門 G3-01～G3-02。 |

**5.5.3 技術風險與前置條件**

| # | 風險領域 | SALES 提請重點 | 架構部意見／前置條件 |
| :-: | :-- | :-- | :-- |
| B-09 | 帳務計算正確性 | 規則引擎或程式化計算、四捨五入與稽核軌跡 | **PASS（附條件）**。Phase 2 採「參數表＋程式化策略」確定性計算，**不引入通用規則引擎或腳本**。金額一律定點十進位（資料庫 `numeric`、程式 `BigDecimal`，禁浮點）；進位模式與進位點（單行或單據）依客戶書面規則；每筆分錄記錄規則版本與輸入快照雜湊，可重算驗證；流程為「計算 → 預覽 → 人工確認 → 過帳」，計算者與核可者職責分離；借貸平衡以延遲約束觸發器強制；驗收以客戶核准之合成範例逐筆比對（PRD Phase 2 驗收 4）。 |
| B-10 | 私有儲存（照片／單據） | Provider 選型、加密、短效連結、保存／刪除、容量成本（承 A-07、T-03） | **PASS（附條件；Provider 於 Stage 3 定案）**。判準：私有 bucket、傳輸與靜態加密、短效簽名連結、保存週期／生命週期規則、S3 相容介面（利於不綁廠商）、區域與商業條款合規、不得公開讀取。現行 `DriverPhotoStorage` 契約（`putOnce` 須持久讀回驗證、不屬資料庫 ACID、無公開 URL、無刪除 API）可保留為寫入端口，**須新增**讀取授權（簽名連結）與保存／刪除政策端口；刪除與不可變歷史之衝突以「物件刪除、保留 metadata 與 SHA-256 墓碑紀錄」處理。細節見 5.5.5-③。 |
| B-11 | GPS 介接 | 廠商 API／協定、回傳頻率、資料量、斷訊處理；**硬體由客戶自備** | **PASS（附條件；規格鎖定前不得估算與開工）**。須先取得書面廠商 API／協定、認證方式、回傳頻率與測試帳號（G3-03）。架構為介面隔離之 Adapter＋非同步寫入＋時序保留／歸檔策略；司機行蹤屬敏感資料，須最小蒐集與告知。邊界：不含硬體採購安裝、不擔保訊號品質、不承擔廠商 API 變更或停用。細節見 5.5.6-②。 |
| B-12 | OCR | 服務選型（雲端或本地）、個資外送風險、辨識率與人工覆核流程 | **PASS（附條件；選型前須 SECURITY 評估個資外送）**。**未經人工覆核不得生效**為硬規則。雲端 OCR 會外送含人名、車牌、地址之影像，須評估資料處理條款（不得用於訓練、區域、保存）、必要時先裁切／遮罩；本地 OCR 須獨立容器，不得與應用容器共用 512 MiB。辨識率以客戶去識別化樣張實測，**不預先承諾準確率**。細節見 5.5.6-③。 |
| B-13 | 報表／BI 效能 | 彙總查詢對交易庫之影響、是否需讀取副本或匯出 | **PASS（附條件）**。Phase 2 以「批次彙總表（或具唯一索引之 Materialized View 並行更新）＋獨立唯讀資料庫角色＋ `statement_timeout`＋非同步匯出」處理，不對 OLTP 直接跑重彙總；Phase 3 BI 以唯讀 schema／檢視或匯出介面提供，**僅當量測顯示報表拖累交易連線池**才升級為讀取副本。資料量級待 I-02、I-03 訪談，無實測前不預設副本。 |
| B-14 | 主機與容量 | Phase 2／3 之 STG／PRD 主機選型與 DB TLS 基準（承 A-08） | **PASS（附條件；選型不在本次簽核，維持 T-03）**。Phase 1 之 Railway 512 MiB 結論（C-02、C-06）**不得外推到 Phase 2／3**：物件儲存、非同步工作者、報表、（Phase 3）GPS 攝入與 OCR 均需獨立容量評估。STG／PRD 候選須同時滿足：商業用途條款、DB TLS（`verify-full`＋`channelBinding=require`＋RSA／ECDSA 憑證，禁 Ed25519）、PostgreSQL 17.x、備份還原與 RPO／RTO（T-08）、可部署非同步工作者與物件儲存、對 `btree_gist`／RLS 之支援；NAS 維持不列候選（D4 之佐證見 PR #80 補遺）；PRD 採購屬 OOS-07，須董事長另准。 |

**5.5.4 技術公版對齊與平滑演進路徑**

| 階段 | 時點 | 技術基線 | 架構部要求 |
| :-- | :-- | :-- | :-- |
| E0 Phase 1 | 12/28 UAT 至驗收止（UAT 簽核基線 2027-01-15，`[待董事長確認]`） | Spring Boot **4.1.3 例外**（Java 21）＋既有 `xk-app-logistics` MVP；同源 Session＋CSRF；單 instance | C-05 補登例外決議編號，期限**僅至驗收止**；期間僅接受 UAT 修補，**不混入升版或新功能**；C-01～C-06 全數沿用。 |
| E1 Phase 2 開工閘門 W0 | 驗收通過後、任何 Phase 2 功能開發前 | 升 **Spring Boot 4.2.x（Java 21 不變）**；**PostgreSQL 17.x**；**DB TLS：`sslmode=verify-full`＋`channelBinding=require`＋RSA／ECDSA 憑證，禁 Ed25519**；CI 與 `main`／`release/*` 流程對齊（T-06） | 以**獨立 PR** 升版並全量 `verify`＋E2E 回歸；複核 Flyway、Hibernate、JDBC 驅動版本與 4.1.x→4.2.x 差異（T-07）；4.1.3 例外於此結束，維護期不得續用。 |
| E2 Phase 2（含維護期） | Phase 2 開發與驗收 | 4.2.x；內部使用者同源 Session＋CSRF 維持；**司機 PWA 同源**，沿用 HttpOnly Cookie，不將憑證存於 localStorage；新增私有物件儲存與非同步工作者 | 補**全域 Rate Limiting**（現僅登入限流、單 instance 記憶體實作）；完成 T-02 認證偏差之正式結論；敏感欄位加密審查（本次未審）；非同步工作以資料庫佇列（`FOR UPDATE SKIP LOCKED`）起步，**不預先引入訊息中介**。 |
| E3 Phase 3 前置 | 外部帳號上線前 | 多 instance 就緒：分散式 Session（建議以 PostgreSQL 為後端之 Session 儲存，避免新增元件）與分散式限流；**外部入口獨立前綴與獨立 `SecurityFilterChain`** | 外部（客戶／委外）入口以專用前綴（建議 `/api/portal/**`，Stage 3 定案）與 `/api/admin/**`（內部）嚴格隔離；公司標準之 `/api/public/**` 僅供**未驗證**之公開端點，不放登入後資料。外部入口採 **BFF／同源 Session＋CSRF**（瀏覽器僅持 HttpOnly Cookie）；**JWT** 僅用於伺服器對伺服器（如 GPS Webhook 之簽章驗證）或日後原生 App 等無法同源之客戶端，且須短效存取權杖＋刷新輪替，兩種機制以各自獨立之過濾鏈並存，不混用。 |

> 前端選型：`frontend/` 現為 React 19.3.1＋Vite；與 XK-DOC-0045 之符合度本次**未逐項核對**，列 T-12。

**5.5.5 Phase 2 架構可行性、資料隔離與效能／容量風險**

1. **拖板獨立占用與車頭／板車綁定（P2-01～P2-03；LG-POL-001 核准為前提）**
   - 資料模型：新增獨立**拖板主檔**（與車輛主檔分離，各自之狀態與字典）；**綁定歷程表**含車頭、拖板、有效期間（期間型別）、操作者、原因；同一車頭、同一拖板於任一時點各至多一筆有效綁定（是否允許一車頭同時掛多板由 I-19 確認）。
   - 防重疊：以排除約束（`EXCLUDE USING gist`，車頭與期間重疊、拖板與期間重疊各一條）作為資料庫層最終防線；應用層另於派工交易內重檢。關閉綁定僅可一次性寫入結束時間，沿用現行 `released_at` 慣例並以觸發器禁止其餘 UPDATE／DELETE。
   - 退路：受管 PostgreSQL 不支援 `btree_gist` 時，改用交易內對資源列的悲觀鎖＋延遲約束觸發器；**Flyway 需有建立擴充之權限，須於選定平台實測（T-10）**。
   - 占用語意：若僅需「執行中不得重複占用」，擴充現有部分唯一索引至拖板即可；若需「預排時段」，改用時段排除約束。
   - 維修中禁派：已有基礎（見 B-04），Phase 2 補拖板維修狀態、自動化測試與明確訊息。
2. **規則推薦引擎（P2-04）**：先以**確定性規則＋評分權重表**實作（權重與否決規則為版本化參數，結果附命中規則與分數明細，可解釋、可稽核），推薦只是建議，**人工確認與指定 ADMIN 例外**維持（LG-POL-002、003）；**不採黑盒模型**。現有 `RecommendationFactsReader`／`DispatchEligibilityPolicy` fail-closed 骨架可承接。
3. **單據拍照私有儲存（P2-06、P2-10）**：私有 S3 相容 bucket＋短效簽名讀取連結；上傳**驗證魔數與內容類型、尺寸與大小上限、剝除 EXIF（含定位）**；現驗證器僅支援 PNG／JPEG，行動端常見 HEIC／WebP 之處理（前端先壓縮轉 JPEG 為建議）須實機驗證。為避免大檔穿過 512 MiB 級容器，建議改為簽名直傳＋伺服器端回查（或維持串流並限制並行），擇一於 Stage 3 以實測決定。保存／刪除政策（含個資法考量，非法律意見）須客戶書面核准；容量以實測校正 LG-PRD-003B 情境值，含壓縮與保留策略。
4. **出勤／油單／點檢與日報（P2-07、P2-09、P2-10）**：與 TMS 司機執行模組（`tms_driver_*`）**解耦**，獨立模組與資料表；出勤狀態與可派狀態之連動以「讀取介面或領域事件」達成，不共用表、不循環依賴。離線佇列為**客戶端**實作（IndexedDB），伺服器端沿用既有「冪等鍵＋請求雜湊」命令表模式（`tms_driver_command`），新模組採同型設計，使重送安全；打卡**同時記錄客戶端時間與伺服器時間**，差距超過容忍值走補打卡核准流程（客戶端時間不可信）。
5. **帳務分錄與不可篡改稽核（P2-11、P2-13）**：①**僅追加**：分錄表以觸發器禁止 UPDATE／DELETE（沿用 V10～V17 之 immutable 慣例）；②**沖銷**：更正一律新增沖銷分錄並指向原分錄，不改歷史；③**雜湊鏈或稽核日誌**：每筆分錄記錄前一筆之雜湊，或將關鍵異動寫入獨立稽核日誌；④**職責分離**：建立／計算、核可、過帳、沖銷為不同權限，同一人不得兼任（細部矩陣待客戶訪談）；⑤應用程式之資料庫角色不具 UPDATE／DELETE 歷史帳之權限（現行 V15 註記「直接資料庫管理為特權信任邊界」之限制須如實沿用：資料庫管理者仍可停用觸發器，須以角色分離與外部備份補強）。
6. **營運報表（P2-12）**：見 B-13；報表明細須可勾稽至分錄與訂單；匯出以串流與非同步作業進行，設單次筆數／記憶體上限；報表資料庫角色唯讀並設逾時。
7. **效能與容量風險彙整**：Phase 2 新增之記憶體與 I/O 消耗者為（a）照片處理、（b）報表彙總與匯出、（c）非同步工作者、（d）分錄與稽核資料成長；均**不得以 Phase 1 之 512 MiB 免費方案結論外推**，須於 E1／W0 後重新壓測並記錄容量決策。

**5.5.6 Phase 3 架構與資安前置條件**

1. **五角色（CUS、PTN 與既有 ADM／DSP／DRV）之租戶／帳號隔離（M-1.11、M-2.1～M-2.4）**——角色以 PRD v2.0 為準：內部 ADMIN、DISPATCHER、DRIVER，外部 CUSTOMER、PARTNER（暫定名稱，客戶帳號治理規則待 6.2 第 10 項）。
   - ①**資料模型**：新增組織主體（客戶組織、委外組織）；外部帳號必綁定單一組織；業務表以「擁有客戶」與「受派委外組織」兩個維度標示可見性（客戶主檔已存在，作為客戶維度之錨點）。現有 `company_scope=SINGLE_COMPANY` 常數與其 CHECK 須以遷移策略處理（T-13）。
   - ②**強制查詢過濾**：以**單一 scope 解析元件**自 Session 取得組織，由 Repository／查詢層強制附加條件；**禁止由請求參數傳入組織 ID**；回應不洩漏資源存在性（跨組織一律同一種 404）。
   - ③**資料庫縱深**：對 CUS／PTN 可讀之表啟用 PostgreSQL **RLS**（以交易內 `SET LOCAL` 傳遞組織，連線帳號不得為表擁有者且無 `BYPASSRLS`；須驗證連線池下 `SET LOCAL` 之正確性），先於少數核心表試行再擴大；應用層 scope 為主、RLS 為備援，兩者不可只取其一。
   - ④**IDOR 防護測試**：每個外部可達資源 × 每個外部角色 × （跨組織、跨案件、已撤銷帳號）之負向測試矩陣，納入 CI 必過；此為 PRD Phase 3 驗收 1 之技術落實。
   - ⑤**獨立限流與入口隔離**：外部入口獨立 Rate Limiting（依帳號與來源）、獨立前綴與過濾鏈（見 5.5.4 E3）；帳號開通／停用／重設全程稽核；停用帳號之 Session 須即時失效。
   - ⑥**委外轉單**：PTN 僅見「轉給本組織」之案件，其司機（若由 PTN 自帶）之可見範圍須另定；轉單之歷史與撤改比照現行派工事件表之不可變慣例。
2. **GPS 自備硬體 API 介接邊界（M-3.4、P3-05）**：①**規格鎖定前提**：書面 API／協定、認證、頻率、測試帳號（不入 Git）；②**Adapter 介面隔離**：定義標準化定位事件（裝置、車輛對應、記錄時間、座標、速度、來源序號），廠商差異僅存在於 Adapter；支援 Webhook（簽章驗證＋重放防護）或排程輪詢兩種接入；③**非同步寫入**：攝入不佔用交易連線池，以批次寫入；以（裝置、記錄時間）去重；④**時序保留**：依時間分區，熱資料保留天數與歸檔／降採樣由客戶書面核准，容量以「車數 × 頻率 × 單筆大小」於實測後定；⑤**斷訊**：逾時門檻轉為「訊號中斷」狀態並於貨況顯示；⑥**邊界**：不含硬體採購安裝（OOS-02）、不擔保訊號品質與廠商介面長期穩定；位置屬司機行蹤，個資處理須最小蒐集與告知。
3. **OCR 人工覆核管線（P3-06）**：①影像進**非同步工作佇列**，工作含來源影像、供應商、逐欄位**信心分數**；②低於門檻或必填欄位缺漏者進**人工覆核工作台**，覆核通過才寫入正式資料（**未經覆核一律不生效**）；③任務具冪等鍵與重試上限，失敗可追蹤；④**原圖脫敏與保留週期**：可行時先遮罩無關區域再外送，原圖與辨識結果之保留與刪除依客戶核准政策；⑤**第三方 OCR 邊界**：服務條款（不得用於訓練、資料區域與保存）、用量配額與可用性、準確率皆為外部變數，須以客戶去識別化樣張實測，不得預先承諾準確率；供應商選型與個資外送評估由 SECURITY 簽核（G3-04）。
4. **BI 與客製化帳務設定（M-1.8 P3、M-1.12、M-1.13）**：客製化以**預設公式模板＋參數化設定**實現（模板為程式碼審查過之策略類別，設定僅為其參數，具生效期間與版本），**禁止任意腳本、運算式字串求值或使用者上傳程式**（防注入與維護黑洞）；設定變更須雙人核可並進稽核日誌；進階 BI 僅以**唯讀檢視或匯出介面**提供，不給客戶直連交易庫。

**5.5.7 司機端方案評估（D13：RWD／PWA vs 原生 App；供維運商務部第 3 波規格依據，不含任何金額或人力估算）**

| 評估面向 | RWD＋PWA | 封裝 App（Capacitor 類，沿用同一 React 程式碼） | 原生 App（React Native 或 Swift／Kotlin） |
| :-- | :-- | :-- | :-- |
| 離線拍照與暫存 | 以相機擷取輸入＋IndexedDB 暫存＋回線重送；**iOS Safari 無 Background Sync**，須使用者開啟頁面才重送；瀏覽器儲存可能被系統回收，須有「尚未上傳」提示 | 同 PWA，另可用原生檔案系統暫存，較不易被回收 | 最完整：原生檔案系統、背景上傳排程、相機細部控制 |
| 背景 GPS 定位 | **受限**：網頁僅前景定位，螢幕關閉或頁面進背景後定位中斷（iOS PWA 尤甚）；**不能保證連續軌跡** | 可用原生背景定位外掛，但須通過商店審核與權限說明 | 可行（含電量與審核限制） |
| 推播通知 | Android Chrome 支援；iOS 須 16.4 以上且限加入主畫面之 PWA，送達性與設定門檻較高 | 原生推播，送達性較佳 | 原生推播，送達性最佳 |
| 裝置相容性 | 依瀏覽器版本；一份程式碼，需實機矩陣驗證（iOS Safari、Android Chrome） | 依 WebView 與 OS 版本 | 依 OS 版本，另須各機型相機／定位差異測試 |
| 上架審核週期 | **無**（部署即更新，無商店審核） | 有（兩大商店審核，週期不確定、可能被退件） | 有（同左） |
| 雙平台維護技術債 | **最低**：單一程式碼庫，與現行 RWD 共用元件與測試 | 低～中：單一程式碼庫＋原生專案維護、外掛相容與 OS 升級回歸 | 中～高：React Native 為第二套 UI；Swift／Kotlin 為兩套程式碼 |
| 帳號與憑證保護 | 同源 HttpOnly Cookie＋CSRF，與現行 Session 模型一致 | 需另設計 App 端憑證儲存（系統金鑰庫）、裝置遺失遠端登出；可能引入 JWT 與獨立過濾鏈 | 同左，另加憑證釘選與越獄偵測等議題 |
| 階段演進彈性 | 可由 RWD 漸進加入 manifest、service worker、離線佇列；日後**可平滑升級為封裝 App** | 自 PWA 升級成本低、可選配 | 自 PWA 升級須重寫 UI，**不建議作為起點** |
| 持續性成本項（僅列類別） | 儲存與流量 | 開發者帳號（須歸公司主體）、商店隱私標示、OS 升級回歸 | 同左，另有雙平台並行維護 |

**架構推薦**：
1. **Phase 1**：維持現有 RWD（375 px 起，已實作），不加 PWA，避免擴大 12/28 UAT 範圍。
2. **Phase 2**：預設採 **RWD＋PWA**——web manifest、service worker 靜態快取、IndexedDB 離線佇列＋既有冪等鍵重送、前端壓縮（長邊上限）再上傳；單一程式碼庫、免商店審核、可快速迭代；Stage 3 須以 iOS Safari 與 Android Chrome 實機矩陣驗證（T-11）。
3. **Phase 3 條件觸發才評估原生**：僅當出現下列任一情形，才以 **Capacitor 類封裝**（優先）或輕量原生 App 作為**選配模組**另案評估：①客戶明確要求**手機背景持續定位**，且軌跡**不是**由車機 GPS API 提供；②要求 iOS 推播可靠送達且不接受「加入主畫面」限制；③需深度原生硬體整合（藍牙、專用掃碼 SDK 等）；④客戶或委外夥伴政策要求商店上架。**不得在 Phase 1～2 預先建置原生專案或預留過度設計**。
4. **估價前提（供 OPS）**：以「RWD＋PWA」為**基準範圍**；原生／封裝 App 為**獨立選配項**，須載明：司機端若依賴背景連續定位，需客戶先確認以車機 GPS API 或 App 定位二擇一；商店帳號歸屬（公司主體）、審核與 OS 升級回歸為持續性責任。D13 最終仍 `[待董事長確認]`。

**5.5.8 條件與追蹤事項（v2.0 新增；C-01～C-06 沿用）**

| 編號 | 條件／事項 | 閘門對象 |
| :-: | :-- | :-- |
| G2-01 | **W0 升版與合規**：驗收後、Phase 2 功能開發前，獨立 PR 升 Spring Boot 4.2.x、DB TLS 對齊（`verify-full`＋`channelBinding=require`＋RSA／ECDSA）、CI 對齊，全量 verify／E2E 回歸 | 開工 Phase 2 前 |
| G2-02 | LG-POL-001 書面核准且 I-19 規則確認（綁定數量、換綁、即時或預排占用）後，才開放拖板占用／綁定 | P2-01～03 |
| G2-03 | 照片儲存 Provider 定案、容量實測、保存／刪除政策客戶核准，並完成 HEIC／WebP 與壓縮策略決議 | P2-06、P2-10 |
| G2-04 | 帳務規則書面核准（含進位規則與合成範例）；P2-13 操作紀錄先行或同步；職責分離矩陣確認 | P2-11 |
| G2-05 | 全域 Rate Limiting、T-02 認證偏差正式結論、敏感欄位加密審查完成 | Phase 2 驗收前 |
| G2-06 | Phase 2 容量重估：照片、報表、非同步工作者不得沿用 512 MiB 結論 | STG／PRD 選型（T-03） |
| G3-01 | 租戶隔離設計經 SECURITY 簽核，IDOR 負向測試矩陣納入 CI 必過 | 外部帳號上線前 |
| G3-02 | 分散式 Session 與限流、外部入口獨立前綴與過濾鏈就緒 | 外部帳號上線前 |
| G3-03 | GPS 書面 API／協定與測試帳號取得、保留與歸檔天數核准 | P3-05 |
| G3-04 | OCR 個資外送評估通過（SECURITY 簽核）、人工覆核責任書面確認、樣張實測 | P3-06 |
| G3-05 | 客製化帳務僅參數化模板，禁任意腳本；BI 僅唯讀／匯出 | P3-07、P3-08 |
| T-09 | Stage 3 規格書須含：拖板／綁定／占用 ERD、帳務分錄 ERD、外部組織與 RLS 設計、離線冪等命令設計 | Stage 3 |
| T-10 | 於選定平台實測 `btree_gist` 擴充權限、RLS 與連線池 `SET LOCAL` 行為、PostgreSQL 17.x 與 DB TLS | Stage 3／W0 |
| T-11 | PWA 離線拍照、重送與推播之 iOS Safari／Android Chrome 實機矩陣 | Phase 2 |
| T-12 | 前端選型與 XK-DOC-0045 符合度逐項核對 | Stage 3 |
| T-13 | `company_scope=SINGLE_COMPANY` 常數與 CHECK 之 Phase 3 遷移策略 | Phase 3 前 |

**維運商務部（OPS）第 3 波規格依據之技術前提摘要**：①D13 基準為 RWD＋PWA，原生為選配；②Phase 2 須含 W0 升版與合規，不可省略；③Phase 2／3 之物件儲存、非同步工作者、備份與監控為持續性營運項目（僅列類別）；④GPS 不含硬體與訊號品質、OCR 為第三方變數（準確率與用量條款），均須以書面規格與樣張為前提；⑤Phase 3 之隔離設計、IDOR 測試與 SECURITY 簽核為不可壓縮之工作；⑥I-19、I-21、I-25、I-27 之訪談結果會改變資料模型與範圍，須於估算前回收；⑦512 MiB 免費方案不得作為 Phase 2／3 之容量基準。

**5.5.9 紅線與合規自檢（架構部視角）**：本節新增內容未含任何金額、人力估算、個資、憑證、金鑰或內部商務資訊；雙軌分流維持（官網線不納入三期，與系統線不共用資料庫與帳號）；XK-DOC-0023 方案 B 與 XK-DOC-0046 之 Git 流程（工作分支 → PR、標準雙父節點合併、不自行合併 `main`）沿用；本審查僅唯讀核對被檢倉庫，未修改任何被檢倉庫，未對外聯繫。

**5.5.10 v2.0 簽核欄位**

| 簽核項目 | 角色 | 結果 | 日期 | 備註 |
| :-- | :-- | :-- | :-- | :-- |
| v2.0 全配三期技術可行性 | `ARCHITECT_AGENT` | ☐ `PASS`　☒ `PASS（附條件）`　☐ `待補充` | 2026-12-12 | 條件：C-01～C-06（Phase 1，沿用）、G2-01～G2-06、G3-01～G3-05、T-09～T-13；D13 建議 RWD＋PWA 為基準、原生為 Phase 3 條件觸發選配。ARCHITECT 非本 PRD 作者，無自審；**不代表已凍結**。 |
| 資安與方案 B 檢核（含 OCR／GPS 個資） | `SECURITY_AGENT`／`QA_AGENT` | ☐ `PASS`　☐ `待補充` | ＿＿＿＿ | ＿＿＿＿ |
| GM 規格凍結確認 | XK SYSTEM 總經理（`GM`） | ☐ 已確認凍結　☐ 退回 | ＿＿＿＿ | GM 不得自審 |
| 董事長核准 | 董事長陳祿元 | ☐ 核准　☐ 退回 | ＿＿＿＿ | 【待董事長核准後執行】 |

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
11. **D11** `[待董事長確認]` 模組計數：工研院原檔為 1.0 主平台 14 項＋2.0 客戶平台 4 項＋3.0 司機 APP 5 項＝23 項，派工單稱「22 項」；本版依原檔逐項列出，請確認無誤或指示合併項目。
12. **D12** `[待董事長確認]` 該建議書原為太陽國際撰寫（業主關係見 D1），以其模組作為隆通 v2.0 全配基準之授權與適用範圍；原檔經費與時程不沿用。
13. **D13** `[待董事長確認]` 司機端是否需原生 App 上架（v2.0 預設手機瀏覽器；影響架構與報價）。
14. **D14** `[待董事長確認]` 未列入三大塊之項目（多租戶、AI 輔助、電子發票、外部推播通知供應商）確認不做（OOS-08）。

### 6.2 `[待客戶提供]`（**經董事長核准後方可聯繫客戶**）
1. 客戶 UAT 負責人與三角色測試人員。
2. LG-Q01～Q10 書面核准（駕照適格、推薦權重、例外白名單與核准人、照片格式／保存／刪除、安全確認與異常責任、報表需求、主機與 RPO/RTO）。
3. 現況 KPI 基準值與目標值。
4. 正式主檔由客戶自建之時程與窗口。
5. 官網線訪談五題：核心目標（形象／詢價／SEO）、多語系、後台更新頻率、第三方串接（LINE、GA4）、素材準備度。
6. 官網線實際承作服務、服務區域、正式聯絡管道、Logo、實景照片與授權、網域。
7. **Phase 2**：帳務規則書面核准（應收／應付計算邏輯、請款／放款流程、油單核銷）；油單、安全點檢表、線上日報表欄位樣式（去識別化樣張）。
8. **Phase 2**：出勤打卡規則（班別、補打卡、核准人）與照片保存合規政策。
9. **Phase 3**：GPS 設備廠商、API／協定規格與測試帳號（**硬體由客戶自備**；帳號不入 Git）。
10. **Phase 3**：委外與客戶帳號治理規則、OCR 單據種類與辨識率容忍度、人工覆核責任、客製化帳務需求。

### 6.3 系統線客戶訪談題（吸收 `cm-003` §5；**經董事長核准後方可聯繫客戶**，草稿【待董事長核准後執行】）

> 來源：`xplore-kaleidoscope` `doc/99_archive/05_projects/cm-003-logistics-commercial-delivery.md` §5「客戶訪談待確認」。已去除商務／金額相關題目，商務條件一律由 OPS 計算並經董事長核准，本檔不列。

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
| I-13 | 財務需求（v2.0 已歸入 Phase 2 帳務作業；本題確認實際規則與優先度） | LG-Q08、6.2 第 7 項 |
| I-14 | 網域 | 6+3 §8 |
| I-15 | 期望上線時間（僅記錄客戶期望，**不構成交期承諾**） | D5 |
| I-16 | 維護責任 | Stage 2（OPS） |
| I-17 | 請客戶提供**匿名案例**，並指定業務與安全核准者 | C1、C2 |
| I-18 | 確認原則：不得將工程合成規則當作法規或正式政策 | C2 |

**v2.0 全配補充訪談題（Phase 2／3；同樣經董事長核准後方可聯繫客戶，草稿【待董事長核准後執行】）**

| # | 訪談題 | 對應分期／缺口 |
| :-: | :-- | :-- |
| I-19 | 車頭／板車綁定方式、拖板數量與占用規則、維修中車輛之通報流程 | Phase 2（P2-01～03） |
| I-20 | 多趟次／加點之實際案例（匿名）與計費關聯 | Phase 2（P2-05、P2-11） |
| I-21 | 應收／應付科目、計算邏輯、請款／放款週期（僅記規則，不記金額） | Phase 2（P2-11）、6.2 第 7 項 |
| I-22 | 油單、代收代付、安全點檢表、日報表之現行紙本格式（去識別化樣張） | Phase 2（P2-07、P2-10）、6.2 第 7 項 |
| I-23 | 出勤打卡規則與例外處理 | Phase 2（P2-09）、6.2 第 8 項 |
| I-24 | 需要哪些營運、績效、獲利貢獻報表與檢視角色 | Phase 2（P2-12）、LG-Q07 |
| I-25 | 現有 GPS 車機廠牌、API 是否開放、回傳頻率 | Phase 3（P3-05）、6.2 第 9 項 |
| I-26 | 委外運輸公司數量、轉單方式；貨主是否需要自行建立託運單與查詢貨況 | Phase 3（P3-01～04）、6.2 第 10 項 |
| I-27 | OCR 欲辨識之單據種類、可接受錯誤率與人工覆核人 | Phase 3（P3-06）、6.2 第 10 項 |
| I-28 | 客製化帳務資源與設定之具體需求 | Phase 3（P3-08） |

---

## 七、後續流程與紅線

- **下一步（v2.0）**：GM 覆核本 PR → `ARCHITECT_AGENT` 補齊 §5.5 全配三期技術可行性簽核 → DESIGN 依本版更新 Stage 2 視覺簡報 → OPS（維運商務部）依本版規格於第 3 波重新報價並經董事長核准 → 呈董事長裁示第六節 → 經董事長核准後由 SALES 擬訪談／確認草稿【待董事長核准後執行】→ 客戶答覆後更新版本 → GM 凍結。
- **R2 分流**：PRD 凍結後，技術規格部分依 `XK-DEC-0009` R2 移入 `xk-app-logistics` `docs/`；商務與 6+3 紀錄留總部庫。
- 全程零對外聯繫、零報價、零交期承諾；不使用 Codex；不送華威／遠雄資料。
- Git：僅經工作分支 → PR，標準雙父節點 `--merge`（禁 Squash／Rebase、保留分支），SALES_AGENT 不自行合併 `main`。

---

## 修訂紀錄

| 版本 | 日期 | 修訂者 | 內容 |
| :-- | :-- | :-- | :-- |
| v0.1 | 2026-12-12 | SALES_AGENT | Stage 1 初稿 |
| v0.2 | 2026-12-12 | SALES_AGENT | 依董事長核准方案 A 與跨 8 倉＋雙 Drive 盤點補齊：2022–2026 歷史沿革、D1 間接線索、Out-of-Scope 明確補列與角色精簡、吸收 `cm-003` §5 訪談題、新增 D9／D10。規格仍為 DRAFT，未凍結。 |
| v2.0 | 2026-12-12 | SALES_AGENT | 董事長正式指示全配規格重整：新增 §1.3 全配範圍聲明、§3.0 三大塊 23 項模組總表（模組編號、功能描述、角色權限、分期、現況）、§3.1.1～3.1.3 Phase 1／2／3 範圍與邊界／驗收／假設、§3.1.4 永久 Out-of-Scope（OOS-01～08）與 v0.2 S-OUT 處置對照、§4.0 全配三期 User Flow、§5.5 架構部 v2.0 簽核預留區（5.1～5.4 v0.1 紀錄原文保留）、D11～D14、6.2 第 7～10 項、訪談題 I-19～I-28；完整承接 PR #78（v0.2）。規格仍為 DRAFT，未凍結，不含任何報價金額。 |
