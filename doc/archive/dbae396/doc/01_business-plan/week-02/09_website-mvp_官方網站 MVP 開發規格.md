# Xplore Kaleidoscope — 官方網站 MVP 開發規格

本文是公司規劃文件。官網程式、專案根目錄與實際部署設定以 [xk2022/xk-website](https://github.com/xk2022/xk-website) 為準。 官網分兩階段託管：階段一以 GitHub Actions 發布 GitHub Pages 靜態站，階段二正式上線採用 Vercel，詳見 [2026-11-20 決議](../../decisions/2026-11-20.md)。GitHub Pages 為靜態匯出，無 SSR 與 API routes，切換 Vercel 時須重新驗收。本文件中的 Vercel 設定屬正式上線階段的規劃。

URL 狀態：xk-website 已實作 `/`、`/about`、`/services`（單頁）、`/solutions`（單頁）、`/portfolio`、三個 portfolio 詳頁、`/contact`、`/privacy`。`/services/<子頁>` 與 `/solutions/ai-business-assistant` 尚未實作，標示 **TODO**。

- 文件名稱： 官方網站 MVP 開發規格（Website MVP Specification）
- 品牌名稱： Xplore Kaleidoscope
- 品牌簡稱： XK
- 文件版本： 1.0
- 文件狀態： 初版規劃
- 建立日期： 2026-11-18
- 主要語言： 繁體中文

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 官方網站第一階段 MVP（Minimum Viable Product）的功能需求、頁面規格、元件需求、開發優先級及驗收標準。

目標是將品牌規劃及網站架構轉換成實際可開發的工作項目。

官方網站初期主要負責：

- 建立 Xplore Kaleidoscope 專業品牌形象。
- 展示網站、Java、系統整合及 AI 技術服務。
- 建立潛在客戶聯絡管道。
- 提升搜尋引擎曝光。
- 展示技術能力及作品案例。
- 為未來 XK AI Business Assistant SaaS 產品建立入口。

## 2. MVP 商業目標

### 2.1 核心商業定位

Xplore Kaleidoscope 是整合 Website Development、Java Enterprise Solutions、System Architecture、AI Business Solutions 的技術服務品牌。

品牌標語：

Explore Possibilities. Create Digital Value.

技術標語：

Building Digital Solutions with Web, Java & AI.

### 2.2 目標客戶

| 客戶類型 | 主要需求 |
| --- | --- |
| 台灣中小企業 | 企業網站、數位轉型 |
| 傳統企業 | 系統整合、流程自動化 |
| 專業服務公司 | 網站、AI 知識管理 |
| 數位代理商 | 技術外包、開發合作 |
| 海外 SMEs | Web、Java、AI 技術服務 |
| 新創公司 | MVP、API、AI Integration |

### 2.3 MVP 成功指標

| 指標 | 初期目標 |
| --- | --- |
| 網站正式上線 | 1 個 |
| 核心服務頁面 | 5 個（TODO：xk-website 目前 `/services` 為單頁，尚無服務明細頁） |
| 完成作品案例 | 2–3 個 |
| 聯絡表單 | 1 組 |
| SEO 基礎設定 | 完成 |
| 行動裝置支援 | 完成 |
| 潛在客戶聯絡 | 每月 5–10 筆作為初期驗證目標 |

以上為初期管理目標，應依實際流量及轉換情況調整。

## 3. 技術堆疊

沿用已確認的技術決策。

| 分類 | 技術 |
| --- | --- |
| Framework | Next.js |
| UI Library | React |
| Language | TypeScript |
| CSS | Tailwind CSS |
| Components | shadcn/ui |
| Icons | Lucide |
| Frontend Hosting | 階段一 GitHub Pages（靜態匯出，無 SSR、API routes）；階段二正式上線 Vercel |
| Backend | Java / Spring Boot |
| Database | PostgreSQL |
| Version Control | GitHub |
| Infrastructure | Docker；Cloud VPS 為 TODO Pending（備援方案，見決議第 1 節） |

### 3.1 開發原則

- 使用 Next.js App Router。
- 使用 TypeScript。
- 優先使用 Server Components。
- 使用 Tailwind CSS。
- 共用元件集中管理。
- 初期以靜態內容為主。
- 不為靜態頁面額外建立 API。
- 前後端分離部署。
- 保留未來多語系及 SaaS 擴充能力。

## 4. MVP 功能範圍

### 4.1 Must Have — 必須完成

| ID | 功能 | 說明 |
| --- | --- | --- |
| F01 | Homepage | 官方首頁 |
| F02 | Brand Identity | 品牌視覺與介紹 |
| F03 | Services | 服務總覽 |
| F04 | Service Details | 核心服務介紹 |
| F05 | About | 公司及品牌介紹 |
| F06 | Contact | 聯絡頁面 |
| F07 | Contact Form | 潛在客戶表單 |
| F08 | Responsive | 行動裝置支援 |
| F09 | SEO | 基礎搜尋引擎最佳化 |
| F10 | Navigation | 全站導覽 |
| F11 | Footer | 全站頁尾 |
| F12 | Deployment | 官網正式部署 |

### 4.2 Should Have — 建議完成

| ID | 功能 | 說明 |
| --- | --- | --- |
| F13 | Portfolio | 作品案例 |
| F14 | Technology Stack | 技術能力展示 |
| F15 | Project Process | 專案合作流程 |
| F16 | Open Graph | 社群分享資訊 |
| F17 | Analytics | 網站流量分析 |
| F18 | Privacy Policy | 隱私權政策 |
| F19 | Custom 404 | 自訂錯誤頁面 |

### 4.3 Could Have — 未來擴充

| ID | 功能 | 說明 |
| --- | --- | --- |
| F20 | English Website | 英文版網站 |
| F21 | Blog | 技術文章 |
| F22 | CMS | 內容管理 |
| F23 | AI Chatbot | 官網 AI 助理 |
| F24 | Customer Portal | 客戶專區 |
| F25 | SaaS Product Portal | AI SaaS 入口 |
| F26 | Online Booking | 線上預約 |
| F27 | Newsletter | 電子報 |

MVP 不應同時開發所有 Could Have 功能。

## 5. 網站 Sitemap

正式網站第一階段路由：

```text
/
├── about/
├── services/                                    (單頁，已實作)
│   ├── website-development/                     (TODO：尚未實作)
│   ├── java-enterprise-solutions/               (TODO：尚未實作)
│   ├── system-architecture-integration/         (TODO：尚未實作)
│   ├── ai-business-solutions/                   (TODO：尚未實作)
│   └── maintenance/                             (TODO：尚未實作)
├── solutions/                                   (單頁，已實作)
├── portfolio/
│   ├── corporate-website/
│   ├── enterprise-management/
│   └── integration-hub/
├── contact/
└── privacy/
```

### 5.1 頁面說明

| URL | 頁面名稱 | 優先級 | 實作狀態 |
| --- | --- | --- | --- |
| `/` | 首頁 | P0 | 已實作 |
| `/services` | 服務總覽 | P0 | 已實作（單頁） |
| `/services/website-development` | 網站建置 | TODO（規劃 P0） | TODO：尚未實作 |
| `/services/java-enterprise-solutions` | Java 企業系統 | TODO（規劃 P0） | TODO：尚未實作 |
| `/services/system-architecture-integration` | 系統架構整合 | TODO（規劃 P0） | TODO：尚未實作 |
| `/services/ai-business-solutions` | AI 商業應用 | TODO（規劃 P0） | TODO：尚未實作 |
| `/services/maintenance` | 系統維護 | TODO（規劃 P1） | TODO：尚未實作 |
| `/about` | 關於我們 | P0 | 已實作 |
| `/solutions` | 解決方案 | P1 | 已實作（單頁） |
| `/portfolio` | 作品案例 | P1 | 已實作 |
| `/portfolio/[slug]` | 案例詳頁 | P1 | 已實作三個 slug：`corporate-website`、`enterprise-management`、`integration-hub` |
| `/contact` | 聯絡我們 | P0 | 已實作（尚無收件管道） |
| `/privacy` | 隱私權政策 | P0 | 已實作（草案，公開環境 404） |

P0 為正式上線前必須完成，P1 為建議在初版完成。服務明細頁於 xk-website 實作前，服務內容由 `/services` 單頁呈現。服務明細頁的 slug 以規劃文件的完整名稱為準（2026-11-20 決議第 9 節）。

## 6. Homepage 功能規格

首頁是官方網站最重要的商業入口。

### 6.1 Hero Section

目的：

快速傳達品牌定位與核心價值。

內容：

- XK Logo。
- 品牌主標題。
- 品牌描述。
- 主要 CTA。
- 次要 CTA。
- 品牌視覺元素。

建議文案：

Explore Possibilities. Create Digital Value.

整合 Web、Java 與 AI 技術，協助企業打造高效、可靠且具擴展性的數位解決方案。

按鈕：

- 了解服務
- 聯絡我們

### 6.2 Introduction Section

介紹 Xplore Kaleidoscope 的品牌定位。

內容：

- 公司介紹。
- 技術整合能力。
- 服務對象。
- 商業價值。

### 6.3 Services Section

展示六大核心服務（R01–R06）：

| 編號 | 服務 | 英文名稱 |
| --- | --- | --- |
| R01 | 網站建置 | Website Development |
| R02 | Java 企業系統 | Java Enterprise Solutions |
| R03 | 系統架構與整合 | System Architecture & Integration |
| R04 | AI 商業應用 | AI Business Solutions |
| R05 | 系統維護 | Maintenance Services |
| R06 | AI SaaS 產品 | AI SaaS Products（XK AI Business Assistant，於 `/solutions` 呈現） |

備註：xk-website 的 `/services` 目前呈現五類技術服務（網站開發、Java 企業系統、系統整合與資料管理、AI 與自動化、雲端基礎架構），與六大分類（R01–R06）的對應為 **TODO**。

每項服務包含：

- Service Icon。
- 服務名稱。
- 服務簡介。
- 主要技術。
- Learn More 連結。

### 6.4 Technology Section

展示主要技術：

#### Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS

#### Backend

- Java
- Spring Boot
- Spring AI

#### Database

- PostgreSQL
- MySQL

#### AI

- OpenAI API
- Claude
- RAG
- AI Agents
- n8n

#### Infrastructure

- Docker
- GitHub
- GitHub Pages（階段一，靜態匯出）
- Vercel（階段二，正式上線）
- Cloud VPS（TODO Pending，備援方案）

技術展示應著重解決問題的能力，而不是單純羅列 Logo。

### 6.5 Solutions Section

展示整合型解決方案：

- Corporate Digital Solutions
- Enterprise System Integration
- AI Knowledge Management
- Workflow Automation
- AI Business Assistant

其中 XK AI Business Assistant 為第一個自有產品方向，初期可先展示產品概念及應用場景，不宣稱尚未完成的功能已正式提供。

### 6.6 Process Section

展示合作流程：

```text
01 Discovery
|
02 Requirement Analysis
|
03 Proposal & Planning
|
04 Development
|
05 Testing & Delivery
|
06 Maintenance
```

### 6.7 CTA Section

主要目標：

引導訪客進入聯絡頁面。

建議文案：

Ready to Create Digital Value?

無論是企業網站、Java 系統、API 整合或 AI 應用，讓我們一起探索適合您的數位解決方案。

按鈕：

開始討論專案

## 7. Services 頁面規格

### 7.1 Website Development

服務內容：

- Corporate Website
- Landing Page
- Business Website
- Next.js Web Application
- CMS Integration
- Multilingual Website

技術：

- Next.js
- React
- TypeScript
- Tailwind CSS

### 7.2 Java Enterprise Solutions

服務內容：

- Java Development
- Spring Boot API
- Enterprise Backend
- Legacy System Refactoring
- Database Integration

技術：

- Java
- Spring Boot
- Spring Data JPA
- PostgreSQL
- MySQL

### 7.3 System Architecture & Integration

服務內容：

- System Architecture
- API Integration
- Requirements Analysis
- Backend Planning
- Enterprise Integration

### 7.4 AI Business Solutions

服務內容：

- AI Chatbot
- Enterprise RAG
- Knowledge Base
- AI Business Assistant
- Workflow Automation

技術：

- OpenAI API
- Claude
- Spring AI
- Vector Search
- n8n

### 7.5 Maintenance Services

服務內容：

- Website Maintenance
- Backend Maintenance
- API Monitoring
- AI Application Maintenance
- Deployment Support

## 8. Contact Form 規格

### 8.1 表單欄位

| 欄位 | 資料類型 | 必填 |
| --- | --- | --- |
| 姓名 | String | 是 |
| Email | Email | 是 |
| 公司名稱 | String | 否 |
| 服務需求 | Enum | 是 |
| 預算範圍 | Enum | 否 |
| 專案描述 | Text | 是 |
| 個資告知確認 | Boolean | 是 |

### 8.2 服務需求選項

```text
Website Development
Java Enterprise Solutions
System Architecture & Integration
AI Business Solutions
Maintenance Services
Other
```

### 8.3 預算範圍

```text
Under NT$30,000
NT$30,000–60,000
NT$60,000–100,000
NT$100,000–200,000
Above NT$200,000
Not Sure Yet
```

### 8.4 表單流程

```text
Visitor
|
v
Fill Contact Form
|
v
Frontend Validation
|
v
Submit API
|
v
Spring Boot
|
v
Backend Validation
|
v
Database Storage
|
v
Email Notification
|
v
Success Message
```

### 8.5 API 規格

Endpoint：

`POST /api/v1/contact`

Request：

```json
{
  "name": "王小明",
  "email": "example@email.com",
  "company": "Example Company",
  "serviceType": "AI_BUSINESS_SOLUTIONS",
  "budget": "30000_60000",
  "message": "希望建立企業 AI 知識管理系統。",
  "privacyAccepted": true
}
```

Response：

```json
{
  "code": "0000",
  "message": "您的需求已成功送出。",
  "data": null,
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

錯誤回應使用統一格式 `{code, message, data, timestamp}` 與對應的 HTTP Status Code，錯誤碼見 [2026-11-20 決議](../../decisions/2026-11-20.md)。聯絡表單目前尚無收件管道（TODO，見 xk-website 的 `/contact`）。

### 8.6 安全要求

- 前端驗證。
- 後端驗證。
- Email 格式驗證。
- 防止垃圾表單。
- Rate Limiting。
- 輸入資料長度限制。
- 防止 XSS。
- 個資告知及同意紀錄。
- API 錯誤處理。

## 9. Portfolio 作品案例

初期建立 2–3 個具代表性的作品展示。

若尚無正式客戶案例，可以使用清楚標示的自製 Demo Project，不得將虛構專案描述成真實客戶交付成果。

建議案例方向：

### Project 01 — Corporate Website

展示：

- Next.js。
- Responsive Design。
- SEO。
- UI / UX。

### Project 02 — Enterprise API System

展示：

- Java。
- Spring Boot。
- REST API。
- Database Design。

### Project 03 — AI Knowledge Assistant

展示：

- RAG。
- Document Processing。
- AI Chat。
- Source References。

案例內容包含：

- Project Overview。
- Business Problem。
- Solution。
- Technology Stack。
- Key Features。
- Screenshots。
- Demo Link（若有）。

## 10. UI/UX 規格

### 10.1 品牌視覺

沿用：

- `01_brand-identity_品牌視覺識別規範.md`
- `02_logo-guidelines_XK Logo 設計與使用規範.md`
- `03_color-palette_品牌色彩系統規範.md`
- `04_typography_品牌字體與排版規範.md`

### 10.2 設計原則

- 現代科技感。
- 幾何萬花筒視覺。
- 專業且可信賴。
- 清晰資訊層級。
- 適當留白。
- 一致的按鈕與卡片樣式。
- 避免過度動畫。

### 10.3 Responsive

| 裝置 | 設計要求 |
| --- | --- |
| Mobile | 單欄內容、漢堡選單 |
| Tablet | 彈性雙欄 |
| Desktop | 多欄內容及完整導覽 |

### 10.4 Accessibility

- 語意化 HTML。
- 鍵盤導覽。
- Focus 狀態。
- 表單 Label。
- 圖片 Alt。
- 合適色彩對比。
- 支援螢幕閱讀器。

## 11. SEO 規格

每個正式頁面必須具備：

- Unique Title。
- Meta Description。
- Canonical URL。
- Open Graph。
- Heading Structure。
- Image Alt。
- Sitemap。
- Robots。

建議關鍵字：

| 主題 | 關鍵字 |
| --- | --- |
| 品牌 | Xplore Kaleidoscope |
| 網站 | 台灣網站建置、企業網站開發 |
| Java | Java 開發、Spring Boot 開發 |
| 系統 | API 整合、企業系統整合 |
| AI | 企業 AI 應用、RAG 知識庫 |
| 自動化 | AI Workflow Automation |

SEO 內容應以實際服務能力及客戶需求為基礎，不進行關鍵字堆砌。

## 12. Analytics 與成效追蹤

初期可以使用 Google Analytics 4 或其他適合的分析工具。

建議追蹤事件：

| Event | 說明 |
| --- | --- |
| page_view | 頁面瀏覽 |
| contact_click | 聯絡 CTA 點擊 |
| form_start | 開始填寫表單 |
| form_submit | 表單送出 |
| form_success | 表單成功 |
| service_view | 服務頁面瀏覽 |

若使用非必要 Cookie 或追蹤技術，應依適用法規及隱私權政策處理告知與同意。

## 13. 開發工作拆解

### Phase 1 — Project Setup

- 建立 Next.js 專案。
- 設定 TypeScript。
- 設定 Tailwind CSS。
- 安裝 shadcn/ui。
- 安裝 Lucide。
- 建立目錄架構。
- 設定 ESLint。
- 設定環境變數。

### Phase 2 — Design System

- 建立 CSS Variables。
- 設定品牌色彩。
- 設定 Typography。
- 建立 Logo Component。
- 建立 Container。
- 建立 Button。
- 建立 Section Heading。

### Phase 3 — Global Layout

- 建立 Root Layout。
- 建立 Header。
- 建立 Footer。
- 建立 Mobile Navigation。
- 建立 404 Page。

### Phase 4 — Homepage

- Hero Section。
- Introduction Section。
- Services Section。
- Solutions Section。
- Technology Section。
- Process Section。
- CTA Section。

### Phase 5 — Inner Pages

- About Page。
- Services Page。
- Website Development Page（TODO：尚未實作）。
- Java Enterprise Page（TODO：尚未實作）。
- System Integration Page（TODO：尚未實作）。
- AI Solutions Page（TODO：尚未實作）。
- Maintenance Page（TODO：尚未實作）。
- Solutions Page（已實作單頁）。
- Portfolio Page。
- Contact Page。
- Privacy Page。

### Phase 6 — Contact Integration

- 建立 Contact Form。
- 前端驗證。
- 串接 Spring Boot API。
- 後端驗證。
- 資料庫儲存。
- Email Notification。
- 錯誤處理。
- 防垃圾表單。

### Phase 7 — SEO & Testing

- Metadata。
- Sitemap。
- Robots。
- Open Graph。
- Responsive Testing。
- Accessibility Testing。
- Lighthouse。
- Build Testing。

### Phase 8 — Deployment

- GitHub Repository。
- GitHub Pages 發布（階段一，`npm run build:pages`，靜態匯出）。
- Vercel Project（階段二，Project 尚未指定，TODO Pending）。
- Environment Variables。
- Domain Configuration。
- HTTPS。
- Production Deployment。
- 正式網站驗收。

## 14. MVP 開發優先順序

考量一人公司的產能，建議分成三個交付階段。

### Release 1 — Basic Website

目標：先讓客戶可以認識品牌及聯絡公司。

- 首頁。
- 關於我們。
- 服務總覽。
- 核心服務介紹。
- 聯絡頁面。
- RWD。
- 基礎 SEO。
- 部署（階段一 GitHub Pages，階段二正式上線 Vercel）。

### Release 2 — Business Website

目標：提升專業度及客戶轉換率。

- Portfolio。
- Technology。
- Project Process。
- Privacy Policy。
- Analytics。
- Contact API。
- 表單通知。

### Release 3 — Growth Features

目標：建立持續內容行銷與產品入口。

- Blog。
- English Website。
- AI Product Introduction。
- AI Chatbot。
- CMS。
- SaaS Product Portal。

## 15. 預估開發時程

以下為一人開發者的初步工時規劃，需視品牌素材、內容準備及 API 整合狀況調整。

| 工作項目 | 預估工時 |
| --- | --- |
| Project Setup | 3–5 小時 |
| Design System | 5–8 小時 |
| Global Layout | 4–6 小時 |
| Homepage | 8–12 小時 |
| Inner Pages | 10–16 小時 |
| Contact Form | 4–8 小時 |
| SEO & Testing | 4–6 小時 |
| Deployment | 2–4 小時 |
| 總計 | 40–65 小時 |

建議安排 1–2 週完成第一版，並保留修改與測試時間。

## 16. 驗收標準

### 16.1 Business Acceptance

- 品牌定位清楚。
- 服務項目完整。
- 技術能力清楚。
- CTA 明確。
- 聯絡方式正常。
- 客戶能理解服務價值。

### 16.2 Technical Acceptance

- Next.js 正常執行。
- TypeScript 通過。
- ESLint 通過。
- Build 成功。
- 所有正式路由正常。
- 無明顯 Console Error。
- 無失效連結。
- API 正常。
- 表單驗證正常。

### 16.3 UX Acceptance

- Desktop 正常。
- Tablet 正常。
- Mobile 正常。
- Navigation 正常。
- 表單操作正常。
- 圖片載入正常。
- 文字易於閱讀。
- 鍵盤操作正常。

### 16.4 Deployment Acceptance

- GitHub 已同步。
- 官網部署成功。
- 正式網域正常。
- HTTPS 正常。
- SEO Metadata 正常。
- Sitemap 正常。
- Robots 正常。

## 17. MVP 完成定義

官方網站 MVP 完成必須符合：

- 使用正式品牌名稱及 Logo。
- 使用核定品牌色彩及字體。
- 首頁與核心服務頁面正常。
- 聯絡方式可以正常使用。
- 手機與桌面版正常。
- SEO 基礎設定完成。
- 依官網庫的發布流程完成部署。
- 使用正式網域。
- GitHub 原始碼完整提交。
- 沒有阻礙正式營運的重大問題。

不要求第一版就完成 Blog、CMS、會員系統或 AI SaaS。

## 18. 下一階段工作

完成本文件後，進入實際開發階段。

建議後續文件：

- frontend-development-guide.md
- deployment-guide.md
- website-launch-checklist.md

官網規劃路徑：`frontend/website/`。

現況：[xk2022/xk-website](https://github.com/xk2022/xk-website) 以 repo 根目錄為專案根（TODO Pending，待專案負責人決定是否搬移）。

第一個實際開發目標：

完成 Next.js 專案初始化、品牌 Design System、Header、Footer 與首頁 Hero Section。

## 19. 結語

Xplore Kaleidoscope 官方網站的第一階段任務，不是打造一個功能龐大的平台，而是建立能夠持續帶來商業機會的專業數位門面。

以最少但必要的功能完成正式上線，開始累積品牌信任、潛在客戶及實際專案案例。

後續再依照客戶需求逐步擴充 AI 應用及 SaaS 產品。

Xplore Kaleidoscope

Explore Possibilities. Create Digital Value.
