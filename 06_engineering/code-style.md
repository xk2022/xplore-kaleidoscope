---
id: XK-DOC-0065
kind: document
title: 前後端程式碼風格與命名規範
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.1"
related:
  - XK-DOC-0008
  - XK-DOC-0042
  - XK-DOC-0046
---

# 前後端程式碼風格與命名規範

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：技術公版以 [architecture.md](architecture.md) 為準，本檔不另定規則。

本文件定義探索萬象科技（XK SYSTEM）所有前端與後端專案之統一程式碼風格、命名慣例與自動化排版基準，以降低跨專案維護成本並減少無意義的 Git Diff 雜訊。

> **AI 程式碼撰寫最高紅線**：
>
> 1. **型別安全零妥協（TypeScript）**：嚴禁使用 `any` 型別（未知型別一律使用 `unknown` 搭配型別守衛），所有 API 契約與表單資料必須明確定義 `interface` 或 `type`。
> 2. **實體與契約隔離（Java / Spring Boot）**：**嚴禁將資料庫 `@Entity` 直接作為 Controller 的 API 回傳值**，所有輸入與輸出必須透過獨立 DTO / `record` 轉換。
> 3. **依賴注入規範**：Spring Bean 一律採用**建構子注入（Constructor Injection）**搭配 `private final`，嚴禁使用 `@Autowired` 欄位注入。
> 4. **本地格式化與單一目的**：release 驗收前必須通過 Lint 與格式化檢查；安全 WIP 保存不以全綠為前提；**嚴禁在業務修改 PR 中順手全域格式化無關檔案**（遵循 `XK-DOC-0046`）。

---

## 1. 跨專案通用基準（`.editorconfig`）

所有程式碼儲存庫根目錄必須配置 `.editorconfig`，統一編碼與換行格式（UTF-8、LF、結尾空行、移除行尾空白）：

```ini
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 2

[*.{java,sql}]
indent_size = 4

[*.md]
trim_trailing_whitespace = false
```

---

### 1.1 程式註解與 API 說明語言

- 公司維護的前端、後端及共用模組，**新開發或本次有實質修改的程式碼**，公開 API 的 Javadoc／TSDoc 說明、商業規則、設計取捨與容易誤解的例外，使用**繁體中文**撰寫。
- 優先說清楚為什麼這樣做、適用條件與限制；程式本身已能說清楚的地方，不重述語法、不要求逐行加註。
- 類別名、函式名、變數名、API 欄位與錯誤碼維持既有英文命名。此規則不變更 API 契約或既有對外語言要求，不要求翻譯第三方程式、產生碼或無關舊碼。

## 2. 前端規範（TypeScript / React / Next.js / Vite）

| 規範項目           | 強制標準                                  | 說明與範例                                                                                                      |
| :----------------- | :---------------------------------------- | :-------------------------------------------------------------------------------------------------------------- |
| **縮排與排版工具** | 2 空格縮排、ESLint + Prettier             | 單引號、尾隨逗號；推送前由 `npm run lint` 本地自動檢查。                                                        |
| **檔案與目錄命名** | 元件 `PascalCase`、其餘 `kebab-case`      | 元件檔 `ServiceHoneycomb.tsx`；Hooks `use-quotation.ts`（函式名 `useQuotation`）；工具與路由目錄 `kebab-case`。 |
| **變數與常數命名** | 變數 `camelCase`、常數 `UPPER_SNAKE_CASE` | 布林值優先使用 `is`、`has`、`can` 前綴（如 `isSubmitting`）。                                                   |
| **匯出與元件結構** | 優先具名匯出（Named Export）              | 除框架強制預設匯出（如 Next.js `page.tsx`、`layout.tsx`）外，一律使用具名匯出以利重構追蹤。                     |
| **樣式撰寫邊界**   | Tailwind CSS Utility Classes              | 嚴禁在 JSX 內撰寫行內 `style={{}}`（動態座標或 CSS 變數傳遞除外）。                                             |

---

## 3. 後端規範（Java 21 / Spring Boot 4.2.x）

> **版本固定**：後端一律採用 **Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31；2026-12-12 董事長裁示固定為後續所有專案標準版本，取代已於 2026/06/30 結束免費支援的 3.5.x）**；不得回退 3.x，實際依賴版本以目標專案 Repo 之 `pom.xml` 實測為準。

