# Week 02 — 網站架構、品牌視覺、網域與主機

品牌定名為探索萬象科技（Xplore Kaleidoscope），使用[正式 Logo 03](../../../assets/brand/logo/)。官網程式與發布紀錄由 [xk2022/xk-website](https://github.com/xk2022/xk-website) 管理。 官網分兩階段託管：階段一以 GitHub Actions 發布 GitHub Pages 靜態站，階段二正式上線採用 Vercel，詳見 [2026-11-20 決議](../../decisions/2026-11-20.md)。GitHub Pages 為靜態匯出，無 SSR 與 API routes。本文件中的 Vercel 設定屬正式上線階段的規劃。

- 專案名稱： Xplore Kaleidoscope
- 英文品牌： Xplore Kaleidoscope
- 品牌標語： Explore Possibilities. Create Digital Value.
- 技術標語： Building Digital Solutions with Web, Java & AI.
- 文件版本： 1.0
- 建置階段： Week 02
- 文件狀態： Planning
- 主要語言： 繁體中文（Traditional Chinese）

## 1. 本週目標

第二週的主要任務是建立 Xplore Kaleidoscope 的品牌視覺識別、官方網站架構，以及網域與主機部署規劃，並開始開發官方網站初版。

本週以實際建置為導向，將第一週完成的商業定位、服務項目、定價策略及客戶開發規劃，轉化為可以對外展示及取得潛在客戶的官方網站。

### 1.1 核心目標

- 建立正式品牌視覺識別系統。
- 完成 XK 幾何萬花筒 Logo 設計規格。
- 定義品牌色彩及中英文 Typography。
- 規劃官方網站 Sitemap 與頁面架構。
- 完成首頁內容及服務介紹文案。
- 確認網域、DNS 及部署架構。
- 建立 Next.js 官網專案。
- 完成第一版 Responsive 官方網站。
- 建立 GitHub 原始碼管理及部署流程（階段一 GitHub Pages，階段二正式上線 Vercel）。

### 1.2 本週交付成果

| 項目 | 預期成果 |
| --- | --- |
| 品牌識別 | Brand Identity Guidelines |
| Logo | XK 幾何萬花筒 Logo |
| 色彩系統 | Brand Color Palette |
| 字體系統 | Typography Guidelines |
| 網站架構 | Website Sitemap |
| 首頁文案 | Homepage Copywriting |
| 網域規劃 | Domain & DNS Configuration |
| 主機規劃 | Hosting & Deployment Architecture |
| 前端架構 | Next.js Project Structure |
| 官網初版 | Responsive Website MVP |

## 2. 品牌識別規劃

### 2.1 品牌定位

Xplore Kaleidoscope 是整合網站開發、Java 企業系統、系統架構、AI 應用及自動化服務的數位技術公司。

透過軟體工程與人工智慧技術，協助台灣及海外企業建立可靠、可擴展且具商業價值的數位解決方案。

### 2.2 品牌設計方向

正式品牌視覺以以下方向為基礎：

- 幾何萬花筒（Geometric Kaleidoscope）
- XK 字母組合（XK Monogram）
- 現代科技感
- 幾何對稱
- 多層次視覺結構
- 專業、國際化、可信賴

### 2.3 品牌識別文件

| 文件 | 說明 | 預定位置 |
| --- | --- | --- |
| `01_brand-identity_品牌視覺識別規範.md` | 完整品牌識別規範 | `week-02/` |
| `02_logo-guidelines_XK Logo 設計與使用規範.md` | Logo 設計與使用規範 | `week-02/` |
| `03_color-palette_品牌色彩系統規範.md` | 品牌色彩系統 | `week-02/` |
| `04_typography_品牌字體與排版規範.md` | 字體與排版規範 | `week-02/` |

### 2.4 品牌素材

預計建立以下素材：

- Primary Logo
- Horizontal Logo
- Symbol Logo
- XK Monogram
- Monochrome Logo
- Favicon
- Social Media Logo

正式 Logo 優先採用 SVG 格式，以確保不同尺寸下的顯示品質。

## 3. 官方網站規劃

### 3.1 網站定位

Xplore Kaleidoscope 官方網站是公司的主要數位門面，也是初期客戶開發及商業詢問的重要管道。

網站主要功能：

- 公司品牌介紹。
- 技術服務展示。
- 專業能力與技術堆疊介紹。
- AI 解決方案展示。
- 客戶專案詢問。
- 未來 SaaS 產品導流。

### 3.2 目標客群

- 台灣中小企業。
- 傳統產業及企業客戶。
- 專業服務公司。
- 數位代理商及技術合作夥伴。
- 海外 SMEs。
- 海外 Startups。

### 3.3 網站技術堆疊

| 技術層 | 採用技術 |
| --- | --- |
| 前端框架 | Next.js |
| UI Framework | React |
| 程式語言 | TypeScript |
| CSS Framework | Tailwind CSS |
| UI Components | shadcn/ui |
| Icon Library | Lucide Icons |
| 前端部署 | 階段一 GitHub Pages（靜態匯出，無 SSR、API routes）；階段二正式上線 Vercel |
| 原始碼管理 | GitHub |
| 後端 API | Java Spring Boot |
| 資料庫 | PostgreSQL |

### 3.4 預計網站頁面

| 頁面 | 路徑 | 說明 |
| --- | --- | --- |
| 首頁 | `/` | 品牌介紹及主要服務 |
| 服務項目 | `/services` | 服務介紹（單頁）；六大核心服務中的 R01–R05，R06 AI SaaS 產品於 `/solutions` 呈現 |
| AI 解決方案 | `/solutions` | AI 及企業自動化服務（單頁） |
| 作品集 | `/portfolio` | 技術作品集；詳頁 slug：`corporate-website`、`enterprise-management`、`integration-hub` |
| 關於我們 | `/about` | 公司介紹與技術能力 |
| 聯絡我們 | `/contact` | 客戶詢問與聯絡表單（尚無收件管道） |
| 隱私權政策 | `/privacy` | 草案（公開環境 404） |

以上為 xk-website 已實作的 URL，依 [2026-11-20 決議](../../decisions/2026-11-20.md)第 9 節。`/services/<子頁>`、`/solutions/ai-business-assistant`、`/insights*`、`/en*`、`/login`、`/app` 尚未實作，列為 **TODO**，詳見 `05_website-sitemap_官方網站資訊架構與網站地圖.md`。

備註：xk-website 的 `/services` 目前呈現五類技術服務（網站開發、Java 企業系統、系統整合與資料管理、AI 與自動化、雲端基礎架構），與六大分類的對應為 **TODO**。

初期優先完成首頁、服務項目、AI 解決方案、作品集、關於我們、聯絡我們及隱私權政策。

### 3.5 首頁內容規劃

首頁預計包含：

- Header / Navigation
- Hero Section
- Introduction
- Core Services
- Technology Stack
- AI Solutions
- XK AI Business Assistant
- Why Choose XK
- Contact / CTA
- Footer

### 3.6 首頁主要文案

主標題：

Explore Possibilities. Create Digital Value.

副標題：

Building Digital Solutions with Web, Java & AI.

中文介紹：

整合網站開發、企業系統、系統架構與人工智慧技術，協助企業打造可靠、有效率且具擴展性的數位解決方案。

主要行動按鈕：

- 開始專案洽詢
- 探索服務項目

## 4. 網域與 DNS 規劃

### 4.1 正式網域

`xplorekaleidoscope.com`

網域作為公司的主要官方識別及網站入口。

### 4.2 網域用途

| 項目 | 預計用途 |
| --- | --- |
| `xplorekaleidoscope.com` | 官方網站 |
| `www.xplorekaleidoscope.com` | 官方網站別名 |
| `api.xplorekaleidoscope.com` | Spring Boot API |
| `app.xplorekaleidoscope.com` | 未來 AI SaaS 平台 |
| `docs.xplorekaleidoscope.com` | 未來技術文件平台 |

上述為規劃用途，尚不代表所有子網域已建立。

### 4.3 DNS 規劃

| Record | Name | Target |
| --- | --- | --- |
| A / CNAME | `@` | 依 Vercel 指定設定 |
| CNAME | `www` | 依 Vercel 指定設定 |
| A / CNAME | `api` | Cloud VPS IP 或指定主機名稱 |
| CNAME | `app` | 未來依部署平台設定 |

實際 DNS 設定以網域註冊商及 Vercel 最新提供的設定值為準。

### 4.4 網域管理原則

- 網域應由公司或創辦人掌握。
- 啟用網域註冊商帳戶雙重驗證。
- 定期檢查網域到期日。
- DNS 設定需保留文件紀錄。
- 正式網站必須使用 HTTPS。

## 5. 主機與部署架構

### 5.1 部署策略

採用前後端分離架構。

Frontend：階段一 GitHub Pages（靜態匯出，無 SSR、API routes），階段二正式上線 Vercel

負責：

- Next.js 官方網站。
- React 使用者介面。
- 靜態資源及前端部署。
- 網站建置與發布。

Backend：Cloud VPS（TODO Pending：決議第 1 節要求正式上線的後端與資料庫一併以 Vercel 佈署，實作方式尚未決定；Cloud VPS 改列為備援方案）

負責：

- Java Spring Boot API。
- PostgreSQL。
- 未來 AI 服務。
- Docker 容器。
- 背景自動化服務。

### 5.2 系統架構

```text
        Internet
           |
           |
 xplorekaleidoscope.com
           |
           v
       Vercel CDN
           |
           v
    Next.js Website
           |
           |
  HTTPS API Requests
           |
           v
api.xplorekaleidoscope.com
           |
           v
       Cloud VPS
           |
     Docker Engine
           |
    +------+--------------+
    |                     |
    v                     v
Spring Boot API       PostgreSQL
    |
    v
Spring AI
    |
    v
OpenAI API
```

### 5.3 部署技術

| 項目 | 技術 |
| --- | --- |
| Frontend Hosting | Vercel |
| Backend Hosting | Cloud VPS |
| Containerization | Docker |
| Backend Framework | Spring Boot |
| AI Integration | Spring AI |
| Database | PostgreSQL |
| Version Control | GitHub |
| Secure Communication | HTTPS |

### 5.4 基礎安全要求

- API 必須使用 HTTPS。
- 資料庫不可直接暴露於公開網際網路。
- API 金鑰及機密資訊使用環境變數管理。
- 正式環境與開發環境分離。
- 定期備份資料庫。
- 限制 VPS 防火牆開放的連接埠。
- 建立基本服務監控及錯誤紀錄。

## 6. Next.js 官網開發規劃

### 6.1 專案位置

```text
frontend/website/
```

規劃路徑為 `frontend/website/`。現況：[xk2022/xk-website](https://github.com/xk2022/xk-website) 以 repo 根目錄為專案根（`package.json`、`src/` 在根目錄）。是否搬入 `frontend/website/` 為 **TODO Pending**，待專案負責人決定。

### 6.2 預計目錄架構

```text
frontend/website/
├── public/
│   ├── images/
│   ├── icons/
│   └── logo/
│
├── src/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   ├── globals.css
│   │   ├── services/
│   │   ├── solutions/
│   │   ├── about/
│   │   └── contact/
│   │
│   ├── components/
│   │   ├── layout/
│   │   ├── sections/
│   │   ├── shared/
│   │   └── ui/
│   │
│   ├── config/
│   ├── lib/
│   └── types/
│
├── package.json
├── tsconfig.json
└── README.md
```

### 6.3 開發原則

- 使用 Next.js App Router。
- 使用 TypeScript。
- 使用 Tailwind CSS。
- 使用 shadcn/ui 建立 UI 元件。
- 預設採用 React Server Components。
- 僅在需要互動時使用 Client Components。
- 建立可重複使用的元件。
- 使用響應式設計。
- 避免過度複雜的前端架構。

### 6.4 初版開發範圍

第一版以公司官方網站為主，不提前導入尚未需要的複雜功能。

必須完成：

- 品牌 Logo 及網站 Header。
- 首頁 Hero Section。
- 六大服務展示。
- 技術能力介紹。
- AI 解決方案介紹。
- About Section。
- Contact Section。
- Footer。
- Responsive Layout。
- 基本 SEO。

## 7. Week 02 工作時程

| 階段 | 工作項目 | 預期成果 |
| --- | --- | --- |
| Day 1 | 品牌識別規劃 | Brand Identity |
| Day 2 | Logo 與色彩系統 | Logo / Color Palette |
| Day 3 | 字體與網站架構 | Typography / Sitemap |
| Day 4 | 首頁文案與設計 | Homepage Copywriting |
| Day 5 | 網域及部署規劃 | Domain / Hosting |
| Day 6 | Next.js 專案建立 | Website Skeleton |
| Day 7 | 官網初版開發 | Website MVP |

實際執行時間可依品牌素材準備及開發進度調整。

## 8. 本週交付清單

### 8.1 品牌識別

- `01_brand-identity_品牌視覺識別規範.md`
- `02_logo-guidelines_XK Logo 設計與使用規範.md`
- `03_color-palette_品牌色彩系統規範.md`
- `04_typography_品牌字體與排版規範.md`
- XK Logo 初版
- Favicon

### 8.2 網站規劃

- `05_website-sitemap_官方網站資訊架構與網站地圖.md`
- `06_homepage-copywriting_官方網站首頁文案規劃.md`
- `08_website-architecture_官方網站 Next.js 技術架構設計.md`
- `09_website-mvp_官方網站 MVP 開發規格.md`
- 官網頁面規劃
- 首頁 UI 設計方向

### 8.3 網域及主機

- `07_domain-hosting_網域、DNS、主機與部署架構規劃.md`
- 確認網域管理權限
- DNS 規劃
- GitHub Pages 發布設定（階段一）
- Vercel 專案設定（階段二，Project 尚未指定）
- Cloud VPS 規劃（TODO Pending，備援方案）
- HTTPS 部署規劃

### 8.4 官網開發

- 建立 Next.js 專案
- 設定 TypeScript
- 設定 Tailwind CSS
- 安裝 shadcn/ui
- 建立共用元件
- 完成首頁初版
- 完成服務介紹
- 完成聯絡頁面
- 建立 GitHub 部署流程
- 確認官網庫的首次部署結果

## 9. GitHub 文件與專案目錄

本週預計建立以下結構：

```text
xplore-kaleidoscope/
│
├── doc/
│   ├── decisions/
│   │   └── 2026-11-20.md
│   └── 01_business-plan/
│       ├── week-01/
│       │   ├── README.md
│       │   ├── 00_company-profile.md（另有中文版 00_公司介紹.md）
│       │   ├── 01_brand-positioning.md（中文版 01_品牌定位.md）
│       │   ├── 02_service-catalog.md（中文版 02_服務項目.md）
│       │   ├── 03_pricing-strategy.md（中文版 03_定價策略.md）
│       │   ├── 04_revenue-model.md（中文版 04_營收模式.md）
│       │   └── 05_customer-development.md（中文版 05_客戶開發策略.md）
│       │
│       ├── week-02/
│       │   ├── README.md
│       │   ├── 01_brand-identity_品牌視覺識別規範.md
│       │   ├── 02_logo-guidelines_XK Logo 設計與使用規範.md
│       │   ├── 03_color-palette_品牌色彩系統規範.md
│       │   ├── 04_typography_品牌字體與排版規範.md
│       │   ├── 05_website-sitemap_官方網站資訊架構與網站地圖.md
│       │   ├── 06_homepage-copywriting_官方網站首頁文案規劃.md
│       │   ├── 07_domain-hosting_網域、DNS、主機與部署架構規劃.md
│       │   ├── 08_website-architecture_官方網站 Next.js 技術架構設計.md
│       │   └── 09_website-mvp_官方網站 MVP 開發規格.md
│       │
│       └── week-03/（技術架構與作品集規劃，共 9 份文件與 README）
│
├── assets/
│   └── brand/
│
├── frontend/
│   └── website/   （規劃路徑；xk-website 現況以 repo 根目錄為專案根，是否搬移為 TODO Pending）
│
├── backend/
├── projects/
├── ai-agents/
├── automation/
└── infrastructure/
```

注意：上述為預計目錄架構，實際建立進度應以 GitHub Repository 為準。

## 10. 本週完成標準

Week 02 的核心驗收目標：

- 具備可使用的 XK 品牌 Logo 初版。
- 完成品牌色彩及字體規範。
- 完成官方網站 Sitemap。
- 完成首頁主要文案。
- 完成網域及主機部署規劃。
- 建立 Next.js 官網專案。
- 完成官方網站主要頁面初版。
- 網站可依官網庫設定正常部署。
- 手機、平板及桌面瀏覽器均可正常瀏覽。
- 本庫提供 Week 02 文件，官網初版原始碼由 xk2022/xk-website 管理。

## 11. 下一週工作規劃

依 [2026-11-20 決議](../../decisions/2026-11-20.md)第 3 節的 Roadmap，每個 Week 是一個工作階段，不是七天期限。

Week 03 — Technical Architecture & Portfolio Planning（技術架構與作品集規劃）

完成條件：每個展示案例有功能範圍、技術選型與驗收標準。

Week 03 文件共 9 份：

- `01_nextjs-architecture_前端技術架構.md`
- `02_springboot-architecture_後端技術架構規劃.md`
- `03_ai-integration-architecture_整合技術架構規劃.md`
- `04_deployment-architecture_部署架構規劃.md`
- `05_github-workflow_開發與版本管理規範.md`
- `06_technical-architecture-overview_整體技術架構總覽.md`
- `07_technical-decisions_技術決策紀錄.md`
- `08_system-integration-overview_系統整合總覽.md`
- `09_implementation-roadmap_技術實作路線圖.md`

Week 04 — Official Website Development（官網開發）

完成條件：官網上線；開發中的展示案例誠實標示狀態。官網程式由 [xk2022/xk-website](https://github.com/xk2022/xk-website) 管理，規劃路徑為 `frontend/website/`（現況與搬移決定見 6.1）。

## 12. 本週總結

Week 02 的核心任務，是將 Xplore Kaleidoscope 從商業規劃階段推進到正式品牌及數位資產建置階段。

本週優先完成品牌識別、官方網站架構、網域與主機規劃，並開始開發 Next.js 官方網站。

開發過程應以一人公司的實際產能為考量，優先建立可以展示專業能力、取得客戶詢問及創造營收的網站功能。

初期不追求過度複雜的架構，而是建立穩定、容易維護、能夠持續擴充的數位基礎。

Xplore Kaleidoscope

Explore Possibilities. Create Digital Value.
