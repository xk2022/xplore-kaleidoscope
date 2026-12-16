> 歷史對話紀錄。以下保留當時的提問與回答，現行經營模式、營收試算、產品驗收與官網位置請見[2026-11-19 決議](../../doc/decisions/2026-11-19.md)。

**ASK:**

# Xplore Kaleidoscope 正式建置技術決策如下：

> **狀態：已封存**｜僅供溯源，不作現行規範。

- 部署：Vercel + Cloud VPS
- 前端：Next.js + Tailwind CSS + shadcn/ui
- Java AI：Spring AI
- Logo：幾何萬花筒 + XK 字母

請依此決策開始產生完整可執行的 GitHub 專案初始檔案、官網程式碼與 Spring Boot 專案骨架。

**ANS:**

## Xplore Kaleidoscope — GitHub 完整建置專案 v1.0

技術架構已確認 開始進入實作階段

正式將本專案定義為：

Xplore Kaleidoscope Digital Platform

- 中文品牌：探索萬象科技
- 英文品牌：Xplore Kaleidoscope
- 品牌簡稱：XK
- 品牌標語：Explore Possibilities. Create Digital Value.
- GitHub Repository：`xplore-kaleidoscope`
- 第一個自有產品：XK AI Business Assistant

這次不再只做規劃文件，而是以能夠建立 GitHub Repository、安裝依賴、啟動開發環境及持續擴充為目標。

## 1. 正式技術架構

### XPLORE KALEIDOSCOPE

DIGITAL TECHNOLOGY & AI

`xplorekaleidoscope.com`

**Vercel**

**Next.js Corporate Website**

**Frontend Layer**

- Next.js App Router
- TypeScript
- Tailwind CSS
- shadcn/ui
- next-intl

**HTTPS / REST API**

**Cloud VPS**

- Docker
- Nginx
- Spring Boot API
- Spring Security
- Spring AI

**PostgreSQL**

Business Data

**pgvector**

Knowledge Embeddings

**LLM API**

AI Inference

**Object Storage**

Documents

架構原則：

1. 官網與 AI 產品分開部署。
2. 官網初期不依賴 Java API 才能顯示。
3. Spring Boot 作為企業產品後端。
4. AI 模型透過 Spring AI 抽象整合。
5. PostgreSQL 同時負責關聯資料與向量檢索。
6. 所有密鑰放在環境變數或 VPS Secret，不提交 GitHub。

版本基準： 使用 Java 21 LTS、Spring Boot 3.x 相容版本及 Spring AI 相容版本；Next.js、Tailwind、shadcn/ui 使用初始化時的相容穩定版本。不要混用不相容的 Spring AI 與 Spring Boot 版本。

## 2. GitHub Repository 最終目錄

採用 Monorepo，讓品牌、官網、後端、產品及部署文件都在同一個 Repository 管理。

```text
xplore-kaleidoscope/
│
├── README.md
├── LICENSE
├── .gitignore
├── .editorconfig
├── .env.example
├── docker-compose.yml
│
├── brand/
│   ├── README.md
│   ├── brand-guidelines.md
│   ├── brand-colors.md
│   └── logo/
│       ├── xk-logo.svg
│       ├── xk-symbol.svg
│       └── favicon.svg
│
├── docs/
│   ├── business-plan/
│   ├── roadmap/
│   ├── architecture/
│   ├── api/
│   ├── deployment/
│   └── development/
│
├── website/
│   └── xk-website/
│       ├── public/
│       ├── messages/
│       ├── src/
│       ├── package.json
│       └── README.md
│
├── products/
│   └── ai-business-assistant/
│       ├── backend/
│       │   ├── pom.xml
│       │   └── src/
│       ├── frontend/
│       └── README.md
│
├── infrastructure/
│   ├── docker/
│   ├── nginx/
│   ├── database/
│   └── scripts/
│
├── automation/
│   └── n8n/
│
├── templates/
│   ├── quotation/
│   ├── proposal/
│   └── requirements/
│
└── management/
    ├── kpi/
    ├── revenue/
    └── customer-pipeline/
```

## 3. 品牌 Logo SVG

第一版採用幾何萬花筒與 XK 字母結合，不依賴圖片檔或外部圖示服務。

建立 `brand/logo/xk-symbol.svg`：

```xml

<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 200 200">
  <defs>
    <linearGradient id="xkGradient"
                    x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#18B6C9"/>
      <stop offset="100%" stop-color="#7658D8"/>
    </linearGradient>
  </defs>

  <rect width="200" height="200" rx="38"
        fill="#101C32"/>

  <g fill="none"
     stroke="url(#xkGradient)"
     stroke-width="9"
     stroke-linejoin="round">
    <path d="M45 48 L100 100 L45 152"/>
    <path d="M155 48 L100 100 L155 152"/>
    <path d="M100 34 L166 100 L100 166 L34 100 Z"
          opacity=".45"/>
  </g>

  <circle cx="100" cy="100" r="10"
          fill="#18B6C9"/>
</svg>
```

建立 `brand/logo/xk-logo.svg`：

