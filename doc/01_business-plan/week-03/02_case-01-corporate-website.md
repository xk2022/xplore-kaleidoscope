# Case 01 — XK Corporate Website Showcase

> **Xplore Kaleidoscope (XK)**  
> Explore Possibilities. Create Digital Value.
>
> Building Digital Solutions with Web, Java & AI.

## 1. 專案概述（Project Overview）

### 1.1 專案名稱

XK Corporate Website Showcase

### 1.2 專案類型

Corporate Website / Business Website

### 1.3 專案定位

本專案為 Xplore Kaleidoscope（以下簡稱 XK）自行規劃及開發的企業網站展示案例。

透過建立一個完整、現代化、響應式的企業網站，展示 XK 在網站規劃、UI Design、Frontend Development、SEO 及網站部署方面的技術能力。

本專案同時作為 XK 官方網站的技術實作參考，優先建立可重複使用的 Design System、Layout 及 UI Components。

### 1.4 專案目的

- 展示 Next.js 企業網站開發能力。
- 展示 React Component Architecture。
- 展示 TypeScript 應用能力。
- 展示 Tailwind CSS 與 shadcn/ui 的整合能力。
- 建立完整的企業網站頁面架構。
- 展示 Responsive Web Design。
- 展示 SEO 基礎建置能力。
- 展示 Contact Form 及 API Integration。
- 建立可部署至 Vercel 的實際網站。
- 作為 XK Website Development 商業服務的展示案例。

### 1.5 專案性質

本案例為 XK 自行開發的 Demonstration Project。

不得描述成真實客戶委託專案，也不得使用虛構客戶評價、營收數據或專案成果。

---

## 2. 商業需求情境（Business Scenario）

### 2.1 目標客戶

本案例主要模擬以下客戶的企業網站需求：

- 台灣中小企業
- 傳統企業
- 專業服務公司
- 新創企業
- 海外 SMEs
- 需要網站改版的企業

### 2.2 Business Challenges

| 問題                  | 說明                     |
| --------------------- | ------------------------ |
| Outdated Website      | 既有網站設計過時         |
| Poor User Experience  | 使用者不容易找到重要資訊 |
| Non-responsive Design | 手機瀏覽體驗不佳         |
| Poor SEO Structure    | 缺乏完善 SEO 基礎        |
| Weak Brand Identity   | 網站缺乏一致品牌識別     |
| No Lead Generation    | 缺乏有效的詢價及聯繫流程 |
| Difficult Maintenance | 網站架構不易維護及擴充   |

### 2.3 Proposed Solution

使用 Next.js 建立現代化企業網站，提供：

- 專業企業首頁
- 品牌與公司介紹
- 服務項目展示
- 作品案例展示
- 聯絡及詢價表單
- 響應式版面
- SEO 基礎架構
- 可維護的元件化架構

### 2.4 Expected Business Value

本展示案例希望讓潛在客戶了解 XK 可以提供：

- 企業網站規劃。
- 網站 UI / UX 設計與開發。
- Next.js Web Application Development。
- Responsive Website。
- SEO 基礎建置。
- Contact Form Integration。
- 網站部署及維護。

對應 XK 商業服務：

**R01 — Website Development**

---

## 3. Technology Stack

本專案沿用 XK 已確認的技術架構，不替換既定技術。

### 3.1 Frontend

| Technology   | Purpose         |
| ------------ | --------------- |
| Next.js      | React Framework |
| React        | UI Components   |
| TypeScript   | Type Safety     |
| Tailwind CSS | Styling         |
| shadcn/ui    | UI Components   |
| Lucide Icons | Icon System     |

### 3.2 Deployment

| Technology | Purpose                |
| ---------- | ---------------------- |
| Vercel     | Frontend Hosting       |
| GitHub     | Source Code Management |
| Git        | Version Control        |

### 3.3 Backend Integration

第一階段以前端展示及網站核心功能為主。

聯絡表單的正式後端整合採用：

| Technology  | Purpose                  |
| ----------- | ------------------------ |
| Java        | Backend Development      |
| Spring Boot | REST API                 |
| PostgreSQL  | Contact Data Storage     |
| Docker      | Backend Containerization |

