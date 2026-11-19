Next.js Architecture
Xplore Kaleidoscope 官方網站前端技術架構
Project: Xplore Kaleidoscope
Repository: xplore-kaleidoscope
Frontend Directory: frontend/website/
Framework: Next.js
UI Library: React
Language: TypeScript
Styling: Tailwind CSS
UI Components: shadcn/ui
Icons: Lucide React
Deployment: Vercel
Future Backend: Java / Spring Boot / Spring AI
Database: PostgreSQL
Document Version: 1.0
Status: Initial Architecture Specification

1. 文件目的

本文件定義 Xplore Kaleidoscope 官方網站的 Next.js 前端技術架構。

主要目標：

建立可長期維護的 Next.js 專案。
採用 Next.js App Router 管理頁面與路由。
使用 React 建立可重複使用的 UI Components。
使用 TypeScript 提高程式碼可靠性。
使用 Tailwind CSS 管理視覺樣式。
使用 shadcn/ui 建立共用 UI 元件。
建立統一的 Design System。
建立清楚的 Components、Sections、Layouts 分層。
支援 SEO、Responsive Design 及網站效能最佳化。
預留 Java Spring Boot API 整合能力。
支援未來 XK AI Business Assistant 產品發展。

本架構以一人公司長期維護為主要考量。

避免過度設計、過多抽象層及不必要的第三方依賴。

2. Technology Stack
   2.1 Frontend Stack
   Technology Purpose
   Next.js Frontend Framework
   React UI Library
   TypeScript Type Safety
   Tailwind CSS Styling
   shadcn/ui Reusable UI Components
   Lucide React Icons
   npm Package Management

以上技術已確認，不得擅自替換。

2.2 Deployment Stack
Technology Purpose
GitHub Source Code Management
Vercel Frontend Hosting
Domain xplorekaleidoscope.com
2.3 Future Backend Stack
Technology Purpose
Java Backend Development
Spring Boot REST API
Spring AI AI Integration
PostgreSQL Database
Docker Containerization

前端與後端保持清楚的服務邊界。

第一階段不需要為尚未實作的後端建立複雜整合架構。

3. Architecture Principles
   3.1 Simplicity First

優先採用 Next.js 及 React 內建能力。

避免：

不必要的 State Management Library。
不必要的 API Client Framework。
過多 Utility Libraries。
過度抽象的 Component Factory。
不必要的 Micro Frontend。
過早導入複雜 Design Patterns。
3.2 Component Reusability

將 UI 分成：

Layout Components。
Section Components。
Shared Components。
UI Components。

重複使用的元件應集中管理。

3.3 Server Components First

預設使用 React Server Components。

只有在需要以下功能時才使用 Client Components：

React State。
Event Handlers。
Browser APIs。
Interactive Navigation。
Client-side Form Interaction。

避免整個網站不必要地使用 "use client"。

3.4 Separation of Concerns

不同功能應保持明確責任：

UI 負責畫面呈現。
Components 負責可重複使用的介面。
Sections 負責頁面區塊。
Config 負責網站設定。
Lib 負責共用工具。
Types 負責 TypeScript 型別。
3.5 Maintainability

程式碼應：

使用明確命名。
避免過長 Component。
避免重複程式碼。
保持目錄結構一致。
使用 TypeScript。
優先使用簡單且可讀的實作。4. Next.js Project Structure

專案根目錄：

frontend/website/

建議結構：