```xml

<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 680 160">
  <rect width="680" height="160" fill="none"/>
  <g transform="translate(10 10)">
    <rect width="140" height="140" rx="28"
          fill="#101C32"/>
    <path d="M38 34 L70 70 L38 106
             M102 34 L70 70 L102 106"
          fill="none" stroke="#18B6C9"
          stroke-width="8" stroke-linecap="round"/>
    <path d="M70 25 L115 70 L70 115 L25 70 Z"
          fill="none" stroke="#7658D8"
          stroke-width="4"/>
  </g>
  <text x="175" y="78"
        font-family="Arial,sans-serif"
        font-size="42" font-weight="700"
        fill="#101C32">XPLORE</text>
  <text x="175" y="118"
        font-family="Arial,sans-serif"
        font-size="29" letter-spacing="3"
        fill="#18B6C9">KALEIDOSCOPE</text>
</svg>
```

這是第一版可用的向量識別，不是最終商標設計；後續可以再依實際品牌應用調整圖形比例與字體授權。

## 4. 根目錄初始設定

`.gitignore`

```gitignore

# Environment
.env
.env.*
!.env.example

# Node
node_modules/
.next/
out/
dist/

# Java
target/
*.class
*.jar
!.mvn/wrapper/maven-wrapper.jar

# IDE
.idea/
.vscode/
*.iml

# OS
.DS_Store
Thumbs.db

# Logs
*.log

# Secrets
*.pem
*.key
credentials.json
```

`.editorconfig`

```ini

root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
indent_style = space
indent_size = 2

[*.java]
indent_size = 4

[*.md]
trim_trailing_whitespace = false
```

根目錄 `.env.example`

```bash

# AI API
OPENAI_API_KEY=

# Database
POSTGRES_DB=xk_ai
POSTGRES_USER=xk
POSTGRES_PASSWORD=change-me

# Backend
BACKEND_PORT=8080

# Frontend
NEXT_PUBLIC_SITE_URL=https://xplorekaleidoscope.com
NEXT_PUBLIC_API_URL=https://api.xplorekaleidoscope.com
```

注意：`NEXT_PUBLIC_` 變數會公開到瀏覽器，只能放公開資訊，絕對不能放 AI API Key 或資料庫密碼。

## 5. Next.js 官網完整 MVP

### 5.1 Sitemap

正式採用：

```text
/zh-TW
/zh-TW/about
/zh-TW/services
/zh-TW/services/web-development
/zh-TW/services/java-enterprise
/zh-TW/services/ai-solutions
/zh-TW/services/system-integration
/zh-TW/products
/zh-TW/products/ai-business-assistant
/zh-TW/portfolio
/zh-TW/insights
/zh-TW/contact

/en
/en/about
/en/services
/en/products
/en/portfolio
/en/insights
/en/contact
```

首頁先完成，其他頁面採取可持續擴充的架構。

### 5.2 初始化 Next.js

在 Repository 根目錄：

```bash
npx create-next-app@latest website/xk-website \
  --typescript \
  --tailwind \
  --eslint \
  --app \
  --src-dir \
  --import-alias "@/*"

cd website/xk-website

npx shadcn@latest init
npx shadcn@latest add button card
npm install lucide-react next-intl
```

### 5.3 專案目錄

```text
website/xk-website/
├── public/
│   └── brand/
│       ├── xk-logo.svg
│       └── xk-symbol.svg
│
├── messages/
│   ├── zh-TW.json
│   └── en.json
│
├── src/
│   ├── app/
│   │   ├── [locale]/
│   │   │   ├── layout.tsx
│   │   │   └── page.tsx
│   │   ├── globals.css
│   │   └── favicon.ico
│   │
│   ├── components/
│   │   ├── layout/
│   │   │   ├── Header.tsx
│   │   │   └── Footer.tsx
│   │   └── home/
│   │       ├── Hero.tsx
│   │       ├── Services.tsx
│   │       ├── About.tsx
│   │       ├── Product.tsx
│   │       └── Contact.tsx
│   │
│   ├── i18n/
│   │   └── routing.ts
│   │
│   └── middleware.ts
│
├── next.config.ts
└── package.json
```

### 5.4 品牌主視覺

`src/app/globals.css`

```css
@import "tailwindcss";

:root {
  --xk-navy: #101c32;
  --xk-cyan: #18b6c9;
  --xk-violet: #7658d8;
  --xk-white: #f3f6fa;
  --background: #ffffff;
  --foreground: #101c32;
}

* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  background: var(--background);
  color: var(--foreground);
  font-family: Arial, "Noto Sans TC", sans-serif;
}

::selection {
  background: var(--xk-cyan);
  color: var(--xk-navy);
}

.xk-gradient {
  background: linear-gradient(120deg, var(--xk-cyan), var(--xk-violet));
}

.xk-hero {
  background:
    radial-gradient(
      circle at 80% 20%,
      rgba(24, 182, 201, 0.22),
      transparent 35%
    ),
    radial-gradient(
      circle at 20% 80%,
      rgba(118, 88, 216, 0.2),
      transparent 35%
    ),
    var(--xk-navy);
}
```

