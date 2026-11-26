---
id: XK-DOC-0041
kind: document
title: APP 部署規範 v1.1
status: reference
source: doc/04_engineering/app-deployment-standard.md
---

# APP 部署規範 v1.1

文件版本 1.0 · [原始文件](../doc/04_engineering/app-deployment-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-deployment-standard.md)

## 平台策略

| 環境 | 前端 | 後端 | 資料庫 |
| --- | --- | --- | --- |
| DEV | 本機 Vite | 本機 Spring Boot / Docker | 本機 PostgreSQL 容器 |
| DEMO（個人、非商業技術驗證） | Vercel Hobby | Render Free Web Service | Neon Free |
| STG（客戶驗收） | 符合商業用途條款的前端平台／獨立容器 | 合規付費或獨立測試容器 | 獨立測試資料庫 |
| PRD | VPS Docker | VPS Docker | VPS PostgreSQL（獨立資料卷；必要時受管資料庫） |

方向已核准；實際帳號、區域、費用、網域、容量、版本與部署證據待首案驗證。不得將 DEMO、STG 與 PRD 共用資料庫。展示僅使用合成資料；正式資料不得複製到公開展示環境。

## 免費 DEMO 邊界

以 NT$0/月為目標，僅使用免費方案及合成資料，不自動升級或建立付費資源。Vercel Hobby 只適用於個人非商業用途；業務招攬、客戶驗收及正式營運須另選合規平台／方案。Render Free 閒置可能休眠且本機檔案不持久；Neon 有儲存與運算額度，須監控用量。免費方案限制可能變動，部署前核對 [Vercel](https://vercel.com/docs/plans/hobby)、[Render](https://render.com/docs/free)、[Neon](https://neon.com/pricing) 官方條款。不得以定時流量規避免費方案休眠限制。

後端以 Dockerfile 部署；資料庫使用 Neon PostgreSQL TLS 連線及獨立環境憑證，Flyway 遷移前後驗證。跨來源僅允許預期前端來源；具有登入／敏感資料的產品另行驗證同源、授權及持久化儲存。Railway 不再是 DEMO 預設選項，必要時另案評估。

## 發布流程

- GitHub Actions 執行品質檢查；以經核准的整合分支發布 STG，main 或 release tag 經核准後發布 PRD。
- 容器映像以 commit SHA 或 digest 追蹤；正式發布不可依賴可變 latest 標籤。
- PRD 採 Docker Compose，反向代理統一 HTTPS 與路由，應用及資料庫使用內部網路；資料庫不對公網開放。
- 各環境獨立設定與機密，連線字串及金鑰使用平台機密管理。
- 先驗證備份、migration 相容性與 rollback 方案，再發布；發布後執行 health、status 及核心流程 smoke test。
- 記錄部署版本、環境、時間、驗收結果及回復方式。未通過不得標示正式上線。

網域依個案確認；建議 DEMO、STG、PRD 各自獨立主機名稱，例如 `<app>-demo.xplorekaleidoscope.com`。此為命名示例，非已開通網址。

[APP 測試](app-testing-standard.md) · [維運](../07_operations/app-operations-standard.md) · [平台決議](../10_decisions/2026-11-25.md)
