# Week 03｜技術架構與開發

本週的交付目標是讓 XK AI Business Assistant 的產品前端在瀏覽器取得第一個 API 回應，後端能從全新的 PostgreSQL 資料庫啟動。文件中的範例供產品實作使用，執行結果應記在對應產品的 CI 或驗收紀錄。

## 文件索引

| 文件 | 負責的技術決定 |
| --- | --- |
| [Next.js 前端](01_nextjs-architecture_前端技術架構.md) | 官網與產品前端的邊界、App Router、API client、瀏覽器驗收 |
| [Spring Boot 後端](02_springboot-architecture_後端技術架構規劃.md) | Maven、API 契約、資料來源、Flyway、健康檢查 |
| [AI 整合](03_ai-integration-architecture_整合技術架構規劃.md) | Spring AI、OpenAI、embedding、檢索、引用與缺少依據的處理 |
| [部署架構](04_deployment-architecture_部署架構規劃.md) | Compose、Nginx、資料庫版本、環境設定與還原 |
| [GitHub 開發流程](05_github-workflow_開發與版本管理規範.md) | 分支、Node／Java 版本、測試、映像發布與環境核准 |

## 共用基準

| 項目 | Week 03 基準 |
| --- | --- |
| 官網 | [xk2022/xk-website](https://github.com/xk2022/xk-website) 獨立開發與發布，沿用 GitHub Actions → GitHub Pages |
| 產品前端 | Next.js App Router、React、TypeScript、Tailwind CSS、shadcn/ui、Lucide；Node 24、npm lockfile。正式託管平台待確認 |
| 產品後端 | Java 21、Maven Wrapper、Spring Boot 3.5.14；AI 階段採用 Spring AI BOM 1.1.7 |
| API | 公開 API 以 `/api/v1` 為前綴；應用健康檢查使用 `/actuator/health` |
| 資料庫 | PostgreSQL 17、pgvector 0.8.5、Flyway；部署時記錄實際 PostgreSQL 小版本與映像 digest |
| 執行環境 | 本機 `local`，部署 `prod`。API 使用 `DB_URL`、`DB_USERNAME`、`DB_PASSWORD` |
| 儲存庫分工 | 公司庫管理規劃；產品庫放原始碼、Compose 與可執行的 workflow。下列產品目錄是範例布局，產品庫位置待確認 |

## 從空庫到第一位試用者

1. **本機整合**：解析 Compose，以獨立開發 volume 啟動資料庫，跑 Flyway，檢查資料庫版本與 `vector`。瀏覽器從產品前端呼叫 `GET /api/v1/status`，頁面顯示 API 回傳值。
2. **文件問答**：在後端配置模型與金鑰，以一份文件測試回答、原文引用和「待確認」，再換第二份文件。企業帳號與訂閱依[已採用決議](../../decisions/2026-11-19.md)排在後續階段。
3. **發布演練**：CI 完成前端建置、後端驗證與空庫測試。用同一份映像驗收 staging，再進行 production 核准。部署前先驗證備份能還原。

創辦人依正職之外可投入的時間安排交付。驗收以實際命令、版本、回應或測試紀錄為依據。展示案例另見 [Week 04](../week-04/README.md)。
