> **狀態：已封存**｜僅供溯源，不作現行規範。

三月手工湯包 × 私房冷滷味

https://showcase.xplorekaleidoscope.com/march-tangbao/

XK SYSTEM 自主規劃的在地餐飲一頁式網站展示案例，提供門市資訊、導航、餐點介紹與滷味預留詢問。

本專案為 XK SYSTEM 自主規劃的網站展示案例（Self-Initiated Demonstration Project），不代表店家已正式委託或確認所有展示資料。

專案資訊
項目 內容
專案名稱 三月手工湯包 × 私房冷滷味
Repository xk-lp-march-tangbao
網站類型 Landing Page（一頁式行銷網站）
專案狀態 portfolio
主要使用者 在地消費者、附近居民及潛在顧客
核心用途 提供門市資訊、餐點介紹、導航及滷味預留詢問
專案性質 XK 自主規劃展示案例
作品集分類 P01 Website Development
服務對應 R01 網站建置服務 / W01 一頁式網站
網站用途
專案目標

透過繁體中文一頁式網站，展示在地餐飲店家的品牌與商品資訊，協助訪客快速取得門市資訊、規劃到店路線，以及整理滷味預留需求。

主要使用者
想了解店家餐點與商品的消費者。
想查詢門市地址與營業時間的附近居民。
想事先整理滷味預留需求的顧客。
核心功能
門市資訊
顯示門市地址及營業時間。
提供門市相關資訊。
提供多個入口開啟 Google Maps 導航。
餐點介紹
展示手工湯包及私房冷滷味。
提供餐點圖片與品項資訊。
菜單及供應情況以門市公告為準。
滷味預留詢問
選擇冰鎮鴨翅及香滷豆干。
填寫各品項預留份數。
選擇希望取餐時間。
自動產生可供複製的詢問訊息。
行動裝置操作
提供手機瀏覽與操作介面。
支援複製預留詢問內容。
複製功能無法使用時，提供手動複製方式。
功能限制
預留表單僅產生詢問訊息，不代表訂單已成立。
預留需求須以店家實際回覆為準。
表單資料僅保留於當頁記憶體，重新整理後會清空。
本專案不提供線上付款、購物車或訂單後台。
不具備獨立的會員及客戶管理系統。
網站網址
類型 網址
作品集展示網站 https://showcase.xplorekaleidoscope.com/march-tangbao/
正式店家營運網站 不適用（自主展示案例）
提案展示 不適用
中央展示部署

所有 XK SYSTEM 作品集展示網站統一透過 XK Showcase Hub 建置及部署。

項目 設定
展示部署 Repository xk2022/xk-showcase
Repository URL https://github.com/xk2022/xk-showcase
展示平台 GitHub Pages
展示網域 https://showcase.xplorekaleidoscope.com
本專案 Slug march-tangbao
Base Path /march-tangbao
完整展示網址 https://showcase.xplorekaleidoscope.com/march-tangbao/
部署管理方式 中央 GitHub Actions
原始碼 Repository xk2022/xk-lp-march-tangbao
中央部署原則
本 Repo 負責網站原始碼、功能開發、測試及技術文件。
本 Repo 不自行發布 GitHub Pages。
中央展示 Repo 透過 config/showcases.json 登記本專案。
中央建置程式取得本 Repo 指定版本的原始碼。
依照展示路徑 /march-tangbao/ 執行靜態建置。
建置成功後，由中央 GitHub Actions 統一部署。

中央展示設定：

xk-showcase/config/showcases.json

中央部署流程：

xk-showcase/.github/workflows/

更新展示網站
在本 Repo 完成程式修改。
執行 ESLint、TypeScript 及 Playwright 驗收。
將通過驗收的變更合併至 main。
前往 xk-showcase 執行中央 Showcase Workflow。
確認中央建置及部署成功。
檢查正式展示網址與主要互動功能。

目前以中央 Workflow 手動觸發為原則。若未來導入跨 Repository 自動觸發，應同步更新本節。

專案交付資訊
項目 內容
交付類型 作品集展示
專案狀態 portfolio
展示狀態 LIVE（展示版已發布）
維護狀態 依專案實際維護安排確認
原始碼 Repository GitHub
展示部署 XK Showcase Hub
正式營運 不適用（自主展示案例）

作品集展示已發布，不代表網站已正式交付店家或正式營運。

技術架構
項目 技術或服務
Frontend Next.js 16 / React 19
Language TypeScript 5
Styling Tailwind CSS 4
UI Icons Lucide React
Backend 不適用（目前以靜態展示及前端互動為主）
Database 不適用
CMS 不適用
Testing Playwright
Hosting GitHub Pages（由 XK Showcase Hub 管理）
CI/CD 個別 Repo CI（如有）/ 中央 Showcase Actions
Runtime Node.js 24.x
Package Manager npm
專案結構
text
xk-lp-march-tangbao/
├── .github/
│ └── workflows/
├── doc/
├── public/
│ └── food/
├── scripts/
├── src/
│ ├── app/
│ ├── components/
│ └── config/
├── tests/
├── .nvmrc
├── package.json
├── package-lock.json
├── next.config.ts
├── playwright.config.ts
├── tsconfig.json
├── VERIFICATION.md
└── README.md

主要目錄說明
路徑 用途
src/app/ Next.js App Router、頁面、全站樣式及 SEO
src/components/ 網站 UI 與互動元件
src/config/store.ts 門市資訊、營業時間、菜單及聯絡方式
src/config/site.ts 網站網址及 XK 官網相關設定
public/food/ 餐點圖片及插圖
scripts/ GitHub Pages 靜態發布檔案處理
tests/ Playwright 瀏覽器驗收
.github/workflows/ 個別專案 CI 或測試流程（如有）
開發與執行
環境需求
Node.js 24.x
npm
Git
安裝環境
bash
nvm install
nvm use
npm ci

