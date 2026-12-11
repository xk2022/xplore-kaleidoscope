# 《Stage 3B Codex 開發派工單》— 永盛精密官網前台（合成測試演練）

> 【合成測試演練】【草稿｜待董事長核准建倉與派工】【尚未交付 Codex】

- **工單／專案**：`XKS-2026-0001` ／ `PROJ-2026-001-yongsheng-cnc`｜階段 Stage 3B（前台實作）
- **版本／日期**：v0.1｜2026-12-11（Asia/Taipei）
- **派工通道**：董事長核准後，由 GM 透過共用技能 `gpt-relay` 的 `/codex` 流程交辦（有效期至 2027-01-05）。**本派工單須整份連同下列規則內文貼給 Codex**——Codex 看不到 XK 私有規範庫，不得假設它能自行讀取。
- **前置條件（均待董事長核准）**：① 建立私有測試倉；② 派工給 Codex；③ 確認 `stage3-design-and-api-spec.md` 第五節 #4、#9、#18。
- **成本**：不得啟用任何付費服務／付費 API／雲端資源；使用既有已付費 Codex 額度，不新增費用。
- **返工上限**：單一工單返工 2 次即停止並回報（轉 `BLOCKED`），不得無限重試。

---

## 一、 任務目標

依 `stage3-design-and-api-spec.md`（隨本單附上全文）實作永盛精密（**合成客戶**）雙語官網**前台**：Next.js 以 API 動態取得產品資料；Stage 3B 以 **Mock API** 獨立運作並可一鍵切換真實 API（環境變數）。後台與 Spring Boot **不在本階段**。

## 二、 開倉資訊（待核准後由 GM 建立，Codex 不自行建倉）

| 項目 | 內容 |
| :-- | :-- |
| 建議倉名 | **`xk2022/xk-corp-yongsheng-cnc`**（Private） |
| 交辦原擬名 | `xk2022/xk-corp-yongsheng-cnc-demo` — **不符合 `XK-DOC-0049`**：該規範禁用保留字 `demo`（正則 `^xk-(lp\|corp\|brand\|shop\|app)-[a-z0-9]+(-[a-z0-9]+)*$` 雖可通過，但主題禁用 test／demo／temp 等字）。測試性質請寫在 README 狀態欄，不放倉名。**待董事長裁示**；裁示前以本建議名為準。 |
| 分類 | `corp`（企業形象官網） |
| 初始分支 | `main`（僅文件：README、AGENTS.md、LICENSE 等）、`dev`（程式整合） |
| 環境 | 僅本機開發；**不部署、不建立 CI/CD、不加入 GitHub Actions** |

## 三、 必須遵守的 XK 開發鐵律（逐條遵守，違反即退回）

### 3.1 技術棧與架構（`XK-DOC-0045`）
1. **Next.js（App Router）＋ TypeScript `strict: true`（禁用 `any`）＋ Tailwind CSS**；官網前台與後台**分離**（後台為另一個 React + Vite 專案，本階段不做，也不得在本倉混入）。
2. 官網/型錄/內容頁使用 **Server Components ＋ Metadata ＋ JSON-LD**；只有互動元件（詢價車、篩選抽屜、表單）才加 `'use client'`。輸出 HTML 原始碼必須含主要文案、Title、Description、OG。
3. **產品資料採 API 動態取得，不採純靜態匯出**；必須實作 `USE_MOCK_API` 模式（合成 fixtures）與真實 API 模式（`API_BASE_URL`＋`rewrites` `beforeFiles`），僅以環境變數切換。
4. 前端只做顯示控制；任何權限由後端驗證（本階段無後台）。
5. 詢價：**僅在收到 API 成功回應後才顯示成功**，失敗必須保留使用者已輸入內容；嚴禁假成功。
6. 軟體版本以實際 `package.json` 實測為準並記錄於 README（Node.js 24.x 為公司已採用基準；其他版本不得憑空宣稱）。

