# CM-009A-V 核心原始碼盤點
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