# Next.js 前端架構

> **狀態：已封存**｜僅供溯源，不作現行規範。

## 官網與應用程式

| 對象 | 技術與邊界 | 發布 |
| --- | --- | --- |
| XK 公司官網 | 品牌、服務、解決方案、作品與聯絡資訊。沿用現有設計系統，靜態頁面可獨立瀏覽 | [官網儲存庫](https://github.com/xk2022/xk-website)以 GitHub Actions 建置、靜態匯出。階段一發布至 GitHub Pages；正式上線改用 Vercel（實際部署 TODO Pending，見[決議第 1 節](../../decisions/2026-11-20.md)） |
| XK AI Business Assistant | 上傳文件、提問、檢視原文引用。瀏覽器只連產品 API，模型與資料庫憑證由後端管理 | 產品前端獨立建置；正式平台與網域 TODO Pending（Vercel 為方向） |

官網原始碼的規劃路徑為 `frontend/website/`。xk-website 目前以 repo 根目錄為專案根（`package.json`、`src/` 在根目錄），是否搬移為 TODO Pending（[決議第 10 節](../../decisions/2026-11-20.md)）。下表路徑相對於前端專案根目錄。

## 路由與元件

使用 Next.js App Router、React、TypeScript、Tailwind CSS、shadcn/ui 與 Lucide。頁面以 Server Component 組合內容，表單、上傳、鍵盤互動及需要瀏覽器狀態的元件使用 Client Component。以元件或 URL 保存局部狀態，有跨頁共享需求時再引入集中管理。

| 位置（相對於前端根目錄） | 用途 |
| --- | --- |
| `src/app/` | 路由、layout、metadata、錯誤與載入畫面 |
| `src/components/ui/`、`layout/`、`sections/` | 基礎元件、頁面框架與內容區段，沿用品牌色、字型、間距與焦點樣式 |
| `src/config/` | 品牌、導覽、聯絡方式與可公開的站台設定 |
| `src/lib/api/` | 產品 API client、端點、型別與錯誤轉換 |
| `public/` | 正式 Logo、favicon 與最佳化圖片 |

官網首頁依序說明品牌、服務、解決方案、技術、作品、合作流程與聯絡方式。聯絡入口應指向實際可用的管道；表單送出後依伺服器結果顯示成功或失敗。

## API 連線契約

`NEXT_PUBLIC_API_BASE_URL` 只填瀏覽器可連到的 origin，API 路徑完整包含一次 `/api/v1`。本機的產品前端與 API 分別使用 `http://localhost:3000`、`http://localhost:8080`。瀏覽器不使用 Compose 服務名稱。

```dotenv
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080
```

以下函式由產品 Client Component 呼叫。公開環境變數在前端建置時設定；切換環境應以該環境的 origin 重新建置。所有 JSON 回應使用統一格式 `{code, message, data, timestamp}`，成功為 `code === "0000"`（見[決議第 7 節](../../decisions/2026-11-20.md)）。

```typescript
type ApiResponse<T> = {
  code: string;
  message: string;
  data: T | null;
  timestamp: string;
};

type ApiStatus = { status: string };

export async function getApiStatus(): Promise<ApiStatus> {
  const origin = process.env.NEXT_PUBLIC_API_BASE_URL;
  if (!origin) throw new Error("缺少 API 位址");
  const response = await fetch(new URL("/api/v1/status", origin));
  const body: ApiResponse<ApiStatus> = await response.json();
  if (body.code !== "0000" || !body.data) throw new Error(body.message);
  return body.data;
}
```

頁面應呈現載入中、實際回應和連線錯誤。後端 CORS 明確允許產品前端的 origin；若未來使用跨域 Cookie，依登入方案另行設定 credentials、CSRF 與允許來源。金鑰、資料庫連線及私人模型設定只留在後端。

## 顯示品質與驗收

- 官網沿用繁體中文、各頁 title／description、canonical 與既有索引政策。靜態匯出須驗證子路徑的導覽、圖片與靜態資源。
- 採語意化標題、可見焦點、鍵盤操作及螢幕閱讀器可辨識的表單標籤；檢查手機與桌面無水平溢出。
- 縮減 Client Component 與大型相依套件，對非首屏資源分段載入，圖片提供尺寸與替代文字。
- 產品 CI 以 Node 24 執行 `npm ci`、lint、型別檢查與 production build。以瀏覽器開啟產品頁，確認網路面板送出 `GET /api/v1/status` 且畫面顯示回應中的 `data.status`；關閉 API 再試一次，畫面應顯示失敗。

後端契約見 [Spring Boot 架構](02_springboot-architecture.md)，環境與發布分工見[部署架構](04_deployment-architecture.md)。

## 品牌、SEO 與版面驗收

沿用[正式 Logo 03](../../../assets/brand/logo/)、品牌色與字型，從共用元件管理 Header／Footer 的圖示、比例及尺寸。以繁體中文為主要語言，檢查中文字型載入與系統備援。手機、平板、桌面至少覆蓋 375、768、1024、1440 px；檢查導覽、CTA、圖片比例、觸控欄位與鍵盤焦點。

公開頁面各自提供標題、描述、Open Graph 與 canonical。依發布模式輸出 sitemap 和 robots；結構化資料只使用可核實的品牌、服務與導覽內容。
