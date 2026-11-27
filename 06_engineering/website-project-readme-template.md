---
id: XK-DOC-0048
kind: document
title: XK SYSTEM 網站專案 README 範本
status: reference
source: doc/04_engineering/website-project-readme-template.md
---

# XK SYSTEM 網站專案 README 範本

文件版本 1.0 · [原始文件](../doc/04_engineering/website-project-readme-template.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/website-project-readme-template.md)

適用範圍：XK SYSTEM 所有新建的網站專案。

本文件定義網站專案 README.md 的統一格式，確保每個 Repo 都能清楚記錄專案用途、網站類型、交付狀態、技術架構及統一展示部署資訊。

## 1. 使用原則
- 每個網站專案 Repo 都應具有 README.md。
- 每個網站專案保留獨立的原始碼 Repo，依照 website-repository-naming.md 命名。
   所有作品集展示網站統一透過 xk2022/xk-website-showcase 建置及部署。
   個別網站 Repo 原則上不自行部署 GitHub Pages。
   個別專案應能依照中央展示平台的規格輸出可部署的靜態網站。
   README 應區分原始碼位置、展示部署位置及正式營運網址。
   專案資訊應反映實際狀態，不得填寫尚未確認或不存在的網址。
   不得在 README 公開 API Key、密碼、Token 或其他敏感資訊。

## 2. README 標準範本

以下內容可直接複製至新建網站 Repo 的 README.md，並依照專案實際情況修改。

專案名稱
用一句話說明網站的主要用途與提供的服務。

### 專案資訊

| 項目 | 內容 |
| --- | --- |
| 專案名稱 | 專案正式名稱 |
| Repository | xk-<類型>-<主題> |
| 網站類型 | Landing Page / Corporate Website / Brand Website / E-commerce / Web Application |
| 專案狀態 | proposal / development / production / portfolio / archived |
| 主要使用者 | 主要使用網站的對象 |
| 核心用途 | 使用者透過網站主要完成的事情 |
| 專案性質 | 客戶委託 / XK 自主規劃 / 內部專案 |
| 最後更新 | YYYY-MM-DD |
網站用途
專案目標

說明本網站建立的目的，以及希望解決的問題。

主要使用者

說明網站的目標使用者，例如：

一般消費者。
企業客戶。
潛在客戶。
內部管理人員。
系統操作人員。

### 核心功能


列出本網站主要提供的功能：

功能一。
功能二。
功能三。

### 功能限制


說明目前尚未提供或不包含的功能，避免閱讀者誤認網站具有尚未實作的能力。


### 網站網址

| 類型 | 網址 |
| --- | --- |
| 作品集展示 | https://showcase.xplorekaleidoscope.com/<slug>/ |
| 正式營運網站 | 依實際情況填寫 |
| 提案展示 | 依實際情況填寫 |
| 其他網址 | 依實際情況填寫 |

沒有對應網址時可以刪除該欄位。

中央展示部署

所有作品集展示網站統一透過以下 Repository 管理：

項目 設定
展示部署 Repository xk2022/xk-website-showcase
展示平台 GitHub Pages
統一展示網域 https://showcase.xplorekaleidoscope.com
本專案展示路徑 /<slug>/
完整展示網址 https://showcase.xplorekaleidoscope.com/<slug>/
部署管理方式 中央 GitHub Actions
原始碼 Repository 本專案 Repo

### 展示路徑（Slug）


每個網站應在中央展示平台具有唯一的 Slug。

例如：

專案 Slug 展示網址
三月手工湯包 march-tangbao https://showcase.xplorekaleidoscope.com/march-tangbao/
宏能興業 honest https://showcase.xplorekaleidoscope.com/honest/
新增專案 <slug> https://showcase.xplorekaleidoscope.com/<slug>/

Slug 使用小寫英文字母、數字及連字號，並確保唯一。

Slug 是展示部署路徑，不一定等於 Repo 名稱中的主題名稱。


### 中央部署流程

個別網站 Repo 維護完整原始碼。
將專案登記至 xk-showcase/config/showcases.json。
設定專案的原始碼 Repository、Branch 或 Tag。
設定靜態輸出所需的環境變數及展示路徑。
中央建置以 `frontend/` 為工作目錄安裝依賴、執行測試及建置。從 Repo 根目錄收集 Next.js 的 `frontend/out/` 或 Vite 的 `frontend/dist/`。搬移既有專案時，同步更新中央建置工作目錄、快取鎖檔路徑、Docker build context 與部署設定，再驗證展示網址。
逐一執行網站建置及靜態資源檢查。
將各網站輸出內容組合至對應的展示子目錄。
產生展示首頁、robots.txt 及 manifest.json。
所有網站建置成功後，由中央 GitHub Actions 統一發布。

