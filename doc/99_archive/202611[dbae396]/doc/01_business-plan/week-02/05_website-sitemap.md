# Xplore Kaleidoscope — 官方網站資訊架構與網站地圖

> **狀態：已封存**｜僅供溯源，不作現行規範。

本文是公司規劃文件。官網程式、專案根目錄與實際部署設定以 [xk2022/xk-website](https://github.com/xk2022/xk-website) 為準。 官網分兩階段託管：階段一以 GitHub Actions 發布 GitHub Pages 靜態站，階段二正式上線採用 Vercel，詳見 [2026-11-20 決議](../../decisions/2026-11-20.md)。GitHub Pages 為靜態匯出，無 SSR 與 API routes。本文件中的 Vercel 設定屬正式上線階段的規劃。

URL 狀態標記：已在 xk-website 實作的 URL 為正式 URL；尚無實作依據的 URL 一律標示 **TODO：尚未實作**。目前 xk-website 的 `/services` 與 `/solutions` 皆為單頁，沒有服務明細頁。

- **文件名稱：** 官方網站資訊架構與網站地圖（Website Sitemap & Information Architecture）
- **品牌名稱：** Xplore Kaleidoscope
- **品牌簡稱：** XK
- **文件版本：** 1.0
- **文件狀態：** 初版規劃
- **建立日期：** 2026-11-18
- **主要語言：** 繁體中文

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 官方網站的資訊架構、頁面分類、導覽結構、URL 規範及網站功能。

透過清楚的網站架構，向潛在客戶展示公司技術能力、服務內容及商業價值，並建立有效的客戶洽詢管道。

本網站不只是公司形象網站，也將作為未來 AI 產品、技術內容及 SaaS 服務的主要入口。

主要目標：

- 建立 Xplore Kaleidoscope 專業品牌形象。
- 展示 Website、Java、System Integration 及 AI 技術能力。
- 提供清楚的服務項目與合作方式。
- 展示作品及技術實績。
- 增加潛在客戶洽詢及合作機會。
- 建立 XK AI Business Assistant 產品入口。
- 預留國際化及 SaaS 產品發展空間。

## 2. 網站定位

### 2.1 網站主要定位

Xplore Kaleidoscope 是整合 Website Development、Java Enterprise Solutions、System Architecture、AI Business Solutions 的技術服務品牌。

網站應呈現：

- 專業企業技術服務。
- 全端網站開發能力。
- Java 企業系統整合能力。
- AI 應用及自動化能力。
- 系統架構及技術顧問能力。
- 國際化合作能力。

### 2.2 目標客群

| 客群 | 主要需求 |
| --- | --- |
| 台灣中小企業 | 企業網站及數位轉型 |
| 傳統企業 | 系統整合及流程自動化 |
| 專業服務公司 | 企業網站及 AI 助理 |
| 數位代理商 | 技術外包及合作開發 |
| 海外 SMEs | Website、Backend、AI Solutions |
| 海外 Startups | MVP 及產品技術開發 |

### 2.3 主要轉換目標

網站最重要的轉換目標是取得有效的商業洽詢。

主要 CTA：

- 預約需求諮詢
- 聯絡我們
- 取得專案報價
- 探索 AI 解決方案

次要 CTA：

- 查看服務項目
- 查看作品案例
- 了解技術能力
- 探索 XK AI Business Assistant

## 3. 網站整體架構

### 3.1 Sitemap Tree

```text
Xplore Kaleidoscope
│
├── Home
│   └── /
│
├── Services
│   └── /services
│       ├── Website Development
│       │   └── /services/website-development                  (TODO：尚未實作)
│       ├── Java Enterprise Solutions
│       │   └── /services/java-enterprise-solutions            (TODO：尚未實作)
│       ├── System Architecture & Integration
│       │   └── /services/system-architecture-integration      (TODO：尚未實作)
│       ├── AI Business Solutions
│       │   └── /services/ai-business-solutions                (TODO：尚未實作)
│       └── Maintenance Services
│           └── /services/maintenance                          (TODO：尚未實作)
│
├── Solutions
│   └── /solutions
│       └── /solutions/ai-business-assistant                   (TODO：尚未實作)
│
├── Portfolio
│   └── /portfolio
│       ├── /portfolio/corporate-website
│       ├── /portfolio/enterprise-management
│       └── /portfolio/integration-hub
│
├── About
│   └── /about
│
├── Insights                                                   (TODO：尚未實作)
│   └── /insights
│       ├── /insights/[slug]
│       └── /insights/category/[slug]
│
├── Contact
│   └── /contact
│
├── Legal
│   ├── /privacy                                               (草案，公開環境 404)
│   └── /terms-of-service                                      (TODO：尚未實作)
│
└── Future                                                     (TODO：尚未實作)
    ├── /en
    ├── /products
    ├── /login
    └── /app
```

## 4. 第一階段網站頁面

初期採用精簡網站架構，優先完成能夠產生客戶詢問的核心頁面。

### 4.1 Phase 1 — MVP Pages

| 頁面 | URL | 優先級 | 實作狀態 |
| --- | --- | --- | --- |
| 首頁 | `/` | P0 | 已實作 |
| 服務總覽 | `/services` | P0 | 已實作（單頁） |
| Website Development | `/services/website-development` | TODO（規劃 P0） | TODO：尚未實作 |
| Java Enterprise Solutions | `/services/java-enterprise-solutions` | TODO（規劃 P0） | TODO：尚未實作 |
| AI Business Solutions | `/services/ai-business-solutions` | TODO（規劃 P0） | TODO：尚未實作 |
| 關於我們 | `/about` | P0 | 已實作 |
| 聯絡我們 | `/contact` | P0 | 已實作（尚無收件管道） |
| 隱私權政策 | `/privacy` | P0 | 已實作（草案，公開環境 404） |

P0 為第一版正式上線的必要頁面。三個服務明細頁在 xk-website 尚未實作，目前 `/services` 為單頁，服務內容暫由該頁呈現。

### 4.2 Phase 2 — Business Expansion

| 頁面 | URL | 優先級 | 實作狀態 |
| --- | --- | --- | --- |
| System Architecture & Integration | `/services/system-architecture-integration` | P1 | TODO：尚未實作 |
| Maintenance Services | `/services/maintenance` | P1 | TODO：尚未實作 |
| 作品集 | `/portfolio` | P1 | 已實作 |
| 案例詳細頁 | `/portfolio/[slug]` | P1 | 已實作三個 slug：`corporate-website`、`enterprise-management`、`integration-hub` |
| AI Business Assistant | `/solutions/ai-business-assistant` | P1 | TODO：尚未實作（目前 `/solutions` 為單頁） |
| 技術文章 | `/insights` | P1 | TODO：尚未實作 |

### 4.3 Phase 3 — Product & Internationalization

| 頁面 | URL | 優先級 | 實作狀態 |
| --- | --- | --- | --- |
| 英文首頁 | `/en` | P2 | TODO：尚未實作 |
| 英文服務頁 | `/en/services` | P2 | TODO：尚未實作 |
| 英文聯絡頁 | `/en/contact` | P2 | TODO：尚未實作 |
| AI 產品登入 | `/login` | P2 | TODO：尚未實作 |
| AI SaaS Dashboard | `/app` | P2 | TODO：尚未實作 |
| 產品方案及訂閱 | `/pricing` | P2 | TODO：尚未實作 |

以上 P2 功能應在商業需求確認後開發，不應為了預留功能而增加初期維護成本。

## 5. Header 導覽列規劃

### 5.1 Desktop Navigation

主要導覽：

```text
[ XK Logo ]

首頁
服務項目
解決方案
作品案例
關於我們
技術文章

[ 聯絡我們 ]
```

建議：

- Logo 位於左側。
- 導覽列置中或靠右。
- 聯絡我們作為主要 CTA。
- Header 採 Sticky Navigation。
- 背景以白色為主。
- 滾動後可增加輕微陰影或背景透明度。

### 5.2 Services Dropdown

```text
服務項目
│
├── Website Development
├── Java Enterprise Solutions
├── System Architecture & Integration
├── AI Business Solutions
└── Maintenance Services
```

### 5.3 Solutions Dropdown

```text
解決方案
│
└── XK AI Business Assistant
```

### 5.4 Mobile Navigation

手機版使用 Hamburger Menu。

導覽項目：

- 首頁
- 服務項目
- 解決方案
- 作品案例
- 關於我們
- 技術文章
- 聯絡我們

設計原則：

- 使用清楚的點擊區域。
- 避免過多巢狀選單。
- CTA 保持明顯。
- 支援鍵盤及螢幕閱讀器操作。

## 6. 首頁資訊架構

首頁是最重要的商業轉換頁面。

建議內容順序：

```text
Home
│
├── 01. Header
│
├── 02. Hero Section
│
├── 03. Introduction
│
├── 04. Core Services
│
├── 05. Technology Capabilities
│
├── 06. Business Solutions
│
├── 07. Selected Projects
│
├── 08. Why Xplore Kaleidoscope
│
├── 09. Working Process
│
├── 10. Insights
│
├── 11. CTA Section
│
└── 12. Footer
```

### 6.1 Hero Section

主要品牌標語：

Explore Possibilities. Create Digital Value.

技術標語：

Building Digital Solutions with Web, Java & AI.

中文介紹：

整合網站開發、Java 企業系統、系統架構與人工智慧技術，協助企業打造可靠、有效率且具擴展性的數位解決方案。

CTA：

- 預約需求諮詢
- 探索服務項目

### 6.2 Introduction

介紹 Xplore Kaleidoscope 的品牌定位及服務範圍。

重點：

- Website Development
- Enterprise Java Solutions
- System Integration
- AI Application Development

### 6.3 Core Services

首頁展示六大核心服務中的 R01–R05，R06 AI SaaS 產品於 `/solutions` 呈現：

| 服務 | 說明 |
| --- | --- |
| Website Development | 企業網站及 Web Application |
| Java Enterprise Solutions | Java 後端及企業系統 |
| System Architecture & Integration | 系統架構及 API 整合 |
| AI Business Solutions | AI Chatbot、RAG 及 Automation |
| Maintenance Services | 系統維護及技術支援 |

R06 AI SaaS Products（XK AI Business Assistant）作為獨立產品方向展示，不與客製化服務混淆。

備註：xk-website 的 `/services` 目前呈現五類技術服務（網站開發、Java 企業系統、系統整合與資料管理、AI 與自動化、雲端基礎架構），與六大分類（R01–R06）的對應為 **TODO**。

### 6.4 Technology Capabilities

展示技術堆疊：

#### Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS
- `shadcn/ui`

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

### 6.5 Selected Projects

展示代表性專案：

- Corporate Website
- Enterprise Backend System
- AI Business Assistant
- Workflow Automation

注意：尚未完成或尚未取得客戶授權的案例，不應冒充正式客戶實績。初期可以使用清楚標示的 Demo Projects 或 Concept Projects。

### 6.6 Working Process

```text
01. Discovery
↓ 02. Planning
↓ 03. Development
↓ 04. Deployment
↓ 05. Maintenance
```

### 6.7 CTA Section

主要文案：

Let's Build Something Valuable.

說明：

無論是企業網站、Java 系統整合或 AI 應用，都可以從一次需求討論開始。

CTA：

預約需求諮詢。

## 7. Services 頁面架構

### 7.1 Services Overview

URL：

`/services`

頁面內容：

- Services Hero。
- 服務介紹。
- 服務分類（六大核心服務中的 R01–R05，R06 AI SaaS 產品於 `/solutions` 呈現）。
- 技術能力。
- 合作流程。
- 常見問題。
- Contact CTA。

### 7.2 R01 Website Development

URL：

`/services/website-development`（TODO：尚未實作）

服務內容：

- Corporate Website。
- Landing Page。
- Business Website。
- Next.js Web Application。
- CMS Integration。
- Multilingual Website。

### 7.3 R02 Java Enterprise Solutions

URL：

`/services/java-enterprise-solutions`（TODO：尚未實作）

服務內容：

- Java Development。
- Spring Boot Development。
- Backend API。
- Enterprise System Development。
- Legacy System Refactoring。
- Database Integration。

### 7.4 R03 System Architecture & Integration

URL：

`/services/system-architecture-integration`（TODO：尚未實作）

服務內容：

- System Architecture。
- API Integration。
- Requirements Analysis。
- Backend System Planning。
- Enterprise System Integration。

### 7.5 R04 AI Business Solutions

URL：

`/services/ai-business-solutions`（TODO：尚未實作）

服務內容：

- AI Chatbot。
- Enterprise RAG Knowledge Base。
- AI Workflow Automation。
- AI Business Assistant。
- Custom AI Integration。

### 7.6 R05 Maintenance Services

URL：

`/services/maintenance`（TODO：尚未實作）

服務內容：

- Website Maintenance。
- Backend Maintenance。
- API Monitoring。
- AI Application Maintenance。
- Cloud Deployment Support。

## 8. XK AI Business Assistant 頁面

URL：

`/solutions/ai-business-assistant`（TODO：尚未實作，目前 `/solutions` 為單頁）

定位：

Xplore Kaleidoscope 第一個自有 AI SaaS 產品。

頁面內容：

- Product Hero。
- 產品介紹。
- 核心功能。
- 使用情境。
- RAG 知識庫說明。
- 文件上傳與知識檢索。
- 產品使用流程。
- Pilot Program。
- 常見問題。
- 產品洽詢 CTA。

### MVP Features

- AI Chat。
- Document Upload。
- Knowledge Retrieval。
- RAG Question Answering。
- Source References。

初期以產品介紹及 Pilot 客戶招募為主，暫不開發完整會員及訂閱系統。

## 9. Portfolio 頁面

URL：

`/portfolio`

目的：

展示技術能力及專案成果，提高潛在客戶信任。

### 9.1 專案分類

| 分類 | 內容 |
| --- | --- |
| Website | 企業網站及 Landing Page |
| Enterprise System | Java 企業系統 |
| AI Solutions | AI Chatbot、RAG |
| Automation | Workflow Automation |

### 9.2 專案詳細頁

URL：

`/portfolio/[slug]`（已實作三個 slug：`corporate-website`、`enterprise-management`、`integration-hub`）

建議內容：

- 專案名稱。
- 專案類型。
- 專案背景。
- 客戶需求。
- 技術挑戰。
- 解決方案。
- 技術堆疊。
- 專案成果。
- 相關圖片。

### 9.3 初期作品策略

一人公司初期可以先建立 2–3 個代表性展示作品：

- XK Corporate Website。
- Java Enterprise API Demo。
- XK AI Business Assistant MVP。

所有非客戶委託的展示作品應標示為 Demo 或 Internal Project。

## 10. About 頁面

URL：

`/about`

內容：

- Brand Introduction。
- Mission。
- Vision。
- Core Values。
- Technical Capabilities。
- Founder Introduction。
- Working Philosophy。
- Contact CTA。

品牌標語：

Explore Possibilities. Create Digital Value.

品牌介紹：

Xplore Kaleidoscope 致力於整合 Web、Java 與 AI 技術，協助企業將想法轉化為具有實際商業價值的數位解決方案。

初期以專業技術服務為核心，逐步發展標準化 AI 服務及自有 SaaS 產品。

## 11. Insights 頁面

URL：

`/insights`（TODO：尚未實作）

目的：

建立專業內容、SEO 流量及品牌信任。

### 11.1 內容分類

| 分類 | 內容 |
| --- | --- |
| Web Development | Next.js、React、網站開發 |
| Java Development | Java、Spring Boot |
| System Architecture | 系統架構及 API |
| Artificial Intelligence | AI、RAG、AI Agents |
| Business Automation | n8n、Workflow Automation |
| Digital Transformation | 企業數位轉型 |

### 11.2 文章詳細頁

URL：

`/insights/[slug]`（TODO：尚未實作）

內容：

- Article Title。
- Summary。
- Publication Date。
- Category。
- Article Content。
- Related Articles。
- CTA。

### 11.3 初期內容策略

每週發布 1–2 篇技術或商業內容。

優先主題：

- 中小企業為什麼需要現代化企業網站？
- Next.js 如何建立高效能企業網站？
- Spring Boot 在企業系統的應用。
- RAG 如何協助企業管理內部知識？
- n8n 如何改善企業工作流程？

## 12. Contact 頁面

URL：

`/contact`

主要目標：

讓潛在客戶能夠快速提出需求。

### 12.1 聯絡表單欄位

| 欄位 | 類型 | 必填 |
| --- | --- | --- |
| 姓名 | Text | 是 |
| 公司名稱 | Text | 否 |
| Email | Email | 是 |
| 服務需求 | Select | 是 |
| 預算範圍 | Select | 否 |
| 專案說明 | Textarea | 是 |

服務需求選項：

- Website Development。
- Java Enterprise Solutions。
- System Architecture & Integration。
- AI Business Solutions。
- Maintenance Services。
- Other。

### 12.2 預算選項

- NT$15,000 以下。
- NT$15,000–30,000。
- NT$30,000–60,000。
- NT$60,000–100,000。
- NT$100,000 以上。
- 尚未確定。

### 12.3 聯絡表單流程

```text
User Submission
↓
Frontend Validation
↓
Backend API
↓
Spam Protection
↓
Email Notification
↓
Lead Record
↓
Response to Customer
```

注意：

聯絡表單正式上線前，必須完成後端驗證、垃圾訊息防護及個人資料告知。

初期可以使用 Spring Boot API 接收表單並透過 Email 通知，不需要先開發完整 CRM。

## 13. Footer 架構

Footer 建議分為四個區域。

### 13.1 Brand

- XK Logo。
- Xplore Kaleidoscope。
- Building Digital Solutions with Web, Java & AI.
- Explore Possibilities. Create Digital Value.

### 13.2 Services

- Website Development。
- Java Enterprise Solutions。
- System Architecture & Integration。
- AI Business Solutions。
- Maintenance Services。

### 13.3 Company

- About。
- Portfolio。
- Insights。
- Contact。

### 13.4 Legal

- Privacy Policy（`/privacy`）。
- Terms of Service（TODO：尚未實作）。

Footer 最下方：

Copyright © Xplore Kaleidoscope. All Rights Reserved.

## 14. URL 命名規範

### 14.1 基本原則

- 全部使用小寫英文。
- 使用 kebab-case。
- URL 保持簡短。
- 不使用中文 URL。
- 不使用無意義數字。
- 盡可能維持穩定，不任意變更。

### 14.2 路由範例

| 頁面 | URL |
| --- | --- |
| 首頁 | `/` |
| 服務 | `/services` |
| 網站開發（TODO） | `/services/website-development` |
| Java 系統（TODO） | `/services/java-enterprise-solutions` |
| 系統整合（TODO） | `/services/system-architecture-integration` |
| AI 解決方案（TODO） | `/services/ai-business-solutions` |
| 系統維護（TODO） | `/services/maintenance` |
| 作品集 | `/portfolio` |
| 關於我們 | `/about` |
| 技術文章（TODO） | `/insights` |
| 聯絡我們 | `/contact` |
| 隱私權政策 | `/privacy` |
| AI Assistant（TODO） | `/solutions/ai-business-assistant` |

## 15. Next.js App Router 目錄規劃

規劃路徑：`frontend/website/`。

現況：[xk2022/xk-website](https://github.com/xk2022/xk-website) 以 repo 根目錄為專案根（`package.json`、`src/` 在根目錄）。是否搬入 `frontend/website/` 為 **TODO Pending**，待專案負責人決定。

目錄結構（規劃路徑；`services/` 子頁、`solutions/ai-business-assistant/`、`insights/`、`terms-of-service/` 為 TODO，xk-website 尚未實作）：

```text
frontend/
└── website/
├── public/
│ ├── images/
│ ├── icons/
│ └── logo/
│
├── src/
│ ├── app/
│ │ ├── layout.tsx
│ │ ├── page.tsx
│ │ ├── globals.css
│ │ │
│ │ ├── services/
│ │ │ ├── page.tsx
│ │ │ ├── website-development/
│ │ │ │ └── page.tsx
│ │ │ ├── java-enterprise-solutions/
│ │ │ │ └── page.tsx
│ │ │ ├── system-architecture-integration/
│ │ │ │ └── page.tsx
│ │ │ ├── ai-business-solutions/
│ │ │ │ └── page.tsx
│ │ │ └── maintenance/
│ │ │ └── page.tsx
│ │ │
│ │ ├── solutions/
│ │ │ └── ai-business-assistant/
│ │ │ └── page.tsx
│ │ │
│ │ ├── portfolio/
│ │ │ ├── page.tsx
│ │ │ └── [slug]/
│ │ │ └── page.tsx
│ │ │
│ │ ├── about/
│ │ │ └── page.tsx
│ │ │
│ │ ├── insights/
│ │ │ ├── page.tsx
│ │ │ └── [slug]/
│ │ │ └── page.tsx
│ │ │
│ │ ├── contact/
│ │ │ └── page.tsx
│ │ │
│ │ ├── privacy/
│ │ │ └── page.tsx
│ │ │
│ │ └── terms-of-service/
│ │ └── page.tsx
│ │
│ ├── components/
│ │ ├── layout/
│ │ │ ├── header.tsx
│ │ │ ├── footer.tsx
│ │ │ └── navigation.tsx
│ │ │
│ │ ├── sections/
│ │ │ ├── hero-section.tsx
│ │ │ ├── services-section.tsx
│ │ │ ├── technology-section.tsx
│ │ │ ├── portfolio-section.tsx
│ │ │ └── contact-cta.tsx
│ │ │
│ │ └── ui/
│ │
│ ├── config/
│ │ ├── site.ts
│ │ └── navigation.ts
│ │
│ ├── lib/
│ │ └── utils.ts
│ │
│ └── types/
│
├── package.json
└── next.config.ts
```

此為目標目錄規劃，並非代表上述檔案已經建立。

## 16. SEO 與網站結構

### 16.1 SEO 基本要求

每個主要頁面應設定：

- Page Title。
- Meta Description。
- Canonical URL。
- Open Graph Metadata。
- 社群分享圖片。
- 正確的 Heading Structure。

### 16.2 Sitemap

正式上線後應提供：

`/sitemap.xml`

由 Next.js Metadata Route 產生。

### 16.3 Robots

正式上線後應提供：

`/robots.txt`

避免搜尋引擎索引尚未公開的管理或測試路徑。

### 16.4 Structured Data

視頁面內容使用：

- Organization。
- ProfessionalService。
- WebSite。
- Article。
- BreadcrumbList。

結構化資料必須符合實際公司資訊，不可填寫虛構評價或不存在的營業地址。

## 17. 國際化規劃

第一階段：

- 預設語言：繁體中文。
- URL：不加語言前綴。
- HTML lang：zh-TW。

第二階段：

- 英文版本：`/en`（TODO：尚未實作）。
- 英文 HTML lang：en。
- 建立語言切換。
- 設定 hreflang。
- 各語言頁面使用獨立 Metadata。

國際化應採用可擴充的路由結構，不需要在第一階段就完成所有英文翻譯。

## 18. 網站開發優先順序

以一人公司的實際產能為考量，網站初期不追求大量頁面，而是先建立能夠取得客戶的有效網站。

### P0 — 官網初版

- Home。
- Services（單頁，已實作）。
- Website Development（TODO：尚未實作）。
- Java Enterprise Solutions（TODO：尚未實作）。
- AI Business Solutions（TODO：尚未實作）。
- About。
- Contact。
- Privacy Policy。

### P1 — 內容與案例

- System Architecture & Integration。
- Maintenance Services。
- Portfolio。
- AI Business Assistant。
- Insights。

### P2 — 產品及國際化

- English Website。
- AI SaaS Login。
- Subscription Pricing。
- User Dashboard。
- Customer Portal。

## 19. 第一版網站驗收標準

### 品牌及設計

- 使用正式 XK Logo。
- 套用品牌色彩系統。
- 套用 Inter 與 Noto Sans TC。
- Desktop RWD 完成。
- Mobile RWD 完成。
- Header 與 Footer 完成。

### 頁面

- 首頁完成。
- 服務總覽完成。
- Website Development 完成（TODO：尚未實作）。
- Java Enterprise Solutions 完成（TODO：尚未實作）。
- AI Business Solutions 完成（TODO：尚未實作）。
- About 完成。
- Contact 完成。
- Privacy Policy 完成。

### 技術

- Next.js App Router 完成。
- TypeScript 正常運作。
- Tailwind CSS 整合完成。
- `shadcn/ui` 整合完成。
- Metadata 設定完成。
- Sitemap 設定完成。
- Robots 設定完成。
- 官網部署成功。

### 商業功能

- 聯絡表單正常運作。
- 表單資料能送達後端。
- Email 通知正常。
- CTA 連結正確。
- 服務內容清楚。
- 網站具備基本 SEO。

## 20. 後續工作

完成 Website Sitemap 後，接續建立：

- `homepage-copywriting.md`：官方首頁完整文案。
- `domain-hosting.md`：網域、DNS、Vercel 與 Cloud VPS 規劃。
- `website-architecture.md`：Next.js 技術架構。
- `website-mvp.md`：官網 MVP 開發規格。

後續正式進入網站初版開發。

## 21. 結論

Xplore Kaleidoscope 官方網站將以企業技術服務為核心，透過清楚的服務分類、技術能力展示、作品案例及聯絡管道，建立專業且可信賴的品牌形象。

初期以最必要的商業頁面為優先，控制一人公司的開發及維護成本。

中長期再逐步擴充技術內容、國際化網站及 XK AI Business Assistant SaaS 產品。

Xplore Kaleidoscope

Explore Possibilities. Create Digital Value.