本機開發
bash
npm run dev

開啟：

http://localhost:3000/

若 3000 Port 已被使用：

bash
npm run dev -- --port 3001

開啟：

http://localhost:3001/

程式碼檢查
bash
npm run lint
npm run typecheck

正式建置
bash
npm run build

建置完成後可以執行：

bash
npm run start

預覽正式建置結果。

靜態展示建置規範

本專案需符合 XK Showcase Hub 的靜態網站輸出規範。

展示路徑
text
/march-tangbao/

網站的 CSS、JavaScript、圖片及其他靜態資源必須正確使用展示路徑。

SEO 與網址設定
Canonical URL。
Open Graph URL。
Sitemap。
Robots。
網站圖示。
結構化資料（如適用）。

Canonical URL：

text
https://showcase.xplorekaleidoscope.com/march-tangbao/

靜態資源檢查
out/index.html 存在。
CSS、JavaScript 及圖片資源可正確載入。
所有資源均位於 /march-tangbao/ 路徑下。
不存在錯誤的根目錄絕對路徑。
Sitemap 可正常產生。
網站內部連結可以正常使用。
功能限制

GitHub Pages 僅提供靜態網站託管，不支援直接執行一般伺服器端程式。

若未來需要登入、資料庫、訂單處理、付款或其他後端服務，應另行規劃 Backend 或第三方服務。

部署資訊
項目 設定
Source Repository xk2022/xk-lp-march-tangbao
Source Branch main
Deployment Repository xk2022/xk-showcase
Deployment Platform GitHub Pages
Build Runtime Node.js 24
Showcase Domain showcase.xplorekaleidoscope.com
Base Path /march-tangbao
Source Build Output out/
Central Deployment Directory march-tangbao/
GitHub Actions

本 Repo 的 CI（如有）主要負責：

安裝 Node.js 24。
安裝專案依賴套件。
執行 ESLint。
執行 TypeScript 型別檢查。
執行 Next.js 靜態建置。
執行 Chromium 瀏覽器驗收。

中央 GitHub Actions 負責：

取得本專案原始碼。
執行中央建置流程。
驗證靜態輸出。
整合所有 Showcase 網站。
統一發布 GitHub Pages。

本 Repo 不需要另外建立 GitHub Pages 部署流程。

本機重現展示建置
bash
PAGES_EXPORT=1 npm run build
npm run prepare:pages

本機預覽：

bash
python3 -m http.server 3001 --bind 127.0.0.1 --directory site

開啟：

http://localhost:3001/march-tangbao/

注意：site/ 為本機展示驗收輸出目錄，不是中央部署目錄。

測試與驗收
安裝 Chromium
bash
npx playwright install chromium

執行 GitHub Pages 驗收
bash
npm run test:pages

驗收範圍
六種螢幕寬度的響應式版面。
GitHub Pages 子路徑資源載入。
頁面導覽與互動操作。
滷味預留詢問表單。
Sitemap。
Robots.txt。
SEO 與社群分享資訊。
網站圖示。

歷次建置與瀏覽器驗收紀錄請參考：

VERIFICATION.md

門市資料維護

所有主要門市資料集中於：

src/config/store.ts

修改資料後應重新執行檢查、建置與驗收，再將變更合併至 main，並透過中央 Showcase Hub 發布。

資料 維護方式
門市地址 更新 store.address，並同步確認搬遷資訊
營業時間 更新 store.hours
湯包品項 更新 store.dumplings
冷滷味品項 更新 store.coldMenu
餐點圖片 更新 public/food/ 內的圖片
Instagram 更新 store.instagramUrl
LINE 確認正式網址後更新 store.lineUrl
資料核對注意事項

正式提供店家使用前，應與店家核對：

門市地址及 Google Maps 定位。
實際營業時間與公休日。
Instagram 與 LINE 聯絡網址。
餐點品項及售價。
每份餐點的份量。
商品供應情況。
餐點照片及圖片使用權。

目前營業時間資料依公開 Instagram 簡介整理，正式使用前仍應取得店家確認。

未確認的菜單資料應保留適當提示，以門市公告為準。

相關文件
VERIFICATION.md：建置及驗收紀錄。
website-repository-naming.md：XK SYSTEM 網站專案 Repo 命名規範。
website-project-readme-template.md：XK SYSTEM 網站專案 README 範本。
XK Showcase Hub：中央展示與部署 Repository。
維護原則
修改門市資訊時，應以 src/config/store.ts 為主要資料來源。
修改網站網址或部署設定時，應同步檢查 SEO、Canonical、Open Graph 及 Sitemap。
修改靜態發布路徑時，應重新執行 GitHub Pages 驗收。
更新餐點圖片時，應確認圖片授權及替代文字。
修改表單功能時，應確認預留訊息內容與複製操作正常。
正式發布前，應再次核對所有店家資訊。
個別 Repo 不負責 GitHub Pages 發布，所有作品集展示部署統一由 XK Showcase Hub 管理。
修改完成後，應確認中央展示網站成功更新。

XK SYSTEM

Website Development · P01

Self-Initiated Demonstration Project

本專案為 XK 自主規劃的網站展示案例，主要用於展示一頁式網站的資訊架構、視覺設計、行動裝置體驗及前端互動能力。
