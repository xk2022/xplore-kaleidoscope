---
id: XK-DOC-0035
kind: document
title: 品牌色票與介面用途
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "2.0"
source: "doc/99_archive/03_brand/color-palette.md"
decision: "2026-11-26.md"
visibility: public
indexable: true
---

# 品牌色票與介面用途

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

[原始文件](../doc/99_archive/03_brand/color-palette.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/03_brand/%E5%93%81%E7%89%8C%E8%89%B2%E7%A5%A8%E8%88%87%E4%BB%8B%E9%9D%A2%E7%94%A8%E9%80%94.md)

> **AI 色彩選用規則**：
>
> 1. **禁止自創色碼**：所有前端 CSS／Tailwind 設定與文件設計，**必須嚴格使用下表定義之 HEX 色碼**，嚴禁自行調配未定義的近似色。
> 2. **母品牌 vs. 既有介面分流**：品牌識別、提案封面、高端深色版面優先使用「Logo V2.0 母品牌色彩」；既有網站與功能型介面沿用「既有介面色票」，確保文字與背景對比度符合無障礙閱讀標準（禁止將未測試過對比度的顏色直接疊加）。

## Logo V2.0 母品牌色彩

| 使用角色 | 色名                        | HEX       |
| -------- | --------------------------- | --------- |
| 背景     | XK Obsidian Black／曜石黑   | `#0C1017` |
| X 與字標 | XK Champagne Gold／香檳金   | `#C5A46D` |
| K        | XK Exploration Blue／探索藍 | `#3977A8` |

依 [Logo 母稿](logo-guidelines.md) 使用。以下既有介面色票仍供原網站與產品使用。

## 既有介面色票

| 使用角色   | 色名                | HEX                  | 適用情境               |
| ---------- | ------------------- | -------------------- | ---------------------- |
| 深色背景   | XK Midnight         | `#101828`            | 深色首屏、頁尾         |
| 品牌底色   | XK Navy             | `#172554`            | 公司提案封面、品牌區塊 |
| 主要互動   | XK Electric Blue    | `#2563EB`            | 主按鈕、可點連結       |
| 創新主題   | XK Violet           | `#7C3AED`            | AI 主題與重點圖形      |
| 科技輔色   | XK Cyan             | `#06B6D4`            | 圖表、局部裝飾         |
| 內容背景   | XK White／Off White | `#FFFFFF`／`#F8FAFC` | 主內容與次要區塊       |
| 本文與說明 | XK Dark Gray／Gray  | `#334155`／`#64748B` | 一般內文與輔助文字     |
| 分隔與邊框 | XK Light Gray       | `#E2E8F0`            | 分隔線、卡片邊框       |

淺色內容區可用白底與深灰內文；深色頁尾可用 Midnight 背景、白色文字及反白 Logo。交付時逐一檢查文字、按鈕與焦點在實際底色上的對比，成功或錯誤訊息也要用文字說明。完整色階、漸層、語意色與 CSS 變數見原稿。

## 歷史依據（僅供溯源，勿直接引用）

- [Week 02 原始規範](../doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-02/03_color-palette.md)
