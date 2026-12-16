---
id: XK-TPL-DESIGN-STAGE3-UIUX
kind: template
title: Stage 3 設計部必做產出：UI/UX 設計系統與頁面線框規格模板
department: DESIGN (DESIGN_AGENT)
stage: Stage 3（系統架構與 UI/UX 設計）
mandatory: true
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
governing_docs:
  - XK-DEPT-003（DESIGN.md）
  - ui_ux_design_system.md（設計部技能切片）
  - XK-DEC-0009 R2（技術規格落點專案倉 docs/）
---

# UI/UX 設計系統與頁面線框規格書（Stage 3 設計部必做模板）

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

> **【Stage 3 必須製作（必做產出）】**
> - 本模板為 `DESIGN_AGENT` 於 Stage 3 必須製作之標準規格母版。
> - **R2 檔案落點規範**：填寫完成之專案實作規格書，必須放置於該專案獨立程式倉的 `docs/` 目錄下（總部庫 `xplore-kaleidoscope` 僅留索引，不雙頭維護）。
> - **工程可落地紅線**：所有設計必須符合 `Next.js + Tailwind CSS`（或該案架構定案之標準前端框架）可實作性，嚴禁脫離預算或難以維護的過度特效；未公開客戶名稱若需揭露須標註「須經該客戶同意」。
> - **交接出口**：完成後經 `GM` 對齊凍結版 PRD 審查（並配合 `SECURITY` 架構安檢），正式交付 `DEVELOPER` 切版實作，並作為 `QA` 視覺驗收基準。

---

## 專案基本資訊

- **專案名稱**：`[填入專案名稱]`
- **專案任務編號**：`XKS-YYYY-NNNN`
- **目標專案 Repo**：`xk2022/xk-<type>-<topic>`（已獲董事長確認）
- **對應凍結版 PRD 路徑**：`docs/prd.md`（或實際路徑）
- **主責設計師**：`DESIGN_AGENT`｜**更新日期**：`YYYY-MM-DD`

---

## 一、 設計系統規範（Design System）

### 1.1 品牌色彩系統（Color Palette & Tokens）

| 色票角色 | Token 名稱 | Hex 色碼 | Tailwind 對應建議 | 使用場景說明 |
| :--- | :--- | :--- | :--- | :--- |
| **品牌主色 (Primary)** | `--color-primary` | `#0F172A` | `slate-900` / 自訂 | 導覽列、主標題、品牌識別（傳產 B2B 建議工業深藍／科技灰） |
| **輔助色 (Secondary)** | `--color-secondary` | `#64748B` | `slate-500` | 次要資訊、圖示、金屬銀／灰調分隔 |
| **強調／行動呼籲色 (CTA)** | `--color-accent` | `#D97706` | `amber-600` | 立即詢價、加購、送出表單等高對比 CTA |
| **背景色 (Surface / Bg)** | `--color-bg` | `#FFFFFF` / `#F8FAFC` | `white` / `slate-50` | 頁面底色、卡片底色 |
| **語意色 (Success / Warn / Error)** | `--color-status-*` | `#16A34A` / `#EAB308` / `#DC2626` | `green-600` / `yellow-500` / `red-600` | 狀態提示、表單驗證錯誤訊息 |

### 1.2 字體與排版層級規範（Typography）

- **繁體中文字體**：`Noto Sans TC`（備援系統無襯線字體）
- **英文與數據字體**：`Inter` 或 `Roboto`
- **基本閱讀底線**：內文字級 **不得小於 `16px`**，行高 **`1.6`**，確保長輩與採購主管跨裝置閱讀無負擔。

| 層級 | 桌面字級 (`1440px`) | 手機字級 (`375px`) | 字重 (Weight) | 行高 (Line Height) | 使用位置 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **H1 主標** | `40px` (`text-4xl`) | `28px` (`text-2xl`) | `700` | `1.25` | Hero 主標題 |
| **H2 區塊標** | `30px` (`text-3xl`) | `24px` (`text-2xl`) | `700` | `1.3` | 各區塊主標題 |
| **H3 卡片標** | `20px` (`text-xl`) | `18px` (`text-lg`) | `600` | `1.4` | 卡片／子區塊標題 |
| **Body 內文** | `16px` (`text-base`) | `16px` (`text-base`) | `400` | `1.6` | 一般段落與說明文字 |
| **Caption 輔助** | `14px` (`text-sm`) | `14px` (`text-sm`) | `400` | `1.5` | 備註、標籤、表單錯誤提示 |

### 1.3 核心元件規範與互動狀態（Components & States）

