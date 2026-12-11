# Stage 3A 設計規格與 API 契約 — 永盛精密工業官網（方案 B 前台）

> 【合成測試演練】【內部草稿｜不含報價／內部數據】【尚未交付 Codex、尚未建立專案 Repo】

- **工單／專案**：`XKS-2026-0001` ／ `PROJ-2026-001-yongsheng-cnc`
- **撰寫視角**：`DESIGN_AGENT`（第一、二節）＋ `ARCHITECT_AGENT`（第三至五節）；GM 審。`FRONTEND_AGENT` 角色檔不存在（`02_ORGANIZATION/prompts/` 僅有 `DESIGNER_AGENT.md`、`ARCHITECT_AGENT.md` 等）→ 前端實作由 Codex 擔任，並**不新增編制**。
- **版本／日期**：v0.1｜2026-12-11（Asia/Taipei）｜階段：Stage 3A（規格凍結前草案，待董事長確認後進 3B）
- **規範依據**：`XK-DOC-0045`（架構）、`XK-DOC-0040`（API 契約）、`XK-DOC-0046 v1.11`（分支與合併）、`XK-DOC-0023` 方案 B（憑證不入庫）、`XK-DOC-0049`（Repo 命名）。
- **架構定案（董事長 2026-12-11）**：官網產品資料由 Spring Boot API 動態取得，後台上架即時生效，不採純靜態匯出。
- **範圍**：本文件涵蓋前台（Next.js）與 API 契約；後台（React + Vite）與 Spring Boot 實作屬 Stage 4，這裡只列端點契約。

---

## 一、 視覺與品牌方向（台中 CNC 精密工業・外銷風格）

> 設計目標：傳達「精密、可靠、可驗證」的製造業形象；以規格與認證建立歐美採購信任；CTA 永遠指向「加入詢價車」。客戶站為客戶自有品牌，**不套用 XK 自家品牌色票**（`XK-DOC-0034/0035/0037` 適用於 XK 自有網站）；客戶 Logo 與認證圖由客戶提供，演練期以佔位圖替代。

### 1.1 色彩系統（Tailwind design tokens）

| Token | 色碼 | 用途 |
| :-- | :-: | :-- |
| `navy-900` | `#0B2545` | 主色：Header、Footer、主標題、深色區塊 |
| `navy-700` | `#13315C` | 次深藍：Hover、次要區塊 |
| `steel-100` | `#F2F4F7` | 淺金屬灰：頁面分區背景 |
| `steel-300` | `#C5CCD6` | 邊框、分隔線 |
| `steel-600` | `#5B6674` | 次要文字 |
| `steel-900` | `#1F2933` | 內文文字 |
| `accent-500` | `#FF7A00` | **CTA 亮橘**（加入詢價車、送出詢價） |
| `accent-600` | `#E86A00` | CTA Hover |
| `success` / `danger` | `#1F8A4C` / `#C0392B` | 成功與錯誤狀態 |

- **使用規則**：CTA 按鈕為「亮橘底＋深藍字」（白字在橘底對比不足，禁用）；每個畫面僅一個主 CTA。
- **對比度**：目標 WCAG 2.1 AA（內文 ≥ 4.5:1）；色碼組合須於 GATE 1／GATE 2 以工具實測，不以目測。焦點環：2px `accent-500` ＋ offset。

### 1.2 字體

| 語系 | 字體 | 載入 |
| :-- | :-- | :-- |
| 繁中 | Noto Sans TC（400／500／700） | `next/font`，依 `lang` 切換 font-family |
| 英文 | Inter（400／500／700） | `next/font`，subset latin |

- 字級：內文 16px／行高 1.6；H1 36→44px、H2 28→32px（手機→桌機）；規格表數字使用 `tabular-nums`。
- 技術參數與單位（mm、μm、HRC）一律以英文字體顯示，繁中頁亦同。

### 1.3 RWD 斷點與版面