預定 API：

`POST /api/v1/contact`

### 3.4 Architecture Principles

- Component-based Architecture
- Type-safe Development
- Responsive Design
- SEO-friendly Structure
- Reusable UI Components
- Environment-based Configuration
- Maintainable Code Structure

---

## 4. Website Information Architecture

### 4.1 Sitemap

```text
/
├── about/
├── services/
│   ├── website-development/
│   ├── java-enterprise/
│   ├── system-integration/
│   ├── ai-solutions/
│   └── maintenance/
├── solutions/
├── portfolio/
│   ├── corporate-website/
│   ├── enterprise-management/
│   └── integration-hub/
├── contact/
└── privacy/
```

### 4.2 Page Objectives

| Page            | Objective                    |
| --------------- | ---------------------------- |
| Home            | 品牌介紹、核心服務及客戶轉換 |
| About           | 品牌理念及技術能力           |
| Services        | 展示 XK 商業服務             |
| Service Details | 詳細說明服務內容             |
| Solutions       | 展示企業應用情境             |
| Portfolio       | 展示技術作品                 |
| Contact         | 取得潛在客戶需求             |
| Privacy         | 隱私權政策                   |

### 4.3 Navigation

主要導覽：

- Home
- About
- Services
- Solutions
- Portfolio
- Contact

Contact 應作為明顯的主要行動入口。

---

## 5. Homepage Functional Specification

首頁是本案例最重要的展示頁面。

### 5.1 Homepage Structure

```text
Homepage
│
├── Header
│   ├── Logo
│   ├── Navigation
│   └── Contact CTA
│
├── Hero Section
│   ├── Main Headline
│   ├── Description
│   ├── Primary CTA
│   └── Secondary CTA
│
├── Introduction Section
│
├── Services Section
│
├── Why Choose XK Section
│
├── Featured Portfolio Section
│
├── Technology Stack Section
│
├── Contact CTA Section
│
└── Footer
```

### 5.2 Hero Section

**Headline**

Explore Possibilities. Create Digital Value.

**Subheadline**

Building Digital Solutions with Web, Java & AI.

**繁體中文介紹：**

運用網站技術、Java 企業系統及 AI 應用，協助企業建立高效、可靠且具擴充性的數位解決方案。

**Primary CTA**

Explore Our Services

**Secondary CTA**

View Our Work

### 5.3 Introduction Section

**Section Title**

Digital Solutions for Business Growth

**Content**

Xplore Kaleidoscope 專注於企業網站建置、Java 系統開發、系統整合及 AI 應用，協助企業改善營運流程，建立符合未來需求的數位基礎。

### 5.4 Services Section

展示六項核心服務：

| Service                           | Description                      |
| --------------------------------- | -------------------------------- |
| Website Development               | 現代化企業網站及 Web Application |
| Java Enterprise Solutions         | Java / Spring Boot 企業系統開發  |
| System Architecture & Integration | 系統架構及 API 整合              |
| AI Business Solutions             | AI Chatbot、RAG 及工作流程自動化 |
| Maintenance Services              | 網站、後端及 AI 系統維護         |
| AI SaaS Products                  | XK 自有 AI SaaS 產品             |

### 5.5 Why Choose XK

建議展示以下特色：

- Full-stack Technical Capability
- Enterprise Development Experience
- Practical Business-oriented Solutions
- Scalable System Architecture
- AI-ready Digital Solutions

所有經驗及能力描述必須符合實際創辦人技術背景，不應虛構公司規模或團隊人數。

### 5.6 Featured Portfolio

首頁展示三個 Week 03 案例：

1. XK Corporate Website Showcase
2. XK Enterprise Management System
3. XK Enterprise Integration Hub

每個案例提供：

- Project Name
- Description
- Technology Stack
- Project Category
- View Details

### 5.7 Technology Stack

展示：

**Frontend**

- Next.js
- React
- TypeScript
- Tailwind CSS

**Backend**

- Java
- Spring Boot
- Spring AI

**Database**

- PostgreSQL
- MySQL

**AI & Automation**

- OpenAI API
- RAG
- AI Agents
- n8n

只展示 XK 實際熟悉或已完成整合的技術，不將尚未實作的能力描述成已交付成果。