text
frontend/website/
├── public/
│ ├── images/
│ ├── icons/
│ └── fonts/
│
├── src/
│ ├── app/
│ │ ├── about/
│ │ │ └── page.tsx
│ │ │
│ │ ├── services/
│ │ │ ├── page.tsx
│ │ │ ├── website-development/
│ │ │ │ └── page.tsx
│ │ │ ├── java-enterprise/
│ │ │ │ └── page.tsx
│ │ │ ├── system-integration/
│ │ │ │ └── page.tsx
│ │ │ ├── ai-solutions/
│ │ │ │ └── page.tsx
│ │ │ └── maintenance/
│ │ │ └── page.tsx
│ │ │
│ │ ├── solutions/
│ │ │ └── page.tsx
│ │ │
│ │ ├── portfolio/
│ │ │ └── page.tsx
│ │ │
│ │ ├── contact/
│ │ │ └── page.tsx
│ │ │
│ │ ├── privacy/
│ │ │ └── page.tsx
│ │ │
│ │ ├── layout.tsx
│ │ ├── page.tsx
│ │ ├── globals.css
│ │ ├── not-found.tsx
│ │ ├── robots.ts
│ │ └── sitemap.ts
│ │
│ ├── components/
│ │ ├── layout/
│ │ │ ├── header.tsx
│ │ │ ├── footer.tsx
│ │ │ ├── navigation.tsx
│ │ │ └── container.tsx
│ │ │
│ │ ├── sections/
│ │ │ ├── hero-section.tsx
│ │ │ ├── brand-intro-section.tsx
│ │ │ ├── services-section.tsx
│ │ │ ├── solutions-section.tsx
│ │ │ ├── technology-section.tsx
│ │ │ ├── process-section.tsx
│ │ │ ├── portfolio-section.tsx
│ │ │ └── contact-cta-section.tsx
│ │ │
│ │ ├── shared/
│ │ │ ├── logo.tsx
│ │ │ ├── section-heading.tsx
│ │ │ └── page-heading.tsx
│ │ │
│ │ └── ui/
│ │ └── shadcn-components
│ │
│ ├── config/
│ │ ├── site.ts
│ │ ├── navigation.ts
│ │ └── services.ts
│ │
│ ├── lib/
│ │ ├── utils.ts
│ │ └── constants.ts
│ │
│ └── types/
│ ├── site.ts
│ └── service.ts
│
├── components.json
├── package.json
├── package-lock.json
├── tsconfig.json
├── next.config.ts
├── postcss.config.mjs
├── eslint.config.mjs
├── .gitignore
├── .env.example
├── .env.local
└── README.md

注意：

此結構為目標架構。
Codex 應先檢查既有專案。
不代表所有目錄及檔案已經建立。
不需要為每個元件預先建立空檔案。
可依實際 Next.js 版本調整設定檔格式。
.env.local 不應提交至 GitHub，通常應由開發者自行建立。5. App Router Architecture
5.1 Routing

使用 Next.js App Router。

路由與目錄對應：

URL File
/ app/page.tsx
/about app/about/page.tsx
/services app/services/page.tsx
/services/website-development app/services/website-development/page.tsx
/services/java-enterprise app/services/java-enterprise/page.tsx
/services/system-integration app/services/system-integration/page.tsx
/services/ai-solutions app/services/ai-solutions/page.tsx
/services/maintenance app/services/maintenance/page.tsx
/solutions app/solutions/page.tsx
/portfolio app/portfolio/page.tsx
/contact app/contact/page.tsx
/privacy app/privacy/page.tsx
5.2 Root Layout

檔案：

src/app/layout.tsx

主要責任：

定義 HTML Root。
設定語言。
載入 Global CSS。
設定網站 Metadata。
整合 Header。
整合 Footer。
定義共用頁面 Layout。

網站主要語言：

text
zh-TW

建議：

tsx

<html lang="zh-TW">
  <body>
    <Header />
    {children}
    <Footer />
  </body>
</html>

此為概念範例，實際程式碼應符合 Next.js Root Layout 規格。

5.3 Page Components

每個頁面的 page.tsx 應負責組合該頁面所需的 Sections。

例如：

tsx
import { HeroSection } from "@/components/sections/hero-section";
import { ServicesSection } from "@/components/sections/services-section";

export default function HomePage() {
return (
<main>
<HeroSection />
<ServicesSection />
</main>
);
}

頁面應避免塞入過多重複 UI 實作。

6. Component Architecture
   6.1 Layout Components

位置：

src/components/layout/

