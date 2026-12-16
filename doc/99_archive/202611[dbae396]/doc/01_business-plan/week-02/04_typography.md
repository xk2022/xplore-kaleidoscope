# Xplore Kaleidoscope — 品牌字體與排版規範

> **狀態：已封存**｜僅供溯源，不作現行規範。

本文是公司規劃文件。官網程式、專案根目錄與實際部署設定以 [xk2022/xk-website](https://github.com/xk2022/xk-website) 為準。 官網現階段以 GitHub Actions 發布 GitHub Pages 靜態站，正式上線採用 Vercel，詳見 [2026-11-20 決議](../../decisions/2026-11-20.md)。本文件中的 Vercel 設定屬正式上線階段的規劃。

- **文件名稱：** 品牌字體與排版規範（Typography Guidelines）
- **品牌名稱：** Xplore Kaleidoscope
- **品牌簡稱：** XK
- **文件版本：** 1.0
- **文件狀態：** 初版規劃
- **建立日期：** 2026-11-18
- **主要語言：** 繁體中文

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 的品牌字體、排版層級、字重、行高、字距及響應式排版規範。

建立統一的 Typography System，確保品牌官方網站、商業文件及未來 AI SaaS 產品具有一致的視覺風格與閱讀體驗。

適用範圍：

- 官方網站。
- 公司簡報。
- 商業提案。
- 技術文件。
- GitHub 文件。
- XK AI Business Assistant。
- 未來 SaaS 產品。
- 行銷及社群素材。

本文件應與以下文件保持一致：

- `brand-identity.md`
- `logo-guidelines.md`
- `color-palette.md`

## 2. 字體設計理念

### 2.1 品牌字體方向

Xplore Kaleidoscope 採用現代無襯線字體（Modern Sans-serif），呈現專業、科技、簡潔及國際化的品牌形象。

字體應具備：

- 清晰易讀。
- 現代科技感。
- 良好的中英文混排能力。
- 跨裝置一致性。
- 適合長時間閱讀。
- 支援企業網站及軟體介面。

### 2.2 字體設計關鍵字

| 類別 | 關鍵字 |
| --- | --- |
| 字體風格 | Modern Sans-serif |
| 品牌形象 | Professional |
| 視覺感受 | Clean |
| 閱讀體驗 | Readable |
| 國際化 | International |
| 技術應用 | Digital Interface |

## 3. 品牌正式字體

### 3.1 英文字體

主要字體：Inter

Inter 是適合現代數位介面及科技品牌的無襯線字體。

使用情境：

- 英文品牌標題。
- 英文內文。
- 導覽列。
- 按鈕。
- 表單。
- Dashboard。
- AI 產品介面。

字體來源：

<https://fonts.google.com/specimen/Inter>

### 3.2 中文字體

主要字體：Noto Sans TC

Noto Sans TC 為繁體中文網站及數位產品適用的無襯線字體。

使用情境：

- 中文標題。
- 中文內文。
- 導覽列。
- 表單。
- 中文 UI。
- 商業文件。

字體來源：

<https://fonts.google.com/noto/specimen/Noto+Sans+TC>

### 3.3 備用字體

英文備用字體：

- Arial
- sans-serif

中文備用字體：

- Microsoft JhengHei
- PingFang TC
- sans-serif

### 3.4 正式字體組合

主要字體順序：

```css
font-family:
"Inter",
"Noto Sans TC",
"Microsoft JhengHei",
"PingFang TC",
sans-serif;
```

設計原則：

- 英文優先使用 Inter。
- 繁體中文使用 Noto Sans TC。
- 系統字體作為備援。
- 不混用過多字體家族。
- Logo 的品牌文字應使用獨立核准的向量資產，不直接依賴網站字體。

## 4. 字體權重規範

### 4.1 正式字重

| 字重名稱 | 數值 | 使用情境 |
| --- | --- | --- |
| Regular | 400 | 一般內文 |
| Medium | 500 | 導覽列、標籤 |
| SemiBold | 600 | 小標題、Card 標題 |
| Bold | 700 | 主要標題 |

### 4.2 使用原則

- 一般內文以 400 為主。
- 導覽列及次要標題使用 500。
- 區塊標題使用 600。
- Hero 主標題使用 700。
- 避免大量使用粗體。
- 避免同一頁面使用過多字重。

初期網站建議以 400、500、600、700 四種字重為主。

## 5. 字體大小系統

### 5.1 Desktop Typography

| 元素 | 字體大小 | 字重 | 行高 |
| --- | --- | --- | --- |
| Display | 64px | 700 | 1.1 |
| H1 | 56px | 700 | 1.15 |
| H2 | 40px | 700 | 1.2 |
| H3 | 28px | 600 | 1.3 |
| H4 | 22px | 600 | 1.4 |
| H5 | 18px | 600 | 1.5 |
| Body Large | 18px | 400 | 1.7 |
| Body | 16px | 400 | 1.7 |
| Body Small | 14px | 400 | 1.6 |
| Caption | 12px | 400 | 1.5 |

### 5.2 Mobile Typography

| 元素 | 字體大小 | 字重 | 行高 |
| --- | --- | --- | --- |
| Display | 40px | 700 | 1.15 |
| H1 | 36px | 700 | 1.2 |
| H2 | 30px | 700 | 1.25 |
| H3 | 24px | 600 | 1.3 |
| H4 | 20px | 600 | 1.4 |
| H5 | 18px | 600 | 1.5 |
| Body Large | 17px | 400 | 1.7 |
| Body | 16px | 400 | 1.7 |
| Body Small | 14px | 400 | 1.6 |
| Caption | 12px | 400 | 1.5 |

### 5.3 響應式字體原則

- 桌面版標題可以較大。
- 手機版應適當縮小標題。
- 內文字體不宜低於 14px。
- 一般閱讀內容以 16px 為基本尺寸。
- 標題應避免在手機版產生不自然的斷行。
- 使用 CSS Clamp 實現流暢縮放。

## 6. CSS Typography Tokens

建議於：

`src/app/globals.css`

建立統一字體 Token。

```css
:root {
/* Font Family */
--font-sans:
"Inter",
"Noto Sans TC",
"Microsoft JhengHei",
"PingFang TC",
sans-serif;

/* Font Weight */
--font-regular: 400;
--font-medium: 500;
--font-semibold: 600;
--font-bold: 700;

/* Font Size */
--text-xs: 0.75rem;
--text-sm: 0.875rem;
--text-base: 1rem;
--text-lg: 1.125rem;
--text-xl: 1.25rem;
--text-2xl: 1.5rem;
--text-3xl: 1.75rem;
--text-4xl: 2.5rem;
--text-5xl: 3.5rem;
--text-6xl: 4rem;

/* Line Height */
--leading-tight: 1.2;
--leading-normal: 1.5;
--leading-relaxed: 1.7;

/* Letter Spacing */
--tracking-tight: -0.025em;
--tracking-normal: 0;
--tracking-wide: 0.025em;
}

body {
font-family: var(--font-sans);
font-size: var(--text-base);
font-weight: var(--font-regular);
line-height: var(--leading-relaxed);
}
```

## 7. Next.js 字體整合

### 7.1 使用 Next.js Font Optimization

官方網站採用 Next.js App Router。

建議使用：

`next/font/google`

將字體在建置階段整合，降低對使用者瀏覽器即時載入第三方字體服務的依賴。

### 7.2 字體設定

檔案：

`src/app/layout.tsx`

```tsx
import type { Metadata } from "next";
import {
Inter,
Noto_Sans_TC,
} from "next/font/google";

import "./globals.css";

const inter = Inter({
subsets: ["latin"],
variable: "--font-inter",
display: "swap",
});

const notoSansTC = Noto_Sans_TC({
subsets: ["latin"],
variable: "--font-noto-sans-tc",
weight: ["400", "500", "600", "700"],
display: "swap",
});

export const metadata: Metadata = {
title: "Xplore Kaleidoscope",
description:
"Building Digital Solutions with Web, Java & AI.",
};

export default function RootLayout({
children,
}: Readonly<{
children: React.ReactNode;
}>) {
return (
<html lang="zh-TW">
<body
className={`${inter.variable} ${notoSansTC.variable}`} >
{children}
</body>
</html>
);
}
```

注意：

實際使用前應確認目前 Next.js 版本、字體套件支援的字重及建置環境。

如果 Google Fonts 無法在部署環境正常取得，應考慮將合法授權的字體檔案放入 `public/fonts/`，改用 `next/font/local`。

### 7.3 globals.css

```css
@import "tailwindcss";

:root {
--font-sans:
var(--font-inter),
var(--font-noto-sans-tc),
sans-serif;
}

body {
font-family: var(--font-sans);
font-size: 16px;
line-height: 1.7;
font-weight: 400;
}
```

## 8. Tailwind CSS Typography

### 8.1 標題使用方式

```tsx
export function TypographyExample() {
return (
<section className="space-y-6">
<h1 className="
        text-4xl
        font-bold
        leading-tight
        tracking-tight
        md:text-5xl
        lg:text-6xl
      ">
Explore Possibilities.
</h1>

      <h2 className="
        text-3xl
        font-bold
        leading-tight
        md:text-4xl
      ">
        Create Digital Value.
      </h2>

      <p className="
        text-base
        leading-relaxed
        text-slate-600
      ">
        整合網站開發、企業系統與人工智慧技術，
        協助企業打造可靠且具擴展性的數位解決方案。
      </p>
    </section>

);
}
```

### 8.2 Responsive Typography

建議使用：

```tsx

<h1 className="
  text-4xl
  font-bold
  leading-tight
  tracking-tight
  sm:text-5xl
  lg:text-6xl
">
  Explore Possibilities.
  Create Digital Value.
</h1>
```

### 8.3 流動式字體大小

對於 Hero 主標題，可使用 CSS Clamp：

```css
.hero-title {
font-size: clamp(2.5rem, 5vw, 4rem);
line-height: 1.15;
font-weight: 700;
letter-spacing: -0.025em;
}
```

## 9. 標題與內文排版規範

### 9.1 Heading Hierarchy

網站應遵循清楚的標題層級：

| HTML 標籤 | 使用目的 |
| --- | --- |
| H1 | 頁面主要標題 |
| H2 | 主要內容區塊 |
| H3 | 次要內容區塊 |
| H4 | Card 或小區塊標題 |
| H5 | 輔助標題 |
| H6 | 特殊資訊標題 |

### 9.2 使用原則

- 每個主要頁面應有明確的 H1。
- H2 用於主要內容區塊。
- H3 用於次要區塊。
- 不應為了字體大小而任意跳過標題層級。
- 標題應描述實際內容。
- 避免將整段內文設為標題。

### 9.3 內文排版

建議：

- 中文內文使用 16px。
- 行高使用 1.7。
- 英文長篇內容應限制最大閱讀寬度。
- 段落之間保持適當距離。
- 長篇文章使用清楚的 H2、H3 結構。

### 9.4 內容最大寬度

建議：

| 類型 | 最大寬度 |
| --- | --- |
| Hero 標題 | 900px |
| 一般內容 | 1200px |
| 長篇文章 | 760px |
| 表單 | 640px |

## 10. 品牌標語排版

### 10.1 Brand Slogan

正式品牌標語：

Explore Possibilities. Create Digital Value.

建議：

- Inter。
- Bold。
- 字距 -0.025em。
- 桌面版 48–64px。
- 手機版 36–40px。

### 10.2 Technical Tagline

正式技術標語：

Building Digital Solutions with Web, Java & AI.

建議：

- Inter。
- Medium。
- 字體大小 16–18px。
- 使用適當的次要文字顏色。

### 10.3 中文品牌介紹

建議：

整合網站開發、Java 企業系統、系統架構與人工智慧技術，協助企業打造可靠、有效率且具擴展性的數位解決方案。

使用：

- Noto Sans TC。
- Regular。
- 16–18px。
- 行高 1.7。

## 11. UI 元件字體規範

### 11.1 Navigation

| 項目 | 設定 |
| --- | --- |
| 字體大小 | 14–16px |
| 字重 | 500 |
| 行高 | 1.5 |

### 11.2 Button

| 項目 | 設定 |
| --- | --- |
| 字體大小 | 14–16px |
| 字重 | 600 |
| 行高 | 1.5 |

### 11.3 Card

| 項目 | 設定 |
| --- | --- |
| 標題 | 18–22px |
| 內文 | 14–16px |
| 字重 | 600 / 400 |

### 11.4 Form

| 項目 | 設定 |
| --- | --- |
| Label | 14px |
| Input | 16px |
| Helper Text | 12–14px |
| Error Message | 12–14px |

### 11.5 AI Chat Interface

XK AI Business Assistant 未來應使用相同的字體系統。

| 元件 | 建議大小 |
| --- | --- |
| Chat Title | 18px |
| User Message | 15–16px |
| AI Response | 15–16px |
| Source Reference | 13–14px |
| Input Placeholder | 14–16px |
| Metadata | 12px |

## 12. 字體與閱讀體驗

### 12.1 中文與英文混排

- 英文使用 Inter。
- 繁體中文使用 Noto Sans TC。
- 中英文相鄰時維持自然視覺間距。
- 避免英文與中文混排造成行高不一致。
- 數字及技術代碼應維持清晰辨識。

### 12.2 數字排版

建議在數字密集的介面使用等寬數字：

```css
.numeric {
font-variant-numeric: tabular-nums;
}
```

適用情境：

- Dashboard。
- 統計數據。
- 價格。
- 日期。
- 使用量。
- API Usage。

### 12.3 程式碼字體

技術文件及程式碼區塊建議使用：

- JetBrains Mono。
- Consolas。
- monospace。

範例：

```css
code,
pre {
font-family:
"JetBrains Mono",
Consolas,
monospace;
}
```

## 13. 品牌字體資產管理

建議目錄：

```text
assets/
└── brand/
└── typography/
├── typography.md
└── font-license-notes.md

frontend/
└── website/
└── public/
└── fonts/
├── inter/
└── noto-sans-tc/
```

注意：

- 使用 Google Fonts 時應遵循對應字體授權。
- 自行下載及託管字體時應保留授權資訊。
- 不應將未授權的商業字體提交至 Repository。
- 若使用 Next.js Google Fonts 自動載入，應確認部署建置時可以取得字體資源。

## 14. Typography 驗收標準

### 14.1 字體規範

- 確認英文主要字體 Inter。
- 確認中文主要字體 Noto Sans TC。
- 確認備用字體。
- 定義字重。
- 定義字體大小。
- 定義行高。
- 定義字距。

### 14.2 前端整合

- Next.js 字體載入完成。
- CSS Variables 建立完成。
- Tailwind CSS 整合完成。
- `shadcn/ui` 字體設定完成。
- Desktop 排版測試完成。
- Mobile 排版測試完成。
- 中文及英文混排測試完成。

### 14.3 品牌一致性

- Hero 標題符合品牌規範。
- 主要服務標題符合字體規範。
- 內文具有良好的閱讀性。
- AI 產品介面使用一致字體。
- 字體資產及授權資訊管理完成。

## 15. 後續工作

完成 Typography 後，接續建立：

- `website-sitemap.md`：官方網站資訊架構。
- `homepage-copywriting.md`：首頁文案。
- `domain-hosting.md`：網域與主機部署規劃。
- `website-architecture.md`：Next.js 官網技術架構。
- `website-mvp.md`：官網 MVP 開發規格。

後續將開始實際建立 Next.js 官方網站專案。

## 16. 結論

Xplore Kaleidoscope 採用 Inter 與 Noto Sans TC 作為主要品牌字體，建立一致的中英文排版系統。

透過統一的字體大小、字重、行高及響應式設計，確保品牌在官方網站、企業文件及未來 AI SaaS 產品中具有一致的視覺表現。

本規範將與品牌色彩、Logo 及前端 Design Tokens 整合，成為 Xplore Kaleidoscope 未來數位產品的共同設計基礎。

Xplore Kaleidoscope

Explore Possibilities. Create Digital Value.