### 5.5 Next.js 設定

`src/i18n/routing.ts`

```typescript
import { defineRouting } from "next-intl/routing";

export const routing = defineRouting({
  locales: ["zh-TW", "en"],
  defaultLocale: "zh-TW",
  localePrefix: "always",
});
```

`src/middleware.ts`

```typescript
import createMiddleware from "next-intl/middleware";
import { routing } from "./i18n/routing";

export default createMiddleware(routing);

export const config = {
  matcher: "/((?!api|_next|_vercel|.*\\..*).*)",
};
```

`next.config.ts`

```typescript
import type { NextConfig } from "next";
import createNextIntlPlugin from "next-intl/plugin";

const withNextIntl = createNextIntlPlugin();

const nextConfig: NextConfig = {};

export default withNextIntl(nextConfig);
```

### 5.6 中英文內容

`messages/zh-TW.json`

```json
{
  "Home": {
    "eyebrow": "WEB · JAVA · AI · INTEGRATION",
    "title": "探索科技可能，創造數位價值。",
    "description": "從網站建置、Java 企業系統到 AI 智慧應用，協助企業打造下一階段的數位競爭力。",
    "cta": "開始合作",
    "services": "探索服務",
    "aboutTitle": "整合技術，實現更多可能。",
    "aboutDescription": "我們結合軟體工程、企業系統與人工智慧，協助企業將技術轉化為實際商業價值。",
    "servicesTitle": "我們的專業服務",
    "productTitle": "XK AI Business Assistant",
    "productDescription": "整合企業知識、AI 問答與智慧工作流程，打造企業專屬的 AI 工作助理。",
    "contactTitle": "一起探索下一個數位可能。"
  }
}
```

`messages/en.json`

```json
{
  "Home": {
    "eyebrow": "WEB · JAVA · AI · INTEGRATION",
    "title": "Explore Possibilities. Create Digital Value.",
    "description": "From web development and Java enterprise systems to intelligent AI applications, we help businesses build their digital future.",
    "cta": "Start a Project",
    "services": "Explore Services",
    "aboutTitle": "Integrated Technology. Greater Possibilities.",
    "aboutDescription": "We combine software engineering, enterprise systems and artificial intelligence to create practical business value.",
    "servicesTitle": "Our Services",
    "productTitle": "XK AI Business Assistant",
    "productDescription": "Connect enterprise knowledge, AI-powered conversations and intelligent workflows.",
    "contactTitle": "Let's Explore Your Next Digital Possibility."
  }
}
```

### 5.7 首頁 Layout

`src/app/[locale]/layout.tsx`

```tsx
import { NextIntlClientProvider } from "next-intl";
import { getMessages } from "next-intl/server";
import { notFound } from "next/navigation";
import { routing } from "@/i18n/routing";
import "../globals.css";

export default async function LocaleLayout({
  children,
  params,
}: {
  children: React.ReactNode;
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;

  if (!routing.locales.includes(locale as "zh-TW" | "en")) {
    notFound();
  }

  const messages = await getMessages();

  return (
    <html lang={locale}>
      <body>
        <NextIntlClientProvider messages={messages}>
          {children}
        </NextIntlClientProvider>
      </body>
    </html>
  );
}
```

### 5.8 官網首頁元件

`src/components/layout/Header.tsx`

```tsx
import Link from "next/link";

export default function Header({ locale }: { locale: string }) {
  const home = `/${locale}`;

  return (
    <header className="sticky top-0 z-50 border-b border-slate-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
        <Link href={home} className="flex items-center gap-3">
          <img src="/brand/xk-symbol.svg" alt="XK Logo" className="h-10 w-10" />
          <span className="font-bold tracking-wide">XPLORE KALEIDOSCOPE</span>
        </Link>

        <nav className="hidden items-center gap-7 text-sm md:flex">
          <Link href={`${home}#about`}>About</Link>
          <Link href={`${home}#services`}>Services</Link>
          <Link href={`${home}#product`}>AI Products</Link>
          <Link href={`${home}#contact`}>Contact</Link>
          <Link href={`/${locale === "en" ? "zh-TW" : "en"}`}>
            {locale === "en" ? "繁體中文" : "EN"}
          </Link>
        </nav>
      </div>
    </header>
  );
}
```

`src/components/home/Hero.tsx`

```tsx
import { useTranslations } from "next-intl";

export default function Hero() {
  const t = useTranslations("Home");

  return (
    <section className="xk-hero relative overflow-hidden">
      <div className="mx-auto max-w-7xl px-6 py-32 md:py-44">
        <p className="mb-6 text-sm font-semibold tracking-[.3em] text-cyan-400">
          {t("eyebrow")}
        </p>

        <h1 className="max-w-4xl text-4xl font-bold leading-tight text-white md:text-7xl">
          {t("title")}
        </h1>

        <p className="mt-8 max-w-2xl text-lg leading-9 text-slate-300">
          {t("description")}
        </p>

        <div className="mt-10 flex flex-wrap gap-4">
          <a
            href="#contact"
            className="rounded-lg bg-cyan-400 px-7 py-4 font-bold text-slate-950 transition hover:bg-cyan-300"
          >
            {t("cta")}
          </a>

          <a
            href="#services"
            className="rounded-lg border border-slate-500 px-7 py-4 text-white hover:bg-white/10"
          >
            {t("services")}
          </a>
        </div>
      </div>
    </section>
  );
}
```

`src/components/home/About.tsx`

```tsx
import { useTranslations } from "next-intl";

