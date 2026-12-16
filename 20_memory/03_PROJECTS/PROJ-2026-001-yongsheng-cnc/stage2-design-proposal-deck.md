---
id: XKS-2026-0001-DECK
kind: document
title: 永盛精密合成測試案｜視覺提案簡報（S2-1，追溯補齊）
project_id: PROJ-2026-001-yongsheng-cnc
task_id: XKS-2026-0001
stage: Stage 2
department: DESIGN
template: 11_templates/stage2-design-mandatory-proposal-deck-template.md
status: draft
synthetic_test_case: true
external_send: forbidden
backfill: XS-90（2026-12-12 追溯補齊）
visibility: internal
---

# 視覺提案簡報 — 永盛精密工業官網全面改版（DESIGN Stage 2）

> ⚠️ **合成測試案例，嚴禁對外寄送**｜`status: draft`｜【草稿待董事長核准後執行】
> - **適用角色**：`DESIGN_AGENT`（覆核：`策衡 Marcus｜XK SYSTEM 總經理`；對外寄出前須經董事長核准——本案為合成案，永不對外寄送）
> - **合規紅線**：未經核准不得揭露客戶名稱、不得對外寄出、不得承諾報價或交期；零憑證、零個資、零華威／遠雄資料。
> - **追溯補齊（XS-90）**：整理自 `stage3-design-and-api-spec.md` 第一節（Stage 3A 已定視覺規格）、`client-proposal-plan-b-draft.md`、`stage1-audit-and-prd-draft.md`；無資料處標 `[待填]`。

---

## 1. 封面與專案願景
- **專案名稱**：永盛精密工業官網全面改版（`PROJ-2026-001-yongsheng-cnc`／`XKS-2026-0001`）
- **客戶名稱**：永盛精密工業有限公司（合成）
- **提案日期**：2026-12-12（追溯補齊；Asia/Taipei）｜**提案單位**：XK SYSTEM（Xplore Kaleidoscope）
- **核心商業目標**：以「精密、可靠、可驗證」的形象與清楚的詢價動線，提升歐美採購的信任與外銷詢價轉換。

---

## 2. 現況官網痛點診斷（引用《官網健檢報告》，**推估非實測**）
- **健檢總分**：約 16–39 / 100（口述推估，待實測；見 `stage1-website-audit-report.md`）
- **核心流失痛點**：
  - **行動裝置（RWD）**：手機版嚴重破版；缺少一鍵詢價入口。
  - **載入速度與技術債**：約 8 年舊架構；實際載入時間**未測**。
  - **SEO 與信任感**：無 HTTPS、無英文頁；Meta／結構化標題狀況**未知**。
  - **商業影響**：歐美採購首屏即疑慮、英文關鍵字無法收錄、詢價路徑長且不可追蹤，導致外銷詢價流失。

---

## 3. 全新網站架構與動線藍圖
~~~mermaid
flowchart TD
    Home["首頁 /zh-TW、/en（Hero＋一鍵瀏覽產品）"] --> About["關於／品質認證"]
    Home --> Products["產品列表（分類＋規格篩選）"]
    Home --> Contact["聯絡頁"]
    Products --> Detail["產品詳情（規格表）"] --> Cart["加入詢價車"]
    Cart --> Rfq["詢價車與 RFQ 表單"]
    Rfq --> Lead(["送出詢價 ➔ 收到成功回應才顯示完成頁 ➔ 業務跟進"])
~~~
- **動線優化重點**：產品詳情頁即可「加入詢價車」（每畫面僅一個主 CTA），詢價車跨頁保留品項（`sessionStorage`，僅存品項與數量、零個資），一次送出多品項，縮短瀏覽到送出詢價的步驟；手機端提供右下浮動詢價車按鈕。

---

