# 架構選擇與系統分工

> **狀態：已封存**｜僅供溯源，不作現行規範。

## 新案前端選型

| 主要需求 | 預設技術 | 適用案例與驗收 |
| --- | --- | --- |
| 公開內容需要搜尋引擎收錄（SEO）與社群分享預覽 | Next.js；純前端部署採靜態產生與匯出 | LP、BRAND、公開的 CORP 企業形象頁。檢查輸出的 HTML 含主要文案、頁面標題、描述與分享資訊。 |
| 使用者登入後依角色與資料權限執行業務流程，需要互動畫面與後端 API | React + TypeScript + Vite 搭配 Spring Boot | APP、AI 文件助理、企業客戶專區或管理後台。以不同權限帳號驗證可執行的操作與可讀取的資料。 |

CORP 依[命名規範](website-repository-naming.md)代表企業形象官網。企業同時需要公開服務頁與登入後台時，公開頁採 Next.js，作業介面採 React + Vite。公開頁即使串接詢價 API，仍依其公開內容與 SEO 需求選型。

前端依權限呈現選單和操作，後端對每次請求檢查操作權限與資料範圍。AI 文件問答須先確認使用者對文件的讀取權限，再檢索段落及產生回答。

## 系統分工

| 使用者要完成什麼 | 需要的元件 | 可驗收的結果 |
| --- | --- | --- |
| 產生可複製的詢價摘要 | 瀏覽器表單與頁面記憶體 | 可修改與複製；重新整理後草稿清空 |
| 正式提交詢問 | 前端、收件端點或約定的第三方收件服務 | 只有收件成功後才顯示成功，失敗時保留輸入 |
| 建立並追蹤業務案件 | 前端、業務 API、資料庫 | 建立後可依權限查詢同一案件與最新狀態 |

前端處理畫面與輸入回饋；後端驗證請求、執行業務規則及操作資料庫。第三方憑證由服務端環境提供。接案時先確認資料要送到哪裡、是否需要保存，再決定部署元件。

| 決策狀態 | 工程基準 |
| --- | --- |
| Confirmed | 產品先採單應用、單租戶；採用 Maven、Flyway、pgvector 及 GitHub Actions。Node.js 24.x 已在官網採用。 |
| Confirmed | **PostgreSQL 17.x** 正式鎖定為標準資料庫版本（2026-12-12 董事長核准 [t508u]，[XK-DEC-0011](../../../10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md)）：最新小版 `17.12`，官方支援至 2029/11/08，小版本隨官方安全修補滾動更新；18.x（支援至 2030/11/14）列為 2027 下半年新案評估選項，19.0 不採用。已於 Little Me 與御品園以 PostgreSQL 17.12 實作驗證。 |
| Confirmed | **Spring Boot 4.2.x（Java 21）** 為公司固定後端標準（2026-12-11 董事長裁示，取代舊 `Spring Boot 3.5.14`）。資料庫連線安全（生產與測試託管資料庫強制）：TLS `sslmode=verify-full`＋`channelBinding=require`；DB 伺服器 TLS 憑證限 **RSA／ECDSA**（禁用 Ed25519，防範 `CVE-2026-53712`／SCRAM-SHA-256-PLUS 降級）；pgJDBC 維持最新修補版並定期 OSV 掃描（[XK-DEC-0011](../../../10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md)）。 |
| TODO Pending | Spring AI 1.1.7、pgvector 0.8.5 為產品文件基準，須在實作庫驗證依賴與整合。認證方案與實際託管驗證仍待確認。APP 部署方向依 2026-11-25 決議採用。 |

當多家客戶共用部署、合約要求資料隔離，或需要企業成員、角色與訂閱時，記錄對資料模型、權限與遷移的影響，交由負責人決定是否引入多租戶。[技術決議](../98_decisions/2026-11-20.md)

APP 新案採 Monorepo + Modular Monolith、React + TypeScript + Vite 與 Spring Boot；詳見 [APP 開發規範](app-development-standard.md) 及 [APP 決議](../98_decisions/2026-11-25.md)。