| 規範項目             | 強制標準                         | 說明與範例                                                                                                                                                                   |
| :------------------- | :------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **縮排與匯入規則**   | 4 空格縮排（Google Java Format） | 單行上限 120 字元；**嚴禁使用 `import *` 萬用字元匯入**。                                                                                                                    |
| **分層與類別命名**   | 嚴格依職責命名後綴               | `*Controller`（僅處理 HTTP 參數與回應）、`*Service`（業務邏輯與 `@Transactional` 邊界）、`*Repository`（資料存取）、`*Entity`（資料表映射）。                                |
| **API 契約物件**     | 獨立 `*Request` / `*Response`    | 優先使用 Java `record` 定義不可變 DTO，並加上 Jakarta Validation 註解（`@NotBlank`、`@Positive` 等）。                                                                       |
| **日誌記錄規範**     | SLF4J 參數化占位符 `{}`          | 使用 `log.info("Order created: {}", orderId)`，嚴禁字串串接，且日誌中嚴禁印出密碼、Token 或個資（遵循 `XK-DOC-0043`）。                                                      |
| **布林屬性命名保護** | **嚴禁使用 `is` 作為屬性前綴**   | Java `@Entity` 與 DTO 的 `boolean` / `Boolean` 屬性應命名為 `active` 或 `deleted`（而非 `isActive`），避免框架自動生成 `isActive()` getter 導致 Jackson 序列化欄位名稱錯亂。 |

## 4. 應用系統（`xk-app-*`）資源、路由、權限與元件命名規範

開發具備 CRUD、權限控管與多頁面操作的 Web 應用系統時，前後端與資料庫的資源命名必須遵循「**實體單數、URL 複數**」的統一原則：

### 4.1 資源（Resource）單複數對照規則

- **核心原則**：業務實體本身、功能代碼、權限代碼與資料表欄位關聯一律使用**單數名詞**（小寫 `kebab-case` 或 `snake_case`）；僅對外暴露的 **URL 路由**與 **REST API 端點**使用**複數形**（集合名詞如 `staff`、`equipment` 維持原樣）。

| 應用場景          | 命名格式               | 標準範例（以 `product` / `document` 為例）                                                        | 單／複數 |
| :---------------- | :--------------------- | :------------------------------------------------------------------------------------------------ | :------- |
| **資源實體名稱**  | 小寫單數名詞           | `product`、`document`、`order-item`                                                               | **單數** |
| **前端路由路徑**  | `/{資源複數形}/{動作}` | `/products/query`、`/products/maintenance`、`/products/view/:id`                                  | **複數** |
| **REST API 端點** | `/api/v1/{資源複數形}` | `/api/v1/products`、`/api/v1/documents`                                                           | **複數** |
| **功能模組代碼**  | `f_{資源單數}_{動作}`  | `f_product_query`、`f_product_maintenance`、`f_product_view`                                      | **單數** |
| **RBAC 權限代碼** | `p_{動作}_{資源單數}`  | `p_read_product`、`p_create_product`、`p_update_product`、`p_delete_product`、`p_upload_document` | **單數** |

### 4.2 標準前端路由結構模式（管理系統適用）

| 路由模式                             | 用途說明                         | 範例                             |
| :----------------------------------- | :------------------------------- | :------------------------------- |
| `/{資源複數形}/query`                | 唯讀查詢列表頁                   | `/documents/query`               |
| `/{資源複數形}/maintenance`          | 維護主頁面（含查詢與 CRUD 操作） | `/products/maintenance`          |
| `/{資源複數形}/maintenance/add`      | 新增資料子頁面                   | `/products/maintenance/add`      |
| `/{資源複數形}/maintenance/edit/:id` | 編輯資料子頁面                   | `/products/maintenance/edit/:id` |
| `/{資源複數形}/view/:id`             | 單筆資料唯讀檢視頁               | `/products/view/:id`             |

### 4.3 標準 UI 元件識別與事件處理命名（React + TypeScript）

- **標準動作按鈕識別**：`searchBtn`（查詢）、`addBtn`（新增）、`editBtn`（編輯）、`deleteBtn`（刪除）、`saveBtn`（儲存）、`backBtn`（返回）、`viewBtn`（檢視）、`exportBtn`（匯出）、`uploadBtn`（上傳）。
- **表單與容器元件命名**：`{欄位名}Input`、`{欄位名}Select`、`{欄位名}DatePicker`、`{功能名}Table`、`{功能名}Dialog`、`{功能名}Form`。
- **事件處理函式命名（camelCase）**：統一採 `on{物件名稱}{事件類型}`（如 `onSearchBtnClick`、`onKeywordInputChange`、`onLoginFormSubmit`）；在單一元件上下文極度明確時，可簡化為 `onSearch`、`onSubmit`。

---

## AI 交付前自檢清單（Code Style Checklist）

- [ ] 前端程式碼是否零 `any` 型別、未使用行內 `style={{}}`，且通過本地 `npm run typecheck` 與 `npm run lint`？
- [ ] 後端 Controller 是否僅接收與回傳 DTO／`record`（未直接暴露 `@Entity`），且所有依賴皆使用建構子注入？
- [ ] 是否僅格式化本次任務修改的檔案，未對無關舊檔案執行全域排版變動？
- [ ] 後端 Controller 是否僅接收與回傳 DTO／`record`（未直接暴露 `@Entity`）、依賴皆使用建構子注入，且 Java 類別無 `is` 開頭的布林屬性？
- [ ] 本次新增或有實質修改的公開 API、商業規則、設計取捨與易誤解的例外，是否已用繁體中文說明，且英文識別字與既有契約不變？