中央部署 Repository：

https://github.com/xk2022/xk-website-showcase

中央展示網址：

https://showcase.xplorekaleidoscope.com/


### 專案交付資訊

| 項目 | 內容 |
| --- | --- |
| 交付類型 | 正式網站 / 提案 / 作品集 / 內部系統 |
| 專案狀態 | proposal / development / production / portfolio / archived |
| 展示狀態 | 未登記 / 已登記 / 已發布 |
| 維護狀態 | 持續維護 / 暫停維護 / 停止維護 |
| 部署管理 | XK Showcase Hub |
| 備註 | 其他必要的交付資訊 |

注意：作品集展示已發布，不代表網站已正式交付或正式營運。


### 技術架構

| 項目 | 技術或服務 |
| --- | --- |
| Frontend | 技術名稱 |
| Backend | 技術名稱 / 不適用 |
| Database | 資料庫名稱 / 不適用 |
| CMS | CMS 名稱 / 不適用 |
| Styling | CSS / Tailwind CSS 等 |
| Testing | 測試工具 / 不適用 |
| Runtime | Node.js 或其他執行環境 |
| Package Manager | npm / pnpm / yarn |
| Hosting | XK Showcase Hub / 其他正式部署平台 |

只列出專案實際使用的技術，不需要為了填滿表格而列出不適用的項目。


### 專案結構

```text
project/
├── .github/workflows/
├── docs/
├── frontend/
│   ├── package.json
│   ├── src/
│   └── public/
├── backend/
├── infrastructure/
├── tests/e2e/
├── AGENTS.md
└── README.md
```

LP、CORP、BRAND、SHOP、APP 採相同首層。純前端專案也保留 `frontend/`，靜態 HTML 的入口放在 `frontend/index.html`。未啟用的共用目錄可用 `.gitkeep` 保留。前端套件、鎖定檔、框架設定及資產放在 `frontend/`；工作流程與跨元件文件留在根目錄。


### 開發與執行


### 環境需求


列出執行專案所需的環境及版本。

例如：

Node.js：版本需求。
Package Manager：npm / pnpm / yarn。
以下命令在同一個 shell 執行。


### 安裝套件

```bash
cd frontend
npm ci
```

本機開發
```bash
npm run dev
```

程式碼檢查
```bash
npm run lint
npm run typecheck
```

上述指令依專案實際設定調整，不適用的指令應刪除。


### 正式建置

```bash
npm run build
```

依照專案架構說明建置方式及輸出目錄。

靜態展示建置規範

需要登記至 XK Showcase Hub 的網站，必須符合中央展示部署要求。

## 1. 靜態輸出

專案應支援靜態網站輸出。

預設輸出目錄：

```text
frontend/out/
```

必要入口檔案：

```text
frontend/out/index.html
```

若專案使用 Next.js，應依照中央展示平台的建置設定啟用 Static Export。

## 2. 展示路徑

網站必須支援自己的展示路徑，避免 CSS、JavaScript、圖片及其他靜態資源錯誤。

例如：

```text
/march-tangbao/
```

網站資源應正確指向：

```text
/march-tangbao/\_next/static/
```

不得將網站資源錯誤指向網域根目錄，造成不同作品集網站互相干擾。

## 3. SEO 與網址設定

應依照實際展示網址設定：

Canonical URL。
Open Graph URL。
Sitemap。
Robots。
結構化資料（如適用）。

每個網站的 Canonical URL 必須指向自己的展示路徑，不得全部指向 Showcase 首頁。

## 4. 靜態資源檢查

建置時應確認：

frontend/out/index.html 存在。
CSS、JavaScript 及圖片資源可正確載入。
所有資源均位於自己的展示路徑。
不存在錯誤的根目錄絕對路徑。
Sitemap 可正常產生。
網站內部連結可以正常使用。

## 5. 功能限制

GitHub Pages 僅提供靜態網站託管，不支援直接執行一般伺服器端程式。

若專案需要登入、資料庫、訂單處理、付款或其他後端服務，應使用獨立的 Backend 或第三方服務，並依照正式系統架構規劃。

GitHub Actions 與部署管理
個別網站 Repo

個別網站 Repo 不需要自行部署 GitHub Pages。

專案可依需求保留 GitHub Actions，執行：

ESLint。
TypeScript 型別檢查。
單元測試。
Playwright。
建置驗證。

這些工作屬於個別專案的品質檢查，不負責中央展示網站的發布。

中央展示 Repo

所有作品集網站統一由：

xk2022/xk-website-showcase