export default function About() {
  const t = useTranslations("Home");

  return (
    <section id="about" className="px-6 py-24">
      <div className="mx-auto max-w-5xl text-center">
        <p className="text-sm font-bold tracking-widest text-cyan-600">
          WHO WE ARE
        </p>

        <h2 className="mt-5 text-3xl font-bold md:text-5xl">
          {t("aboutTitle")}
        </h2>

        <p className="mx-auto mt-7 max-w-3xl text-lg leading-9 text-slate-600">
          {t("aboutDescription")}
        </p>
      </div>
    </section>
  );
}
```

`src/components/home/Services.tsx`

```tsx
const services = [
  {
    number: "01",
    title: "Website Development",
    description: "企業網站、Web Application、RWD 與內容管理系統。",
  },
  {
    number: "02",
    title: "Java Enterprise",
    description: "Java、Spring Boot、企業級後端及系統開發。",
  },
  {
    number: "03",
    title: "System Integration",
    description: "系統分析、API 整合、資料庫與企業系統架構。",
  },
  {
    number: "04",
    title: "AI Business Solutions",
    description: "企業知識庫、RAG、AI 助理及智慧應用。",
  },
  {
    number: "05",
    title: "AI Automation",
    description: "AI Agent、n8n 與企業工作流程自動化。",
  },
  {
    number: "06",
    title: "AI SaaS Products",
    description: "自有 AI 軟體產品與訂閱式服務。",
  },
];

