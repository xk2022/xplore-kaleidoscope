# XK SYSTEM 三階段技術資產與產業產品化發展企劃

日期：2026-12-14（Asia/Taipei）
狀態：STRATEGIC_PLAN_DRAFT｜公司備案，非 confirmed 規範、非工程派工或發布授權
來源：董事長與 ChatGPT 本日共用底座、產業產品線及命名討論。
已確認管理方向：V2.0 三庫重構、八分支 Library 語意、庫內統一跨庫獨立版本；完整能力目錄及16項優先評估；Foundation 命名與全面改名規劃（暫不執行）。六大底座與產業產品線為建議藍圖，待正式決策。

## 四層架構：從共用底座到客戶交付

```text
第 4 層｜客戶交付（xk-app-*）：例如御品園，獨立部署與資料隔離
    ↓ 套用版本化產業產品
第 3 層｜產業產品（xk-product-*，候選）：Restaurant／XK Order Food 方向
    ↓ 按需組裝
第 2 層｜共用業務模組（xk-module-*，候選）：Commerce／Order、Notify、Report 等
    ↓ 引用共用底座
第 1 層｜XK Foundation：Core、Identity、Admin；長期另含 Storefront、Integration、Testing
```

前三層是本企劃的三個資產發展階段；第四層是客戶套用與交付，不是第四個資產開發階段。Admin Shell 屬 Foundation，Food 產業功能屬 Product；客戶資料與個案設定留在交付層。御品園為參考案例，不代表已接上共用底座。工程範本（`xk-template-*`）是支援工具，不另算一層。

