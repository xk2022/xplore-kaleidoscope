# Xplore Kaleidoscope — 品牌色彩系統規範

> **狀態：已封存**｜僅供溯源，不作現行規範。

本文是公司規劃文件。官網程式、專案根目錄與實際部署設定以 [xk2022/xk-website](https://github.com/xk2022/xk-website) 為準。 官網現階段以 GitHub Actions 發布 GitHub Pages 靜態站，正式上線採用 Vercel，詳見 [2026-11-20 決議](../../decisions/2026-11-20.md)。本文件中的 Vercel 設定屬正式上線階段的規劃。

- **文件名稱：** 品牌色彩系統規範（Color Palette Guidelines）
- **品牌名稱：** Xplore Kaleidoscope
- **品牌簡稱：** XK
- **文件版本：** 1.0
- **文件狀態：** 初版規劃
- **建立日期：** 2026-11-18
- **主要語言：** 繁體中文

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 的正式品牌色彩系統，建立統一、可維護且可擴展的色彩規範。

品牌色彩將應用於：

- 官方網站。
- 公司簡報。
- 商業提案。
- 社群媒體。
- GitHub 文件。
- XK AI Business Assistant。
- 未來 AI SaaS 產品。
- 其他品牌行銷素材。

本文件同時定義前端開發所需的色彩 Token、CSS Variables 及 Tailwind CSS 使用方式。

所有色彩設定應與 `brand-identity.md` 及 `logo-guidelines.md` 保持一致。

## 2. 品牌色彩設計理念

### 2.1 色彩設計方向

Xplore Kaleidoscope 採用現代科技品牌的色彩設計方向。

以深藍色作為品牌基礎，搭配電光藍、紫色及青色，呈現專業、創新、智慧及未來科技感。

主要設計概念：

- 深藍色：專業、穩定、信賴。
- 電光藍：科技、創新、行動力。
- 紫色：人工智慧、創意、智慧。
- 青色：數位技術、連結、未來感。
- 白色：簡潔、清晰、現代化。

### 2.2 品牌色彩關鍵字

| 類別 | 關鍵字 |
| --- | --- |
| 品牌形象 | Professional |
| 科技感 | Technology |
| 創新 | Innovation |
| 人工智慧 | Artificial Intelligence |
| 信賴 | Trust |
| 現代化 | Modern |
| 國際化 | International |

## 3. 主要品牌色彩

### 3.1 Primary Colors

主要品牌色彩是 XK 視覺識別的核心。

| 色彩名稱 | HEX | RGB | 用途 |
| --- | --- | --- | --- |
| XK Midnight | `#101828` | 16, 24, 40 | 主要深色背景 |
| XK Navy | `#172554` | 23, 37, 84 | 品牌基礎色 |
| XK Electric Blue | `#2563EB` | 37, 99, 235 | 主要品牌強調色 |
| XK Violet | `#7C3AED` | 124, 58, 237 | AI 與創新視覺 |
| XK Cyan | `#06B6D4` | 6, 182, 212 | 科技輔助色 |

### 3.2 XK Midnight

HEX： `#101828`

RGB： rgb(16, 24, 40)

用途：

- 深色背景。
- Footer。
- 深色導覽列。
- 品牌深色 Logo。
- 深色模式主要背景。

代表意義：

專業、穩定、可信賴。

### 3.3 XK Navy

HEX： `#172554`

RGB： rgb(23, 37, 84)

用途：

- 品牌視覺基礎。
- 深色區塊。
- 品牌簡報。
- 幾何圖形背景。

代表意義：

企業級技術能力及系統穩定性。

### 3.4 XK Electric Blue

HEX： `#2563EB`

RGB： rgb(37, 99, 235)

用途：

- 主要品牌色。
- CTA 按鈕。
- 互動元件。
- 連結。
- 重點資訊。
- Logo 主要圖形。

代表意義：

科技、創新及執行力。

### 3.5 XK Violet

HEX： `#7C3AED`

RGB： rgb(124, 58, 237)

用途：

- AI 相關服務。
- AI Business Assistant。
- 品牌漸層。
- 特殊視覺強調。
- 創新技術展示。

代表意義：

人工智慧、創意及智慧應用。

### 3.6 XK Cyan

HEX： `#06B6D4`

RGB： rgb(6, 182, 212)

用途：

- 科技視覺輔助。
- 幾何圖形。
- 次要強調元素。
- 資訊節點。
- 數位連線視覺。

代表意義：

連結、數位技術及未來感。

## 4. 中性色彩系統

中性色彩主要用於背景、文字、邊框及資訊層級。

### 4.1 Neutral Colors

| 色彩名稱 | HEX | RGB | 用途 |
| --- | --- | --- | --- |
| XK White | `#FFFFFF` | 255, 255, 255 | 主要背景 |
| XK Off White | `#F8FAFC` | 248, 250, 252 | 次要背景 |
| XK Light Gray | `#E2E8F0` | 226, 232, 240 | 邊框 |
| XK Gray | `#64748B` | 100, 116, 139 | 次要文字 |
| XK Dark Gray | `#334155` | 51, 65, 85 | 主要內文 |

### 4.2 文字色彩

| 使用情境 | 色彩 | HEX |
| --- | --- | --- |
| 主要標題 | XK Midnight | `#101828` |
| 主要內文 | XK Dark Gray | `#334155` |
| 次要內文 | XK Gray | `#64748B` |
| 反白文字 | XK White | `#FFFFFF` |
| 深色模式主要文字 | XK White | `#FFFFFF` |
| 深色模式次要文字 | `#CBD5E1` | `#CBD5E1` |

### 4.3 背景色彩

| 使用情境 | HEX |
| --- | --- |
| 主要背景 | `#FFFFFF` |
| 次要背景 | `#F8FAFC` |
| 卡片背景 | `#FFFFFF` |
| 深色背景 | `#101828` |
| 深藍背景 | `#172554` |

## 5. 色彩階層系統

為了讓網站及產品介面具備一致性，主要品牌色應建立不同明暗階層。

### 5.1 Electric Blue 色階

| Token | HEX | 用途 |
| --- | --- | --- |
| Blue 50 | `#EFF6FF` | 淺色背景 |
| Blue 100 | `#DBEAFE` | 淺色區塊 |
| Blue 200 | `#BFDBFE` | 邊框 |
| Blue 300 | `#93C5FD` | 輔助元素 |
| Blue 400 | `#60A5FA` | 深色背景強調 |
| Blue 500 | `#3B82F6` | 主要互動色階 |
| Blue 600 | `#2563EB` | XK 品牌主色 |
| Blue 700 | `#1D4ED8` | Hover |
| Blue 800 | `#1E40AF` | Active |
| Blue 900 | `#1E3A8A` | 深色強調 |

### 5.2 Violet 色階

| Token | HEX |
| --- | --- |
| Violet 50 | `#F5F3FF` |
| Violet 100 | `#EDE9FE` |
| Violet 200 | `#DDD6FE` |
| Violet 300 | `#C4B5FD` |
| Violet 400 | `#A78BFA` |
| Violet 500 | `#8B5CF6` |
| Violet 600 | `#7C3AED` |
| Violet 700 | `#6D28D9` |
| Violet 800 | `#5B21B6` |
| Violet 900 | `#4C1D95` |

### 5.3 Cyan 色階

| Token | HEX |
| --- | --- |
| Cyan 50 | `#ECFEFF` |
| Cyan 100 | `#CFFAFE` |
| Cyan 200 | `#A5F3FC` |
| Cyan 300 | `#67E8F9` |
| Cyan 400 | `#22D3EE` |
| Cyan 500 | `#06B6D4` |
| Cyan 600 | `#0891B2` |
| Cyan 700 | `#0E7490` |
| Cyan 800 | `#155E75` |
| Cyan 900 | `#164E63` |

## 6. 品牌漸層系統

### 6.1 Primary Gradient

主要品牌漸層：

```css
background: linear-gradient(
135deg,
#2563EB 0%,
#7C3AED 100%
);
```

用途：

- 首頁 Hero Section。
- 品牌視覺。
- CTA 按鈕。
- 品牌裝飾。

### 6.2 Technology Gradient

科技漸層：

```css
background: linear-gradient(
135deg,
#06B6D4 0%,
#2563EB 100%
);
```

用途：

- 技術服務區塊。
- 數位連線視覺。
- 科技裝飾。

### 6.3 AI Gradient

AI 專屬漸層：

```css
background: linear-gradient(
135deg,
#2563EB 0%,
#7C3AED 60%,
#06B6D4 100%
);
```

用途：

- XK AI Business Assistant。
- AI 產品介紹。
- AI 功能展示。

### 6.4 Gradient 使用原則

- 漸層應作為輔助視覺。
- 不應取代所有主要背景。
- 避免文字直接放置於對比不足的漸層上。
- 重要資訊應維持良好的閱讀性。
- Logo 漸層必須使用正式核准版本。

## 7. 色彩使用比例

### 7.1 建議比例

| 色彩類別 | 比例 |
| --- | --- |
| 白色與中性色 | 55% |
| 深藍色系 | 25% |
| 電光藍 | 12% |
| 紫色 | 5% |
| 青色 | 3% |

以上為官方網站及品牌視覺的初始參考比例，並非每個頁面都必須嚴格遵循。

### 7.2 色彩使用原則

- 以白色及中性色維持閱讀舒適度。
- 使用深藍色建立專業品牌形象。
- 使用電光藍呈現主要互動及品牌識別。
- 使用紫色強調 AI 及創新服務。
- 使用青色作為科技視覺輔助。
- 避免同一區塊使用過多強調色。

## 8. UI 語意色彩系統

除了品牌色彩，網站及 AI 產品也需要標準化的狀態色彩。

| 類別 | HEX | 用途 |
| --- | --- | --- |
| Success | `#16A34A` | 成功狀態 |
| Warning | `#D97706` | 警告狀態 |
| Error | `#DC2626` | 錯誤狀態 |
| Info | `#0284C7` | 資訊提示 |

### 8.1 使用原則

- 成功、警告及錯誤應使用一致的語意顏色。
- 不應將品牌色與狀態色混為一談。
- 狀態提示必須搭配文字或圖示。
- 不可只透過顏色傳達重要訊息。

## 9. CSS Variables 設定

正式網站應使用 CSS Variables 管理品牌色彩。

建議檔案：

`src/app/globals.css`

```css
@import "tailwindcss";

:root {
/* XK Primary Colors */
--xk-midnight: #101828;
--xk-navy: #172554;
--xk-blue: #2563eb;
--xk-violet: #7c3aed;
--xk-cyan: #06b6d4;

/* XK Neutral Colors */
--xk-white: #ffffff;
--xk-off-white: #f8fafc;
--xk-light-gray: #e2e8f0;
--xk-gray: #64748b;
--xk-dark-gray: #334155;

/* XK Semantic Colors */
--xk-success: #16a34a;
--xk-warning: #d97706;
--xk-error: #dc2626;
--xk-info: #0284c7;

/* Application Colors */
--background: var(--xk-white);
--foreground: var(--xk-midnight);

--primary: var(--xk-blue);
--primary-foreground: var(--xk-white);

--secondary: var(--xk-off-white);
--secondary-foreground: var(--xk-midnight);

--muted: var(--xk-off-white);
--muted-foreground: var(--xk-gray);

--border: var(--xk-light-gray);
--ring: var(--xk-blue);

/* Radius */
--radius: 0.75rem;
}

.dark {
--background: var(--xk-midnight);
--foreground: var(--xk-white);

--primary: #60a5fa;
--primary-foreground: var(--xk-midnight);

--secondary: #172554;
--secondary-foreground: var(--xk-white);

--muted: #1e293b;
--muted-foreground: #cbd5e1;

--border: #334155;
--ring: #60a5fa;
}

body {
background-color: var(--background);
color: var(--foreground);
}
```

注意：

本範例採用 Tailwind CSS v4 的 CSS-first 設定方向。若專案使用 Tailwind CSS v3，應改用對應的 `tailwind.config.ts` 設定方式。

若使用 `shadcn/ui`，應再依照實際初始化的元件主題及 CSS Token 命名整合，不應直接覆蓋既有設定。

## 10. Tailwind CSS 使用方式

### 10.1 品牌色彩應用

使用 CSS Variables：

```tsx
export function BrandButton() {
return (
<button className="
      rounded-lg
      bg-[var(--xk-blue)]
      px-6
      py-3
      font-semibold
      text-white
      transition-colors
      hover:bg-[#1d4ed8]
    ">
開始專案洽詢
</button>
);
}
```

### 10.2 品牌漸層

```tsx
export function BrandHero() {
return (
<section className="
      bg-gradient-to-br
      from-[#2563eb]
      via-[#4f46e5]
      to-[#7c3aed]
      px-8
      py-20
      text-white
    ">
<h1 className="text-4xl font-bold">
Explore Possibilities.
</h1>

      <p className="mt-4 text-lg">
        Create Digital Value.
      </p>
    </section>

);
}
```

### 10.3 `shadcn/ui`

`shadcn/ui` 應以語意 Token 為主要使用方式。

例如：

- `bg-background`
- `text-foreground`
- `bg-primary`
- `text-primary-foreground`
- `bg-secondary`
- `text-muted-foreground`
- `border-border`
- `ring-ring`

避免在每個元件中重複硬編碼品牌色彩。

## 11. Next.js 官網色彩應用規範

### 11.1 Header

建議：

- 背景：白色。
- Logo：正式品牌版本。
- 主要文字：XK Midnight。
- CTA：XK Electric Blue。

### 11.2 Hero Section

建議：

- 使用白色或 XK Midnight 作為基礎背景。
- 使用藍紫色漸層作為視覺重點。
- 以幾何萬花筒作為輔助圖形。
- 確保標題與背景具有足夠對比。

### 11.3 Services Section

建議：

- 背景：XK Off White。
- Card：白色。
- Icon：XK Electric Blue。
- 標題：XK Midnight。
- 說明文字：XK Gray。

### 11.4 AI Solutions Section

建議：

- 使用深藍色或藍紫色背景。
- AI 相關元素使用 Violet。
- 輔助使用 Cyan。
- 使用白色文字。
- 保持內容簡潔。

### 11.5 Footer

建議：

- 背景：XK Midnight。
- 文字：XK White。
- 次要文字：`#CBD5E1`。
- 連結 Hover：XK Cyan。

## 12. 深色與淺色主題

官方網站初期以淺色主題為主要設計方向。

深色主題作為後續擴充功能。

### 12.1 Light Theme

| 項目 | 色彩 |
| --- | --- |
| Background | `#FFFFFF` |
| Foreground | `#101828` |
| Primary | `#2563EB` |
| Secondary | `#F8FAFC` |
| Muted | `#F8FAFC` |
| Border | `#E2E8F0` |

### 12.2 Dark Theme

| 項目 | 色彩 |
| --- | --- |
| Background | `#101828` |
| Foreground | `#FFFFFF` |
| Primary | `#60A5FA` |
| Secondary | `#172554` |
| Muted | `#1E293B` |
| Border | `#334155` |

### 12.3 主題設計原則

- 主要品牌色應維持一致。
- 深色模式應重新確認文字對比。
- 不可單純反轉所有顏色。
- Card、Border 及 Input 必須有明確區隔。
- Logo 應依背景切換對應版本。

## 13. 無障礙色彩規範

網站色彩應以 WCAG 2.1 AA 為基本檢查目標。

### 13.1 對比度要求

| 文字類型 | 最低對比度 |
| --- | --- |
| 一般文字 | 4.5:1 |
| 大型文字 | 3:1 |
| UI 元件及重要圖形 | 3:1 |

大型文字通常指至少 24px 一般字重，或約 18.66px 粗體。

### 13.2 注意事項

- 白色文字不應直接套用在所有品牌色上。
- 小尺寸文字應優先使用高對比配色。
- 按鈕的 Hover 與 Disabled 狀態必須清楚。
- 表單錯誤應同時顯示文字。
- 重要資訊不能只靠顏色區分。

所有實際使用的文字及背景組合，應以 WCAG 對比度工具逐一驗證。

## 14. 品牌色彩管理

### 14.1 色彩 Token 命名

統一使用以下命名原則：

```text
xk-midnight
xk-navy
xk-blue
xk-violet
xk-cyan

xk-white
xk-off-white
xk-light-gray
xk-gray
xk-dark-gray

xk-success
xk-warning
xk-error
xk-info
```

### 14.2 管理原則

- 所有品牌色彩集中管理。
- 避免在不同元件重複定義相同色碼。
- 品牌色彩變更必須同步更新文件。
- 不同產品可以增加輔助色彩。
- 不可任意更改核心品牌色彩。
- 保持網站及產品 UI 的視覺一致性。

### 14.3 未來產品應用

XK AI Business Assistant 可使用：

- Electric Blue 作為主要操作色。
- Violet 作為 AI 功能識別色。
- Cyan 作為知識連結及科技輔助色。

但仍應維持 Xplore Kaleidoscope 的核心品牌色彩系統。

## 15. 品牌色彩驗收標準

- 確認主要品牌色彩。
- 確認中性色彩。
- 建立 Blue 色階。
- 建立 Violet 色階。
- 建立 Cyan 色階。
- 定義品牌漸層。
- 定義 UI 語意色彩。
- 建立 CSS Variables。
- 整合 Tailwind CSS。
- 整合 `shadcn/ui`。
- 完成淺色主題設定。
- 規劃深色主題。
- 驗證 WCAG 色彩對比。
- 將文件提交至 GitHub。

## 16. 後續工作

完成品牌色彩系統後，接續建立：

- `typography.md`：字體與排版規範。
- `website-sitemap.md`：官方網站資訊架構。
- `homepage-copywriting.md`：首頁文案。
- `domain-hosting.md`：網域與主機部署規劃。
- `website-architecture.md`：Next.js 官網技術架構。

完成上述文件後，即可開始進行 Next.js 官網初版開發。

## 17. 結論

Xplore Kaleidoscope 以深藍色作為品牌基礎，搭配電光藍、紫色及青色，建立具有專業性、科技感及創新精神的視覺識別系統。

本色彩規範不只應用於品牌 Logo 與官方網站，也將成為未來企業系統、AI Business Assistant 及 SaaS 產品的共同設計基礎。

透過統一的 CSS Variables、Tailwind CSS 及 `shadcn/ui` 設計 Token，讓品牌識別能夠真正落實於軟體開發流程。

Xplore Kaleidoscope

Explore Possibilities. Create Digital Value.