export default function Services() {
  return (
    <section id="services" className="bg-slate-50 px-6 py-24">
      <div className="mx-auto max-w-7xl">
        <p className="text-sm font-bold tracking-widest text-cyan-600">
          WHAT WE DO
        </p>

        <h2 className="mt-4 text-4xl font-bold">Our Services</h2>

        <div className="mt-12 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          {services.map((service) => (
            <article
              key={service.number}
              className="rounded-2xl border border-slate-200 bg-white p-8 transition hover:-translate-y-1 hover:shadow-xl"
            >
              <span className="text-3xl font-bold text-cyan-600">
                {service.number}
              </span>

              <h3 className="mt-6 text-xl font-bold">{service.title}</h3>

              <p className="mt-4 leading-8 text-slate-600">
                {service.description}
              </p>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
```

`src/components/home/Product.tsx`

```tsx
import { useTranslations } from "next-intl";

export default function Product() {
  const t = useTranslations("Home");

  return (
    <section id="product" className="px-6 py-24">
      <div className="mx-auto max-w-7xl overflow-hidden rounded-3xl bg-[#101C32] p-10 text-white md:p-16">
        <p className="text-sm font-bold tracking-widest text-cyan-400">
          XK PRODUCT
        </p>

        <h2 className="mt-6 text-3xl font-bold md:text-5xl">
          {t("productTitle")}
        </h2>

        <p className="mt-6 max-w-2xl leading-9 text-slate-300">
          {t("productDescription")}
        </p>

        <div className="mt-10 flex flex-wrap gap-3">
          {["Enterprise Knowledge", "AI Q&A", "RAG", "Workflow Automation"].map(
            (feature) => (
              <span
                key={feature}
                className="rounded-full border border-slate-600 px-4 py-2 text-sm"
              >
                {feature}
              </span>
            ),
          )}
        </div>
      </div>
    </section>
  );
}
```

`src/components/home/Contact.tsx`

```tsx
import { useTranslations } from "next-intl";

export default function Contact() {
  const t = useTranslations("Home");

  return (
    <section id="contact" className="px-6 py-24 text-center">
      <div className="mx-auto max-w-3xl">
        <h2 className="text-3xl font-bold md:text-5xl">{t("contactTitle")}</h2>

        <p className="mt-6 leading-8 text-slate-600">
          無論是企業網站、Java 系統開發或 AI 導入，
          歡迎與我們討論你的下一個數位專案。
        </p>

        <a
          href="mailto:hello@xplorekaleidoscope.com"
          className="mt-8 inline-block rounded-lg bg-[#101C32] px-8 py-4 font-bold text-white hover:bg-cyan-700"
        >
          Contact XK
        </a>
      </div>
    </section>
  );
}
```

`src/components/layout/Footer.tsx`

```tsx
export default function Footer() {
  return (
    <footer className="bg-[#101C32] px-6 py-10 text-white">
      <div className="mx-auto flex max-w-7xl flex-col justify-between gap-6 md:flex-row">
        <div>
          <p className="font-bold tracking-widest">XPLORE KALEIDOSCOPE</p>
          <p className="mt-2 text-sm text-slate-400">
            Explore Possibilities. Create Digital Value.
          </p>
        </div>

        <p className="text-sm text-slate-400">
          © {new Date().getFullYear()} Xplore Kaleidoscope. All rights reserved.
        </p>
      </div>
    </footer>
  );
}
```

`src/app/[locale]/page.tsx`

```tsx
import Header from "@/components/layout/Header";
import Footer from "@/components/layout/Footer";
import Hero from "@/components/home/Hero";
import About from "@/components/home/About";
import Services from "@/components/home/Services";
import Product from "@/components/home/Product";
import Contact from "@/components/home/Contact";

export default async function HomePage({
  params,
}: {
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;

  return (
    <>
      <Header locale={locale} />
      <main>
        <Hero />
        <About />
        <Services />
        <Product />
        <Contact />
      </main>
      <Footer />
    </>
  );
}
```

### 5.9 補齊 next-intl 設定

新增 `src/i18n/request.ts`：

```typescript
import { getRequestConfig } from "next-intl/server";
import { hasLocale } from "next-intl";
import { routing } from "./routing";

export default getRequestConfig(async ({ requestLocale }) => {
  const requested = await requestLocale;
  const locale = hasLocale(routing.locales, requested)
    ? requested
    : routing.defaultLocale;

  return {
    locale,
    messages: (await import(`../../messages/${locale}.json`)).default,
  };
});
```

並在 `next.config.ts` 指定 request config：

```typescript
import type { NextConfig } from "next";
import createNextIntlPlugin from "next-intl/plugin";

const withNextIntl = createNextIntlPlugin("./src/i18n/request.ts");

const nextConfig: NextConfig = {};

export default withNextIntl(nextConfig);
```

### 5.10 執行官網

```bash
cd website/xk-website

npm install
npm run dev
```

瀏覽：

- `http://localhost:3000/zh-TW`
- `http://localhost:3000/en`

這個首頁是可運行的第一版品牌展示站。聯絡功能目前使用 Email，不假裝已有後端表單儲存服務；正式接入 Spring Boot 後，再加入需求表單、驗證及防垃圾訊息。

## 6. Spring Boot + Spring AI 後端

產品目錄：

`products/ai-business-assistant/backend`

採用：

- Java 21
- Spring Boot 3.5.x
- Spring AI 1.x 相容 BOM
- PostgreSQL
- pgvector
- Flyway
- Docker

這裡先做成 Modular Monolith，不先拆微服務，避免一人開發時增加部署、監控及維護負擔。

### 6.1 Maven 專案

`pom.xml`

```xml

<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="
         http://maven.apache.org/POM/4.0.0
         https://maven.apache.org/xsd/maven-4.0.0.xsd">

    <modelVersion>4.0.0</modelVersion>

    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>3.5.0</version>
        <relativePath/>
    </parent>

    <groupId>com.xk</groupId>
    <artifactId>xk-ai-business-assistant</artifactId>
    <version>0.1.0-SNAPSHOT</version>

    <name>XK AI Business Assistant</name>
    <description>
        Enterprise Knowledge and AI Assistant
    </description>

    <properties>
        <java.version>21</java.version>
        <spring-ai.version>1.0.0</spring-ai.version>
    </properties>

    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>${spring-ai.version}</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <dependencies>

        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>

        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-validation</artifactId>
        </dependency>

        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>

        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-jpa</artifactId>
        </dependency>

        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-model-openai</artifactId>
        </dependency>

        <dependency>
            <groupId>org.postgresql</groupId>
            <artifactId>postgresql</artifactId>
            <scope>runtime</scope>
        </dependency>

        <dependency>
            <groupId>org.flywaydb</groupId>
            <artifactId>flyway-core</artifactId>
        </dependency>

        <dependency>
            <groupId>org.flywaydb</groupId>
            <artifactId>flyway-database-postgresql</artifactId>
        </dependency>

        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>

    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
        </plugins>
    </build>

</project>
```

這是固定版本的基礎範例，不是聲稱它是 2026 最新版。正式執行前要確認所選 Spring Boot、Spring AI、Java 與 Maven 依賴的相容性；若採用較新 Spring AI 版本，應同步更新 BOM。

### 6.2 Java Package Structure

```text
com.xk.ai
│
├── XkAiApplication.java
│
├── common/
│   ├── config/
│   ├── exception/
│   └── response/
│
├── security/
│   ├── config/
│   └── service/
│
├── tenant/
│   ├── controller/
│   ├── entity/
│   ├── repository/
│   └── service/
│
├── user/
│
├── ai/
│   ├── controller/
│   ├── service/
│   └── dto/
│
├── document/
│   ├── controller/
│   ├── entity/
│   ├── repository/
│   └── service/
│
├── knowledge/
│   ├── controller/
│   ├── service/
│   └── retrieval/
│
├── conversation/
│   ├── controller/
│   ├── entity/
│   └── repository/
│
└── audit/
```

### 6.3 Spring Boot 主程式

`XkAiApplication.java`

```java

package com.xk.ai;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class XkAiApplication {

    public static void main(String[] args) {
        SpringApplication.run(
            XkAiApplication.class,
            args
        );
    }
}
```

### 6.4 `application.yml`

```yaml
server:
  port: ${SERVER_PORT:8080}

spring:
  application:
    name: xk-ai-business-assistant

  datasource:
    url: ${DATABASE_URL:jdbc:postgresql://localhost:5432/xk_ai}
    username: ${DATABASE_USERNAME:xk}
    password: ${DATABASE_PASSWORD:change-me}

  jpa:
    hibernate:
      ddl-auto: validate
    open-in-view: false
    properties:
      hibernate:
        format_sql: true

  flyway:
    enabled: true

  ai:
    openai:
      api-key: ${OPENAI_API_KEY}
      chat:
        options:
          model: ${OPENAI_MODEL:gpt-4.1-mini}

management:
  endpoints:
    web:
      exposure:
        include: health,info

  endpoint:
    health:
      show-details: never
```

### 6.5 AI Chat API

`ai/service/AiChatService.java`

```java

package com.xk.ai.ai.service;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.stereotype.Service;

@Service
public class AiChatService {

    private final ChatClient chatClient;

    public AiChatService(ChatClient.Builder builder) {
        this.chatClient = builder.build();
    }

    public String chat(String message) {
        return chatClient.prompt()
                .user(message)
                .call()
                .content();
    }
}
```

`ai/controller/AiChatController.java`

```java

package com.xk.ai.ai.controller;

import com.xk.ai.ai.service.AiChatService;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;

import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1/ai")
public class AiChatController {

    private final AiChatService aiChatService;

    public AiChatController(AiChatService aiChatService) {
        this.aiChatService = aiChatService;
    }

    @PostMapping("/chat")
    public ChatResponse chat(
            @Valid @RequestBody ChatRequest request) {

        return new ChatResponse(
                aiChatService.chat(request.message())
        );
    }

    public record ChatRequest(
            @NotBlank String message
    ) {}

    public record ChatResponse(
            String answer
    ) {}
}
```

### 6.6 Health API

`common/controller/HealthController.java`

```java

package com.xk.ai.common.controller;

import java.util.Map;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1")
public class HealthController {

    @GetMapping("/health")
    public Map<String, String> health() {
        return Map.of(
            "application", "XK AI Business Assistant",
            "status", "UP"
        );
    }
}
```

這個 Health API 是應用程式回應檢查，不代表資料庫、AI 模型及其他依賴都已通過健康檢查。正式部署應再加入真正的 readiness/liveness 與依賴健康檢查。

## 7. PostgreSQL + pgvector 開發環境

建立 `docker-compose.yml`：

```yaml
services:
  postgres:
    image: pgvector/pgvector:pg17
    container_name: xk-postgres
    restart: unless-stopped
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-xk_ai}
      POSTGRES_USER: ${POSTGRES_USER:-xk}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD}
    ports:
      - "127.0.0.1:5432:5432"
    volumes:
      - xk_postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U xk -d xk_ai"]
      interval: 10s
      timeout: 5s
      retries: 5

volumes:
  xk_postgres_data:
```

注意：這份 Compose 適合本機開發；正式 VPS 部署不應直接公開 PostgreSQL，也應使用獨立的強密碼及備份策略。

### 7.1 Flyway Database Migration

建立：

`backend/src/main/resources/db/migration/V1__init_schema.sql`

```sql

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE tenants (
    id UUID PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE users (
    id UUID PRIMARY KEY,
    tenant_id UUID NOT NULL REFERENCES tenants(id),
    email VARCHAR(255) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (tenant_id, email)
);

CREATE TABLE knowledge_bases (
    id UUID PRIMARY KEY,
    tenant_id UUID NOT NULL REFERENCES tenants(id),
    name VARCHAR(200) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE documents (
    id UUID PRIMARY KEY,
    tenant_id UUID NOT NULL REFERENCES tenants(id),
    knowledge_base_id UUID NOT NULL REFERENCES knowledge_bases(id),
    filename VARCHAR(500) NOT NULL,
    storage_key VARCHAR(1000),
    status VARCHAR(30) NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE document_chunks (
    id UUID PRIMARY KEY,
    tenant_id UUID NOT NULL REFERENCES tenants(id),
    document_id UUID NOT NULL REFERENCES documents(id),
    chunk_index INTEGER NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE conversations (
    id UUID PRIMARY KEY,
    tenant_id UUID NOT NULL REFERENCES tenants(id),
    user_id UUID NOT NULL REFERENCES users(id),
    title VARCHAR(500),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE messages (
    id UUID PRIMARY KEY,
    conversation_id UUID NOT NULL REFERENCES conversations(id),
    role VARCHAR(30) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE audit_logs (
    id UUID PRIMARY KEY,
    tenant_id UUID NOT NULL REFERENCES tenants(id),
    user_id UUID,
    action VARCHAR(200) NOT NULL,
    resource_type VARCHAR(100),
    resource_id VARCHAR(100),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_tenant
    ON users(tenant_id);

CREATE INDEX idx_documents_tenant
    ON documents(tenant_id);

CREATE INDEX idx_chunks_document
    ON document_chunks(document_id);

CREATE INDEX idx_conversations_tenant
    ON conversations(tenant_id);

CREATE INDEX idx_messages_conversation
    ON messages(conversation_id);
```

這裡先建立基本關聯結構。正式 RAG 功能還需要向量欄位、向量索引、文件處理狀態及檢索權限設計。向量維度必須依選定的 Embedding 模型確定，不能隨意固定。

## 8. Docker 部署設定

### 8.1 Spring Boot Dockerfile

`backend/Dockerfile`

```dockerfile

FROM maven:3.9-eclipse-temurin-21 AS build

WORKDIR /app

COPY pom.xml .
RUN mvn dependency:go-offline

COPY src ./src

RUN mvn clean package -DskipTests

FROM eclipse-temurin:21-jre

WORKDIR /app

RUN useradd --system --uid 10001 appuser

COPY --from=build /app/target/*.jar app.jar

USER appuser

EXPOSE 8080

ENTRYPOINT ["java", "-jar", "app.jar"]
```

### 8.2 Nginx Reverse Proxy

`infrastructure/nginx/api.conf`

```nginx

server {
    listen 80;
    server_name api.xplorekaleidoscope.com;

    location / {
        return 301 https://$host$request_uri;
    }
}

server {
    listen 443 ssl;
    http2 on;

    server_name api.xplorekaleidoscope.com;

    ssl_certificate /etc/letsencrypt/live/api.xplorekaleidoscope.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.xplorekaleidoscope.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:8080;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        proxy_connect_timeout 30s;
        proxy_read_timeout 120s;
    }
}
```

正式上線時，TLS 憑證應先由 ACME 工具取得，並設定自動續期。不要在憑證尚未存在時直接啟動這份 HTTPS 設定。

### 8.3 VPS 部署拓樸

**Internet / DNS**

`xplorekaleidoscope.com`

**Vercel**

**Corporate Website**

**Cloud VPS**

**API Infrastructure**

**Nginx + HTTPS**

`api.xplorekaleidoscope.com`

**Docker Services**

**Spring Boot**

**PostgreSQL**

部署安全原則：

- VPS 防火牆只開放必要的 SSH、HTTP、HTTPS。
- SSH 優先使用金鑰登入。
- PostgreSQL 不對公網開放。
- AI Key 不放前端。
- 管理介面與 API 必須加入身分驗證。
- 正式多租戶產品必須驗證 tenant 隔離。
- 檔案上傳須設定格式、大小、病毒掃描及儲存權限。
- 資料庫定期備份並測試還原。

目前 AI Chat API 是開發用原型，尚未完成登入驗證、租戶授權、請求限流、成本限制與稽核，不可直接作為公開商業服務部署。

## 9. 第一個產品的開發 Roadmap

產品名稱：XK AI Business Assistant。

我建議第一版只解決一個問題：

讓企業能夠上傳內部文件，透過 AI 正確回答問題，並附上答案來源。

### XK AI Business Assistant MVP

產品功能分階段開發

1. M1 — AI Chat

   **第一優先**

   - Spring AI ChatClient
   - AI 對話 API
   - 前端聊天介面
   - 模型錯誤處理
2. M2 — Document Management
   - PDF / DOCX / TXT 上傳
   - 文件管理
   - 文件切割
   - Embedding 建立
3. M3 — RAG Knowledge Base
   - pgvector
   - 向量檢索
   - Context 組合
   - 回答來源引用
4. M4 — Enterprise
   - 使用者登入
   - Tenant 隔離
   - RBAC
   - Audit Log
5. M5 — Commercialization
   - 企業試用
   - 使用量統計
   - 計費方案
   - 訂閱管理

第一個 MVP 不要一開始就做 AI Agent、複雜工作流程、CRM、ERP 整合。先讓文件問答的準確度、來源引用及企業資料隔離做好。

## 10. GitHub README 與開發啟動程序

根目錄 `README.md`：

````markdown
# Xplore Kaleidoscope

### 探索萬象科技

**Explore Possibilities. Create Digital Value.**

Integrated Digital Technology, Web Development,
Java Enterprise Solutions and AI Innovation.

## Projects

| Project           | Technology  | Purpose             |
| ----------------- | ----------- | ------------------- |
| XK Website        | Next.js     | Corporate Website   |
| XK AI Assistant   | Spring Boot | AI Business Product |
| XK Infrastructure | Docker      | Deployment          |
| XK Brand          | SVG / CSS   | Brand Identity      |

## Architecture

- Frontend: Next.js + TypeScript
- UI: Tailwind CSS + shadcn/ui
- Backend: Java 21 + Spring Boot
- AI: Spring AI
- Database: PostgreSQL + pgvector
- Deployment: Vercel + Cloud VPS
- DevOps: Docker + GitHub Actions

## Local Development

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/xplore-kaleidoscope.git
cd xplore-kaleidoscope
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Set your database password and API credentials.

### 3. Start PostgreSQL

```bash
docker compose up -d postgres
```

### 4. Start Website

```bash
cd website/xk-website
npm install
npm run dev
```

### 5. Start Backend

```bash
cd products/ai-business-assistant/backend

export OPENAI_API_KEY=your_api_key

mvn spring-boot:run
```

### 6. Test API

```bash
curl http://localhost:8080/api/v1/health
```

### 7. Test AI Chat

```bash
curl -X POST \
  http://localhost:8080/api/v1/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello XK"}'
```

## Business Goal

First Milestone: NT$100,000 Monthly Revenue.

## Mission

Explore Possibilities. Create Digital Value.
````

### 10.1 GitHub 初始化指令

完成檔案建立後：

```bash
git init

git add .

git commit -m "feat: initialize XK digital platform"

git branch -M main

git remote add origin \
  https://github.com/YOUR_GITHUB_USERNAME/xplore-kaleidoscope.git

git push -u origin main
```

`YOUR_GITHUB_USERNAME` 請替換成自己的 GitHub 帳號。

### 10.2 建議建立 GitHub Labels

| Label         | 用途      |
| ------------- | --------- |
| `brand`       | 品牌識別  |
| `website`     | 官網      |
| `backend`     | Java 後端 |
| `ai`          | AI 開發   |
| `database`    | 資料庫    |
| `devops`      | 部署      |
| `business`    | 商業營運  |
| `bug`         | 問題修正  |
| `enhancement` | 功能擴充  |

## 11. 實際執行順序與驗收標準

考量你是一人全職創業，我建議分成四個可驗收的開發里程碑。

| 里程碑 | 交付成果          | 驗收方式                 |
| ------ | ----------------- | ------------------------ |
| M1     | GitHub + XK Brand | Repository、Logo、README |
| M2     | Next.js 官網      | 中英文首頁可正常瀏覽     |
| M3     | Spring Boot API   | Health、AI Chat 可測試   |
| M4     | AI Assistant MVP  | 文件上傳、RAG、來源引用  |

### 開發驗收清單

XK Development Tracker

0/20

#### 品牌與 GitHub

- [ ] 建立 xplore-kaleidoscope Repository

- [ ] 完成品牌 SVG 與色彩規範

- [ ] 完成 README.md 與 .gitignore

- [ ] 建立 GitHub Projects 與 Issues

#### Next.js 官網

- [ ] Next.js 專案初始化

- [ ] 完成中英文路由

- [ ] 完成首頁 Hero 與 Services

- [ ] 完成 AI Product 區塊

- [ ] 完成 Vercel 部署

#### Java / Spring AI

- [ ] Java 21 環境建立

- [ ] Spring Boot 啟動成功

- [ ] PostgreSQL 啟動成功

- [ ] Flyway Migration 成功

- [ ] Health API 通過測試

- [ ] AI Chat API 通過測試

#### AI 產品

- [ ] 文件上傳與儲存

- [ ] 文件切割與 Embedding

- [ ] pgvector 檢索

- [ ] RAG 回答及來源引用

- [ ] Tenant 資料隔離與權限驗證

匯出開發進度

## 12. 接下來最重要的三個商業考量

技術建置不能與營收脫節。

我建議你的第一階段維持兩條工作線：

**Revenue Track**

**NT$100K**

每月營收目標

- 網站建置
- Java 系統開發
- AI 導入顧問
- 維護月費

**Product Track**

**XK AI**

自有產品研發

- AI Assistant
- RAG
- 企業知識庫
- SaaS

建議每週時間分配：

- 60%：客戶開發、專案交付與營收。
- 25%：AI Business Assistant。
- 15%：品牌、官網及公司營運。

這樣不會陷入花三個月打造完美平台，卻還沒有客戶的情況。

## 13. 本次交付範圍與下一步

本次已提供：

- XK 品牌 Logo SVG 初稿。
- GitHub Monorepo 結構。
- Next.js 中英文官網核心程式碼。
- Spring Boot + Spring AI 後端骨架。
- PostgreSQL / pgvector 資料庫初始化。
- Docker 與 Nginx 部署設定。
- README 與 GitHub 初始化指令。
- AI 產品開發 Roadmap。

需要特別說明： 以上是可供建立專案的原始碼與設定範本，不是已經替你建立並推送到 GitHub 的 Repository；我也尚未在實際執行環境完成整合編譯測試。完整商業上線前，仍需補上安全認證、租戶隔離、RAG、檔案處理及正式部署設定。

### 我建議下一個工程任務

**Next Engineering Milestone**

#### XK AI Business Assistant v0.1

優先完成真正可操作的 AI 產品，而不只是空的專案架構。

下一輪應完成：

1. Spring AI + PostgreSQL pgvector 完整整合。
2. PDF、DOCX、TXT 文件上傳。
3. Embedding 與 RAG Retrieval。
4. AI 回答附文件來源及頁碼。
5. Next.js AI Chat Dashboard。
6. 使用者登入與企業租戶隔離。
7. Docker Compose 一鍵啟動開發環境。

開始開發 XK AI Assistant v0.1

Xplore Kaleidoscope 的第一個目標，不是做出很多技術，而是建立一個能接案、能交付、能產生營收，並且逐步擁有自己 AI 產品的科技公司。