---

## 6. UI / UX Design Specification

### 6.1 Design Direction

本專案採用 XK 已確認的品牌視覺方向：

- Modern Technology
- Geometric Kaleidoscope
- Professional Enterprise Style
- Clean and Minimal Layout
- International Brand Identity
- Consistent Typography

### 6.2 Layout Principles

- Desktop-first design planning，並確保 Mobile 使用體驗。
- 使用一致的內容寬度。
- 建立清楚的標題層級。
- 保持適當的留白。
- 避免過度複雜的動畫。
- 使用一致的按鈕及卡片樣式。

### 6.3 Responsive Breakpoints

沿用 Tailwind CSS 預設斷點。

| Breakpoint    | Width    | Layout         |
| ------------- | -------- | -------------- |
| Mobile        | < 640px  | 單欄           |
| Small Tablet  | ≥ 640px  | 彈性排列       |
| Tablet        | ≥ 768px  | 雙欄或多欄     |
| Desktop       | ≥ 1024px | 完整導覽及多欄 |
| Large Desktop | ≥ 1280px | 寬版內容配置   |

### 6.4 Accessibility

基本要求：

- 使用 Semantic HTML。
- 按鈕具有明確文字。
- 表單欄位具有 Label。
- 圖片設定適當 alt。
- 支援鍵盤操作。
- 保持足夠的文字對比。
- Focus 狀態清楚可見。

---

## 7. Design System Specification

本專案建立可重複使用的 XK Design System。

### 7.1 Color Tokens

色彩值應集中管理，不在各元件中隨意定義。

建議採用 Semantic Tokens：

| Token              | Purpose        |
| ------------------ | -------------- |
| background         | 頁面背景       |
| foreground         | 主要文字       |
| primary            | 品牌主要色     |
| primary-foreground | 主要色上的文字 |
| secondary          | 次要背景       |
| muted              | 次要資訊       |
| muted-foreground   | 次要文字       |
| accent             | 強調色         |
| border             | 邊框           |
| card               | 卡片背景       |
| destructive        | 錯誤及危險操作 |

實際 HEX 色碼以 XK color-palette.md 正式版本為準。

### 7.2 Typography Tokens

| Element | Specification  |
| ------- | -------------- |
| H1      | Hero 主標題    |
| H2      | Section 標題   |
| H3      | Card 標題      |
| Body    | 主要內文       |
| Small   | 輔助資訊       |
| Caption | 圖片及補充說明 |

字體及字級以 XK typography.md 正式版本為準。

### 7.3 Spacing

使用一致的間距系統。

主要用途：

- Section Spacing
- Container Padding
- Card Gap
- Button Padding
- Form Spacing

優先使用 Tailwind CSS spacing utilities。

### 7.4 Component Variants

共用元件應提供一致的外觀及互動狀態：

- Default
- Hover
- Focus
- Active
- Disabled
- Loading
- Error

---

## 8. Component Specification

### 8.1 Layout Components

| Component  | Responsibility       |
| ---------- | -------------------- |
| Header     | 品牌 Logo 及主要導覽 |
| Footer     | 品牌資訊及頁尾導覽   |
| MainLayout | 全站共用版面         |
| Container  | 控制內容最大寬度     |
| Section    | 統一區塊間距         |

### 8.2 UI Components

| Component      | Responsibility |
| -------------- | -------------- |
| Button         | CTA 及操作     |
| Card           | 內容展示       |
| Badge          | 分類標籤       |
| SectionHeading | 區塊標題       |
| Icon           | 圖示           |
| Input          | 表單輸入       |
| Textarea       | 多行輸入       |
| Select         | 選項選擇       |

### 8.3 Business Components

| Component      | Responsibility     |
| -------------- | ------------------ |
| ServiceCard    | 服務項目展示       |
| ProjectCard    | Portfolio 案例展示 |
| TechnologyList | 技術堆疊展示       |
| ContactForm    | 聯絡表單           |
| CTASection     | 商業轉換區塊       |

### 8.4 Component Design Principles

- 單一職責。
- 優先重複使用。
- Props 使用 TypeScript 定義。
- 避免不必要的 Client Components。
- 版面與商業資料分離。
- 不將所有邏輯集中在 Homepage。