2026-12-16：原 Base 倉庫已由董事長原地更名為 [`xk-foundation-core`](https://github.com/xk2022/xk-foundation-core)。GitHub 讀回倉庫 ID 仍為 `1478104529`，舊名稱導向同一倉庫，`dev` 與原工作分支皆保留。此次僅更名 GitHub 倉庫，未改 Maven、Java、npm 命名，也未晉升、部署或發布；既有全面命名計畫仍另案處理。

同日，原 UPMS 倉庫由董事長原地更名為 [`xk-foundation-identity`](https://github.com/xk2022/xk-foundation-identity)。新舊名稱均讀回同一私有倉庫 ID `1478104996`；`dev`（`87ecc19`）及既有候選（`0fc5886`）保留。此更名未修改依賴設定，也未解除原有安全阻擋。

## 第一階段｜Foundation 技術底座標準化
目標：建立可重複使用的 Java 21 / Spring Boot 4.2.x / PostgreSQL 17.x 與 React/TS/Vite 技術底座，公開前台依公司規範採 Next.js。
- 既有三庫目標映射：xk-base → xk-foundation-core；xk-upms → xk-foundation-identity；xk-adm → xk-foundation-admin。保留原庫 ID、歷史、分支、PR；不刪除重建。
- 全面改名候選：Maven artifact 採 xk-foundation-core-*、xk-foundation-identity-*、xk-foundation-bom；Java 採 com.xk.foundation.core / identity；npm 採 @xk-system/foundation-admin-*。保留 com.xk groupId 與 @xk-system scope 為建議。Admin 後端僅候選，不自動授權。
- Core：Contract、Web、Persistence、DB TLS、Security、PII、Audit、BOM；Identity：Core、Starter、選配 Tenant；Admin：tsconfig、eslint-config、design-tokens、api-client、auth-session、rbac、ui、admin-shell、i18n。
- 長期六大底座：Core、Identity、Admin、Storefront（主題、版型、SEO、無障礙）、Integration（HTTP、事件、外部適配）、Testing（測試與合成資料）。後三者先在既有授權範圍驗證，非新庫授權；Testing 不進營運依賴。基礎設施與開發工具先沿用 Template。
- Golden Path：隔離合成 Consumer 驗證登入、權限、CRUD、API、Migration、單租戶及選配多租戶；RMP 首驗候選，先釐清 DEC-0012 生效及 LeadFlow 首驗衝突。
- 驗收：固定 SHA/Tree、可重建封裝、契約/安全/架構/相容性測試、遷移與回復指南。Registry 仍須 SM-005、實戰及管理核准；未核准維持固定 SHA 快照。

## 第二階段｜Module 共用能力產品化
目標：以實證抽離通用能力，不將 Core 變成業務大雜燴。
- 優先16項：Test Support、Idempotency、Observability、HTTP Integration、Cache、Validation、Crypto、Import、Notify、Workflow、Scheduler、Report、OSS、Time、Lock、Event。
- 完整 Capability Catalog 另涵蓋 Query、Transaction、Migration、Concurrency、Data Scope、Sequence、History、Batch、Archive、Outbox/Inbox、Retry、Resilience、Task、State Machine、文件/在地化、UPMS/ADM 擴充及 DX 工具；去重、明確責任與非責任。
- 候選領域：Commerce（Catalog、Pricing、Order、Customer、Payment、Availability、Report）、CRM、OSS、Notify、Report、Workflow；既有 Pay/RAG 藍圖保留。命名 xk-module-* 僅候選。
- 三振法則：第一案內建、第二案微調、第三案實質同需求才抽離；DEC-0012 破例不得擴張。Package → Artifact → Repository，禁止空模組；ADMIN 核心3＋擴充4上限維持，TOM/FMS 平級例外不延伸推定。
- 優先 JDK/Spring/PostgreSQL 與已核准依賴；新增依賴須驗證版本、授權、安全、傳遞依賴、維護與成本，不預設外部中介服務。
- 驗收：三案固定來源證據、責任差異、Consumer Test、維護效益、獨立版本與適用核准。商品庫存與餐飲每日配額、出貨與製作流程不得強制共用狀態機。

## 第三階段｜Product 產業標準產品化
目標：依營運模式而非商品種類建立可重複交付產品。
| 產品線候選 | 參考 | 專屬能力 |
|---|---|---|
| Retail | Little Me、未來冷凍湯包 | SKU、購物車、庫存、配送、售後；食品批號效期與冷鏈選配 |
| Restaurant | 御品園 | 菜單、加料、取餐、每日配額、接單/製作、團訂 |
| Logistics | 隆通貨運 | 託運、派車、司機車輛、簽收、運費對帳 |
| Sales | 汽車銷售需求 | CRM、預約、報價、成交追蹤 |
| Membership | 扶青 RMP | 組織、年度職務、會員、活動、會費 |

候選 Repo 前綴：xk-product-*；客戶交付維持 xk-app-*，工程範本 xk-template-*。顧客前台共用元件與產業模板、品牌客製；Admin Shell 共用並載入產業功能；後端以共用技術及領域模組組裝，產品保留業務規則；客戶獨立部署與資料隔離。中央入口、SSO、多租戶 SaaS 為後續另案評估，不預設共用資料庫。
商業模式候選：建置、授權、客製、維運、功能擴充、成熟後訂閱；原始碼買斷須先確認合約及共用資產智慧財產權。
驗收：實際客戶導入、可重複交付、版本升級/回滾、資料隔離、工時及維護成本量測；不以主觀重用百分比當實證。

## 執行與治理
- 三階段為成熟度路線，非強制時程；既有 Little Me、御品園已晉升 release/uat 的紀錄不等於部署或客戶驗收，交付優先，不因本案重構。
- 正式參考庫 xk-app-littleme、xk-app-yupinyuan-ordering；舊試作庫僅歷史參考。其他產品依實際正式庫確認。
- 依 DOC-0046、0066、0071、0074、DEC-0008、DEC-0012 及最新索引查核；DEC-0012 publication_status 曾為 candidate，須核對正式合併證據。正式規範變更走 B 級 PR、獨立覆核與董事長核准，不由 AI 自行合併。
- 原 V2.0 Master、Enterprise Capability Extension、Golden Path、Foundation Rename 規劃統一整合，不建立平行工單體系。先做規範衝突、能力目錄、依賴與外部整合唯讀盤點、遷移計畫；實際改名另核准。
- KPI 建議：初始化工時、重複開發工時、實際採用產品數、版本可追溯率、回歸通過率、維護成本與毛利；先量測基準再設定目標。
- 本備案不授權新 Repo、改名、修改產品或共用庫程式、CI/CD、發布、部署、採購或解除阻擋。新增現金支出 NT$0。
- 下一步：GM 讀取本備案，依既有工單/決策索引確認正式企劃與 ADR 是否需提 B 級 PR；不得把候選藍圖當成已生效規範。