| 斷點 | 寬度 | 設計基準 | 版面 |
| :-- | :-: | :-- | :-- |
| 預設（手機） | < 640 | 375 | 單欄；篩選改抽屜；浮動詢價按鈕 |
| `sm` | ≥ 640 | — | 產品卡 2 欄 |
| `md` | ≥ 768 | 768 | 產品卡 2–3 欄；Header 展開選單 |
| `lg` | ≥ 1024 | — | 產品列表左側篩選欄＋右側 3 欄 |
| `xl` | ≥ 1280 | 1280 | 容器最大寬 1280px；產品卡 4 欄（首頁精選） |

- 手機優先（Mobile-first）；觸控目標 ≥ 44×44px；圖片使用 `next/image`（寬高比固定，避免位移 CLS）。

### 1.4 路由與語系（雙語）

| 路由 | 說明 |
| :-- | :-- |
| `/` | 依 `Accept-Language` 導向 `/zh-TW` 或 `/en`（middleware；預設 `en`） |
| `/{lang}` | 首頁（`lang` ∈ `zh-TW`、`en`） |
| `/{lang}/products` | 產品列表＋篩選（`?category=&material=&keyword=&page=`） |
| `/{lang}/products/{slug}` | 產品詳情（`slug` 為**語系中立**，兩語共用） |
| `/{lang}/rfq` | 詢價車＋RFQ 表單 |
| `/{lang}/rfq/thank-you` | 送出完成頁（僅於收到成功回應後導向） |
| `/{lang}/about`、`/{lang}/quality`、`/{lang}/contact`、`/{lang}/privacy` | 靜態內容頁（演練以合成內容） |

- **hreflang**：每頁輸出 `zh-TW`、`en`、`x-default`（指向 `/en`）三組 alternates；`canonical` 指向自身語系；語系切換器保留所在頁與合法查詢參數。
- 列表頁 `keyword` 搜尋結果頁 `noindex`；分頁頁 `canonical` 指向自身頁。

### 1.5 線框規格（文字版）

**全站 Header／Footer**

~~~text
[Logo]  產品 Products | 關於 About | 品質 Quality | 聯絡 Contact   [繁中|EN]  [詢價車(n)]
...（內容區）...
Footer：公司簡介 ｜ 隱私權政策 ｜ 型錄 PDF 下載 ｜ © 合成測試資料
~~~

**首頁（/zh-TW、/en）**

~~~text
1 Hero：深藍底＋加工能力一句話（H1）｜主 CTA「瀏覽產品 / Browse Products」｜次 CTA「索取型錄 / Catalog」
2 信任列：認證標章 ×4（佔位）｜成立年數｜外銷地區（合成文案）
3 加工能力三格：車銑複合 / 五軸 / 精密檢測（圖示＋一行說明）
4 產品分類入口：分類卡 ×4（圖＋名稱＋「查看 / View」）
5 精選產品：產品卡 ×4（圖、名稱、材質標籤、「加入詢價車」）
6 詢價流程三步：選產品 → 送詢價 → 業務回覆
7 底部 CTA 帶：「取得報價 / Request a Quote」→ /rfq
手機：各區塊單欄堆疊；右下浮動「詢價車」圓鈕（顯示數量）
~~~

**產品列表頁（/products）**

~~~text
麵包屑：首頁 > 產品
標題 H1 ＋ 結果數
桌機：[左 篩選欄] 分類(單選) / 材質(多選) / 關鍵字    [右 產品卡 3 欄 + 分頁]
手機：[篩選] 按鈕 → 底部抽屜；已選條件以標籤列顯示，可逐一移除
產品卡：縮圖(固定比例)｜名稱｜摘要(2行截斷)｜材質標籤｜[加入詢價車]
空狀態：「找不到符合條件的產品」＋[清除篩選]；錯誤狀態：友善訊息＋[重試]
~~~

**產品詳情頁（/products/{slug}）**