---

## 9. Contact Form Specification

### 9.1 Form Fields

| Field           | Type     | Required |
| --------------- | -------- | -------- |
| Name            | Text     | Yes      |
| Email           | Email    | Yes      |
| Company         | Text     | No       |
| Service         | Select   | Yes      |
| Subject         | Text     | Yes      |
| Message         | Textarea | Yes      |
| Privacy Consent | Checkbox | Yes      |

### 9.2 Service Options

- Website Development
- Java Enterprise Solutions
- System Architecture & Integration
- AI Business Solutions
- Maintenance Services
- Other

### 9.3 Validation

基本驗證：

- Name 不可空白。
- Email 格式必須正確。
- Service 必須選擇。
- Subject 不可空白。
- Message 不可空白。
- 必須同意隱私權政策。

### 9.4 Submission Flow

```text
User
  |
  v
Contact Form
  |
  v
Frontend Validation
  |
  v
POST /api/v1/contact
  |
  v
Spring Boot API
  |
  v
Request Validation
  |
  v
PostgreSQL
  |
  v
Success / Error Response
  |
  v
Frontend Feedback
```

### 9.5 API Specification

**Endpoint**

`POST /api/v1/contact`

**Content-Type**

`application/json`

**Request Example**

```json
{
  "name": "Demo User",
  "email": "demo@example.com",
  "company": "Demo Company",
  "service": "WEBSITE_DEVELOPMENT",
  "subject": "Corporate Website Development",
  "message": "We would like to discuss a corporate website project.",
  "privacyConsent": true
}
```

**Success Response Example**

```json
{
  "success": true,
  "message": "Your message has been received."
}
```

**Error Response Example**

```json
{
  "success": false,
  "message": "Unable to submit your request."
}
```

以上為 API 初步契約範例，正式欄位及錯誤格式應由 Frontend 與 Spring Boot Backend 一致定義。

### 9.6 Security Requirements

- 前後端均進行輸入驗證。
- 不信任瀏覽器端傳入的資料。
- 防止垃圾訊息。
- 實作適當的 Rate Limiting。
- 不將個人資料寫入公開 Log。
- 不在前端暴露資料庫資訊。
- API Secret 使用 Environment Variables。
- 正式環境必須使用 HTTPS。

---

## 10. SEO Specification

### 10.1 Metadata

每個主要頁面設定：

- Title
- Description
- Canonical URL
- Open Graph Metadata
- Social Sharing Image

### 10.2 Technical SEO

- 使用 Semantic HTML。
- 建立 sitemap.xml。
- 建立 robots.txt。
- 設定適當 URL。
- 使用正確的 Heading Structure。
- 圖片設定 alt。
- 避免重複 Metadata。
- 建立內部連結。
- 設定適當的 Open Graph 資訊。

### 10.3 Structured Data

視實際內容加入適當的 Schema.org 結構化資料。

例如：

- Organization
- WebSite
- Service
- BreadcrumbList

不得加入不真實的評價或營運數據。

### 10.4 Performance

注意：

- Next.js Image Optimization。
- 避免過大的 JavaScript Bundle。
- 延遲載入非首屏圖片。
- 減少不必要的 Client Components。
- 優化字體載入。
- 避免不必要的第三方 Script。

---

## 11. Project Directory Structure