## 4. 視覺風格提案（Moodboard & 首頁概念圖）
- **色彩配置（Stage 3A 已定 design tokens）**：主色 `#0B2545`（navy-900）／次深藍 `#13315C`／輔色（淺金屬灰）`#F2F4F7`、邊框 `#C5CCD6`／強調色（CTA 亮橘）`#FF7A00`（Hover `#E86A00`）／背景色 `#F2F4F7`／內文 `#1F2933`。CTA 為亮橘底＋深藍字（白字在橘底對比不足，禁用）。客戶站為客戶自有品牌，**不套用 XK 自家色票**；客戶 Logo、品牌色以客戶提供為準（`[待客戶確認]`）。
- **字體規範**：中文 Noto Sans TC（400／500／700）／英數 Inter（400／500／700）；技術單位（mm、μm、HRC）一律以英文字體顯示。
- **對比度**：目標 WCAG 2.1 AA，須於 GATE 1／2 以工具實測，不以目測。
- **RWD 斷點**：基準 375／768／1280（與 XK 標準 375／768／1440 之差異：本案前台容器最大寬 1280px，`[待董事長／ARCHITECT 確認是否須對齊 1440]`）。
- **首頁 Hero 視覺概念**：深藍底＋加工能力一句話 H1＋主 CTA「瀏覽產品 / Browse Products」＋次 CTA「索取型錄 / Catalog」；其後依序為信任列、加工能力三格、產品分類入口、精選產品、詢價流程三步、底部報價 CTA（詳見 `stage3-design-and-api-spec.md` `1.5 線框）。**概念示意圖：尚未生成／`[待填]`**（演練期以佔位圖）。
- **AI 視覺生圖提示詞規範（強制）**：提示詞必須註明「無文字浮水印（no text, no watermark）、高解析商業攝影質感、符合台灣製造業真實廠房與精密儀器調性」。
  - **預定 Prompt（尚未執行生圖，未產生費用）**：`Wide hero photo of a modern Taiwanese CNC machining shop floor, five-axis machine cutting a precision metal part, deep navy and steel-gray tones with a subtle orange accent, clean industrial lighting, no text, no watermark, high-resolution commercial photography quality, realistic Taiwan manufacturing factory and precision instruments`

---

## 5. 技術優勢與資安保障
- **現代化前後端架構**：官網 Next.js（App Router，SEO／SSR）＋ Spring Boot API 動態取資料（上架即時生效，非純靜態匯出）＋獨立 React／Vite 精簡後台；後端標準 Java 21 + Spring Boot 4.2.x 與 PostgreSQL（版本以實際 `pom.xml` 為準，`[待 ARCHITECT 確認]`）。
- **效能與搜尋優化**：全站 RWD、圖片最佳化、語意化 SEO（hreflang、Metadata、JSON-LD、sitemap）。
- **資安與合規**：全站 HTTPS、後端逐請求權限驗證（零信任）、輸入防禦、隱私權政策與 Cookie 同意機制。

---

## 6. 標準開發時程與服務方案
| 階段 | 核心交付物 | 預估時程 |
| :--- | :--- | :--- |
| Stage 1 需求凍結 | 深化 6+3、官網健檢、PRD（草案，未凍結） | 草案已完成（凍結：`[待填]`） |
| Stage 2 提案報價簽約 | 視覺提案簡報、報價單與合約草稿 | 草稿已備（合成案不簽署） |
| Stage 3 架構與設計 | 設計規格與 API 契約（3A）、前端 MVP（3B）、獨立 QA | 3A 完成；3B 前端 MVP 已合入專案倉 `dev`（PR #1），獨立 QA 結論 CONDITIONAL_PASS |
| Stage 4–5 開發與 UAT | 後台與 Spring Boot API、整合測試、UAT | 示例 2027-02 至 2027-03 中旬 |
| Stage 6 上線交付 | 上線、操作手冊與售後維運 | 示例 2027-03 下旬（須董事長核准） |

- **服務方案與報價金額（粗估區間，非正式報價）**：方案 A（基礎雙語＋精簡後台）NT$ 98,000–147,000；**方案 B（建議，含詢價車）NT$ 141,000–214,000**（稅別待確認）— **【草稿待董事長核准後執行】**；實際金額依 OPS 正式報價單及合約為準，報價有效期 14 天；請款 50／40／10。

---

## 7. 交付與核准前檢核
- [x] 已對齊 Stage 1 PRD 草案與官網健檢（推估）數據。
- [x] 報價金額欄位已標註「【草稿待董事長核准後執行】」。
- [x] 生圖提示詞已含「無文字浮水印、高解析商業攝影質感」規範。
- [x] 尚未對外寄出；合成測試案例，嚴禁對外寄送。
- [ ] 概念示意圖／Moodboard 待產出（`[待填]`）；客戶品牌色確認（`[待客戶確認]`）。