~~~text
麵包屑：首頁 > 產品 > 分類 > 名稱
左：圖片輪播（主圖＋縮圖，含 alt）｜右：名稱 H1、摘要、材質標籤、數量輸入、[加入詢價車](主 CTA)、[下載型錄 PDF]
下：規格表（名稱／數值／單位）｜詳細說明｜相關產品 ×4
手機：圖在上、資訊在下；底部固定列「加入詢價車」
~~~

**詢價車＋RFQ 表單（/rfq）**

~~~text
左(桌機)/上(手機)：詢價車清單 — 縮圖｜名稱｜數量(+/-)｜備註(選填)｜移除；空車→引導回產品頁
右/下：聯絡表單 — 姓名*｜公司*｜Email*｜電話｜國家／地區*｜留言｜隱私權同意*｜[送出詢價](主 CTA)
送出中：按鈕 disabled＋進度提示；失敗：保留所有輸入，欄位級錯誤＋頂部錯誤訊息；成功才導向 /rfq/thank-you
~~~

---

## 二、 資料契約總則（對齊 `XK-DOC-0040`）

- 路徑前綴 `/api/v1`；全小寫名詞複數、連字號分隔、無動詞；JSON 與 Query 一律 camelCase。
- 所有回應（成功與失敗）皆為四欄位：`code`（成功 `"0000"`）、`message`（可顯示的繁體中文）、`data`、`timestamp`（`+08:00` ISO 8601）。
- 分頁沿用標準：Query `page`（預設 1）、`pageSize`（預設 15，建議 10–100）、`sort`、`order`；回應 `data` 含 `items、total、page、pageSize、totalPages、hasNext、hasPrevious`。
- 錯誤碼：`E0400` 驗證失敗（400）、`E0404` 找不到（404）、`E0429` 請求過於頻繁（429，屬 `E04xx` 通用請求錯誤）、`E1xxx` 領域規則（`E1001` 詢價品項超過上限，422）、`E05xx` 伺服器錯誤（500，不外洩細節）。
- **與交辦原文的差異（以現行 confirmed 規範為準，請董事長知悉）**：
  1. 分頁參數用 `pageSize`（交辦寫 `size`）→ 依 `XK-DOC-0040 §2.1`。
  2. 詢價送出端點用 `POST /api/v1/public/rfqs`（交辦寫 `/rfq`）→ 依 `XK-DOC-0040 §1.1` 名詞複數規範。
  3. 公開列表 `GET` 的「篩選條件」為 4 個（`lang`、`category`、`material`、`keyword`），≤ 5；分頁／排序參數依標準另計。無個資、無敏感條件，故不改用 `POST …/inquiry`（亦利於快取與 SEO）。
- **EN 介面訊息**：`message` 僅有繁體中文；英文介面依 `code` 對應本地 i18n 字典顯示英文訊息，未對應者顯示通用英文訊息。

---

## 三、 公開前台 API 契約（Stage 3B 以 Mock 實作，Stage 4 由 Spring Boot 實作）

### 3.1 `GET /api/v1/public/categories`

- Query：`lang`（`zh-TW`｜`en`，預設 `zh-TW`）
- 回應 `data`：

~~~json
{
  "items": [
    { "id": 1, "slug": "turning-parts", "name": "車削零件", "parentId": null, "sortOrder": 10, "productCount": 6 }
  ]
}
~~~

### 3.2 `GET /api/v1/public/products`

| Query | 型別 | 說明 |
| :-- | :-- | :-- |
| `lang` | string | `zh-TW`｜`en`，預設 `zh-TW`；僅回傳有該語系內容的已上架產品 |
| `category` | string | 分類 `slug` |
| `material` | string | 材質代碼，可重複傳值或以逗號分隔（如 `al6061,sus304`） |
| `keyword` | string | 名稱／摘要關鍵字，長度 ≤ 50，後端轉義 |
| `page`／`pageSize`／`sort`／`order` | — | 標準分頁；`sort` 僅允許 `sortOrder`｜`name`｜`updatedAt`，預設 `sortOrder asc` |

