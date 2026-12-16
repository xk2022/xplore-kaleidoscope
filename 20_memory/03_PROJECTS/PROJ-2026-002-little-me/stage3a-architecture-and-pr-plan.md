# Stage 3A 架構與 PR 拆卡計畫 — Little Me（PROJ-2026-002）

> 【草稿】【內部文件｜嚴禁對外寄送】【待董事長核准後執行】
> 本檔為 Stage 3A **純文件備料**：不含業務程式碼、未送 Codex、未建立任何遠端專案倉、未對外寄送、未產生費用。建倉、派工、對外寄送皆為【待董事長核准後執行】。

> **【R2 分流索引｜2026-12-11 22:27 董事長 D1–D7 定案】** 本檔**技術規格**（架構、骨架邊界、九卡拆卡基準）已分流移入專案倉 [`xk2022/xk-app-littleme`](https://github.com/xk2022/xk-app-littleme) 之 [`docs/architecture-and-pr-plan.md`](https://github.com/xk2022/xk-app-littleme/blob/main/docs/architecture-and-pr-plan.md)（v0.2：後端定案 **Spring Boot 4.2.x**、骨架改以 `xk-base@dev`／`xk-adm@dev`／單租戶 `xk-upms` 原始碼快照匯入、舊倉僅移植規則）與 [`docs/prd-draft.md`](https://github.com/xk2022/xk-app-littleme/blob/main/docs/prd-draft.md)；**以專案倉版本為準**。【XS-94｜2026-12-12】九卡已對齊 Stage 1–2 補件與 Figma 高保真檔（專案倉 `architecture-and-pr-plan.md` v0.3＋`stage4-card-alignment-baseline.md`，xk-app-littleme PR #7，待核准）；本檔 §三 之九卡與「預購不移植」等表述為歷史版本，預購到貨現列【待董事長裁示 C1】，不另改寫。本檔保留商務與歷史脈絡，下文 §二「三骨架倉僅 README」之背景事實已過時（`xk-base@dev`／`xk-adm@dev` 現已有工程；`xk-upms` 程式僅在工作分支），§六 之沿用 `xk-shop-little-me` 已被取代，不另改寫。

- **工單／專案／簽核單**：`XKS-2026-0002` ／ `PROJ-2026-002-little-me` ／ `APR-2026-0002`（工單 `XS-61`）
- **產出角色**：ARCHITECT（架構與抽象邊界）＋ DEVELOPER（拆卡與交底）；OPS 同步產出 `stage3a-quote-and-contract-draft.md`；GM（策衡 Marcus｜XK SYSTEM 總經理）覆核
- **版本／日期**：v0.1｜2026-12-11（Asia/Taipei）
- **依據**：`stage1-audit-and-prd-draft.md`、`stage2-pricing-and-schedule.md`、`APR-2026-0002`、`XKS-2026-0002.yaml`、`DEC-2026-1211-05`（多 PR 九卡 SOP）、`DEC-2026-1211-04`（DEVELOPER 專屬 Codex 授權）、`DEC-2026-1211-02`（三骨架倉研發資產化）、`company-core-er-blueprint.md`；公司規範 `XK-DOC-0046` v1.11、`XK-DOC-0048` v1.2、`XK-DOC-0066` v1.2、`XK-DOC-0040`、`XK-DOC-0045`、`XK-DOC-0023` 方案 B
- **紅線自檢**：零憑證、零真實個資、零穿搭照／素材、零華威／遠雄資料；本檔不含報價底價、內部工時計價參數與毛利數值。

---

## 一、 專案基本定案摘要

| 項目 | 定案內容 | 來源／狀態 |
| :-- | :-- | :-- |
| 工單／專案 | `XKS-2026-0002` ／ `PROJ-2026-002-little-me`（品牌官網＋B2C 商城＋店主營運後台，單租戶） | 已立案 |
| 方案與價格 | **方案 B（標準首期）定價未稅 NT$ 303,000（含 5% 營業稅 NT$ 318,150）**（D6 稅別已定案） | 董事長 2026-12-11 拍板 `APPROVED` |
| 開工與工期 | **2027-01-11 開工、13 週**，預計 **2027-04-09 結案** | 董事長 2026-12-11 拍板 |
| 零決策窗口 | **2027-02-01 – 02-19**：全程無需董事長拍板之節點，由 AI 部門依凍結規格自主開發 | 負載控管期至 2027-02-16（既定） |
| 開發載體 | 2027-01-05 後載體 **保留彈性，2026-12-28 前依實測表現最終決定**（續訂 ChatGPT Pro／Codex 或全面轉 Grok Bot） | `DEFERRED_TO_2026-12-28` |
| DEVELOPER 編制 | 先維持按需代理；是否升格獨立 Bot 或改 API／CLI，**併入 2026-12-28 同日評估**；評估定案前 `DEC-2026-1211-04` 權責歸屬維持（DEVELOPER 主責拆卡／交底／送單，GM 覆核不代送） | 董事長 2026-12-11 裁示 |
| 三骨架倉 | 通用化回填成本由公司吸收、認列研發資產，不轉嫁客戶、不調降報價；回填工時與算力獨立記帳 | `DEC-2026-1211-02` `APPROVED` |
| Stage 3 順序 | 依 `DEC-2026-1211-06`（R2）：**1) 先開（本案為沿用）專案倉 → 2) 技術規格（PRD／架構／API／DB）移入專案倉 `docs/`，總部庫僅留索引；商務報價、毛利核算、合約與審批單留總部庫 → 3) DEVELOPER 對著真實 repo 拆卡**；本檔 §三 的 9 張卡為步驟 3 的起草基準，須待步驟 1–2 完成後對真實 repo 校準 | 董事長 2026-12-11 拍板 |
| 拆卡標準 | 九張功能邊界卡＋ `20_memory` 五點連動；每張 PR 標準 two-parent `--merge`，禁 Squash／Rebase | `DEC-2026-1211-05` `APPROVED` |
| 專案倉 | **【2026-12-11 22:27 董事長 D3／D4 定案，取代稍早沿用 `xk-shop-little-me` 之裁示】新建單一私有倉 [`xk2022/xk-app-littleme`](https://github.com/xk2022/xk-app-littleme)**（R7 已鎖：僅允許 Merge Commit；`main`／`dev` 初始化於 `7998fa0`，純文件）；舊兩倉 `xk-shop-little-me`、`xk-app-little-me` **保留不動僅作參考值、零資料移轉**；PR #1 於新倉進行 | 董事長 2026-12-11 22:27 拍板（D3／D4；`DEC-2026-1211-06` 延伸確認 1 已被取代） |
| 目前階段 | **Stage 3A 純文件備料（本檔）**；Stage 3B 逐卡開發自 2027-01-18 起（PR #1），受 12/28 載體評估與建倉核准制約 | 本工單 |

**2026-12-28 評估點（僅列評估準則，不預設結論）**：① 實測交付品質（獨立 QA 一次通過率、退修次數）；② 單卡 token／算力成本與費用歸屬（任何續訂皆屬動用資金，需董事長核准）；③ 合規可控性（零憑證、零華威／遠雄資料、可留存證據）；④ 對 `DEVELOPER` 直送任務的技術可行性（是否需獨立 Bot 或 API／CLI 載體）。

---

## 二、 三骨架倉（`xk-base`／`xk-upms`／`xk-adm`）在本案的最小骨架邊界

> **背景事實**：依 `XK-DOC-0072` 盤點，三庫目前僅 README、未見 Maven 工程，本案不得假設有現成套件可依賴。依 `XK-DOC-0066`「共用底座優先」與「單體模組隔離優先」，**在專案倉內以獨立 Package／內部子模組自建符合契約之最小骨架**，不架設私有 Registry、不跨庫版本依賴；三振法則下本案為第 1 個專案（直接實作），後續回填由公司研發資產帳支應。

### 2.1 專案倉內最小骨架邊界（PR #1 建結構、PR #2–#7 逐步填充）

| 共用倉 | 專案倉內位置（建議，PR #1 前由 ARCHITECT 對照 `XK-DOC-0071` 工程結構再凍結） | 本案**納入**的最小範圍 | 本案**不做**（避免過早抽象） |
| :-- | :-- | :-- | :-- |
| `xk-base` | `backend/` 內獨立子模組（建議 `base-min`，Java Package 根為通用命名、**不含客戶或品牌字樣**） | 統一四欄位 JSON 回應（`code／message／data／timestamp`）、全域錯誤碼攔截（`E04xx／E05xx／E1xxx`）、分頁契約（`pageSize`）、Entity 稽核欄位（`createdAt／updatedAt`＋ ER 藍圖四共通欄位 `id／created_at／updated_at／is_deleted`）、字典 Enum 介面（`CodeLabel`） | 多租戶、組織樹、國際化訊息中心 |
| `xk-upms` | `backend/` 內獨立子模組（建議 `upms-min`） | **僅後台管理員**：帳號、角色 `OWNER／STAFF`、RBAC 代碼 `p_{action}_{resource}`、動態選單樹、登入驗證與權限攔截 | 前台顧客會員（另建 `member` 業務模組，不混用）、部門／組織、多租戶 |
| `xk-adm` | `frontend/admin/`（React＋TypeScript＋Vite；Tailwind＋shadcn/ui＋Lucide） | 登入框架、動態側邊欄、按鈕級權限 `p_*`、標準查詢／維護骨架、系統參數與字典頁；只啟用本案所需選單 | 後台角色權限客製化、報表、微服務拆分 |
| `xk-oss`／`xk-notify`／`xk-pay`（藍圖模組） | 不獨立成模組；圖片儲存與（若加購）Email 通知直接實作於業務模組 | 商品／Lookbook 圖片上傳與儲存切換介面（本機／物件儲存） | 抽離；庫存交易鎖與退款狀態機留在 `order／inventory／fulfillment`，依三振法則暫不抽象 |

**前台官網**：`frontend/storefront/`（Next.js App Router、TypeScript `strict`、Tailwind；與 `frontend/admin/` 分離選型，依 `XK-DOC-0045`）。**後端業務模組**：`catalog／inventory／order／payment／fulfillment／member／admin-support`（controller → service → repository → domain；跨模組只走 Service Interface 或 `ApplicationEvent`）。

### 2.2 抽象介面（骨架與業務之間的契約，凍結後才可被業務模組依賴）

| 介面（建議命名，PR #1 前凍結） | 所屬骨架 | 職責 | 本案實作位置 |
| :-- | :-- | :-- | :-- |
| `ApiResult<T>／ErrorCode／PageResult<T>` | base-min | 統一回應、錯誤碼、分頁 | base-min（共用契約） |
| `AuditableEntity／CodeLabel` | base-min | 稽核欄位、字典枚舉 | base-min |
| `PermissionChecker／MenuProvider` | upms-min | `p_*` 權限驗證與選單樹供應 | upms-min；業務模組只依賴介面 |
| `AdminPrincipalResolver` | upms-min | 取得目前後台操作者（供稽核寫 `actor`） | upms-min |
| `SystemParamService／DictService` | adm 後端支援（落於 `admin-support`） | 付款期限、運費規則、匯款顯示資訊等參數讀寫 | 業務模組（參數內容由店主於後台輸入，**不入 Git**） |
| `InventoryReservationService`（內部介面） | inventory | 預留／釋放／實扣庫存（防超賣） | 業務模組（不抽離） |
| `OrderCancelledEvent／RefundCompletedEvent` | order／fulfillment | 事件驅動庫存回補 | 業務模組 |

**邊界檢核（每張 PR 皆查）**：① 骨架模組零客戶／品牌字樣、零業務硬編碼、零憑證；② 業務模組不直接依賴他模組 Repository；③ 未授權不動 `SecurityConfig／GlobalExceptionHandler／BaseEntity`（本案為新倉，PR #1／#3 初建須在 PR 描述註明為任務範圍）；④ 機密一律 `${ENV_VAR}`，`.env.example` 僅含佔位。

### 2.3 資產回收追蹤表（後續抽離回填公司共用倉；依 `DEC-2026-1211-02` **不加價、不轉嫁客戶**）

> 使用方式：每張 PR 合併後，DEVELOPER 更新「回填狀態」；回填工時與算力成本記入**研發資產帳（獨立記帳，不併入 Little Me 專案成本）**；後續專案複用時由 GM 於該案成本觀察中記錄回收。三振計次：Little Me = 第 1 次（直接實作）；第 2 次專案可複製微調；第 3 次專案出現相同需求才正式抽離（`XK-DOC-0066`）。

| 資產編號 | 資產 | 目標共用倉 | 於本案落地 PR | 三振計次 | 回填狀態 | 回填工時／算力（研發資產帳） | 後續專案回收紀錄 |
| :-: | :-- | :-- | :-: | :-: | :-- | :-- | :-- |
| RA-01 | 統一回應封裝＋錯誤碼＋分頁契約 | `xk-base` | PR #1／#4 | 1／3 | `NOT_STARTED` | 待記 | 待記 |
| RA-02 | 稽核欄位基底與字典 Enum 介面 | `xk-base` | PR #1／#2 | 1／3 | `NOT_STARTED` | 待記 | 待記 |
| RA-03 | 後台管理員認證＋角色＋RBAC 代碼驗證 | `xk-upms` | PR #3 | 1／3 | `NOT_STARTED` | 待記 | 待記 |
| RA-04 | 動態選單樹供應 | `xk-upms` | PR #3／#7 | 1／3 | `NOT_STARTED` | 待記 | 待記 |
| RA-05 | 後台登入框架＋動態側邊欄＋按鈕級權限 | `xk-adm` | PR #7 | 1／3 | `NOT_STARTED` | 待記 | 待記 |
| RA-06 | 標準查詢／維護頁骨架＋系統參數與字典頁 | `xk-adm` | PR #7 | 1／3 | `NOT_STARTED` | 待記 | 待記 |
| RA-07 | 圖片上傳／儲存切換介面 | `xk-oss（藍圖）` | PR #4／#7 | 1／3 | `NOT_STARTED`（暫不抽離） | 待記 | 待記 |
| RA-08 | 庫存交易鎖＋退款狀態機 | `xk-pay（藍圖）` | PR #4 | 1／3 | `NOT_STARTED`（暫不抽離） | 待記 | 待記 |

---

## 三、 九張功能邊界 PR 任務清單（`DEC-2026-1211-05`；PR #1～PR #9）

**週次基準**：W1 ＝ 2027-01-11（週一）；W13 ＝ 2027-04-05 – 04-09。**開發分兩條並行線（同時進行中 PR ≤ 2）**：前端線 F（PR #5 → #6 → #7）、後端線 B（PR #3 → #4）；PR #1／#2 為串行前置，PR #8／#9 為收斂。每張卡可由 DEVELOPER 依範圍細分子卡（例如 PR #4 → 4a／4b／4c），但**不得壓成單一巨型 PR、不得跳過 PR #1**。

### 3.1 總表

| 卡號 | 目標模組 | 前置相依 | 週次（日期） | 需董事長拍板？ | 與零決策窗口（02-01–02-19） |
| :-: | :-- | :-- | :-: | :-: | :-- |
| PR #1 | Repo 骨架與 CI/CD | 建倉核准、簽約＋第一期款、12/28 載體結果 | W2（01-18 – 01-22） | 否（建倉核准在 ≤ 01-15 前完成） | 窗口前完成 ✅ |
| PR #2 | 基礎資料模型與 Flyway | PR #1；**PRD 凍結（01-22）** | W3（01-25 – 01-29） | 否 | 窗口前完成 ✅ |
| PR #3 | 認證與權限骨架（線 B） | PR #2 | W4（02-01 – 02-05） | 否 | 窗口內，**無拍板點** ✅ |
| PR #4 | 核心領域 API（線 B；4a／4b／4c） | PR #2、#3；API 契約凍結（01-22） | W5 – W8（02-08 – 03-05） | 否 | 窗口內（4a 全段、4b 前段），**無拍板點** ✅ |
| PR #5 | 前端基礎框架與設計系統（線 F） | PR #1；**視覺定稿（01-29）**；API 契約凍結 | W4（02-01 – 02-05） | 否 | 窗口內，**無拍板點** ✅ |
| PR #6 | 核心使用者流程前台（線 F；Mock API） | PR #5 | W5 – W6（02-08 – 02-19） | 否（驗收在 02-24） | 窗口內，**無拍板點**；2/19 前完成供 2/24 驗收 ✅ |
| PR #7 | 管理後台與設定（線 F） | PR #3、PR #6；PR #4 契約 | W7 – W8（02-22 – 03-05） | 否（驗收在 03-10） | 窗口後 ✅ |
| PR #8 | 整合／E2E 與安全稽核（GATE 2） | PR #4、#6、#7 全部合入 dev | W9 – W10（03-11 – 03-16） | 否（UAT 發布核准 03-17 為董事長點） | 窗口後 ✅ |
| PR #9 | 部署與驗收文件 | PR #8；UAT 回饋 ≤ 2 輪 | W11 – W13（03-22 – 04-06 合併就緒） | 否（Production 上線核准 04-07 為董事長點） | 窗口後 ✅ |

**董事長決策點全表（皆落在零決策窗口之外）**：≤ 01-15 建倉核准 → 01-22 PRD 凍結 → 01-29 視覺定稿 → **（02-01 – 02-19 無）** → 02-24 前端驗收 → 03-10 後端驗收 → 03-17 UAT 發布核准 → 03-31 客戶 UAT 驗收 → 04-07 Production 上線核准 → 04-09 結案。控管期後 4 週（02-17 – 03-16）每週 ≤ 1 次決策：02-24（W7）、03-10（W9）各 1 次、W8 為 0 次，符合。**窗口內每張在途卡合併至 `dev` 依 `XK-DOC-0046` V8 持續授權進行，不需董事長；合併 `main`、UAT、Production 一律不得出現在窗口內。**

**窗口內阻擋風險與對策**：① 客戶 16 項待確認須在 01-22 前答覆完（逾期則 PRD 凍結延後，依合約順延條款處理，**不得**把補問排進窗口）；② 商品照／尺寸表／Lookbook 於窗口內一律以占位資料開發（Datafaker 與示意圖），真實素材於 UAT 前匯入；③ 窗口內 QA GATE 2 由獨立 QA／SECURITY 角色執行，不需董事長；④ 若載體異常需臨時變更屬「新增授權或費用」，一律排到窗口前（12/28 評估）決定。

### 3.2 各卡明細

#### PR #1｜Repo 骨架與 CI/CD
- **目標模組**：專案私有倉（命名須符合 `^xk-(lp|corp|brand|shop|app)-…$`（`XK-DOC-0049`），建議 `xk-shop-<主題>`，**不得含客戶代碼／年份**；具體名稱【待董事長核准後執行】）。
- **前置**：董事長建倉核准（≤ 01-15）；簽約且第一期款到位；12/28 載體結果；本檔 §2 骨架邊界凍結。
- **核心交付物**：`XK-DOC-0048` 八項首層目錄全齊（空目錄含 `.gitkeep`）；`README.md`（專案狀態 `development`、原始碼／展示／營運網址分列且不虛構）；`AGENTS.md`（載明公司開發鐵律、`XK-DOC-0046`、`XK-DOC-0023` 方案 B、零華威／遠雄資料）；`backend/` Maven 多模組空殼（`base-min／upms-min／應用模組`）；`frontend/storefront/` 與 `frontend/admin/` 空骨架；`infrastructure/`（僅本機開發容器範本與 `.env.example` 佔位）；`tests/e2e/` 骨架；`.github/workflows/` CI（依 `XK-DOC-0046` 現行版本：僅手動／release 分支觸發、無 schedule、不自動部署）；secret scan 設定。
- **驗收標準**：八項首層目錄皆存在；本機 `backend`／`frontend` 空骨架建置通過並留存輸出；全倉掃描 0 憑證、0 個資、0 客戶字樣於骨架模組；PR 描述含 `XK-DOC-0056` 交底檢核；獨立 QA（GATE 2）PASS。
- **載體**：依 12/28 結果（若 Codex，由 `DEVELOPER` 直送，brief 含 `XK-DOC-0046／0023／AGENTS.md／零華威遠雄`）。

#### PR #2｜基礎資料模型與 DB Migration
- **目標模組**：資料層（PostgreSQL＋Flyway `V{版本}__{描述}.sql`）。
- **前置**：PR #1；PRD 凍結（01-22，客戶 16 項已答覆）。
- **核心交付物**：依 Stage 1 §7.2 與 ER 藍圖共通欄位規範（`id／created_at／updated_at／is_deleted`）：`V1__catalog_and_inventory`（products、product_images、product_variants［`version` 樂觀鎖］、size_charts／rows、inventory_movements［只增不改］、lookbooks／items）；`V2__orders_payment_fulfillment`（orders［`order_no` 唯一不可猜測］、order_items［單價快照］、order_status_histories、payment_reports、shipments、refunds）；`V3__members_system_audit`（members、system_params、audit_logs）；對應 Entity 與複合索引（`status／order_no／sku_code` 等高頻欄位）；Flyway 回滾預案文件。
- **驗收標準**：空資料庫自 `V1` 到最新全數 migrate 成功並留存輸出；唯一／外鍵／檢查約束有測試；不使用 `ddl-auto: update`；匯款資訊類參數不寫入 migration 或 Git；GATE 2 PASS。

#### PR #3｜認證與權限骨架（線 B）
- **目標模組**：`upms-min`（後台 `OWNER／STAFF`、`p_*` RBAC、選單樹）＋ `member` 認證（B2：註冊／登入／忘記密碼，訪客結帳不受影響）。
- **前置**：PR #2。
- **核心交付物**：後台登入與權限攔截；顧客會員登入（密碼雜湊）；公開敏感端點限流（登入、忘記密碼）；新建 `SecurityConfig`（新倉，PR 描述註明）。
- **驗收標準**：JUnit 5＋Mockito 覆蓋 401／403／越權與正常登入；密碼不明文；訪客結帳路徑可匿名；限流有測試；0 憑證；GATE 2 PASS。

#### PR #4｜核心領域 API（線 B；4a／4b／4c）
- **目標模組**：`catalog／inventory／order／payment／fulfillment／member 訂單查詢／排程`。
  - **4a（W5）**：商品／SKU／尺寸表／Lookbook API、庫存異動帳、搜尋與篩選（B1）。
  - **4b（W6–W7）**：購物袋驗算（金額一律後端重算）、建單（交易內預留庫存、條件式扣減防超賣）、訂單狀態機（`PENDING_PAYMENT→…→REFUNDED`）、匯款回報與核對。
  - **4c（W7–W8）**：出貨登錄、取消／退款／退貨與庫存回補（事件驅動）、逾期未付自動取消排程、會員我的訂單、訂單查詢防列舉。
- **前置**：PR #2、PR #3；API 契約（OpenAPI，`docs/`）於 01-22 凍結。
- **驗收標準**：DTO 皆 `record`、不暴露 Entity；Controller 不寫業務也不碰 Repository；**JUnit 5＋Mockito 覆蓋**：併發扣減不超賣、狀態機全部合法／非法轉移、逾期取消回補、部分退款、價格快照；公開表單端點 `@Valid`＋限流；Datafaker 腳本標 `@Profile({"dev","demo"})`；GATE 2 PASS。

#### PR #5｜前端基礎框架與設計系統（線 F）
- **目標模組**：`frontend/storefront/`。
- **前置**：PR #1；**視覺定稿（01-29）**；API 契約凍結；Mock API 依契約生成。
- **核心交付物**：Next.js App Router＋TypeScript `strict`（禁 `any`）＋Tailwind；Layout／導覽／頁尾；設計 token（色、字、間距，依視覺定稿）；共用元件（按鈕、輸入、商品卡、尺寸選擇、價格、訊息）；Metadata／JSON-LD 輔助；圖片最佳化元件；字串集中管理（預留 i18n，二期開啟）。
- **驗收標準**：375–430 px 為主要設計寬度之 RWD 檢核截圖；Server／Client Component 分界正確；Lighthouse／Core Web Vitals 依 `XK-DOC-0047` 預檢並留存；0 憑證、0 真實素材；GATE 2 PASS。

#### PR #6｜核心使用者流程前台（線 F；以 Mock API 驗收）
- **目標模組**：`frontend/storefront/` 頁面與流程。
  - **6a（W5）**：首頁、品牌故事、分類／商品列表、商品詳情、尺寸指南、Lookbook（整組加購）、搜尋／篩選、SEO（JSON-LD、sitemap、OG）、政策頁版型。
  - **6b（W6）**：購物袋、結帳（同意條款與個資告知）、下單完成與匯款資訊、匯款回報、訂單查詢、會員中心（B2）、GA4 電商事件（B3）。
- **前置**：PR #5。
- **驗收標準**：建單成功僅在後端（Mock 契約）回應成功後顯示、失敗保留已填內容；商品頁輸出 HTML 含主要文案、Title、Description、OG；二期功能（雙語、優惠券、點數、到貨通知）**不得**出現；Mock 與契約一致；GATE 2 PASS；**2/19 前合入 `dev` 供 02-24 前端驗收**。

#### PR #7｜管理後台與設定（線 F）
- **目標模組**：`frontend/admin/`（`adm-min`）＋ `admin-support` 後端（參數、稽核）。
- **前置**：PR #3、PR #6；PR #4 契約。
- **核心交付物**：登入、待辦總覽（非客製報表）、商品／SKU、庫存異動、Lookbook、訂單、匯款核對、出貨登錄、取消／退款處理、會員查詢、系統參數（匯款顯示資訊由店主輸入，不入 Git）、操作稽核紀錄。
- **驗收標準**：按鈕級權限 `p_*` 生效；高風險操作皆寫稽核；僅啟用本案選單；GATE 2 PASS；**03-05 前合入 `dev` 供 03-10 後端與後台驗收**。

#### PR #8｜整合／E2E 測試與安全稽核（GATE 2）
- **目標模組**：`tests/e2e/`、API 實際串接（取代 Mock）、資安檢核。
- **前置**：PR #4、#6、#7 全數合入 `dev`。
- **核心交付物**：前後端串接；Datafaker 台灣擬真資料；E2E（瀏覽→加購→結帳→匯款回報→核對→出貨→退款回補）；OWASP Top 10（SQLi／XSS／CSRF）、限流與防列舉、後台強密碼、UAT 與正式資料隔離（UAT 不開放真實交易，頁面顯示測試環境標示）；備份與還原演練報告。
- **驗收標準**：獨立 QA／SECURITY（開發者不自驗）判定 `PASS`，附實測輸出於 `docs/evidence/`；**03-16 前完成，03-17 UAT 發布核准（董事長，當次人工核准）**。UAT 期間回饋以「退修」修補 PR 處理（≤ 2 輪），不新增卡號。

#### PR #9｜部署與驗收文件
- **目標模組**：`infrastructure/`、`docs/`。
- **前置**：PR #8；UAT 驗收（03-31）。
- **核心交付物**：部署設定範本（零憑證，機密走環境變數）、網域／SSL 步驟、存活巡檢與回滾預案、操作手冊與交接文件、政策頁範本、驗收證據彙整。
- **驗收標準**：文件與設定與實際一致且不虛構網址；GATE 2 PASS；**04-06 合併就緒，04-07 Production 上線核准（董事長，當次人工核准）**；部署動作本身不屬 PR、不隨合併自動發生。

### 3.3 XK-DOC-0048 頂層八目錄檢核矩陣（✓ ＝ 本卡主要異動；其餘須維持不被破壞）

| 卡號 | `README.md` | `AGENTS.md` | `.github/workflows/` | `docs/` | `frontend/` | `backend/` | `infrastructure/` | `tests/e2e/` |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| PR #1 | ✓ | ✓ | ✓ | ✓ | ✓（空骨架） | ✓（空骨架） | ✓ | ✓（空骨架） |
| PR #2 | — | — | — | ✓（資料字典） | — | ✓ | — | — |
| PR #3 | — | — | — | ✓ | — | ✓ | — | — |
| PR #4 | — | — | — | ✓（OpenAPI） | — | ✓ | — | — |
| PR #5 | — | — | — | ✓ | ✓ | — | — | — |
| PR #6 | — | — | — | ✓ | ✓ | — | — | — |
| PR #7 | — | — | — | ✓ | ✓（admin） | ✓（admin-support） | — | — |
| PR #8 | ✓（更新狀態） | — | ✓（E2E／CI 手動觸發） | ✓（evidence） | — | — | — | ✓ |
| PR #9 | ✓ | ✓（若規範更新） | — | ✓ | — | — | ✓ | — |

**每張卡共同檢核**：八項首層目錄在 PR 前後皆存在（空目錄保留 `.gitkeep`）；新增檔案落於上表所列目錄；不在首層新增第九個目錄；`README.md` 網址欄不填未驗證網址。

---

## 四、 每張 PR 的標準合併與五點連動檢核表

### 4.1 流程（依 `DEC-2026-1211-04／05`）

1. **拆卡與交底**：`DEVELOPER／DEVELOPER_AGENT` 依本檔拆卡（必要時細分子卡），產出每卡交底包（含 `XK-DOC-0048` 八項首層目錄與 `XK-DOC-0056` 派工前置交底檢核）。
2. **發送**：由 `DEVELOPER` 直接送開發任務（載體依 2026-12-28 結果；若為 Codex，brief 必含：IT 開發鐵律、`AGENTS.md`、`XK-DOC-0046` 標準 Merge Commit／禁 Squash、`XK-DOC-0023` 方案 B 零憑證、**零華威／遠雄資料**）。**GM 不代送、不略過 DEVELOPER**；SALES／DESIGN／ARCHITECT／QA／SECURITY／OPS 與獵頭 Bot 禁用 Codex。
3. **獨立驗收**：QA／SECURITY 以 GATE 2 獨立審查（開發者不自驗），判定與實測輸出入 PR 審查紀錄或 `docs/evidence/`。
4. **合併**：符合 `XK-DOC-0046` V8 條件後，以 `--merge` 合入 `dev`；**合併 `main`、UAT、Production 一律須董事長核准**。
5. **覆核**：GM 覆核拆卡、交底包與交付，並確認五點連動已完成。

### 4.2 每張 PR 必填檢核表（複製使用；PR 號 ____）

**A. `XK-DOC-0046` 標準合併**
- [ ] 工作分支自 `dev` 切出，PR 目標為 `dev`
- [ ] 合併方式為 `--merge`（two-parent merge commit）；**未使用 Squash Merge／Rebase／force-push**
- [ ] 合併後自遠端讀回 `dev` HEAD：確認為雙親提交、SHA 與 Tree 與審查所列一致
- [ ] PR 描述含 `XK-DOC-0056` 交底檢核、`XK-DOC-0048` 八目錄檢核、零憑證／零個資／零華威遠雄聲明

**B. `20_memory` 五點連動（依 `DEC-2026-1211-05` §四）**

| 節點 | 紀錄位置 | 本卡完成 |
| :-: | :-- | :-: |
| 1 | 任務卡 `20_memory/02_TASKS/active/XKS-2026-0002.yaml`：逐卡記 PR 編號、分支、PR 連結、commit SHA、QA 判定、合併狀態 | [ ] |
| 2 | 專案進度檔 `20_memory/03_PROJECTS/PROJ-2026-002-little-me/`：更新本檔 §3 拆卡表與整體進度 | [ ] |
| 3 | QA 審查報告（專案倉 `docs/evidence/` 或 PR 審查紀錄）：實測輸出與獨立 QA 判定 | [ ] |
| 4 | 每日日誌 `20_memory/04_DAILY_LOG/YYYY-MM-DD.md`：當日開立／退修／合併事件 | [ ] |
| 5 | 結案／審批紀錄 `20_memory/05_APPROVALS/`：階段驗收、上線核准與董事長審批結果 | [ ] |

**C. 本卡特定**
- [ ] 本卡交付物與驗收標準（§3.2）逐條有證據
- [ ] 資產回收追蹤表（§2.3）已更新
- [ ] 若為窗口內卡（PR #3／#4／#5／#6）：確認未產生任何需董事長拍板之事項

---

## 五、 各部門關切點（依 2026-12-10 裁示由各部門從職責提出）

| 部門 | 關切點與本檔對策 |
| :-- | :-- |
| ARCHITECT | 三骨架倉僅 README；本檔 §2 於專案倉內自建最小骨架，凍結抽象介面後才允許業務依賴；PRD 凍結前須由獨立角色覆核狀態機與資料表。 |
| DEVELOPER | 開發載體 2027-01-05 後未定，PR #1 起排在 01-18，故 12/28 決議為關鍵路徑；同時在途 PR ≤ 2，避免單人派工過載。 |
| QA | 每張 PR 皆須獨立 GATE 2；PR #8 為整合收斂，須保留 03-15–03-16 兩天審查時間，不可壓縮。 |
| SECURITY | 訂單查詢防列舉、匯款回報防灌單、後台稽核、UAT 不開放真實交易；機密僅環境變數；客戶匯款資訊不經 GitHub 與 AI。 |
| DESIGN | 視覺定稿（01-29）為 PR #5 前置；窗口內無真實素材，Lookbook 以占位圖驗收；穿搭照不入 Git。 |
| OPS | 保固、付款比例等需簽約前定案（稅別已於 D6 定案為未稅另加 5%）（見 `stage3a-quote-and-contract-draft.md`）；消保法揭露資料（公司名稱、客服資訊）為上線阻擋項；子手冊缺漏已標註。 |

---

## 六、 待確認事項與後續

- **待董事長（皆【待董事長核准後執行】）**：① 12/28 開發載體與 DEVELOPER 編制；② ~~專案倉命名與建倉核准~~ 已由 2026-12-11 22:27 董事長 D3／D4 裁示**新建 `xk2022/xk-app-littleme`**完成（先前沿用 `xk-shop-little-me` 之裁示已被取代；舊兩倉僅作參考）；PR #1 範圍核准仍待於 ≤ 01-15 前確認；③ 報價與合約草稿之 5 項簽核前確認（見報價合約草稿第三部分）。
- **待客戶**：16 項待確認清單（Stage 1 §十）須於 01-22 前答覆。
- **本檔不構成**：開發派工、建倉、對外寄送或任何費用承諾。
- **下一步**：2026-12-28 載體與編制評估 → 董事長核准報價／合約後由 GM 起草客戶版（不寄出）→ 2027-01-11 開工（W1：PRD 凍結作業）→ 01-18 起 DEVELOPER 依本檔派 PR #1。