Case 01 為獨立示範。以下目錄用於示範專案，正式官網另由 [xk2022/xk-website](https://github.com/xk2022/xk-website) 管理。

建議本展示案例的專案位置：

`frontend/corporate-website-demo/`

### 11.1 Directory Structure

```text
frontend/
└── website/
    ├── public/
    │   ├── images/
    │   │   ├── brand/
    │   │   ├── portfolio/
    │   │   └── services/
    │   ├── icons/
    │   └── favicon.ico
    │
    ├── src/
    │   ├── app/
    │   │   ├── layout.tsx
    │   │   ├── page.tsx
    │   │   ├── globals.css
    │   │   │
    │   │   ├── about/
    │   │   │   └── page.tsx
    │   │   │
    │   │   ├── services/
    │   │   │   ├── page.tsx
    │   │   │   ├── website-development/
    │   │   │   ├── java-enterprise/
    │   │   │   ├── system-integration/
    │   │   │   ├── ai-solutions/
    │   │   │   └── maintenance/
    │   │   │
    │   │   ├── solutions/
    │   │   │   └── page.tsx
    │   │   │
    │   │   ├── portfolio/
    │   │   │   ├── page.tsx
    │   │   │   ├── corporate-website/
    │   │   │   ├── enterprise-management/
    │   │   │   └── integration-hub/
    │   │   │
    │   │   ├── contact/
    │   │   │   └── page.tsx
    │   │   │
    │   │   └── privacy/
    │   │       └── page.tsx
    │   │
    │   ├── components/
    │   │   ├── layout/
    │   │   │   ├── header.tsx
    │   │   │   ├── footer.tsx
    │   │   │   └── container.tsx
    │   │   │
    │   │   ├── sections/
    │   │   │   ├── hero-section.tsx
    │   │   │   ├── services-section.tsx
    │   │   │   ├── portfolio-section.tsx
    │   │   │   └── cta-section.tsx
    │   │   │
    │   │   ├── portfolio/
    │   │   │   └── project-card.tsx
    │   │   │
    │   │   └── ui/
    │   │
    │   ├── config/
    │   │   └── site.ts
    │   │
    │   ├── data/
    │   │   ├── services.ts
    │   │   └── projects.ts
    │   │
    │   ├── lib/
    │   │   ├── utils.ts
    │   │   └── api.ts
    │   │
    │   └── types/
    │       └── index.ts
    │
    ├── .env.example
    ├── .gitignore
    ├── components.json
    ├── next.config.ts
    ├── package.json
    ├── tsconfig.json
    └── README.md
```

上述為目標架構，實際目錄及檔案應隨開發逐步建立，不代表目前已存在。

---

## 12. Development Milestones

採用 MVP First 開發方式。

### Milestone 1 — Project Initialization

工作內容：

- 建立 Next.js 專案。
- 設定 TypeScript。
- 設定 Tailwind CSS。
- 安裝 shadcn/ui。
- 安裝 Lucide Icons。
- 建立 Git Repository。
- 建立基本目錄架構。

驗收：

- Next.js 開發伺服器正常啟動。
- TypeScript 正常編譯。
- Tailwind CSS 正常運作。
- shadcn/ui 可以正常使用。

### Milestone 2 — Brand Design System

工作內容：

- 建立 XK Color Tokens。
- 設定 Typography。
- 設定 Spacing。
- 建立 Container。
- 建立 Button。
- 建立 Card。
- 建立 SectionHeading。

驗收：

- 全站使用一致的設計規範。
- 元件可重複使用。
- Desktop / Mobile 呈現正常。

### Milestone 3 — Layout Components

工作內容：

- Header。
- Navigation。
- Footer。
- MainLayout。
- Responsive Navigation。

驗收：

- 所有主要頁面可共用 Layout。
- Navigation 可正常使用。
- Mobile Menu 操作正常。

### Milestone 4 — Homepage

工作內容：

- Hero Section。
- Introduction Section。
- Services Section。
- Why Choose XK。
- Featured Portfolio。
- Technology Stack。
- Contact CTA。

驗收：

- 首頁完整呈現品牌定位。
- 核心服務資訊正確。
- Portfolio 連結正常。
- CTA 可以導向正確頁面。

### Milestone 5 — Inner Pages

工作內容：

- About。
- Services。
- Service Details。
- Solutions。
- Portfolio。
- Contact。
- Privacy。

驗收：

- 主要頁面均可正常瀏覽。
- 導覽連結正確。
- 各頁面 Metadata 完整。

### Milestone 6 — Contact Integration

工作內容：

- Contact Form。
- Frontend Validation。
- Spring Boot API Integration。
- Loading State。
- Success State。
- Error State。

驗收：

- 表單驗證正常。
- API 成功及失敗狀態正確。
- 不會重複送出。
- 個人資料處理符合隱私要求。

### Milestone 7 — SEO & Deployment

工作內容：

- Metadata。
- Sitemap。
- Robots。
- Open Graph。
- Vercel Deployment。
- Domain Configuration。

驗收：

- 正式部署成功。
- HTTPS 正常。
- 主要頁面可以公開瀏覽。
- SEO 基礎設定完成。

---

## 13. Development Commands

以下指令以專案根目錄 `frontend/corporate-website-demo/` 為執行位置。

### 13.1 Initialize Next.js

```bash
npx create-next-app@latest frontend/corporate-website-demo
```

初始化時選擇：

- TypeScript：Yes
- ESLint：Yes
- Tailwind CSS：Yes
- src/ directory：Yes
- App Router：Yes
- Import alias：`@/*`

如果已經位於 frontend/ 目錄，則改用：

```bash
npx create-next-app@latest website
```

### 13.2 Install Dependencies

```bash
cd frontend/corporate-website-demo

npm install
```

安裝 Lucide Icons：

```bash
npm install lucide-react
```

### 13.3 Initialize shadcn/ui

```bash
npx shadcn@latest init
```

依照既定 Design System 設定主題及 CSS Variables。

需要時新增元件：

```bash
npx shadcn@latest add button card input textarea select
```

### 13.4 Development

```bash
npm run dev
```

預設網址：

`http://localhost:3000`

### 13.5 Production Build

```bash
npm run build
```

### 13.6 Production Start

```bash
npm run start
```

### 13.7 Code Quality

```bash
npx eslint .
npx tsc --noEmit
```

以上指令依實際安裝的 ESLint 及 TypeScript 設定執行。

---

## 14. Environment Variables

前端環境變數範例：

`.env.example`

```env
NEXT_PUBLIC_SITE_URL=https://xplorekaleidoscope.com
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080
```

正式環境設定：

```env
NEXT_PUBLIC_SITE_URL=https://xplorekaleidoscope.com
NEXT_PUBLIC_API_BASE_URL=https://api.example.com
```

注意事項：

- .env.local 不得提交 Git。
- 不可在前端環境變數中存放 Secret。
- `NEXT_PUBLIC_` 開頭的變數會公開至瀏覽器。
- 正式 API 網址應依實際部署環境設定。
- API Secret 必須保留在 Spring Boot Backend。

---

## 15. Git Workflow

### 15.1 Branch Strategy

初期採用簡單的 Git Branch Workflow。

```text
main
  |
  └── develop
        |
        ├── feature/project-setup
        ├── feature/design-system
        ├── feature/header-footer
        ├── feature/homepage
        └── feature/contact-form
```

一人開發初期可以直接以 main 搭配短期 Feature Branch，避免不必要的流程負擔。

### 15.2 Commit Convention

建議採用 Conventional Commits。

| Type     | Usage      |
| -------- | ---------- |
| feat     | 新功能     |
| fix      | 修正問題   |
| docs     | 文件更新   |
| style    | 格式調整   |
| refactor | 程式重構   |
| test     | 測試       |
| chore    | 維護及設定 |

範例：

```bash
git add .
git commit -m "feat: initialize XK corporate website"
git commit -m "feat: add brand design system"
git commit -m "feat: implement responsive header and footer"
git commit -m "feat: build corporate homepage"
```

### 15.3 Pull Request

即使是一人開發，也建議使用清楚的 Commit History。

重要功能完成後：

1. 執行 Build。
2. 執行 TypeScript Check。
3. 檢查 Desktop。
4. 檢查 Mobile。
5. Commit。
6. Merge 至 main。

---

## 16. Testing Strategy

### 16.1 Functional Testing

| Feature      | Test                  |
| ------------ | --------------------- |
| Navigation   | 所有連結正常          |
| Header       | Desktop / Mobile 正常 |
| Footer       | 頁尾連結正常          |
| Homepage     | 所有區塊正常          |
| Services     | 詳細頁面正常          |
| Portfolio    | 案例頁面正常          |
| Contact Form | 表單驗證正常          |
| CTA          | 正確導向目標頁面      |

### 16.2 Responsive Testing

至少測試：

- Mobile：375px
- Mobile：390px
- Tablet：768px
- Desktop：1280px
- Large Desktop：1440px

### 16.3 SEO Testing

確認：

- Page Title
- Meta Description
- Canonical URL
- Open Graph
- Sitemap
- Robots
- Heading Structure
- Image Alt

### 16.4 Performance Testing

以 Lighthouse 作為初期檢測工具。

檢查：

- Performance
- Accessibility
- Best Practices
- SEO

以實際測試結果作為改善依據，不預先宣稱已達到特定分數。

---

## 17. Security & Privacy

本展示網站可能會接收潛在客戶的聯繫資訊，因此必須注意：

- 使用 HTTPS。
- 前後端均驗證表單。
- 實作適當的垃圾訊息防護。
- 不公開伺服器設定資訊。
- 不將敏感資料寫入瀏覽器 Console。
- 避免在 URL 中傳遞個人資料。
- 建立 Privacy Policy。
- 僅收集必要的客戶資訊。
- 定義聯繫資料的保存及刪除方式。

正式上線前應確認隱私權政策符合實際營運方式及適用法規。

---

## 18. Estimated Development Effort

本專案預估開發工時：

**40–65 Hours**

| Milestone              | Estimated Hours |
| ---------------------- | --------------: |
| Project Initialization |             3–5 |
| Design System          |             5–8 |
| Header / Footer        |             4–6 |
| Homepage               |            8–12 |
| Inner Pages            |            8–12 |
| Contact Form           |             4–6 |
| SEO / Deployment       |             3–5 |
| Testing / Fixes        |            5–11 |
| **Total**              |       **40–65** |

以上為初步估算，實際時間會依設計複雜度、頁面內容及 API 整合範圍調整。

---

## 19. Acceptance Criteria

### 19.1 Project Setup

- [ ] Next.js 專案建立完成。
- [ ] TypeScript 設定完成。
- [ ] Tailwind CSS 正常運作。
- [ ] shadcn/ui 初始化完成。
- [ ] Lucide Icons 安裝完成。
- [ ] Git 管理正常。

### 19.2 Design System

- [ ] XK Brand Colors 整合完成。
- [ ] Typography 設定完成。
- [ ] Design Tokens 建立完成。
- [ ] 共用 UI Components 建立完成。
- [ ] Responsive Layout 完成。

### 19.3 Website Pages

- [ ] Homepage。
- [ ] About。
- [ ] Services。
- [ ] Service Details。
- [ ] Solutions。
- [ ] Portfolio。
- [ ] Contact。
- [ ] Privacy。

### 19.4 Core Functions

- [ ] Header Navigation。
- [ ] Mobile Navigation。
- [ ] Footer。
- [ ] Contact Form。
- [ ] Form Validation。
- [ ] CTA Links。
- [ ] SEO Metadata。
- [ ] Responsive Design。

### 19.5 Deployment

- [ ] GitHub Repository 更新。
- [ ] Vercel Deployment。
- [ ] HTTPS。
- [ ] Domain Configuration。
- [ ] Production Build。
- [ ] Desktop / Mobile Testing。

以上為目標驗收項目，不代表目前已完成。

---

## 20. Future Enhancements

第一階段完成後，再依照商業需求逐步擴充。

### Phase 2

- English Website
- Blog
- CMS Integration
- Advanced SEO
- Analytics

### Phase 3

- AI Chatbot
- Customer Portal
- Online Booking
- Advanced Contact Management

### Phase 4

- XK AI Business Assistant Integration
- SaaS Product Portal
- Customer Account Management
- Subscription Integration

不在第一階段提前開發完整 SaaS 平台。

---

## 21. Conclusion

XK Corporate Website Showcase 是 Xplore Kaleidoscope Week 03 的第一個核心展示案例。

本專案透過 Next.js、React、TypeScript、Tailwind CSS 及 shadcn/ui 建立現代化企業網站，展示 XK 從網站規劃、Design System、Frontend Development 到正式部署的完整能力。

本案例同時作為 XK 官方網站的技術實作基礎，讓展示作品與實際商業營運相互支援。

開發過程以 MVP First、Reusable Components、Maintainability 及 Business Value 為主要原則。

**Xplore Kaleidoscope (XK)**

_Building Digital Solutions with Web, Java & AI._

**Explore Possibilities. Create Digital Value.**