- 回應 `data`（標準分頁＋`facets` 擴充，供篩選欄顯示選項與數量）：

~~~json
{
  "items": [
    {
      "id": 101, "slug": "precision-shaft-a01", "name": "精密傳動軸 A01",
      "summary": "SUS304，公差 ±0.01 mm", "categorySlug": "turning-parts", "categoryName": "車削零件",
      "materials": [{ "code": "sus304", "label": "SUS304" }],
      "thumbnailUrl": "/mock/products/a01-thumb.jpg", "thumbnailAlt": "精密傳動軸 A01"
    }
  ],
  "total": 12, "page": 1, "pageSize": 15, "totalPages": 1, "hasNext": false, "hasPrevious": false,
  "facets": { "materials": [{ "code": "sus304", "label": "SUS304", "count": 5 }] }
}
~~~

### 3.3 `GET /api/v1/public/products/{slug}`

- Query：`lang`。找不到或未上架 → HTTP 404、`E0404`、`message`：「找不到此產品，請返回產品列表重新選擇」。
- 回應 `data`：

~~~json
{
  "id": 101, "slug": "precision-shaft-a01", "name": "精密傳動軸 A01", "summary": "…",
  "description": "純文字／受限 Markdown（後端淨化，前端不使用 dangerouslySetInnerHTML）",
  "category": { "slug": "turning-parts", "name": "車削零件" },
  "materials": [{ "code": "sus304", "label": "SUS304" }],
  "specs": [{ "key": "tolerance", "label": "公差", "value": "±0.01", "unit": "mm" }],
  "images": [{ "url": "/mock/products/a01-1.jpg", "alt": "…", "width": 1200, "height": 900 }],
  "catalogPdfUrl": null,
  "relatedProducts": [{ "slug": "…", "name": "…", "thumbnailUrl": "…", "thumbnailAlt": "…" }],
  "seo": { "title": "…", "description": "…", "ogImageUrl": "…" },
  "availableLangs": ["zh-TW", "en"],
  "updatedAt": "2026-12-11T17:30:00+08:00"
}
~~~

### 3.4 `POST /api/v1/public/rfqs`（詢價車送出）

- Request Body：

~~~json
{
  "lang": "en",
  "contactName": "Sample Buyer",
  "company": "Sample Co.",
  "email": "buyer@example.com",
  "phone": "",
  "country": "US",
  "message": "",
  "items": [{ "slug": "precision-shaft-a01", "quantity": 100, "note": "" }],
  "consent": true,
  "website": "",
  "formStartedAt": "2026-12-11T17:40:00+08:00"
}
~~~

| 欄位 | 規則 |
| :-- | :-- |
| `contactName`／`company` | 必填，≤ 100 字 |
| `email` | 必填，格式驗證 |
| `phone` | 選填，≤ 30 字，僅數字與 `+ - ( )` 與空白 |
| `country` | 必填，ISO 3166-1 alpha-2 |
| `message` | 選填，≤ 2000 字 |
| `items` | 1–20 項；`quantity` 為 1–1,000,000 的整數；`note` ≤ 200 字；`slug` 必須存在於已上架產品 |
| `consent` | 必須為 `true`（隱私權政策同意） |
| **防濫用** | `website`：蜜罐欄位（人類看不到，必須為空）；`formStartedAt`：表單開啟時間，後端拒絕送出間隔 < 3 秒；每 IP 限流（建議每 10 分鐘 5 次，超限 `E0429`）；`captchaToken` 為預留欄位，本階段不啟用，不放任何金鑰 |

- 成功（HTTP 200）`data`：`{ "rfqNo": "RFQ-MOCK-0001", "receivedAt": "…+08:00" }`。**前端僅在收到此成功回應後才顯示成功並導向完成頁。**
- 失敗：欄位驗證 → HTTP 400／`E0400`／`data` 為「欄位名→繁中錯誤訊息」Map；品項過多 → 422／`E1001`；限流 → 429／`E0429`；蜜罐或時間檢查不通過 → 400／`E0400`（通用訊息，不提示偵測規則）。
- **隱私**：Mock 實作**不持久化、不寄信、不在日誌輸出個人欄位**；正式實作的個資保存與保留期限依客戶隱私政策另案確認（待客戶確認清單新增 1 題）。

