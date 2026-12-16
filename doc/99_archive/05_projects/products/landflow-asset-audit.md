# CM-009A-V 核心原始碼盤點
> **狀態：已封存**｜僅供溯源，不作現行規範。

2026-12-01，In Review。前輪19庫 README，新增 Showcase registry 發現 xk-template-lp（共20個已識別候選，非完整清冊）。本輪六個固定版本的選定原始碼/套件/發布契約查核，非全庫審計。
| Repo | SHA | 已讀路徑及發現 |
|---|---|---|
| xk-template-lp | bed3c363106b41f3d62c60e5b6bfc55f7bff0a5d | README, frontend/package.json, frontend/src/app/page.tsx, config/industry-types.ts, config/industries.ts, components/industry-page.tsx（後三者在 frontend/src）；六產業資料與固定排列 renderer，圖示白名單，未知產業不 fallback |
| xk-website | 5ba9b1d6b351f247ad78a79d8fb9d8ef2df69b9c | frontend/package.json, src/app/page.tsx, src/config/design-collection.ts（src在frontend）；三風格 registry、freeze、anchor、SEO、共用路由 |
| xk-lp-march-tangbao | a41f672831f865c22f0bf04bf323b4bd249a61d1 | frontend/package.json, src/app/page.tsx, src/components/reservation-form.tsx；台北日期、日期 roundtrip、營業時段、摘要失效、外部測試入口；不可重用店家網址與庫存政策 |
| xk-lp-qiangang-windows | f3f7c33d5385764ed1caed9d93d37aa61b921f77 | frontend/package.json, src/app/page.tsx, src/components/inquiry.tsx；情境事件、focus、照片 object URL 清理、驗證分離；不等於上傳或預約 |
| xk-lp-honest-diecut | 4fbca72f5c169a6c08fbeece0db6a8d02e8d4d11 | frontend/package.json, src/app/page.tsx, src/components/quote-experience.tsx, frontend/tests/quote.test.ts；選樣保留欄位、錯誤焦點、摘要、正整數字串（含超 JS safe integer），不可擅自轉 Number |
| xk-website-showcase | a663e691c0b6ea4391f3eeea8ff0f9af7fa010f4 | config/showcases.json, doc/static-artifact.md；固定來源SHA/ZIP SHA256、限定Release URL、互斥輸入模式；不執行私有來源 |
套件宣告：template Next ^16.0.0 React ^19.2.0 Lucide ^0.468.0；windows Next ^16.2.0 React ^19.2.0 Lucide ^0.577.0；march/honest Next ^16.4.6 React ^19.3.1 Lucide ^1.77.0；website Next 16.4.6 React 19.3.1 Lucide ^1.74.0。皆 Node24；不代表實際 lock 版本或可安裝性。統一依賴需查 lock、license、漏洞及 build。讀取為選定檔案片段，未執行測試。
萃取優先：template Industry 契約/registry→PageSpec；website style/route→Design/Route Registry；honest 純驗證與摘要→Form Core；march 日期/時段→業務 adapter；windows 情境/焦點/本機照片→互動 adapter；Hub 固定產物→Publisher contract。共用行為重寫或抽取須先核對授權與測試，禁止複製客戶資料/品牌/URL。其餘14候選仍需固定SHA、逐庫原始碼、lock、授權、CI及發布查核；不聲稱全量完成。
## V2 補查 14 庫
以下均已讀固定 SHA 的 package.json 與首頁入口（一般 frontend/src/app/page.tsx；青雲及蕋咖啡為根 package.json/src/app/page.tsx；元廣為 frontend/src/App.tsx）。僅選定入口與 import/宣告證據，不代表被引用元件已逐行審計或測試通過。
| Repo | SHA | 框架宣告 | 候選能力 |
|---|---|---|---|
| xk-lp-hongjia-birdnest | 3f3e98e8372e47ee4f93d13154b8c93e131d5d62 | Next 16.4.6 | GiftingProvider、GiftEntry/GiftForm、responsive srcset |
| xk-lp-longtong-logistics | 015dc3ab1b945c01a2123ff04c7fc7aaa5cbcc6d | Next ^16.4.6 | BatchForm、example diagram |
| xk-website-lp-campaign | dac4b4952ee2f44e8814fb6b5ffd97ae1e211fc1 | Next ^16.0.0 | BriefTool、ScenarioStart、pricing publish gate |
| xk-corp-truck-transport | cc47d52291bb92c0ecaec296b9baa6849ae68f96 | Next ^16.0.0 | shared CTA、FactNote、metadata |
| xk-lp-qingyun-packaging | 63ff40c8149a50161f2cefe0d3e62a1a9ad736b8 | Next ^16.4.6 | InquiryTool、packing/materials route；根目錄 |
| xk-lp-yupinyuan-bento | a1222234c5183cca3c37a86912b29d36047f019b | Next 16.4.6 | GroupOrderForm、delivery verification/address match |
| xk-lp-guanghai-software | cb3abaf7b3cc4a027b2c969e1d114a8480af5b3b | Next ^16.4.6 | DemandTool、虛構流程標示 |
| xk-brand-shengfengyang | a5b58405c1829b154b2791502f32905e37fb162c | Next 16.4.6 | ProductCard、series、metadata |
| xk-brand-rui-cafe | 00880db13b70649f75710b0e0d754c9db1d82e8b | Next 16.4.6 | Photo、TextLink、AI示意、metadata；根目錄 |
| xk-brand-hongjia-birdnest | 8cf7a42ccf2243885bff8562b736e1498cceee32 | Next 16.4.6 | JournalList、picture、metadata |
| xk-lp-esan-interior | 3d8c47454ca5dc456454536c034783044d45154c | Next ^16.0.0 | ConsultationLink、ExternalLink、MaterialStudy |
| xk-lp-taiyang-logistics | 04bfdf1b0992da33a8a55c0b667b7539f98f1dd9 | Next ^16.4.6 | QuoteTool、ExampleLink、PortCards |
| xk-lp-consulting-chengce | 4f15707778d8f0bcac44e9ec5f91a9ec4ca08390 | Next ^16.0.0 | 獨立 Header/Footer/Hero/About/Services/Consultant/Audience/Process/Faq/Contact |
| xk-brand-yuan-guang-pcb | b0be0f039d8c69d1df8567322b59a761341b1bf4 | Vite ^7.2.0 | parseLocation、lazy pages、metadata、PageBoundary、axe dependency |
20/20 已識別候選完成固定版本選定原始碼/發布契約盤點；非完整組織清冊。青雲/蕋咖啡在所查SHA仍為根目錄結構，元廣Vite不強制遷移；Next版本宣告不一致。尚未逐庫核對 lockfile、授權、全部依賴、完整CI與被引用元件行為；不量化重用率。