### 3.2 API 契約（`XK-DOC-0040`）
- 嚴格依 `stage3-design-and-api-spec.md` 第二、三節：`/api/v1` 前綴、四欄位封裝 `code/message/data/timestamp`、camelCase、`pageSize`、`/api/v1/public/rfqs`。
- `message` 為繁體中文；英文介面依 `code` 對照 i18n 字典，不直接顯示中文訊息，也不得把原始例外／StackTrace 顯示給使用者。

### 3.3 程式品質
- 禁止 TODO／空殼假實作／`...rest of code` 式省略；禁止空 catch；錯誤要有明確處理與友善提示。
- **只改任務相關檔案**；不引入未列於下方清單的新依賴。允許：`next-intl`（i18n，唯一新增執行期依賴）、`vitest`、`@testing-library/react`、`@playwright/test`（devDependencies）、`eslint`／`prettier` 設定。其他新增依賴須在 PR 說明理由並等待核准。
- 核心互動邏輯（詢價車加入／合併／數量邊界／上限 20 項；RFQ 表單驗證；API 封裝解析）必須附單元測試（正常＋邊界）。
- 機密與設定一律走環境變數；倉內只放 `.env.example`（佔位符，如 `YOUR_REVALIDATE_SECRET_HERE`），並將 `.env*`（除 example）加入 `.gitignore`。
- 輸出方式：標註檔案路徑；修改既有檔案時只呈現被修改的區塊（含前後 3 行）；新檔案完整提供。

### 3.4 分支與合併（`XK-DOC-0046 v1.11`＋董事長 2026-12-11 裁示）
1. **一律從 `dev` 切出工作分支**：`feat/XKS-2026-0001-<主題>`（修復用 `fix/…`）；Commit 使用 Conventional Commits（`feat:`、`fix:`、`docs:`、`ci:`）。
2. **嚴禁直接 Push `dev` 或 `main`**；產品庫 `main` 僅放文件，不放程式碼。
3. 整合至 `dev` 必須經 PR，並使用**標準 Merge Commit（`--merge`，保留兩個父節點）**；**全面禁用 Squash Merge 與 Rebase，禁止 Force Push／改寫歷史／刪除工作分支**（工作分支永久保留）。
4. 工作分支可受控 Push；是否合併進 `dev` 須等待 GM 完成**獨立審查**（見 3.6）後才執行。

### 3.5 資安紅線（`XK-DOC-0023` 方案 B）
1. **嚴禁寫入**任何明文帳密、API Key、Token、Webhook URL、私鑰、真實客戶個資；正式／UAT 憑證一律不入庫。
2. **嚴禁輸入或引用任何華威／遠雄相關資料、規格或程式碼**；本案客戶為**合成測試資料**，所有人名、Email、電話皆為假資料（Email 僅用保留網域 `example.com`）。
3. 不使用任何真實網域；站台網址以 `NEXT_PUBLIC_SITE_URL` 提供，預設 `https://example.com`。
4. 不對外發送任何請求（除本機 Mock 與必要的套件安裝）；不接真實 Email／分析／驗證碼服務；Mock RFQ **不持久化、不寄信、不記錄個人欄位到日誌**。
5. 疑似憑證外洩時立即停止並回報，不自行處理歷史。

### 3.6 驗收硬證據（GATE 2）與獨立審查
Codex 為開發者，**不得自審**。完成後必須提交下列證據（存放於功能分支 `docs/evidence/stage3b/`，並摘要貼入 PR）：

| # | 證據 | 要求 |
| :-: | :-- | :-- |
| 1 | `npm run lint` | 通過；附完整輸出、Node／npm 版本、執行時間、`git rev-parse HEAD` |
| 2 | `npm run build` | 通過；附完整輸出（同上資訊） |
| 3 | `npm test` | 通過；附輸出與覆蓋的案例清單 |
| 4 | 型別檢查 | `tsc --noEmit`（`strict`）通過 |
| 5 | 雙語截圖 | `/zh-TW` 與 `/en` 的 首頁、產品列表、產品詳情、詢價車與表單（含錯誤態與成功導向完成頁），各以 **手機 375px** 與 **桌機 1280px** 截圖，共 ≥ 16 張，檔名含頁面／語系／寬度 |
| 6 | 安全自查 | 全倉 grep 無憑證樣式字串；`.env.example` 僅佔位符；無真實個資 |
| 7 | 無障礙／效能 | 對比度與基本 a11y 檢查結果；本機 Lighthouse（手機）報告為參考 |
| 8 | README | 依公司 README 範本：專案狀態（`development／測試演練`）、技術架構表（實測版本）、環境變數說明、啟動與切換 Mock 模式步驟 |