負責全站共用的結構。

Header

責任：

品牌 Logo。
Desktop Navigation。
Mobile Navigation。
Contact CTA。
Responsive Layout。
Footer

責任：

Brand Introduction。
Navigation Links。
Services Links。
Contact Information。
Copyright。
Privacy Policy Link。
Container

責任：

統一頁面內容寬度。
管理左右 Padding。
提供 Responsive Layout。
6.2 Section Components

位置：

src/components/sections/

每個 Section 負責一個明確的頁面區塊。

例如：

Hero Section。
Brand Introduction。
Services。
Solutions。
Technology Stack。
Project Process。
Portfolio。
Contact CTA。

Section 應保持獨立，方便未來調整頁面順序及內容。

6.3 Shared Components

位置：

src/components/shared/

負責跨頁面重複使用的元件。

例如：

Logo。
Section Heading。
Page Heading。
Reusable CTA。
Breadcrumb。
6.4 UI Components

位置：

src/components/ui/

使用 shadcn/ui 管理共用 UI Components。

可能使用：

Button。
Card。
Input。
Textarea。
Form Elements。
Dialog。
Dropdown Menu。

只加入實際需要的元件。

不要為了完整性而一次安裝全部元件。

7. Design System Architecture
   7.1 Global Styles

檔案：

src/app/globals.css

負責：

Tailwind CSS。
CSS Variables。
Brand Colors。
Typography。
Theme Tokens。
Global Reset。
Base Styles。
7.2 Design Tokens

Design Tokens 應依據：

color-palette.md

及：

typography.md

建立。

建議分類：

text
Design Tokens
│
├── Colors
│ ├── Primary
│ ├── Secondary
│ ├── Background
│ ├── Surface
│ ├── Text
│ └── Border
│
├── Typography
│ ├── Font Family
│ ├── Font Size
│ ├── Font Weight
│ └── Line Height
│
├── Spacing
│
├── Radius
│
├── Shadows
│
└── Layout
├── Container
└── Breakpoints

不得自行重新定義已經確認的品牌色彩。

7.3 Typography

主要語言：

繁體中文。

使用字體時應考慮：

中文字型顯示。
英文字型一致性。
字體載入效能。
系統字型備援。
不同裝置的字型差異。

如果使用外部字型，應考慮載入策略及授權。

7.4 Logo Component

位置：

src/components/shared/logo.tsx

需求：

支援 Icon。
支援 Brand Name。
支援不同尺寸。
支援 Header 與 Footer。
方便未來替換正式 Logo。

正式 Logo 尚未完成定稿。

開發階段可以使用暫時性的 XK 幾何標誌，但必須清楚區分 Temporary Logo 與 Official Logo。

8. Homepage Architecture

首頁：

src/app/page.tsx

建議區塊順序：

text
Homepage
│
├── Hero
│
├── Brand Introduction
│
├── Core Services
│
├── Business Solutions
│
├── Technology Stack
│
├── Project Process
│
├── Portfolio
│
└── Contact CTA

8.1 Hero Section

檔案：

src/components/sections/hero-section.tsx

主要品牌資訊：

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.

CTA：

Explore Our Services
Contact Us

設計方向：

幾何萬花筒視覺。
現代科技感。
清楚的文字層級。
Responsive Layout。
適度使用視覺裝飾。
8.2 Services Section

顯示核心服務：

Website Development。
Java Enterprise Solutions。
System Architecture & Integration。
AI Business Solutions。
Maintenance Services。

服務資料應集中管理，避免在不同頁面重複維護相同文字。

8.3 Technology Section

顯示技術能力：

Frontend：

Next.js。
React。
TypeScript。
Tailwind CSS。

Backend：

Java。
Spring Boot。
Spring AI。

Database：

PostgreSQL。
MySQL。

AI：

OpenAI API。
RAG。
AI Agents。
Workflow Automation。

Automation：

n8n。

實際呈現應符合品牌視覺，不需要將所有技術做成過度複雜的圖表。

