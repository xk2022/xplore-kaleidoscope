---
id: XK-DOC-0041
kind: document
title: APP 部署規範 v1.4
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.4"
source: "XK-DEC-0007; XK-DEC-0006; doc/99_archive/04_engineering/app-deployment-standard.md"
decision:
  - XK-DEC-0003
  - XK-DEC-0006
  - XK-DEC-0007
related:
  - XK-DOC-0023
  - XK-DOC-0040
  - XK-DOC-0046
visibility: internal
indexable: true
---

# APP 部署規範 v1.4

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：交付與驗收以 [testing-and-release.md](testing-and-release.md) 為準，本檔不另定規則。

[原始文件](../doc/99_archive/04_engineering/app-deployment-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-deployment-standard.md)

> **AI 部署與環境隔離最高紅線**：
>
> 1. **資料庫與憑證絕對隔離**：`DEV`、`SIT`、`DEMO`、`UAT` 與 `PROD` **嚴禁共用資料庫或憑證**；公開展示環境僅能使用合成資料，嚴禁複製任何正式環境或真實客戶資料（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。
> 2. **免費方案法務與技術紅線**：`Vercel Hobby` **僅限個人非商業技術驗證**，商業招攬、客戶驗收（`UAT`）與正式營運（`PROD`）必須使用合規商業方案；**嚴禁使用 Cron Job 或定時 Ping 流量規避 Render Free 休眠限制**；自動化腳本嚴禁自動升級或建立任何付費雲端資源。
> 3. **不可變映像檔與部署狀態**：`UAT` 與 `PROD` 部署容器時，**必須使用精確的 `commit SHA` 或 `image digest`**，嚴禁依賴可變的 `latest` 標籤。部署完成未通過 Smoke Test 前，嚴禁標示為「正式上線」。

---

## 1. 多環境平台策略

| 環境       | 用途定位             | 前端                                 | 後端                      | 資料庫                                         |
| :--------- | :------------------- | :----------------------------------- | :------------------------ | :--------------------------------------------- |
| **`DEV`**  | 開發測試（按需）             | 本機 Vite / Next.js                  | 本機 Spring Boot / Docker | 本機 PostgreSQL 容器                           |
| **`SIT`** | 系統整合測試 | 隔離測試前端 | 隔離測試後端 | 獨立測試資料庫 |
| **`DEMO`** | 個人、非商業技術驗證 | Vercel Hobby                         | Render Free Web Service   | Neon Free                                      |
| **`UAT`**  | 客戶驗收（商業合規） | 符合商業用途條款的前端平台／獨立容器 | 合規付費或獨立測試容器    | 獨立測試資料庫                                 |
| **`PROD`**  | 正式商業營運         | VPS Docker                           | VPS Docker                | VPS PostgreSQL（獨立資料卷；必要時受管資料庫） |

- **狀態說明**：平台架構方向已核准；實際帳號、區域、費用、網域、容量、版本與部署證據待首案驗證。

## 2. 免費 DEMO 環境邊界（NT$0／月上限）