負責：

管理展示網站清單。
取得各專案指定版本的原始碼。
安裝依賴並執行建置。
檢查靜態輸出。
組合各網站展示目錄。
產生 Showcase 首頁。
統一部署 GitHub Pages。
更新展示網站

個別網站更新後：

將變更合併至來源 Repo 的指定 Branch。
確認個別專案的測試與建置正常。
前往 xk-showcase 執行 Showcase Hub Workflow。
等待所有登記網站完成建置及驗證。
確認中央部署成功。
檢查本專案展示網址及主要互動功能。

目前採用手動觸發中央 Workflow 的方式。若未來導入跨 Repository 自動觸發，再依照實際部署機制更新本節。


### 測試與驗收

測試範圍

依照專案功能選擇適合的測試項目：

桌面版與手機版響應式版面。
網站導覽及內部連結。
表單與互動功能。
靜態資源載入。
展示路徑正確性。
SEO 與社群分享資訊。
瀏覽器相容性。
無障礙基本檢查。
驗收紀錄

記錄測試工具、執行方式及驗收結果。

例如：

VERIFICATION.md


### 維護資訊

專案維護狀態：
主要維護範圍：
已知限制：
其他維護備註：

### 相關文件

website-repository-naming.md：XK SYSTEM 網站專案 Repo 命名規範。
website-project-readme-template.md：XK SYSTEM 網站專案 README 範本。
xk-showcase：中央展示與部署 Repository。
其他技術文件或專案規格：依實際情況補充。

## 3. 專案狀態定義

所有網站專案統一採用以下狀態：

| 狀態 | 英文代碼 | 定義 |
| --- | --- | --- |
| 提案展示 | proposal | 用於提案、概念驗證或客戶確認，尚未正式交付 |
| 開發中 | development | 正在開發、測試或調整 |
| 正式上線 | production | 已完成正式交付並上線提供服務 |
| 作品集展示 | portfolio | 主要用途為作品集或成果展示 |
| 已封存 | archived | 已停止維護或不再持續使用 |

狀態選擇原則：

一個專案同一時間只指定一個主要狀態。
狀態應依照目前主要交付目的及實際進度決定。
已正式上線的網站若持續維護，維持 production。
已完成但尚未正式上線的專案，不應標記為 production。
portfolio 用於以作品集展示為主要交付目的的專案，不應單純因為網站被放進作品集就變更正式網站狀態。
archived 代表專案已停止持續維護，不代表 Repo 必須刪除。

## 4. 不同網站類型的 README 撰寫重點
### 4.1 Landing Page：xk-lp-

應特別說明：

推廣活動或服務名稱。
目標客群。
主要行銷目的。
主要轉換行動。
表單或聯絡方式。
### 4.2 Corporate Website：xk-corp-

應特別說明：

公司或企業簡介。
主要服務項目。
服務區域。
合作流程。
聯絡方式。
### 4.3 Brand Website：xk-brand-

應特別說明：

品牌定位。
品牌故事。
主要產品系列。
品牌特色。
銷售通路或購買資訊。
### 4.4 E-commerce：xk-shop-

應特別說明：

商城經營主體。
商品類別。
購物流程。
訂單及付款功能。
配送或售後服務。
### 4.5 Web Application：xk-app-

應特別說明：

系統使用對象。
核心業務流程。
主要功能模組。
使用者權限。
資料管理及系統整合方式。

## 5. README 維護規範
專案建立時應完成基本資訊及網站用途。
網站網址或部署設定異動時，應同步更新。
專案狀態改變時，應更新專案資訊。
新增重要功能或模組時，應更新核心功能說明。
技術架構有重大異動時，應更新技術架構。
Showcase Slug 或中央展示設定異動時，應同步更新網址資訊。
專案封存時，應更新狀態並說明停止維護的情況。
不需要記錄每一次程式修改，詳細變更應透過 Git Commit、Git Tag 或其他變更紀錄管理。

## 6. 文件適用邊界

本文件僅定義網站專案 README 的資訊結構與維護原則。

以下內容應依照各自的專案文件或管理規範處理：

服務方案與報價代碼。
客戶管理資訊。
完整需求規格。
UI/UX 設計規範。
API 文件。
資料庫結構。
正式環境部署與維運操作手冊。
資安與權限管理文件。

README 的目的是讓閱讀者快速理解專案，不取代完整的技術文件或專案規格文件。

核心原則：每個網站保留獨立的原始碼 Repo，所有作品集展示網站統一交由 XK Showcase Hub 建置及部署。README 負責說明專案用途、交付狀態、技術架構及展示網址，中央 Repo 負責統一管理展示發布。