9. Configuration Architecture
   9.1 Site Configuration

檔案：

src/config/site.ts

集中管理：

Brand Name。
Website URL。
Tagline。
Brand Slogan。
Description。
Contact Information。
Social Links。

概念範例：

ts
export const siteConfig = {
name: "Xplore Kaleidoscope",
abbreviation: "XK",
url: "https://xplorekaleidoscope.com",
locale: "zh-TW",
tagline: "Building Digital Solutions with Web, Java & AI.",
slogan: "Explore Possibilities. Create Digital Value.",
};

實際內容應以核准的品牌文件為準。

9.2 Navigation Configuration

檔案：

src/config/navigation.ts

集中管理網站導覽資料。

避免 Header 與 Footer 分別維護相同的路由資訊。

9.3 Services Configuration

檔案：

src/config/services.ts

集中管理：

Service ID。
Service Name。
Description。
URL。
Icon。
Featured Status。

服務內容應以既有 Service Catalog 為準。

10. TypeScript Standards

所有主要應用程式程式碼使用 TypeScript。

10.1 Type Definitions

位置：

src/types/

例如：

ts
export interface Service {
id: string;
title: string;
description: string;
href: string;
}

10.2 Coding Rules
避免使用 any。
優先使用明確型別。
共用資料建立 Interface 或 Type。
Props 必須有適當型別。
避免不必要的 Type Assertion。
對外部資料進行必要驗證。
10.3 Strict Mode

TypeScript 建議啟用 Strict Mode。

確保開發期間可以及早發現型別錯誤。

11. State Management

初期官方網站不需要導入大型全域 State Management Library。

11.1 Local State

使用 React State 處理：

Mobile Navigation。
Dropdown。
Modal。
Interactive UI。
11.2 Server Components

靜態內容及一般頁面資訊優先使用 Server Components。

11.3 Client Components

只有在需要互動時使用：

tsx
"use client";

避免整個頁面因為少數互動元件而轉變成 Client Component。

11.4 Future State Management

未來 AI SaaS 需要：

Authentication。
Organization Context。
Conversation State。
Usage Information。

屆時再依實際需求規劃，不提前為官方品牌網站導入複雜狀態架構。

12. API Integration Architecture
    12.1 Initial Stage

第一階段官方網站以靜態內容為主。

不需要依賴尚未建立的 Spring Boot API。

Contact Form 可先建立前端介面及驗證，實際提交服務必須在後端或經核准的表單服務準備完成後才啟用。

不得將 API Secret 放在前端程式碼。

12.2 Future Backend

未來 API Base URL：

text
https://api.xplorekaleidoscope.com

建議前端 API 呼叫集中管理。

例如：

text
src/
└── lib/
└── api/
├── client.ts
└── endpoints.ts

只有在實際需要 API 整合時才建立。

12.3 Environment Variables

開發環境：

.env.local

範例：

env
NEXT_PUBLIC_SITE_URL=http://localhost:3000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080

正式環境應由 Vercel Environment Variables 管理。

注意：

NEXT*PUBLIC* 變數會暴露於瀏覽器。
不可將 Secret 放入 NEXT*PUBLIC* 變數。
正式環境 API URL 應使用 HTTPS。
.env.local 不得提交 GitHub。
12.4 Error Handling

未來 API 整合應具備：

Loading State。
Success State。
Error State。
Timeout Handling。
Response Validation。

不要讓 API 錯誤直接造成整個網站無法使用。

13. Contact Form Architecture

Contact Form 屬於官方網站的重要商業功能。

初期設計：

text
Contact Page
|
v
Form Validation
|
v
Submission Handler
|
v
Backend API
|
v
Business Inquiry

表單欄位可包含：

Name。
Company。
Email。
Service Interest。
Project Description。

要求：

前端必須驗證必要欄位。
顯示明確的提交狀態。
顯示錯誤訊息。
防止重複提交。
提供隱私權政策連結。
後端必須重新驗證資料。
加入適當的垃圾訊息防護。
不應將客戶資料寫入公開日誌。

