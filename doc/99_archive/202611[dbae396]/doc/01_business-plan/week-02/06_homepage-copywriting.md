# Xplore Kaleidoscope — 官方網站首頁文案規劃

> **狀態：已封存**｜僅供溯源，不作現行規範。

本文是公司規劃文件。官網程式、專案根目錄與實際部署設定以 [xk2022/xk-website](https://github.com/xk2022/xk-website) 為準。 官網分兩階段託管：階段一以 GitHub Actions 發布 GitHub Pages 靜態站，階段二正式上線採用 Vercel，詳見 [2026-11-20 決議](../../decisions/2026-11-20.md)。GitHub Pages 為靜態匯出，無 SSR 與 API routes。本文件中的 Vercel 設定屬正式上線階段的規劃。

URL 狀態：本文件引用的 `/services/<子頁>`、`/solutions/ai-business-assistant`、`/insights` 在 xk-website 尚未實作，均標示 **TODO：尚未實作**。目前 `/services` 與 `/solutions` 為單頁，連結落地前可先導向 `/services`、`/solutions`。

- **文件名稱：** 官方網站首頁文案規劃（Homepage Copywriting）
- **品牌名稱：** Xplore Kaleidoscope
- **品牌簡稱：** XK
- **文件版本：** 1.0
- **文件狀態：** 初版規劃
- **建立日期：** 2026-11-18
- **主要語言：** 繁體中文
- **網站類型：** B2B 技術服務及 AI 解決方案官方網站

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 官方網站首頁的完整文案、內容結構及行動呼籲（CTA）。

首頁是品牌與潛在客戶接觸的重要入口，應清楚傳達品牌定位、技術能力、服務價值及合作方式。

本網站不以單純展示技術為目的，而是以協助企業解決實際問題及取得商業成果為核心。

主要目標：

- 建立專業且可信賴的品牌形象。
- 清楚展示 Web、Java、System Architecture 及 AI 技術能力。
- 讓企業客戶理解各項服務的實際價值。
- 引導潛在客戶提出專案需求。
- 增加 Discovery Meeting 及 Proposal 機會。
- 推廣 XK AI Business Assistant。
- 為未來海外市場及英文網站預留空間。

## 2. 首頁文案策略

### 2.1 品牌定位

Xplore Kaleidoscope 是整合網站開發、Java 企業系統、系統架構、AI 應用與自動化服務的數位技術服務品牌。

協助台灣及海外企業將商業需求轉化為可靠、有效率且具擴展性的數位解決方案。

### 2.2 核心品牌訊息

#### Brand Slogan

Explore Possibilities. Create Digital Value.

#### Technical Tagline

Building Digital Solutions with Web, Java & AI.

#### 中文品牌訊息

整合 Web、Java 與 AI 技術，打造具有商業價值的數位解決方案。

### 2.3 目標客群

- 台灣中小企業。
- 傳統企業。
- 專業服務公司。
- 數位代理商。
- 技術合作夥伴。
- 海外 SMEs。
- 海外 Startups。

### 2.4 首頁主要轉換目標

主要 CTA：

- 預約需求諮詢。
- 聯絡我們。

次要 CTA：

- 探索服務項目。
- 查看作品案例。
- 了解 AI 解決方案。

## 3. 首頁整體內容架構

```text
Homepage
│
├── 01. Header Navigation
│
├── 02. Hero Section
│
├── 03. Brand Introduction
│
├── 04. Business Challenges
│
├── 05. Core Services
│
├── 06. Technology Capabilities
│
├── 07. AI Business Solutions
│
├── 08. Selected Projects
│
├── 09. Why Xplore Kaleidoscope
│
├── 10. Working Process
│
├── 11. Insights
│
├── 12. Contact CTA
│
└── 13. Footer
```

## 4. Header Navigation

### 4.1 品牌 Logo

顯示：

XK Logo

Xplore Kaleidoscope

### 4.2 導覽項目

- 首頁
- 服務項目
- 解決方案
- 作品案例
- 關於我們
- 技術文章

### 4.3 CTA

聯絡我們

英文：

Contact Us

### 4.4 設計原則

- 保持簡潔。
- Logo 位於左側。
- 主要導覽置於右側。
- CTA 使用品牌主色。
- 支援 Desktop 及 Mobile。
- Sticky Header 不應遮擋頁面內容。

## 5. Hero Section — 首屏主視覺

Hero 是首頁最重要的區塊。

使用者應在幾秒內理解 XK 的品牌定位及主要服務。

### 5.1 英文品牌標語

Explore Possibilities. Create Digital Value.

### 5.2 中文主標題

整合 Web、Java 與 AI 技術，打造企業數位競爭力。

### 5.3 副標題

從企業網站、Java 後端系統到 AI 應用與流程自動化，Xplore Kaleidoscope 協助企業將技術構想轉化為實際可用的數位解決方案。

無論是建立全新的數位服務、整合既有企業系統，或導入 AI 技術，我們都能從需求分析、系統設計到開發部署，提供完整的技術支援。

### 5.4 技術標語

Building Digital Solutions with Web, Java & AI.

### 5.5 CTA

主要按鈕：

預約需求諮詢

連結：

`/contact`

次要按鈕：

探索服務項目

連結：

`/services`

### 5.6 Hero 視覺建議

視覺方向：

- 幾何萬花筒視覺。
- XK 品牌 Logo。
- 幾何對稱圖形。
- 深色科技背景。
- 品牌漸層。
- 抽象數位網絡。

避免：

- 過度複雜的動畫。
- 大量無意義的科技圖片。
- 過多裝飾元素。
- 影響文字閱讀的背景效果。

## 6. Brand Introduction — 品牌介紹

### 6.1 區塊標題

從技術出發，創造真正的數位價值。

英文：

Technology Meets Business Value.

### 6.2 正式文案

在快速變化的數位時代，企業需要的不只是網站或單一軟體，而是能夠真正解決問題、改善流程並持續創造價值的技術方案。

Xplore Kaleidoscope 整合網站開發、Java 企業系統、系統架構與人工智慧技術，協助企業從數位基礎建設到智慧化應用，逐步建立具備擴展性的數位能力。

我們重視技術品質、系統可靠性與實際商業需求，讓每一項技術投入都能對應清楚的使用情境與目標。

### 6.3 品牌核心價值

| 核心價值 | 說明 |
| --- | --- |
| Innovation | 探索創新技術與應用可能 |
| Integration | 整合不同技術及企業系統 |
| Reliability | 重視系統品質與穩定性 |
| Business Value | 以實際商業價值為導向 |

## 7. Business Challenges — 企業面臨的問題

### 7.1 區塊標題

企業的數位轉型，不應只是增加更多工具。

### 7.2 副標題

真正有效的數位解決方案，應該能夠改善工作流程、整合資訊並提升企業營運效率。

### 7.3 常見企業問題

#### 01. 企業網站缺乏競爭力

網站設計老舊、行動裝置體驗不佳，難以建立專業形象或有效取得客戶。

解決方向：

現代化企業網站、Landing Page 及 Web Application。

#### 2. 既有系統難以整合

企業使用不同系統管理資料，造成資訊分散、重複輸入及維護困難。

解決方向：

Java Backend Development、API Integration 及 System Architecture。

#### 3. 重複性工作消耗人力

大量人工處理文件、查詢資訊及跨系統操作，影響營運效率。

解決方向：

AI Workflow Automation 及 Business Process Automation。

#### 4. 企業知識難以有效利用

文件、作業流程及內部知識分散，員工難以快速找到正確資訊。

解決方向：

Enterprise RAG Knowledge Base 及 AI Business Assistant。

## 8. Core Services — 核心服務

### 8.1 區塊標題

整合技術能力，提供完整數位解決方案。

### 8.2 副標題

從網站建置、企業系統開發到 AI 應用整合，依據企業需求提供合適的技術服務。

本區塊呈現六大核心服務中的 R01–R05，R06 AI SaaS 產品於 `/solutions` 呈現（見 10.4）。xk-website 的 `/services` 目前呈現五類技術服務（網站開發、Java 企業系統、系統整合與資料管理、AI 與自動化、雲端基礎架構），與六大分類的對應為 **TODO**。

### 8.3 R01 Website Development

企業網站與 Web 應用開發

建立現代化、高效能且具備良好使用體驗的企業網站與網頁應用程式。

服務項目：

- Corporate Website。
- Landing Page。
- Business Website。
- Next.js Web Application。
- CMS Integration。
- Multilingual Website。

CTA：

了解網站開發服務。

連結：

`/services/website-development`（TODO：尚未實作）

### 8.4 R02 Java Enterprise Solutions

Java 企業系統與後端開發

運用 Java 與 Spring Boot 技術，打造穩定、可靠且具備擴展性的企業後端系統。

服務項目：

- Java / Spring Boot Development。
- Backend API。
- Enterprise System Development。
- Legacy System Refactoring。
- Database Integration。

CTA：

了解 Java 企業系統服務。

連結：

`/services/java-enterprise-solutions`（TODO：尚未實作）

### 8.5 R03 System Architecture & Integration

系統架構設計與 API 整合

從需求分析、系統架構規劃到 API 整合，協助企業建立清楚且可持續發展的技術基礎。

服務項目：

- System Architecture。
- API Integration。
- Requirements Analysis。
- Backend System Planning。
- Enterprise System Integration。

CTA：

了解系統整合服務。

連結：

`/services/system-architecture-integration`（TODO：尚未實作）

### 8.6 R04 AI Business Solutions

AI 商業應用與自動化

將生成式 AI、RAG 及自動化技術導入企業流程，協助企業改善知識管理及工作效率。

服務項目：

- AI Chatbot。
- Enterprise RAG Knowledge Base。
- AI Workflow Automation。
- AI Business Assistant。
- Custom AI Integration。

CTA：

了解 AI 商業解決方案。

連結：

`/services/ai-business-solutions`（TODO：尚未實作）

### 8.7 R05 Maintenance Services

系統維護與技術支援

提供網站、後端系統及 AI 應用的持續維護，協助企業維持服務穩定及系統品質。

服務項目：

- Website Maintenance。
- Backend Maintenance。
- API Monitoring。
- AI Application Maintenance。
- Cloud Deployment Support。

CTA：

了解維護服務。

連結：

`/services/maintenance`（TODO：尚未實作）

## 9. Technology Capabilities — 技術能力

### 9.1 區塊標題

以成熟技術打造可靠的數位系統。

### 9.2 副標題

選擇適合專案需求的技術組合，兼顧開發效率、系統品質與未來擴展性。

### 9.3 Frontend Development

技術：

- Next.js
- React
- TypeScript
- Tailwind CSS
- `shadcn/ui`

說明：

建立快速、響應式且具有良好使用體驗的現代化網站及 Web Application。

### 9.4 Backend Development

技術：

- Java
- Spring Boot
- Spring AI

說明：

建構可靠的企業後端服務、API 及 AI 整合應用。

### 9.5 Database

技術：

- PostgreSQL
- MySQL

說明：

依據系統需求進行資料庫設計、資料管理及效能規劃。

### 9.6 AI & Automation

技術：

- OpenAI API
- Claude
- RAG
- AI Agents
- n8n

說明：

整合生成式 AI、企業知識檢索及自動化流程，建立具備實際應用價值的 AI 解決方案。

### 9.7 Infrastructure

技術：

- Docker
- GitHub
- GitHub Pages（階段一，靜態匯出）
- Vercel（階段二，正式上線）
- Cloud VPS（TODO Pending，備援方案）

說明：

建立可維護、可部署且具備擴展能力的系統環境。

## 10. AI Business Solutions — AI 商業解決方案

### 10.1 區塊標題

讓 AI 成為企業真正可用的工作夥伴。

### 10.2 正式文案

AI 不只是生成文字或回答問題，更有機會協助企業整合知識、改善流程及提升資訊處理效率。

Xplore Kaleidoscope 將 AI 技術與企業實際需求結合，協助企業建立符合自身工作流程的智慧化應用。

### 10.3 AI 應用場景

#### AI Knowledge Assistant

讓員工透過自然語言快速查詢企業文件及內部知識。

#### Enterprise RAG

整合企業文件及知識庫，提供具有來源依據的 AI 問答服務。

#### AI Workflow Automation

整合 AI 與自動化工具，改善重複性工作流程。

#### Custom AI Integration

將 AI 能力整合至現有網站、企業系統及工作流程。

### 10.4 XK AI Business Assistant

XK AI Business Assistant

企業知識管理與智慧問答助理。

透過文件上傳、知識檢索及 RAG 技術，協助企業將分散的知識轉化為容易查詢及使用的資訊。

MVP 核心功能：

- AI Chat。
- Document Upload。
- Knowledge Retrieval。
- RAG Question Answering。
- Source References。

CTA：

了解 XK AI Business Assistant。

連結：

`/solutions/ai-business-assistant`（TODO：尚未實作，目前 `/solutions` 為單頁）

初期以 Pilot Program 驗證市場需求，不宣稱尚未實際完成的商業功能已正式提供。

## 11. Selected Projects — 精選作品

### 11.1 區塊標題

將技術構想轉化為實際成果。

### 11.2 副標題

透過專案展示網站開發、企業系統整合及 AI 應用的實作能力。

### 11.3 初期展示作品

#### Project 01 — XK Corporate Website

類型：

Corporate Website

技術：

- Next.js
- React
- TypeScript
- Tailwind CSS

介紹：

以現代化前端技術建立品牌官方網站，呈現企業服務、技術能力及商業價值。

專案類型：

Internal Project / Demo

#### Project 02 — Java Enterprise API Demo

類型：

Enterprise Backend

技術：

- Java
- Spring Boot
- PostgreSQL
- Docker

介紹：

展示企業後端 API 設計、資料庫整合及系統架構能力。

專案類型：

Demo Project

#### Project 03 — XK AI Business Assistant

類型：

AI Application

技術：

- Java
- Spring Boot
- Spring AI
- OpenAI API
- PostgreSQL

介紹：

探索企業文件管理、知識檢索及 AI 問答的應用模式。

專案類型：

Internal Product / MVP

### 11.4 CTA

查看所有作品案例。

連結：

`/portfolio`（xk-website 已實作三個展示案例：`/portfolio/corporate-website`、`/portfolio/enterprise-management`、`/portfolio/integration-hub`）

注意：

正式客戶案例應取得客戶授權後才公開。Demo Project 必須明確標示，不得虛構客戶名稱、營收成果或使用成效。

## 12. Why Xplore Kaleidoscope — 為什麼選擇 XK

### 12.1 區塊標題

不只完成開發，更重視系統的長期價值。

### 12.2 四大合作優勢

#### 01. Full-Stack Technical Capability

整合前端、後端、資料庫及 AI 技術，減少不同技術服務之間的溝通成本。

#### 2. Business-Oriented Solutions

從企業實際需求出發，選擇合適的技術與架構，而不是為了使用新技術而增加不必要的複雜度。

#### 3. Scalable Architecture

重視程式品質、系統架構及未來擴展性，讓系統能隨著業務成長持續演進。

#### 4. Direct Technical Communication

由技術負責人直接參與需求討論與開發，讓技術溝通更清楚、決策更有效率。

## 13. Working Process — 合作流程

### 13.1 區塊標題

從需求討論到正式交付，建立清楚的合作流程。

### 13.2 合作步驟

#### STEP 01 — Discovery

需求了解。

了解企業目前面臨的問題、商業目標及預期成果。

#### STEP 02 — Planning

需求分析與方案規劃。

確認功能需求、技術架構、開發範圍及預算。

#### STEP 03 — Development

系統設計與開發。

依據確認的需求進行開發、測試及階段性交付。

#### STEP 04 — Deployment

正式部署。

完成環境設定、系統部署及上線驗證。

#### STEP 05 — Maintenance

持續維護。

依照合作方案提供系統維護、技術支援及後續改善。

## 14. Insights — 技術與商業洞察

### 14.1 區塊標題

分享技術經驗，探索數位應用的更多可能。

### 14.2 副標題

從 Web Development、Java Enterprise 到 AI Application，分享技術實務及企業數位轉型相關知識。

### 14.3 初期文章主題

- Next.js 如何建立現代化企業網站？
- Spring Boot 在企業後端系統的應用。
- RAG 如何協助企業建立智慧知識庫？
- AI Workflow Automation 如何改善企業流程？
- 中小企業導入 AI 前應該考慮哪些事情？

CTA：

閱讀更多技術文章。

連結：

`/insights`（TODO：尚未實作）

初期尚無文章時，可以暫時隱藏此區塊，不應展示空白文章或虛構發布紀錄。

## 15. Contact CTA — 聯絡我們

### 15.1 區塊標題

有想法，就從一次技術討論開始。

### 15.2 正式文案

無論是建立企業網站、開發 Java 後端系統、整合既有企業平台，或探索 AI 在企業中的應用方式，都歡迎與我們分享您的需求。

讓我們一起釐清問題、評估可行方案，將想法逐步轉化為具有實際價值的數位成果。

### 15.3 主要 CTA

預約需求諮詢

連結：

`/contact`

### 15.4 次要 CTA

了解服務項目

連結：

`/services`

### 15.5 補充文字

初步需求討論可協助確認專案方向、技術可行性及預估工作範圍。

正式報價將依據需求、開發範圍及交付條件評估。

## 16. Footer — 頁尾文案

### 16.1 品牌資訊

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.

### 16.2 Services

- Website Development
- Java Enterprise Solutions
- System Architecture & Integration
- AI Business Solutions
- Maintenance Services

### 16.3 Company

- About Us
- Portfolio
- Insights
- Contact Us

### 16.4 Solutions

XK AI Business Assistant

### 16.5 Legal

- Privacy Policy
- Terms of Service

### 16.6 Copyright

Copyright © 2026 Xplore Kaleidoscope. All Rights Reserved.

## 17. SEO 文案規劃

### 17.1 Homepage Title

建議：

Xplore Kaleidoscope｜網站開發、Java 系統整合與 AI 解決方案

### 17.2 Meta Description

建議：

Xplore Kaleidoscope 整合 Next.js 網站開發、Java Spring Boot 企業系統、API 整合、AI Chatbot、RAG 知識庫及流程自動化，協助台灣及海外企業打造可靠且具擴展性的數位解決方案。

### 17.3 SEO Keywords

主要關鍵字：

- 網站開發。
- 企業網站設計。
- Next.js 開發。
- Java 開發。
- Spring Boot 開發。
- API 整合。
- 系統整合。
- AI 應用開發。
- AI Chatbot。
- RAG 知識庫。
- AI 工作流程自動化。

### 17.4 Open Graph

建議：

Title：

Xplore Kaleidoscope — Explore Possibilities. Create Digital Value.

Description：

Building Digital Solutions with Web, Java & AI.

Image：

`/images/og-image.jpg`

圖片建議尺寸：

1200 × 630 px。

## 18. 首頁文案與前端元件對應

| 區塊 | 建議元件 | 優先級 |
| --- | --- | --- |
| Header | Header / Navigation | P0 |
| Hero | HeroSection | P0 |
| Introduction | IntroductionSection | P0 |
| Business Challenges | ChallengesSection | P1 |
| Core Services | ServicesSection | P0 |
| Technology | TechnologySection | P1 |
| AI Solutions | AISolutionsSection | P0 |
| Portfolio | PortfolioSection | P1 |
| Why XK | AdvantagesSection | P1 |
| Working Process | ProcessSection | P1 |
| Insights | InsightsSection | P2 |
| Contact CTA | ContactCTA | P0 |
| Footer | Footer | P0 |

第一版可優先完成 P0 區塊，其餘區塊依實際內容及開發產能逐步加入。

## 19. 首頁文案驗收標準

### 品牌一致性

- 使用正式品牌名稱 Xplore Kaleidoscope。
- 使用正式品牌標語。
- 使用正式技術標語。
- 使用繁體中文為主要語言。
- 使用統一品牌色彩及字體。

### 商業溝通

- 清楚介紹品牌定位。
- 清楚介紹六大核心服務（R01–R05 於首頁服務區塊，R06 AI SaaS 產品於 `/solutions`）。
- 清楚展示技術能力。
- 清楚介紹 AI 解決方案。
- 有明確的合作流程。
- 有清楚的聯絡方式。
- CTA 能引導使用者提出需求。

### 內容品質

- 避免過度誇大技術能力。
- 不虛構客戶案例。
- 不宣稱尚未完成的產品功能。
- 確認所有連結有效。
- 確認 Desktop 及 Mobile 排版。
- 完成 SEO Metadata。

## 20. 後續工作

完成首頁文案後，接續建立：

- `domain-hosting.md`：網域、DNS、Vercel 及 Cloud VPS 規劃。
- `website-architecture.md`：Next.js 官網技術架構。
- `website-mvp.md`：官網 MVP 開發規格。

Next.js 官網規劃路徑：`frontend/website/`。

現況：[xk2022/xk-website](https://github.com/xk2022/xk-website) 以 repo 根目錄為專案根（TODO Pending，待專案負責人決定是否搬移）。

預計完成：

- Next.js 專案初始化。
- TypeScript 設定。
- Tailwind CSS 整合。
- `shadcn/ui` 初始化。
- 品牌 Design Tokens。
- Header / Footer。
- Homepage。
- Responsive Layout。
- 部署：階段一 GitHub Pages，階段二正式上線 Vercel。

## 21. 結論

Xplore Kaleidoscope 首頁以企業實際需求為核心，整合品牌形象、技術服務、AI 解決方案及客戶洽詢功能。

透過清楚的內容層級及商業導向的文案，讓潛在客戶快速理解品牌價值，並進一步採取合作行動。

初期網站以取得有效客戶詢問為主要目標，避免投入過多時間於非必要的複雜功能。

未來再逐步擴充作品案例、技術文章、英文網站及 XK AI Business Assistant SaaS 產品入口。

Xplore Kaleidoscope

Explore Possibilities. Create Digital Value.