### 3.5 後台預留端點清單（Stage 4 實作；本階段只定契約，不實作）

> 原則：全部位於 `/api/v1/admin/**`，**後端對每個請求獨立驗證身分與權限**（零信任）；前端僅控制顯示。認證機制（JWT／Session）與沿用 `xk-base／xk-upms／xk-adm` 之裁切範圍由 Stage 4 的 `ARCHITECT_AGENT` 決定；登入憑證不入庫（`XK-DOC-0023` 方案 B）。

| 功能 | 方法與路徑 | 說明 |
| :-- | :-- | :-- |
| 登入 | `POST /api/v1/admin/sessions` | 建立登入狀態（避免動詞路徑） |
| 登出 | `DELETE /api/v1/admin/sessions/current` | — |
| 目前使用者 | `GET /api/v1/admin/profile` | 回傳角色／按鈕權限 |
| 產品 | `GET`／`POST /api/v1/admin/products`；`GET`／`PUT`／`DELETE /api/v1/admin/products/{id}` | 中英雙欄位；刪除為軟刪除 |
| 產品上下架 | `PATCH /api/v1/admin/products/{id}/status` | 上架即觸發第四節再驗證 |
| 產品圖片 | `POST /api/v1/admin/product-images` | multipart，限制格式／大小，伺服端重新編碼 |
| 分類 | `GET`／`POST /api/v1/admin/categories`；`GET`／`PUT`／`DELETE /api/v1/admin/categories/{id}` | 刪除前檢查是否仍有產品（`E1xxx`） |
| 詢價單 | `GET /api/v1/admin/rfqs`（分頁、依狀態與日期篩選）；`GET /api/v1/admin/rfqs/{id}`；`PATCH /api/v1/admin/rfqs/{id}`（狀態、內部備註） | 個資欄位僅授權角色可見 |
| 詢價單匯出 | `POST /api/v1/admin/rfq-exports` | 條件放 Body，避免個資入 URL |

---

## 四、 Next.js 資料流與快取策略

### 4.1 資料取得層

- `lib/api/` 單一封裝：`getCategories`、`getProducts`、`getProduct`、`postRfq`；統一解析四欄位封裝、型別守衛（TypeScript `strict`，禁用 `any`）。
- **Mock 模式**（`USE_MOCK_API=true`，Stage 3B 預設）：伺服端直接讀取合成 fixtures（至少 12 筆產品、4 個分類、2 語系），回傳與真實 API 同一封裝；同時於 `app/api/v1/public/**` 提供 Route Handlers 供瀏覽器端（RFQ 送出）呼叫。
- **真實模式**（`API_BASE_URL` 設定且 `USE_MOCK_API` 非 true）：伺服端直接 fetch `API_BASE_URL`；瀏覽器端以 `next.config` 的 `rewrites`（`beforeFiles`）將 `/api/v1/*` 轉發至後端（同源、免 CORS）。切換模式僅靠環境變數，不改程式碼。
- 逾時 8 秒（`AbortSignal.timeout`）；GET 失敗重試 1 次；POST 不自動重試（避免重複詢價）。

### 4.2 渲染與快取

| 頁面 | 策略 | 說明 |
| :-- | :-- | :-- |
| 首頁、靜態內容頁 | Server Component ＋ `revalidate: 300` | 精選產品與分類取自 API |
| 產品列表 | Server Component，依 `searchParams` 動態渲染；底層 fetch `revalidate: 60`＋tag `products`/`categories` | 篩選以 URL 驅動，可分享、可收錄 |
| 產品詳情 | Server Component ＋ ISR：`revalidate: 300`＋tag `product:{slug}`；不存在 → `notFound()` | 輸出 HTML 即含主要文案、Title、Description、OG（`XK-DOC-0045` 驗收重點） |
| 詢價車／RFQ 表單 | Client Component（僅互動元件使用 `'use client'`） | 見 4.4 |

