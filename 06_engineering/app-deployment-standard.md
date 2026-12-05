---
id: XK-DOC-0041
kind: document
title: APP 部署規範 v1.1
status: confirmed
version: "1.1"
source: "doc/04_engineering/app-deployment-standard.md"
decision: "2026-11-25.md"
related:
  - XK-DOC-0023
  - XK-DOC-0040
visibility: internal
indexable: true
---

# APP 部署規範 v1.1

[原始文件](../doc/04_engineering/app-deployment-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-deployment-standard.md)

> **AI 部署與環境隔離最高紅線**：
>
> 1. **資料庫與憑證絕對隔離**：`DEV`、`DEMO`、`STG` 與 `PRD` **嚴禁共用資料庫或憑證**；公開展示環境僅能使用合成資料，嚴禁複製任何正式環境或真實客戶資料（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。
> 2. **免費方案法務與技術紅線**：`Vercel Hobby` **僅限個人非商業技術驗證**，商業招攬、客戶驗收（`STG`）與正式營運（`PRD`）必須使用合規商業方案；**嚴禁使用 Cron Job 或定時 Ping 流量規避 Render Free 休眠限制**；自動化腳本嚴禁自動升級或建立任何付費雲端資源。
> 3. **不可變映像檔與部署狀態**：`STG` 與 `PRD` 部署容器時，**必須使用精確的 `commit SHA` 或 `image digest`**，嚴禁依賴可變的 `latest` 標籤。部署完成未通過 Smoke Test 前，嚴禁標示為「正式上線」。

---

## 1. 四階段環境平台策略

| 環境       | 用途定位             | 前端                                 | 後端                      | 資料庫                                         |
| :--------- | :------------------- | :----------------------------------- | :------------------------ | :--------------------------------------------- |
| **`DEV`**  | 本機開發             | 本機 Vite / Next.js                  | 本機 Spring Boot / Docker | 本機 PostgreSQL 容器                           |
| **`DEMO`** | 個人、非商業技術驗證 | Vercel Hobby                         | Render Free Web Service   | Neon Free                                      |
| **`STG`**  | 客戶驗收（商業合規） | 符合商業用途條款的前端平台／獨立容器 | 合規付費或獨立測試容器    | 獨立測試資料庫                                 |
| **`PRD`**  | 正式商業營運         | VPS Docker                           | VPS Docker                | VPS PostgreSQL（獨立資料卷；必要時受管資料庫） |

- **狀態說明**：平台架構方向已核准；實際帳號、區域、費用、網域、容量、版本與部署證據待首案驗證。

## 2. 免費 DEMO 環境邊界（NT$0／月上限）

- **資源與用途限制**：以 `NT$0/月` 為上限，僅使用免費方案及合成資料，嚴禁自動升級付費。部署前須核對 [Vercel](https://vercel.com/docs/plans/hobby)、[Render](https://render.com/docs/free)、[Neon](https://neon.com/pricing) 最新官方免費條款。
- **架構與連線規範**：
  - 後端一律以 `Dockerfile` 建置部署；Render Free 閒置會休眠且本機檔案系統不持久，嚴禁將狀態或上傳檔存於容器本機。
  - 資料庫使用 Neon PostgreSQL **TLS 加密連線**及獨立環境憑證，並於 Flyway 遷移前後執行驗證（同時監控儲存與運算額度）。
  - CORS 跨來源設定僅允許預期的前端網域；具備登入或敏感資料的產品須另行驗證同源策略、授權邊界與持久化儲存。
  - **已棄用選項**：`Railway` 不再作為 DEMO 預設選項，必要時須另案評估。

## 3. 標準發布與驗收流程（Release Gate）

1. **CI 與分支觸發**：由 GitHub Actions 執行完整品質與測試檢查；以經核准的整合分支發布 `STG`，`main` 或 `release tag` 經核准後發布 `PRD`。
2. **容器與網路隔離**：容器映像鎖定 `commit SHA` 或 `digest`；`PRD` 採用 Docker Compose，由反向代理統一處理 HTTPS 與路由，應用與資料庫置於內部私有網路（**資料庫嚴禁對公網開放**）。
3. **機密管理**：各環境獨立設定檔與機密，連線字串及 API 金鑰一律透過平台機密管理（Secrets）注入，嚴禁寫入程式碼庫。
4. **發布前檢查與發布後驗證**：發布前須先確認備份狀態、Flyway Migration 相容性與 Rollback 回復方案；發布後必須依序執行 `/actuator/health`、`/api/v1/status` 及核心業務流程 Smoke Test。
5. **留存交付紀錄**：完整記錄部署版本、環境、時間、驗收結果及回復方式。未通過驗證前，不得標示正式上線。
6. **子網域命名建議**：依個案確認，建議各環境獨立主機名稱（例如 `<app>-demo.xplorekaleidoscope.com`，**此為命名示例，非已開通網址**）。

## 關聯文件與決議

- [APP 測試](app-testing-standard.md) · [維運](../07_operations/app-operations-standard.md) · [平台決議](../10_decisions/2026-11-25.md)

## INFRA-002 規劃補充

[雲端主機與部署平台規範候選](cloud-hosting-standard.md)（`XK-DOC-0067`）記錄 Cloud First 免費優先方向及待驗證選項；不取代本文件及既有正式部署決議，執行仍須符合授權與發布門檻。