- **資源與用途限制**：以 `NT$0/月` 為上限，僅使用免費方案及合成資料，嚴禁自動升級付費。部署前須核對 [Vercel](https://vercel.com/docs/plans/hobby)、[Render](https://render.com/docs/free)、[Neon](https://neon.com/pricing) 最新官方免費條款。
- **架構與連線規範**：
  - 後端一律以 `Dockerfile` 建置部署；Render Free 閒置會休眠且本機檔案系統不持久，嚴禁將狀態或上傳檔存於容器本機。
  - 資料庫使用 Neon PostgreSQL **TLS 加密連線**及獨立環境憑證，並於 Flyway 遷移前後執行驗證（同時監控儲存與運算額度）。
  - CORS 跨來源設定僅允許預期的前端網域；具備登入或敏感資料的產品須另行驗證同源策略、授權邊界與持久化儲存。
  - **已棄用選項**：`Railway` 不再作為 DEMO 預設選項，必要時須另案評估。

## 3. 標準發布與驗收流程（Release Gate）

1. **發布證據、CI 與分支觸發**：依 [XK-DOC-0046 v1.9](development-workflow.md)／INFRA-002 V9，L3 為正式發布證據驗收，依適用證據及獨立覆核判定，不以 GitHub Actions 或 AQG Publisher 為通用必要工具。平台實際強制 Required Checks 仍須通過，不得關閉、刪除、繞過或偽造；無法滿足時保留具體阻擋並另提管理決策。main、dev、sit、uat 與一般工作分支的 Push／PR／Merge 不得觸發 CI/CD。僅 release/dev、release/sit、release/uat、release/prod 具 CI/CD 資格；每次晉升、實際執行遠端 CI/CD、套件發布與部署，須有對應環境的獨立管理授權並鎖定候選 SHA／Tree／適用 Digest。一般 DEV 整合（dev 由工程開發部合併，見 XK-DOC-0046 §2.1 合併權限規範）及環境已啟用不代表 release/dev 或其他 release 授權；UAT／PROD 必須分別人工核准。核准範圍內才可自動化執行，main 不部署。本條保留 V8 對 V7 自動晉升推定的修正，原文及歷史授權由 Git 保留；V9 補正僅於公司文件 PR 實際合併 main 並遠端讀回後生效，之前繼續遵守 V8。
2. **容器與網路隔離**：容器映像鎖定 `commit SHA` 或 `digest`；`PROD` 採用 Docker Compose，由反向代理統一處理 HTTPS 與路由，應用與資料庫置於內部私有網路（**資料庫嚴禁對公網開放**）。
3. **機密管理**：各環境獨立設定檔與機密，連線字串及 API 金鑰一律透過平台機密管理（Secrets）注入，嚴禁寫入程式碼庫。
4. **發布前檢查與發布後驗證**：發布前須先確認備份狀態、Flyway Migration 相容性與 Rollback 回復方案；發布後必須依序執行 `/actuator/health`、`/api/v1/status` 及核心業務流程 Smoke Test。
5. **留存交付紀錄**：完整記錄部署版本、環境、時間、驗收結果及回復方式；依 [測試與發布](testing-and-release.md) 分開記錄 L3、發布就緒與實際 L4／發布結果。`L3_PASS` 不等於 `L4_PASS` 或 `RELEASED`，未通過適用 L4 驗收不得標示發布完成或正式上線。正式 L3 結果與固定證據保存於對應 PR 或授權 GitHub 驗收紀錄；文字紀錄不得冒稱平台原生 Checks。
6. **子網域命名建議**：依個案確認，建議各環境獨立主機名稱（例如 `<app>-demo.xplorekaleidoscope.com`，**此為命名示例，非已開通網址**）。

## 關聯文件與決議

- [APP 測試](app-testing-standard.md) · [維運](../07_operations/app-operations-standard.md) · [平台決議](../10_decisions/2026-11-25.md)
- [INFRA-002 V8 管理決議](../10_decisions/2026-12-08-infra-002-v8.md)（`XK-DEC-0006`）

## INFRA-002 規劃補充

[雲端主機與部署平台規範候選](cloud-hosting-standard.md)（`XK-DOC-0067`）記錄 Cloud First 免費優先方向及待驗證選項；不取代本文件及既有正式部署決議，執行仍須符合授權與發布門檻。

DEV/SIT 按需啟動，UAT/PROD 依需求常駐；DEMO 為額外展示用途，不是晉升階段，須指定核准 release 來源。STG/PRD 為歷史稱呼，個案遷移需核對實際用途。手動部署亦須鎖定 SHA/Digest、核准、備份、Migration、Smoke、回滾及記錄，不繞過品質門檻。平台商用條款及零支出未確認不得啟用。