- **後台上架即時生效**：Stage 4 後端於產品／分類異動後，伺服端呼叫 Next.js `POST /api/revalidate`，Header `x-revalidate-secret`（值由環境變數 `REVALIDATE_SECRET` 提供，**不入庫**），Body `{ "tags": ["products", "product:precision-shaft-a01"] }`，由 Route Handler 執行 `revalidateTag`。未收到通知時，時間型 `revalidate` 為保底（最長 5 分鐘內更新）。Mock 模式下此端點可存在但無實際效果。

### 4.3 空狀態與錯誤處理

| 情境 | 處理 |
| :-- | :-- |
| 列表無結果 | 友善空狀態＋「清除篩選」，保持 200，頁面 `noindex`（僅限 `keyword` 查詢） |
| 產品不存在 | `notFound()` → 自訂 404（雙語） |
| API 逾時／5xx | `error.tsx` 顯示雙語友善訊息＋「重試」，不洩漏技術細節 |
| 圖片載入失敗 | 佔位圖＋保留版面 |
| RFQ 失敗 | 保留全部輸入；欄位級錯誤對應 `data` Map；頂部顯示雙語訊息（依 `code` 對照字典） |
| 載入中 | 骨架屏（列表）與按鈕 loading 態 |

### 4.4 詢價車狀態

- Client 端 Context＋Reducer：加入（同 `slug` 合併數量）、調整（1–1,000,000）、移除、清空；上限 20 項。
- 僅將「slug／數量／備註」存入 `sessionStorage`（跨頁導覽與重新整理保留；**絕不儲存姓名、Email 等個人欄位**）。
- ⚠️ 與 `XK-DOC-0045 §2` 範例（「重新整理清空」）有差異：詢價車需跨頁，故採 sessionStorage 僅存品項。**待董事長確認視為採納／或改為純記憶體**（見派工單待確認事項）。
- 加入成功給予即時回饋（Header 數量徽章＋短暫提示，`aria-live`）。

### 4.5 SEO Metadata 與 JSON-LD

- 各頁 `generateMetadata`：`title`（雙語）、`description`、`alternates.canonical`、`alternates.languages`（hreflang）、Open Graph／Twitter Card。
- JSON-LD（Server 端輸出 `<script type="application/ld+json">`）：首頁 `Organization`＋`WebSite`；列表 `ItemList`＋`BreadcrumbList`；詳情 `Product`（**不含 price／offers**，本站為詢價制）＋`BreadcrumbList`。
- `app/sitemap.ts`（兩語系、含 alternates，資料取自 API）、`app/robots.ts`；站台網址由 `NEXT_PUBLIC_SITE_URL` 提供（演練使用保留網域 `https://example.com`，不使用任何真實網域）。
- GA4：僅在 `NEXT_PUBLIC_GA_ID` 有值且使用者同意 Cookie 後才載入；演練不設值。事件：`add_to_rfq_cart`、`rfq_submit_success`。

### 4.6 無障礙與效能（驗收基線）

- 語意化標籤、鍵盤可操作、表單 `label` 與錯誤 `aria-describedby`、影像 `alt`；WCAG 2.1 AA 為目標。
- 本機 Lighthouse（手機）：Performance／Accessibility／SEO 作為參考指標並附報告；不設為硬性通過門檻（待董事長確認是否轉為驗收條件）。

---

## 五、 GATE 1 規格自檢表（Stage 3A）

> 狀態：✅ 規格已對齊｜⚠️ 有差異或待確認｜⏳ 待後續階段驗證。自檢人 = 撰寫者，**非獨立審查**；GATE 2 獨立審查另行安排。

