# Xplore Kaleidoscope — 官方網站技術架構設計

> **狀態：已封存**｜僅供溯源，不作現行規範。

本文是公司規劃文件。官網程式、專案根目錄與實際部署設定以 [xk2022/xk-website](https://github.com/xk2022/xk-website) 為準。 官網現階段以 GitHub Actions 發布 GitHub Pages 靜態站，正式上線採用 Vercel，詳見 [2026-11-20 決議](../../decisions/2026-11-20.md)。本文件中的 Vercel 設定屬正式上線階段的規劃。

- 文件名稱： 官方網站技術架構設計（Website Architecture）
- 品牌名稱： Xplore Kaleidoscope
- 品牌簡稱： XK
- 文件版本： 1.0
- 文件狀態： 初版規劃
- 建立日期： 2026-11-18
- 主要語言： 繁體中文

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 官方網站的技術架構、專案目錄、前端開發規範、元件設計及部署方式。

目標是建立一套：

- 現代化且具有專業科技品牌形象的企業網站。
- 易於一人開發者維護的 Next.js 架構。
- 支援未來 AI SaaS 產品整合的前端系統。
- 具備良好 SEO 與效能的企業官方網站。
- 能與 Java Spring Boot Backend 整合的前端應用程式。
- 可以透過 GitHub 持續部署的開發環境（階段一 GitHub Pages 靜態匯出，正式上線 Vercel）。

本階段優先完成官方網站 MVP，不過度設計大型企業級前端架構。

## 2. 已確認技術堆疊

以下技術選擇沿用既有專案決策。

| 分類 | 技術 |
| --- | --- |
| Framework | Next.js |
| Library | React |
| Language | TypeScript |
| Styling | Tailwind CSS |
| UI Components | shadcn/ui |
| Icon | Lucide |
| Package Manager | npm |
| Version Control | Git |
| Repository | GitHub |
| Frontend Hosting | 階段一：GitHub Pages（靜態匯出，無 SSR 與 API routes）；正式上線：Vercel |
| Backend | Java / Spring Boot |
| AI Integration | Spring AI |
| Database | PostgreSQL / MySQL |

### 2.1 架構原則

- 採用 Next.js App Router。
- 使用 TypeScript。
- 優先使用 Server Components。
- 只有需要互動的元件才使用 Client Components。
- 使用 Tailwind CSS 管理樣式。
- 使用 shadcn/ui 建立共用 UI 元件。
- 使用 Lucide 作為主要 Icon Library。
- 前端與後端分離部署。
- 透過環境變數管理不同環境設定。
- 避免不必要的第三方套件。

## 3. 系統整體架構

### 3.1 架構圖

```text
Website Visitors
|
v
xplorekaleidoscope.com
|
v
GitHub Pages（階段一）／Vercel CDN（正式上線）
|
v
Next.js App
|
+-------------+-------------+
| | |
v v v
Homepage Services Contact
| | |
+-------------+-------------+
|
v
API Client
|
v
api.xplorekaleidoscope.com
|
v
Reverse Proxy（TODO Pending，見決議第 1 節）
|
v
Spring Boot Backend
|
+------------+------------+
| | |
v v v
Business AI Service Database
API Spring AI PostgreSQL
```

### 3.2 前後端職責

#### Frontend — Next.js

負責：

- 官方網站呈現。
- 品牌視覺展示。
- 服務內容介紹。
- 作品案例展示。
- SEO。
- 聯絡表單介面。
- AI SaaS 產品入口。
- 客戶互動介面。

#### Backend — Spring Boot

負責：

- 聯絡表單處理。
- API Integration。
- 使用者管理。
- AI Service。
- 資料庫操作。
- 未來 SaaS Business Logic。

#### Database

負責：

- 聯絡資訊。
- 客戶資料。
- 服務資料（未來需要動態管理時）。
- AI SaaS 使用者及組織資料。
- 系統相關資料。

官方網站初期可以使用靜態內容，不需要為每一個頁面建立後端 API。

> 託管限制（決議第 1 節）：階段一以 GitHub Pages 發布靜態匯出（`npm run build:pages`，輸出 `out/`），無法使用 Next.js 的 SSR、Route Handler（API routes）與 ISR。本文中涉及這些功能的範例，僅適用於正式上線的 Vercel 階段，切換時須重新驗收。

## 4. Next.js 專案架構

### 4.1 專案位置

Repository：

xk2022/xk-website

Frontend：

規劃路徑為 `frontend/website/`。

> TODO Pending（決議第 10 節）：xk-website 目前以 Repository 根目錄 `.` 為專案根（`package.json`、`src/` 在根目錄）。是否搬入 `frontend/website/`，或在公司庫以此路徑納管，須專案負責人決定。在此之前，本文以 `frontend/website/` 為規劃路徑，現況為 [xk2022/xk-website](https://github.com/xk2022/xk-website) 根目錄。

完整目錄：

以下為規劃目錄示意。服務明細頁為 TODO（xk-website 目前沒有服務明細頁，`/services` 為單頁）。

```text
xplore-kaleidoscope/
│
├── frontend/
│ └── website/
│ │
│ ├── public/
│ │ ├── images/
│ │ ├── logos/
│ │ ├── icons/
│ │ └── fonts/
│ │
│ ├── src/
│ │ ├── app/
│ │ │ ├── layout.tsx
│ │ │ ├── page.tsx
│ │ │ ├── globals.css
│ │ │ ├── not-found.tsx
│ │ │ ├── sitemap.ts
│ │ │ ├── robots.ts
│ │ │ │
│ │ │ ├── about/
│ │ │ │ └── page.tsx
│ │ │ │
│ │ │ ├── services/
│ │ │ │ ├── page.tsx
│ │ │ │ ├── website-development/ # TODO
│ │ │ │ │ └── page.tsx
│ │ │ │ ├── java-enterprise-solutions/ # TODO
│ │ │ │ │ └── page.tsx
│ │ │ │ ├── system-architecture-integration/ # TODO
│ │ │ │ │ └── page.tsx
│ │ │ │ ├── ai-business-solutions/ # TODO
│ │ │ │ │ └── page.tsx
│ │ │ │ └── maintenance/ # TODO
│ │ │ │ └── page.tsx
│ │ │ │
│ │ │ ├── solutions/
│ │ │ │ ├── page.tsx
│ │ │ │ └── ai-business-assistant/ # TODO
│ │ │ │ └── page.tsx
│ │ │ │
│ │ │ ├── portfolio/
│ │ │ │ ├── page.tsx
│ │ │ │ ├── corporate-website/
│ │ │ │ │ └── page.tsx
│ │ │ │ ├── enterprise-management/
│ │ │ │ │ └── page.tsx
│ │ │ │ └── integration-hub/
│ │ │ │ └── page.tsx
│ │ │ │
│ │ │ ├── contact/
│ │ │ │ └── page.tsx
│ │ │ │
│ │ │ └── privacy/
│ │ │ └── page.tsx
│ │ │
│ │ ├── components/
│ │ │ ├── layout/
│ │ │ │ ├── header.tsx
│ │ │ │ ├── footer.tsx
│ │ │ │ └── mobile-navigation.tsx
│ │ │ │
│ │ │ ├── sections/
│ │ │ │ ├── hero-section.tsx
│ │ │ │ ├── services-section.tsx
│ │ │ │ ├── solutions-section.tsx
│ │ │ │ ├── technology-section.tsx
│ │ │ │ ├── process-section.tsx
│ │ │ │ └── cta-section.tsx
│ │ │ │
│ │ │ ├── shared/
│ │ │ │ ├── section-heading.tsx
│ │ │ │ ├── container.tsx
│ │ │ │ └── logo.tsx
│ │ │ │
│ │ │ └── ui/
│ │ │
│ │ ├── config/
│ │ │ ├── site.ts
│ │ │ ├── navigation.ts
│ │ │ └── services.ts
│ │ │
│ │ ├── lib/
│ │ │ ├── utils.ts
│ │ │ ├── api-client.ts
│ │ │ └── constants.ts
│ │ │
│ │ ├── types/
│ │ │ ├── api.ts
│ │ │ └── common.ts
│ │ │
│ │ └── hooks/
│ │
│ ├── .env.example
│ ├── .gitignore
│ ├── components.json
│ ├── eslint.config.mjs
│ ├── next.config.ts
│ ├── package.json
│ ├── package-lock.json
│ ├── postcss.config.mjs
│ ├── tsconfig.json
│ └── README.md
│
├── backend/
├── docs/
├── infrastructure/
└── README.md
```

以上為目標架構，實際建立時可依開發進度逐步增加目錄。

## 5. 網站路由規劃

使用 Next.js App Router。狀態依 [2026-11-20 決議](../../decisions/2026-11-20.md)第 9 節：標示「已實作」者以 xk-website 現況為依據，標示 TODO 者尚無實作依據。

| URL | 頁面 | 說明 |
| --- | --- | --- |
| / | Home | 官方首頁 |
| /about | About | 品牌與公司介紹 |
| /services | Services | 服務介紹（已實作，單頁） |
| /services/website-development | Website | 網站建置（TODO） |
| /services/java-enterprise-solutions | Java | Java 企業系統（TODO） |
| /services/system-architecture-integration | Integration | 系統架構與整合（TODO） |
| /services/ai-business-solutions | AI Solutions | AI 商業應用（TODO） |
| /services/maintenance | Maintenance | 維護服務（TODO） |
| /solutions | Solutions | 解決方案及產品（已實作，單頁） |
| /solutions/ai-business-assistant | AI Business Assistant | AI 商業助理（TODO） |
| /portfolio | Portfolio | 技術作品集（已實作） |
| /portfolio/corporate-website | Case | 展示案例詳頁（已實作） |
| /portfolio/enterprise-management | Case | 展示案例詳頁（已實作） |
| /portfolio/integration-hub | Case | 展示案例詳頁（已實作） |
| /contact | Contact | 聯絡我們（已實作，尚無收件管道） |
| /privacy | Privacy | 隱私權政策草案（已實作，公開環境 404） |

其他規劃中、尚無實作依據的 URL（TODO）：`/insights`、`/insights/[slug]`、`/insights/category/[slug]`、`/en`、`/en/services`、`/en/contact`、`/login`、`/app`。

未來產品商業化後，可增加：

- /products
- /products/ai-business-assistant
- /login
- /register
- /dashboard

初期不需要提前實作完整會員及管理系統。

## 6. 網站 UI 與元件架構

### 6.1 Layout

全站使用 Root Layout。

`src/app/layout.tsx`

主要負責：

- HTML 結構。
- 全域 CSS。
- 字體載入。
- Metadata。
- Header。
- Footer。

範例：

```tsx
import type { Metadata } from "next";
import { Noto_Sans_TC, Inter } from "next/font/google";

import "./globals.css";

import { Header } from "@/components/layout/header";
import { Footer } from "@/components/layout/footer";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
});

const notoSansTC = Noto_Sans_TC({
  subsets: ["latin"],
  variable: "--font-noto-sans-tc",
});

export const metadata: Metadata = {
  metadataBase: new URL("https://xplorekaleidoscope.com"),
  title: {
    default: "Xplore Kaleidoscope",
    template: "%s | Xplore Kaleidoscope",
  },
  description: "Building Digital Solutions with Web, Java & AI.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh-Hant" className={`${inter.variable} ${notoSansTC.variable}`}>
      <body>
        <Header />
        <main>{children}</main>
        <Footer />
      </body>
    </html>
  );
}
```

字體載入應使用 Next.js 字體最佳化功能，正式建置前確認所選字體的可用字重及部署環境。

### 6.2 Header

`src/components/layout/header.tsx`

功能：

- XK Logo。
- 主導覽。
- Services 下拉選單。
- Solutions。
- About。
- Contact CTA。
- RWD Mobile Navigation。

導覽項目：

```text
XK Logo

Home
Services
Solutions
About
Contact

[Let's Talk]
```

### 6.3 Footer

Footer 包含：

- Logo。
- 品牌標語。
- 服務連結。
- 公司資訊。
- 聯絡方式。
- 社群連結。
- Copyright。

### 6.4 Homepage Sections

首頁由以下 Section 組成：

| 順序 | Section | 主要目的 |
| --- | --- | --- |
| 1 | Hero | 建立品牌第一印象 |
| 2 | Introduction | 公司定位 |
| 3 | Services | 展示核心服務 |
| 4 | Solutions | 展示商業解決方案 |
| 5 | Technology | 技術能力 |
| 6 | Process | 專案合作流程 |
| 7 | CTA | 引導客戶聯絡 |
| 8 | Footer | 品牌及網站資訊 |

每個 Section 優先保持獨立元件，避免首頁程式碼過度集中。

## 7. 品牌 Design Tokens

視覺系統依照以下文件：

- brand-identity.md
- logo-guidelines.md
- color-palette.md
- typography.md

所有色彩及字體應集中管理，不在各頁面隨意定義。

### 7.1 CSS Variables

`src/app/globals.css`

```css
@import "tailwindcss";

:root {
  --background: #ffffff;
  --foreground: #111827;

  --primary: #2563eb;
  --secondary: #7c3aed;

  --muted: #f3f4f6;
  --border: #e5e7eb;

  --font-sans: var(--font-noto-sans-tc), var(--font-inter), sans-serif;
}

@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-primary: var(--primary);
  --color-secondary: var(--secondary);
  --color-muted: var(--muted);
  --color-border: var(--border);

  --font-sans: var(--font-sans);
}

* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  background: var(--background);
  color: var(--foreground);
  font-family: var(--font-sans);
}
```

上述色彩為架構範例。正式值應以 color-palette.md 的核定色票為準。

Tailwind CSS 的設定方式應配合實際安裝版本，避免混用不同主版本的設定語法。

## 8. 共用元件設計

### 8.1 Container

`src/components/shared/container.tsx`

```tsx
import type { ReactNode } from "react";

interface ContainerProps {
  children: ReactNode;
  className?: string;
}

export function Container({ children, className = "" }: ContainerProps) {
  return <div className={`mx-auto w-full max-w-7xl px-6 ${className}`}>{children}</div>;
}
```

### 8.2 Section Heading

`src/components/shared/section-heading.tsx`

```tsx
interface SectionHeadingProps {
  eyebrow?: string;
  title: string;
  description?: string;
}

export function SectionHeading({ eyebrow, title, description }: SectionHeadingProps) {
  return (
    <div className="mb-12 max-w-3xl">
      {eyebrow && (
        <p className="mb-3 text-sm font-semibold uppercase tracking-wider text-primary">
          {eyebrow}
        </p>
      )}

      <h2 className="text-3xl font-bold tracking-tight md:text-4xl">{title}</h2>

      {description && (
        <p className="mt-4 text-base leading-8 text-gray-600">{description}</p>
      )}
    </div>
  );
}
```

### 8.3 Logo

`src/components/shared/logo.tsx`

Logo 應使用正式核定的 XK Logo SVG 或其他品牌素材。

不應在不同頁面重複手寫 Logo。

建議支援：

- Light Version。
- Dark Version。
- Icon Only。
- Horizontal Version。

## 9. Server Components 與 Client Components

### 9.1 使用原則

Next.js App Router 預設採用 Server Components。

適合 Server Components：

- 首頁內容。
- 服務介紹。
- 品牌介紹。
- SEO Metadata。
- 靜態內容。
- 作品展示。

適合 Client Components：

- Mobile Navigation。
- Dropdown Menu。
- 表單互動。
- Tabs。
- Dialog。
- 動態篩選。
- 需要瀏覽器狀態的元件。

### 9.2 Client Component 範例

```tsx
"use client";

import { useState } from "react";

export function MobileNavigation() {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div>
      <button
        type="button"
        aria-expanded={isOpen}
        aria-label="切換導覽選單"
        onClick={() => setIsOpen(!isOpen)}
      >
        {isOpen ? "Close" : "Menu"}
      </button>

      {isOpen && (
        <nav>
          <a href="/">Home</a>
          <a href="/services">Services</a>
          <a href="/solutions">Solutions</a>
          <a href="/about">About</a>
          <a href="/contact">Contact</a>
        </nav>
      )}
    </div>
  );
}
```

正式版本應使用 Next.js Link 及 shadcn/ui 或其他適合的無障礙互動元件。

## 10. 設定檔與內容管理

### 10.1 Site Configuration

`src/config/site.ts`

```ts
export const siteConfig = {
  name: "Xplore Kaleidoscope",
  shortName: "XK",

  url: "https://xplorekaleidoscope.com",

  description: "Building Digital Solutions with Web, Java & AI.",

  slogan: "Explore Possibilities. Create Digital Value.",

  locale: "zh-TW",

  email: "contact@xplorekaleidoscope.com",
};
```

### 10.2 Navigation Configuration

`src/config/navigation.ts`

```ts
export const navigation = [
  {
    title: "首頁",
    href: "/",
  },
  {
    title: "服務項目",
    href: "/services",
  },
  {
    title: "解決方案",
    href: "/solutions",
  },
  {
    title: "關於我們",
    href: "/about",
  },
  {
    title: "聯絡我們",
    href: "/contact",
  },
];
```

### 10.3 Services Configuration

`src/config/services.ts`

```ts
export const services = [
  {
    id: "R01",
    title: "Website Development",
    titleZh: "網站建置",
    description: "打造現代化、具備良好使用體驗的企業網站與 Web Application。",
    href: "/services/website-development", // TODO
  },
  {
    id: "R02",
    title: "Java Enterprise Solutions",
    titleZh: "Java 企業系統",
    description: "提供 Java、Spring Boot 與企業後端系統開發服務。",
    href: "/services/java-enterprise-solutions", // TODO
  },
  {
    id: "R03",
    title: "System Architecture & Integration",
    titleZh: "系統架構與整合",
    description: "協助企業規劃系統架構、API 與跨系統整合。",
    href: "/services/system-architecture-integration", // TODO
  },
  {
    id: "R04",
    title: "AI Business Solutions",
    titleZh: "AI 商業應用",
    description: "整合 AI、RAG 與工作流程自動化，提升企業營運效率。",
    href: "/services/ai-business-solutions", // TODO
  },
  {
    id: "R05",
    title: "Maintenance Services",
    titleZh: "系統維護服務",
    description: "提供網站、後端、API 及 AI 系統維護服務。",
    href: "/services/maintenance", // TODO
  },
];
```

內容集中管理，未來增加服務時不需要在多個頁面重複維護相同資料。

補充（決議第 9、11 節）：

- 核心服務共六大（R01–R06）。上列範例只列 R01–R05，第六項 R06 AI SaaS 產品於 `/solutions` 呈現。
- 上列 `href` 為規劃中的服務明細頁路徑，均為 TODO；xk-website 目前沒有服務明細頁，`/services` 為單頁。
- xk-website 現況 `/services` 呈現五類技術服務（網站開發、Java 企業系統、系統整合與資料管理、AI 與自動化、雲端基礎架構），與六大分類的對應為 TODO。

## 11. API Integration

### 11.1 API Base URL

正式 API（TODO Pending：正式上線的後端與資料庫託管方式尚未決定，見決議第 1 節）：

`https://api.xplorekaleidoscope.com`

環境變數：

`.env.example`

```env
NEXT_PUBLIC_SITE_URL=http://localhost:3000

NEXT_PUBLIC_API_BASE_URL=http://localhost:8080
```

正式上線（Vercel 階段）應在 Vercel 設定。階段一 GitHub Pages 為靜態匯出，`NEXT_PUBLIC_*` 變數於建置時寫入，須在 GitHub Actions 建置步驟提供：

```env
NEXT_PUBLIC_SITE_URL=https://xplorekaleidoscope.com

NEXT_PUBLIC_API_BASE_URL=https://api.xplorekaleidoscope.com
```

### 11.2 API Client

`src/lib/api-client.ts`

```ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL;

if (!API_BASE_URL) {
  throw new Error("NEXT_PUBLIC_API_BASE_URL is not configured.");
}

export async function apiRequest<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
  });

  // 後端失敗時仍回傳統一格式（code 為 E 開頭），先解析再判斷
  const body = (await response.json().catch(() => null)) as ApiResponse<T> | null;

  if (!body) {
    throw new ApiError("E0500", `API request failed: ${response.status}`, response.status);
  }

  if (!response.ok || body.code !== "0000") {
    throw new ApiError(body.code, body.message, response.status);
  }

  return body.data as T;
}
```

統一回應格式（決議第 7 節）的型別與錯誤類別，放在 `src/types/api.ts`，由 `api-client.ts` 引入（`import { ApiError, type ApiResponse } from "@/types/api";`）：

```ts
export interface ApiResponse<T> {
  code: string; // 成功為 "0000"；失敗為 E 開頭的四位數
  message: string; // 可顯示的繁體中文說明
  data: T | null; // 失敗時為 null（驗證錯誤可放欄位明細）
  timestamp: string; // ISO 8601，含 +08:00 時區
}

export class ApiError extends Error {
  constructor(
    public readonly code: string,
    message: string,
    public readonly httpStatus: number,
  ) {
    super(message);
    this.name = "ApiError";
  }
}
```

成功回應範例：

```json
{
  "code": "0000",
  "message": "成功",
  "data": { "userId": 1001, "userName": "王小明" },
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

錯誤處理原則：

- 以 `code` 判斷結果，`message` 可直接顯示給使用者，不含 stack trace。
- `E04xx` 為通用請求錯誤（如 `E0401` 未認證、`E0404` 資源不存在），`E05xx` 為系統錯誤，`E1xxx` 為業務錯誤，`E2xxx` 為 AI 與外部服務。
- `/api/v1/status` 是前端整合驗收用的業務 API，回傳上述格式。健康檢查使用後端 Actuator 的 `/actuator/health`，不屬於前端 API Client 的呼叫範圍。

正式實作時應依 API 回應格式增加：

- Error Handling。
- Timeout。
- Authentication。
- Request Validation。
- Logging。
- Retry Policy（僅適用於安全且可重試的請求）。

API Client 不應直接將敏感金鑰放在瀏覽器端。

### 11.3 CORS

Spring Boot Backend 必須設定允許的前端 Origin。

正式環境：

https://xplorekaleidoscope.com

開發環境：

http://localhost:3000

不可為方便開發而在正式環境開放所有 Origin。

## 12. Contact Form

### 12.1 功能需求

聯絡表單欄位：

| 欄位 | 類型 | 必填 |
| --- | --- | --- |
| 姓名 | Text | 是 |
| Email | Email | 是 |
| 公司名稱 | Text | 否 |
| 服務需求 | Select | 是 |
| 預算範圍 | Select | 否 |
| 專案描述 | Textarea | 是 |

### 12.2 提交流程

```text
Visitor
|
v
Contact Form
|
v
Frontend Validation
|
v
Spring Boot API
|
v
Backend Validation
|
v
Database
|
v
Email Notification
|
v
Success Response
```

### 12.3 安全要求

- 前後端都必須驗證資料。
- 實施 Rate Limiting。
- 避免垃圾表單。
- 不在前端暴露郵件服務 API Key。
- 防止惡意輸入。
- 加入隱私權告知。
- 依實際需求評估 CAPTCHA 或其他防濫用機制。

## 13. SEO 與網站效能

### 13.1 SEO

每個正式頁面應設定：

- Title。
- Meta Description。
- Canonical URL。
- Open Graph。
- Twitter Metadata。
- 正確的 Heading 結構。
- 圖片 Alt。
- Sitemap。
- Robots。

### 13.2 Metadata 範例

```tsx
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "AI 與企業系統整合服務",

  description:
    "Xplore Kaleidoscope 提供網站建置、Java 企業系統、系統整合及 AI 商業應用服務。",

  alternates: {
    canonical: "https://xplorekaleidoscope.com/services",
  },

  openGraph: {
    title: "Xplore Kaleidoscope",
    description: "Building Digital Solutions with Web, Java & AI.",
    url: "https://xplorekaleidoscope.com",
    siteName: "Xplore Kaleidoscope",
    locale: "zh_TW",
    type: "website",
  },
};
```

### 13.3 Sitemap

使用 Next.js Metadata API：

`src/app/sitemap.ts`

```ts
import type { MetadataRoute } from "next";

export default function sitemap(): MetadataRoute.Sitemap {
  const baseUrl = "https://xplorekaleidoscope.com";

  const routes = [
    "",
    "/about",
    "/services",
    "/services/website-development", // TODO
    "/services/java-enterprise-solutions", // TODO
    "/services/system-architecture-integration", // TODO
    "/services/ai-business-solutions", // TODO
    "/services/maintenance", // TODO
    "/solutions",
    "/portfolio",
    "/portfolio/corporate-website",
    "/portfolio/enterprise-management",
    "/portfolio/integration-hub",
    "/contact",
    "/privacy",
  ];

  return routes.map((route) => ({
    url: `${baseUrl}${route}`,
    lastModified: new Date(),
    changeFrequency: "monthly",
    priority: route === "" ? 1 : 0.7,
  }));
}
```

正式網站應避免將尚未發布的頁面加入 Sitemap。標示 TODO 的服務明細頁在實際建立前應自 `routes` 移除。

靜態匯出（GitHub Pages 階段）時，`sitemap.ts` 與 `robots.ts` 須宣告 `export const dynamic = "force-static"`。

### 13.4 Robots

`src/app/robots.ts`

```ts
import type { MetadataRoute } from "next";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: "*",
      allow: "/",
    },
    sitemap: "https://xplorekaleidoscope.com/sitemap.xml",
  };
}
```

Preview 與測試環境應避免被搜尋引擎索引。

### 13.5 效能目標

| 指標 | 建議目標 |
| --- | --- |
| LCP | ≤ 2.5 秒 |
| INP | ≤ 200 ms |
| CLS | ≤ 0.1 |
| Mobile Performance | 持續優化 |
| Image Optimization | Next.js Image |
| JavaScript | 控制 Client Bundle |

以 Core Web Vitals 作為效能評估依據。

## 14. Responsive Web Design

網站必須支援：

- Desktop。
- Laptop。
- Tablet。
- Mobile。

建議設計斷點：

| 裝置 | 寬度 |
| --- | --- |
| Mobile | 小於 640px |
| Tablet | 640px–1023px |
| Desktop | 1024px 以上 |

採用 Mobile First 設計方式。

主要注意：

- Mobile Navigation。
- Hero 區塊文字比例。
- Section 間距。
- 卡片排列。
- 按鈕觸控範圍。
- 圖片比例。
- 表單操作體驗。

## 15. 無障礙設計

基本要求：

- 使用語意化 HTML。
- 所有圖片提供適當 Alt。
- 表單提供 Label。
- 鍵盤可以操作主要導覽。
- Focus 狀態清楚。
- 色彩對比符合 WCAG 2.2 AA 的適用要求。
- 不只使用顏色傳遞重要資訊。
- 支援螢幕閱讀器。

## 16. 測試策略

### 16.1 基礎測試

| 測試類型 | 工具 |
| --- | --- |
| Type Check | TypeScript |
| Lint | ESLint |
| Unit Test | Vitest |
| Component Test | React Testing Library |
| E2E Test | Playwright |
| Performance | Lighthouse |
| Accessibility | axe-core |

不需要在 MVP 階段導入所有複雜測試工具。

優先確保：

- TypeScript 無錯誤。
- ESLint 通過。
- 核心頁面正常。
- 聯絡表單正常。
- 手機版顯示正常。
- SEO Metadata 正確。

### 16.2 建議測試命令

```bash
npm run lint
npm run typecheck
npm run build
```

typecheck Script 需要在 package.json 中自行設定。

## 17. Git Workflow

### 17.1 Branch

| Branch | 用途 |
| --- | --- |
| main | Production |
| develop | Development |
| feature/_ | 新功能 |
| fix/_ | 問題修復 |

### 17.2 Commit 命名

建議使用 Conventional Commits：

```text
feat: add homepage hero section
feat: add services page
fix: correct mobile navigation
style: update brand colors
refactor: improve component structure
docs: update website architecture
```

### 17.3 開發流程

```text
Create Feature Branch
|
v
Develop Feature
|
v
Run Lint / Typecheck / Build
|
v
Commit Changes
|
v
Push to GitHub
|
v
Pull Request
|
v
Vercel Preview（正式上線階段；階段一由 GitHub Actions 建置 GitHub Pages）
|
v
Review
|
v
Merge to main
|
v
Production Deployment
```

## 18. 部署設定

### 18.0 階段一：GitHub Pages

- 以 GitHub Actions 執行 `npm run build:pages`，輸出 `out/`，預設路徑 `/xk-website`。
- 靜態匯出，無 SSR、Route Handler（API routes）與 ISR。
- 與後端串接僅限瀏覽器端呼叫公開 API（見第 11 節）。

### 18.1 正式上線：Vercel Project Configuration

以下為正式上線階段（決議第 1 節）的規劃。Vercel Team／Project 尚未指定，實際部署為 TODO Pending。

| 項目 | 設定 |
| --- | --- |
| Project Name | xplore-kaleidoscope-website |
| Framework | Next.js |
| Root Directory | `.` |
| Build Command | npm run build |
| Production Branch | main |

### 18.2 環境變數

#### Development：

```env
NEXT_PUBLIC_SITE_URL=http://localhost:3000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080
```

#### Production：

```env
NEXT_PUBLIC_SITE_URL=https://xplorekaleidoscope.com
NEXT_PUBLIC_API_BASE_URL=https://api.xplorekaleidoscope.com
```

正式上線後，環境變數應依 Vercel 的 Production、Preview、Development 分別設定。

## 19. 開發階段規劃

### Phase 1 — Project Initialization

- 建立 Next.js 專案。
- 設定 TypeScript。
- 設定 Tailwind CSS。
- 安裝 shadcn/ui。
- 設定 ESLint。
- 建立目錄架構。

### Phase 2 — Design System

- 建立品牌色彩。
- 設定 Typography。
- 建立 Logo Component。
- 建立 Container。
- 建立 Button。
- 建立 Section Heading。

### Phase 3 — Layout

- 建立 Header。
- 建立 Footer。
- 建立 Mobile Navigation。
- 建立 Root Layout。

### Phase 4 — Homepage

- Hero Section。
- Introduction Section。
- Services Section。
- Solutions Section。
- Technology Section。
- Process Section。
- CTA Section。

### Phase 5 — Inner Pages

- About。
- Services。
- Solutions。
- Contact。
- Privacy。

### Phase 6 — SEO & Optimization

- Metadata。
- Sitemap。
- Robots。
- Open Graph。
- Responsive。
- Performance。
- Accessibility。

### Phase 7 — Deployment

- GitHub Integration。
- 階段一：GitHub Pages 靜態匯出（GitHub Actions）。
- 正式上線：Vercel Project（TODO Pending）。
- Domain Configuration。
- HTTPS。
- Production Deployment。

## 20. MVP 驗收標準

官方網站初版完成時，應符合：

### Website

- 首頁正常顯示。
- 品牌 Logo 正確。
- 品牌色彩一致。
- Typography 正確。
- Header 正常。
- Footer 正常。
- Responsive 正常。
- 主要服務頁面完成。
- 聯絡頁面完成。

### Technical

- Next.js App Router 正常。
- TypeScript 正常。
- Tailwind CSS 正常。
- shadcn/ui 正常。
- ESLint 通過。
- Build 成功。
- Metadata 完成。
- Sitemap 正常。
- Robots 正常。

### Deployment

- GitHub Repository 已連結。
- 階段一：GitHub Pages 發布成功。
- 正式上線：Vercel Preview 正常（TODO Pending）。
- Production Deployment 成功。
- 正式網域正常。
- HTTPS 正常。

### Business

- 清楚呈現品牌定位。
- 清楚呈現六大服務分類。
- 有明確聯絡 CTA。
- 有正式聯絡方式。
- 網站內容以繁體中文為主。
- 保留未來英文版擴充能力。

## 21. 後續開發文件

建議接續建立：

- website-mvp.md：官方網站 MVP 功能規格。
- frontend-development-guide.md：前端開發規範。
- deployment-guide.md：正式部署操作手冊。

規劃專案位置為 `frontend/website/`；現況為 [xk2022/xk-website](https://github.com/xk2022/xk-website) Repository 根目錄（TODO Pending，見第 4.1 節）。

## 22. 結論

Xplore Kaleidoscope 官方網站採用 Next.js、React、TypeScript、Tailwind CSS 與 shadcn/ui 作為前端技術基礎。

使用 App Router 建立模組化網站架構，將 Layout、Section、Shared Components、Configuration 及 API Client 分開管理。

部署方面，階段一以 GitHub Pages 發布靜態站，正式上線採用 Vercel，並透過 GitHub 建立版本控制與自動部署流程。

初期以企業形象、服務展示、SEO 及客戶聯絡為主要目標，未來再逐步整合 XK AI Business Assistant 與其他 AI SaaS 產品。

Xplore Kaleidoscope

Explore Possibilities. Create Digital Value.