未建立可用的提交服務前，不得宣稱表單已具備正式收件能力。

14. SEO Architecture
    14.1 Metadata

各頁面應設定：

Title。
Description。
Canonical URL。
Open Graph。
Social Sharing Metadata。

首頁及各服務頁應有不同的標題與描述。

14.2 Sitemap

使用 Next.js Metadata Route：

src/app/sitemap.ts

管理公開頁面 Sitemap。

14.3 Robots

使用：

src/app/robots.ts

管理搜尋引擎爬蟲規則。

14.4 Structured Data

未來可依實際業務內容加入 Schema.org 結構化資料。

例如：

Organization。
WebSite。
Service。
BreadcrumbList。

不得加入不實的客戶評價、地址或企業資訊。

15. Performance Architecture
    15.1 Image Optimization

優先使用 Next.js Image。

注意：

適當設定圖片尺寸。
使用合理的圖片格式。
避免不必要的大型圖片。
Hero 重要圖片應優先載入。
非首屏圖片可使用 Lazy Loading。
15.2 Rendering

優先使用 Server Components。

避免：

不必要的 Client Components。
不必要的 Hydration。
大型第三方 JavaScript。
過多動畫。
不必要的 API Requests。
15.3 Font Optimization

優先考慮 Next.js 字型載入機制。

確保字型來源、授權及載入策略合理。

15.4 Performance Goals

建議使用 Lighthouse 進行檢測。

初期目標：

Metric Target
Performance 90+
Accessibility 90+
Best Practices 90+
SEO 90+

以上是努力目標，不是未經測試的效能保證。

Core Web Vitals 應另外觀察：

LCP。
INP。
CLS。16. Responsive Design

網站必須支援：

Mobile。
Tablet。
Desktop。
Large Desktop。

設計原則：

Mobile-first。
Navigation 必須支援行動裝置。
內容不能超出畫面。
文字大小適合閱讀。
CTA 在行動裝置容易操作。
圖片應保持適當比例。
表單欄位應適合觸控操作。

測試至少涵蓋：

375px。
768px。
1024px。
1440px。17. Accessibility

遵循基本 WCAG 可及性原則。

要求：

使用 Semantic HTML。
Navigation 使用正確標籤。
所有互動元件支援鍵盤操作。
圖片設定適當 Alt Text。
表單提供 Label。
焦點狀態清楚。
色彩對比適當。
不單純依靠顏色傳達重要資訊。

優先使用原生 HTML 語意元素。

18. Security Architecture

前端應遵循：

不暴露 API Keys。
不將 Secret 寫入 Source Code。
驗證使用者輸入。
不信任前端傳入資料。
不使用不安全的 HTML 注入方式。
避免不必要的第三方 Script。
依需求設定 Security Headers。
定期更新依賴套件。

未來與 Spring Boot API 整合時，後端仍必須自行執行 Authentication、Authorization 及 Input Validation。

前端隱藏按鈕不等於安全性控制。

19. Testing Strategy
    19.1 Development Testing

每個 Phase 完成後執行：

bash
npm run lint
npx tsc --noEmit
npm run build

19.2 UI Testing

檢查：

Header。
Footer。
Navigation。
Buttons。
Links。
Homepage Sections。
Responsive Layout。
19.3 Routing Testing

確認所有規劃路由正常。

不存在的頁面應顯示適當的 Not Found Page。

19.4 Browser Testing

至少測試：

Chrome。
Safari。
Edge。
Mobile Safari。
Mobile Chrome。
19.5 Testing Principle

不要只確認首頁可以開啟。

應驗證主要頁面、導覽、行動裝置及正式 Build。

20. Git Workflow
    20.1 Branch Strategy

初期使用簡單 Git Workflow。

text
main
|
+-- feature/website-foundation
|
+-- feature/homepage
|
+-- feature/service-pages
|
+-- feature/contact-seo

20.2 Commit Convention