| # | 規範（來源） | 檢核項 | 狀態 | 說明 |
| :-: | :-- | :-- | :-: | :-- |
| 1 | `XK-DOC-0045` | 公開官網採 Next.js、與後台分離選型 | ✅ | 前台 Next.js；後台 React + Vite（Stage 4） |
| 2 | `XK-DOC-0045` | 輸出 HTML 含主要文案、Title、Description、OG | ✅ | Server Component＋`generateMetadata` |
| 3 | `XK-DOC-0045 §2` | 正式提交詢問僅在收到成功回應後顯示成功；失敗保留輸入 | ✅ | 見 3.4、4.3 |
| 4 | `XK-DOC-0045 §2` | 詢價草稿「重新整理清空」範例 | ⚠️ | 詢價車採 sessionStorage 僅存品項，待董事長確認 |
| 5 | `XK-DOC-0045` | 後端零信任：每次 API 獨立驗權限 | ✅ | 3.5 明訂；Stage 4 實作與測試 |
| 6 | `XK-DOC-0045` Pending | 軟體版本以目標 Repo 實測為準 | ⏳ | 3B 以 `package.json` 實測並記錄於 README |
| 7 | `XK-DOC-0040` | `/api/v1` 前綴、四欄位封裝、camelCase | ✅ | 第二、三節 |
| 8 | `XK-DOC-0040` | URL 名詞複數、無動詞、≤ 3 層 | ✅ | 採 `/rfqs`、`/sessions`、`/rfq-exports`（與交辦原文有差異，見第二節） |
| 9 | `XK-DOC-0040` | 分頁標準 `page/pageSize` | ⚠️ | 交辦寫 `size`，依現行規範改 `pageSize`，待知悉 |
| 10 | `XK-DOC-0040` | `message` 繁中、無 StackTrace | ✅ | EN 介面依 `code` 對照字典 |
| 11 | `XK-DOC-0040` | 個資不入 URL Query | ✅ | RFQ 用 POST Body；匯出用 POST |
| 12 | `XK-DOC-0040` | Actuator 僅開放 health／Flyway 不可變 | ⏳ | Stage 4 適用 |
| 13 | `XK-DOC-0046 v1.11` | feat 分支自 dev 切出；禁止直推 dev／main；標準 Merge Commit；禁 Squash／Rebase | ✅ | 已寫入派工單 |
| 14 | `XK-DOC-0046` | 產品庫 main 僅放文件，程式經 feat → dev | ✅ | 派工單明訂 |
| 15 | `XK-DOC-0023` 方案 B | 零明文憑證／Token／Key；環境變數＋佔位符 | ✅ | `REVALIDATE_SECRET` 等僅以環境變數與 `.env.example` 佔位符 |
| 16 | `XK-DOC-0023` | 零真實個資；僅合成資料 | ✅ | fixtures 與表單範例皆合成；Mock 不持久化 |
| 17 | 公司紅線 | 零華威／遠雄資料 | ✅ | 本規格與派工單皆無 |
| 18 | `XK-DOC-0049` | Repo 命名正則與禁用字 | ⚠️ | 交辦擬名 `xk-corp-yongsheng-cnc-demo` 含禁用保留字 `demo`；建議 `xk-corp-yongsheng-cnc`，待董事長裁示 |
| 19 | `XK-DOC-0047` | 測試、交付與發布（L0–L4） | ⏳ | 本階段未讀取全文，Codex 開工前須讀並對齊證據格式 |
| 20 | 品牌 `XK-DOC-0034/35/37` | 客戶站不套用 XK 自有品牌規範 | ✅ | 已於第一節聲明 |
| 21 | PRD | F1–F5、F7、F8 前台項目皆有規格；F6 後台屬 Stage 4 | ✅ | — |
| 22 | 無障礙 | WCAG 2.1 AA 目標、對比度實測 | ⏳ | 3B 以工具實測並附證據 |

**結論**：規格可進入 Stage 3B，但需董事長先確認 **#4（詢價車儲存方式）、#9（`pageSize`／`/rfqs` 命名差異）、#18（Repo 名稱）**，並核准建立測試倉與交辦 Codex。
