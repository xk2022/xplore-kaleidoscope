# Week 03｜技術架構與作品集規劃

Week 03 的工作是技術架構與作品集規劃，範圍依 [2026-11-20 決議](../../decisions/2026-11-20.md)第 3 節。本文件定義 Week 04–05 實作的驗收標準：產品前端在瀏覽器取得第一個 API 回應，後端能從全新的 PostgreSQL 資料庫啟動。文件中的範例供產品實作使用，執行結果應記在對應產品的 CI 或驗收紀錄。

狀態標記（Confirmed、TODO Pending）的定義見 [2026-11-20 決議](../../decisions/2026-11-20.md)。文件與決議衝突時，以決議為準。

## 文件索引

| 文件 | 負責的技術決定 |
| --- | --- |
| [Next.js 前端](01_nextjs-architecture_前端技術架構.md) | 官網與產品前端的邊界、App Router、API client、瀏覽器驗收 |
| [Spring Boot 後端](02_springboot-architecture_後端技術架構規劃.md) | Maven、API 契約、資料來源、Flyway、健康檢查 |
| [AI 整合](03_ai-integration-architecture_整合技術架構規劃.md) | Spring AI、OpenAI、embedding、檢索、引用與缺少依據的處理 |
| [部署架構](04_deployment-architecture_部署架構規劃.md) | Compose、Nginx、資料庫版本、環境設定與還原 |
| [GitHub 開發流程](05_github-workflow_開發與版本管理規範.md) | 分支、Node／Java 版本、測試、映像發布與環境核准 |
| [整體技術架構總覽](06_technical-architecture-overview_整體技術架構總覽.md) | 前端、後端、資料庫與 AI 各層的整體關係與邊界 |
| [技術決策紀錄](07_technical-decisions_技術決策紀錄.md) | 各技術項目的 Confirmed／TODO Pending 狀態與決策核准規則 |
| [系統整合總覽](08_system-integration-overview_系統整合總覽.md) | 前端、後端、資料庫、AI 與外部服務之間的整合方式 |
| [技術實作路線圖](09_implementation-roadmap_技術實作路線圖.md) | 技術實作的階段順序與各階段完成條件 |

## 共用基準

| 項目 | Week 03 基準 | 狀態 |
| --- | --- | --- |
| 官網 | 階段一 GitHub Pages（[xk2022/xk-website](https://github.com/xk2022/xk-website) 的 GitHub Actions），正式上線 Vercel | GitHub Pages Confirmed；Vercel 方向 Confirmed，實際部署 TODO Pending |
| 產品前端 | Next.js App Router、React、TypeScript、Tailwind CSS、shadcn/ui、Lucide；Node 24、npm lockfile | Node 24 Confirmed；託管 TODO Pending（Vercel 為方向） |
| 產品後端 | Java 21、Maven Wrapper、Spring Boot 3.5.14；AI 階段採用 Spring AI BOM 1.1.7 | TODO Pending：文件基準，產品庫建立後驗證 |
| 資料庫 | PostgreSQL 17、pgvector 0.8.5、Flyway；部署時記錄實際 PostgreSQL 小版本與映像 digest | 版本 TODO Pending：文件基準，產品庫建立後驗證；Flyway、pgvector 選型 Confirmed |
| API | 公開 API 以 `/api/v1` 為前綴。健康檢查使用 `/actuator/health`；前端整合驗收用業務 API `/api/v1/status` | `/api/v1` Confirmed |
| 回應格式 | 所有 JSON 回應使用決議第 7 節的統一格式（`code`、`message`、`data`、`timestamp`），`/api/v1/status` 亦同 | Confirmed（決議第 7 節） |
| 後端／資料庫正式託管 | 專案負責人要求正式上線一併以 Vercel 佈署，方式待確認（決議第 1 節）。Cloud VPS（Compose、Nginx）為備援 | TODO Pending |
| 多租戶 | 後續階段，預設單應用（決議第 4 節） | TODO Pending |
| 執行環境 | 本機 `local`，部署 `prod`。API 使用 `DB_URL`、`DB_USERNAME`、`DB_PASSWORD` | |
| 儲存庫分工 | 公司庫管理規劃；產品庫放原始碼、Compose 與可執行的 workflow。下列產品目錄是範例布局，產品庫位置待確認 | TODO Pending |

## 從空庫到第一位試用者

此流程對應 Week 05 AI MVP（上傳文件、依文件回答並附來源、基本錯誤處理）。

1. **本機整合**（Week 04–05 的驗收基礎）：解析 Compose，以獨立開發 volume 啟動資料庫，跑 Flyway，檢查資料庫版本與 `vector`。瀏覽器從產品前端呼叫 `GET /api/v1/status`，頁面顯示統一回應格式中的 `data`。
2. **文件問答**（對應 Week 05 AI MVP 的核心功能）：在後端配置模型與金鑰，以一份文件測試回答、原文引用和「待確認」，再換第二份文件。缺少依據時仍為成功回應，`data.answer` 為「待確認」。企業帳號與訂閱依[已採用決議](../../decisions/2026-11-19.md)排在後續階段。
3. **發布演練**（Week 05–06，第一位使用者試用）：CI 完成前端建置、後端驗證與空庫測試。用同一份映像驗收 staging，再進行 production 核准。部署前先驗證備份能還原。

經營模式為一人公司，依實際可投入工時安排交付。驗收以實際命令、版本、回應或測試紀錄為依據。展示案例另見 [Week 04](../week-04/README.md)。

## 相關決議

- [2026-11-20 文件對齊決議](../../decisions/2026-11-20.md)
- [2026-11-19 決議](../../decisions/2026-11-19.md)