- **獨立審查**：由 GM 指派 `QA_AGENT`（與 Codex 不同主體）依本表與 `stage3-design-and-api-spec.md` 第五節逐項審查並出具報告；**未通過 GATE 2 不得合併 `dev`**，不得由 Codex 自行宣稱通過。
- 沒有實體證據者，工單狀態不得標為 `ACCEPTED`。

## 四、 Stage 3B 驗收範圍

| # | 範圍 | 驗收要點 |
| :-: | :-- | :-- |
| 1 | 繁英雙語首頁 | `/zh-TW`、`/en`；Hero／信任列／加工能力／分類入口／精選產品／詢價流程／CTA；語系切換保留頁面；hreflang 與 canonical |
| 2 | 產品分類篩選頁 | 分類、材質、關鍵字、分頁，URL 驅動；空狀態與錯誤狀態；手機篩選抽屜 |
| 3 | 產品詳情頁 | 圖片、規格表、相關產品、加入詢價車、型錄 PDF 連結（無則隱藏）；不存在 → 雙語 404；JSON-LD `Product`（無價格） |
| 4 | 詢價車與 RFQ 表單＋Mock API | 加入／調整／移除；表單驗證與防濫用欄位；送出成功才導向完成頁；失敗保留輸入；`/api/v1/public/*` Mock Route Handlers 與規格一致 |
| 5 | 共通 | Header／Footer、手機浮動詢價按鈕、Cookie 同意條與 GA4 條件載入（無 ID 不載入）、隱私權頁（合成文案）、`sitemap.ts`、`robots.ts`、`/api/revalidate` 端點（Mock 下無效果） |

**不在 3B 範圍**：後台、Spring Boot 實作、部署與網域、真實 Email 寄送、真實 GA4 ID、專業翻譯與真實素材、CI/CD。

## 五、 停止條件（請 Codex 立即回報，不得自行裁決）
- 規格與規範衝突或需求矛盾；需要新增依賴或超出範圍；需要任何憑證或外部服務；發現疑似真實個資或華威／遠雄資料；返工達 2 次。

## 六、 待董事長確認事項（派工前）
1. 是否核准建立私有測試倉，**倉名用 `xk-corp-yongsheng-cnc`（建議）或維持原擬名**（原擬名違反 `XK-DOC-0049`）。
2. 詢價車採 `sessionStorage` 僅存品項（建議）或純記憶體（重新整理即清空）？
3. 知悉並接受：分頁用 `pageSize`、RFQ 端點用 `/api/v1/public/rfqs`（對齊 `XK-DOC-0040`，與交辦原文不同）。
4. 是否核准派工給 Codex（`gpt-relay` `/codex`）執行 Stage 3B。
5. （選配）Lighthouse 分數是否要轉為驗收門檻。

## 七、 交辦 Codex 的給定指令（核准後使用，精簡版）
「你是 XK SYSTEM 的前端開發者（Codex）。請依下列《Stage 3B Codex 開發派工單》與《Stage 3A 設計規格與 API 契約》實作永盛精密（合成客戶）雙語官網前台。必須逐條遵守派工單第三節之 XK 開發鐵律（技術棧、API 契約、分支與 Merge Commit、資安紅線、驗收硬證據）。遇到第五節停止條件請立即回報。完成後提交證據並等待獨立審查，不得自行宣稱通過。」＋貼附本檔全文與 `stage3-design-and-api-spec.md` 全文。