| 元件名稱 | 尺寸與圓角 | Default | Hover | Focus | Disabled / Error |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **主要按鈕 (Primary CTA)** | 高度 `>=44px`、`rounded-lg` | 實心強調色＋白字 | 亮度加深 10% | `ring-2 ring-offset-2` | 降低透明度 50%、`cursor-not-allowed` |
| **次要按鈕 (Secondary)** | 高度 `>=44px`、`rounded-lg` | 邊框主色＋白底 | 淺灰底色 | `ring-2 ring-offset-2` | 灰框灰字不可點 |
| **表單輸入框 (Input / Select)** | 高度 `>=44px`、`rounded-md` | `border-slate-300` | `border-slate-400` | `border-primary ring-1` | `Error`: `border-red-600`＋下方紅字錯誤提示 |
| **卡片元件 (Card)** | `rounded-xl`、`p-6` | 白底＋細框／微陰影 | 微浮起陰影 | 鍵盤可聚焦外框 | N/A |
| **導覽列與頁尾 (Nav / Footer)** | 固定高度／安全邊距 | 清晰層級 | 主色高亮 | 鍵盤 Tab 可達 | 當前頁面 Active 標示 |

---

## 二、 頁面線框規格（RWD Wireframes & Conversion UX）

### 2.1 三大斷點排版網格（Grid & Breakpoints）

| 裝置斷點 | 寬度基準 | 欄位數 (Columns) | 欄距 (Gutter) | 邊距 (Margin) | 轉換動線配置（Conversion UX） |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **手機版 (Mobile)** | **`375px`** | 4 欄 | `16px` | `16px` | 底部固定「一鍵撥號 ＋ 官方 LINE ＋ 快速詢價」三合一浮動導覽列（須預留安全邊距避免遮擋頁尾） |
| **平板版 (Tablet)** | **`768px`** | 8 欄 | `24px` | `24px` | 兩欄卡片並排、漢堡或精簡導覽列 |
| **桌面版 (Desktop)** | **`1440px`** | 12 欄（容器 max `1280px`） | `24px` | 自動置中 | 右上角固定顯示「立即詢價 / 聯絡我們」高對比 CTA 按鈕 |

### 2.2 核心頁面清單與線框區塊規格

| 頁面編號 | 頁面名稱與路由 | 對應 PRD 編號 | 核心區塊由上而下結構 | 關鍵互動與轉換動作 |
| :--- | :--- | :--- | :--- | :--- |
| **P-01** | 首頁 (`/`) | `[PRD-01]` | 導覽列 → Hero 視覺與主 CTA → 核心優勢／產品精選 → 信任背書 → 詢價引導 → 頁尾 | 點擊主 CTA 導向表單／商品頁 |
| **P-02** | `[列表頁 / 服務頁]` | `[PRD-02]` | 麵包屑 → 分類篩選列 → 響應式卡片網格 → 分頁 | 分類篩選、點擊進入詳情 |
| **P-03** | `[詳情頁 / 結帳或詢價頁]` | `[PRD-03]` | 圖片展示 → 規格與價格／按鈕 → 說明分頁 → 表單（含個資法勾選框） | 送出驗證、Loading 與成功／錯誤回饋 |
| **P-04** | `[後台管理頁面（如有）]` | `[PRD-04]` | 側邊選單 → 狀態篩選＋搜尋列 → 資料表格 → 編輯抽屜／彈窗 | 權限按鈕顯示、操作二次確認 |

### 2.3 頁面線框示意（ASCII / Mermaid / 連結）

- `[貼上各關鍵頁面線框結構或 Figma / 視覺參考檔案連結]`

---

## 三、 Stage 3 設計部交付檢核（交 `GM` 審查與 `DEVELOPER`／`QA` 交接）

- [ ] 設計系統已完整定義色彩代碼、字體層級（內文 `>=16px`、行高 `1.6`）與核心元件狀態（`Hover / Focus / Error`）。
- [ ] 已完整定義 `375px`、`768px`、`1440px` 三大斷點排版網格與轉換動線（含手機底部浮動列安全邊距）。
- [ ] 所有頁面線框與欄位均對齊凍結版 PRD，無擅自增刪功能範圍。
- [ ] 所有設計元件皆符合 `Next.js + Tailwind CSS`（或本案定案技術棧）標準實作邏輯。
- [ ] 凡涉及表單頁面皆已預留《隱私權保護政策與個資蒐集告知聲明》勾選框位置。
- [ ] **總經理 `策衡 Marcus｜XK SYSTEM 總經理` 對齊凍結版 PRD 審查狀態**：`[待審 / PASS / 退回修正]`