建議使用 Conventional Commits。

例如：

text
feat(website): initialize nextjs frontend

feat(website): add brand design system

feat(website): implement header and footer

feat(website): implement homepage hero

feat(website): add service pages

fix(website): improve mobile navigation

docs(website): update frontend documentation

20.3 Git Safety

Codex 執行任務前：

bash
git status

確認現有變更。

不得覆蓋未提交的使用者修改。

未經同意不得執行：

git reset --hard
git clean -fd
git push --force
不可逆的 Git 操作

正式提交及 Push 應經過創辦人確認。

21. Environment Architecture
    21.1 Local Development
    text
    Developer Machine
    |
    v
    Next.js Development Server
    |
    v
    localhost:3000

啟動：

bash
cd frontend/website
npm install
npm run dev

21.2 Preview Environment

透過 Vercel Preview Deployment 進行驗收。

用途：

UI Review。
Feature Testing。
Responsive Testing。
Regression Testing。
21.3 Production Environment

正式環境：

text
https://xplorekaleidoscope.com

由 Vercel 部署。

正式環境變更必須經過創辦人授權。

22. Codex Development Rules

Codex 開發必須遵守：

先讀取 Week 02 全部相關文件。
先檢查 Repository。
不假設尚未建立的檔案存在。
不修改已確認的品牌定位。
不修改既定技術堆疊。
不擅自建立正式 Logo。
不一次修改整個 Repository。
每個 Phase 獨立執行。
完成後執行 Build、Lint、TypeScript。
提供修改檔案清單。
提供執行結果。
等待驗收後再進入下一階段。

如果發現既有文件互相衝突：

必須先提出問題，不可自行重新定義品牌或架構。

23. Development Roadmap
    Phase 0 — Repository Inspection

工作：

檢查 GitHub Repository。
讀取 Week 02 文件。
檢查既有專案。
確認 Node.js 及 npm。
確認目前 Git 狀態。

交付：

Repository Inspection Report。

Phase 1 — Foundation

工作：

Next.js Initialization。
App Router。
TypeScript。
Tailwind CSS。
shadcn/ui。
Lucide Icons。
Design Tokens。
Logo Component。
Header。
Footer。
Homepage Hero。

驗收：

專案正常啟動。
Header / Footer 完成。
Responsive Navigation 正常。
品牌視覺符合文件。
Build 成功。
Phase 2 — Main Pages

工作：

Homepage。
About。
Services。
Service Details。
Solutions。
Portfolio。

驗收：

主要頁面完整。
路由正常。
內容符合既有文件。
Responsive Layout 正常。
Phase 3 — Contact & SEO

工作：

Contact Form。
Privacy Policy。
Metadata。
Open Graph。
Sitemap。
Robots。
Accessibility Review。

驗收：

表單具備清楚的狀態及錯誤處理。
SEO Metadata 完整。
隱私政策頁面正常。
無明顯可及性問題。
Phase 4 — Production Readiness

工作：

Build。
Lint。
TypeScript。
Browser Testing。
Mobile Testing。
Lighthouse。
Vercel Deployment Preparation。

驗收：

Production Build 成功。
Lint 通過。
TypeScript 無錯誤。
路由正常。
行動裝置版面正常。
無已知重大阻斷問題。

正式部署另行取得授權。

24. Final Architecture

Xplore Kaleidoscope 官方網站採用簡潔且可擴充的 Next.js 架構。

核心原則：

Next.js App Router。
React Server Components First。
TypeScript。
Tailwind CSS。
shadcn/ui。
Lucide React。
Component-based Architecture。
Responsive Design。
SEO-friendly。
Vercel Deployment。
Future Spring Boot API Integration。

第一階段優先完成官方品牌網站。

未來再依實際業務需求整合：

Java Spring Boot。
Spring AI。
PostgreSQL。
OpenAI API。
RAG。
XK AI Business Assistant。

不提前建立不必要的複雜架構。

以穩定、清楚、可維護及可持續擴充為最高原則。

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
