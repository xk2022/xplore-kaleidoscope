# APP 部署規範 v1.0

## 平台策略

| 環境 | 前端 | 後端 | 資料庫 |
| --- | --- | --- | --- |
| DEV | 本機 Vite | 本機 Spring Boot / Docker | 本機 PostgreSQL 容器 |
| DEMO | Vercel | Railway | Railway PostgreSQL |
| STG | Vercel 或獨立測試容器 | Railway 或獨立測試容器 | 獨立測試資料庫 |
| PRD | VPS Docker | VPS Docker | VPS PostgreSQL（獨立資料卷；必要時受管資料庫） |

方向已核准；實際帳號、區域、費用、網域、容量、版本與部署證據待首案驗證。不得將 DEMO、STG 與 PRD 共用資料庫。展示僅使用合成資料；正式資料不得複製到公開展示環境。

## 發布流程

- GitHub Actions 執行品質檢查；以經核准的整合分支發布 STG，main 或 release tag 經核准後發布 PRD。
- 容器映像以 commit SHA 或 digest 追蹤；正式發布不可依賴可變 latest 標籤。
- PRD 採 Docker Compose，反向代理統一 HTTPS 與路由，應用及資料庫使用內部網路；資料庫不對公網開放。
- 各環境獨立設定與機密，連線字串及金鑰使用平台機密管理。
- 先驗證備份、migration 相容性與 rollback 方案，再發布；發布後執行 health、status 及核心流程 smoke test。
- 記錄部署版本、環境、時間、驗收結果及回復方式。未通過不得標示正式上線。

網域依個案確認；建議 DEMO、STG、PRD 各自獨立主機名稱，例如 `<app>-demo.xplorekaleidoscope.com`。此為命名示例，非已開通網址。

[APP 測試](app-testing-standard.md) · [維運](app-operations-standard.md) · [平台決議](../98_decisions/2026-11-25.md)
