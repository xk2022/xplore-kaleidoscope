---
id: XK-DOC-0044
kind: document
title: APP 測試與品質規範 v1.1
status: confirmed
version: "1.1"
source: "doc/04_engineering/app-testing-standard.md"
decision: "2026-11-25.md"
related:
  - XK-DOC-0023
  - XK-DOC-0040
  - XK-DOC-0041
  - XK-DOC-0042
visibility: internal
indexable: true
---

# APP 測試與品質規範 v1.1

[原始文件](../doc/04_engineering/app-testing-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-testing-standard.md) · 原文待核事項見[遷移報告](../migration-report.md)

> **AI 測試與品質門檻最高紅線**：
>
> 1. **禁止只測 Happy Path**：所有自動化測試必須同時涵蓋**正常情境**與**錯誤／邊界情境**（例如無效輸入、權限阻擋、並發或狀態衝突），確保錯誤碼與繁中提示符合 [API 契約](api-and-data.md)（`XK-DOC-0040`）。
> 2. **環境未就緒誠實標記**：若當前環境受限（例如無 Docker 無法啟動 Testcontainers 或無瀏覽器環境無法跑 Playwright），**必須在驗收報告中明確記錄「未執行／受環境限制」**，嚴禁直接勾選為通過或用 Mock 假裝通過。
> 3. **測試資料與正式環境隔離**：嚴禁對正式環境（`PROD`）執行寫入型測試；測試一律使用獨立隔離的測試資料庫與合成資料（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。

---

## 1. 五層測試金字塔與工具標準

| 測試層級               | 指定工具                         | 核心驗收重點                                                                        |
| :--------------------- | :------------------------------- | :---------------------------------------------------------------------------------- |
| **後端單元測試**       | `JUnit`                          | 領域商業規則（Domain Logic）、純函式計算與邊界條件。                                |
| **後端整合測試**       | `Testcontainers` + `JUnit`       | 真實 PostgreSQL 連線、Flyway 遷移驗證（空庫初始化與版本升級）、完整 API JSON 契約。 |
| **前端單元／元件測試** | `Vitest`                         | UI 元件渲染、表單欄位驗證、前端狀態管理及 API 錯誤訊息呈現。                        |
| **端到端測試（E2E）**  | `Playwright`                     | 登入驗證（如適用）、跨頁面主要業務流程、角色權限隔離與失敗回饋。                    |
| **部署後冒煙測試**     | `HTTP` / `Playwright smoke test` | 驗證 `/actuator/health`、`/api/v1/status` 及核心唯讀／核心流程在目標環境正常運作。  |

## 2. CI 品質門檻與證據保存規範

- **release 正式 PR 必跑檢查（Pull Request Gate）**：
  - **前端**：Lint、TypeScript 型別檢查（`typecheck`）、單元測試（`Vitest`）與建置（`build`）。
  - **後端**：`Maven verify`、單元與整合測試（`Testcontainers`）及打包建置。
  - **阻擋規則**：release PR 任何必要檢查失敗**嚴禁合併（Merge）**；尚未配置或受限未執行的項目須明確留存紀錄。
- **E2E 與覆蓋率規則**：
  - E2E 測試於具備完整測試環境（`SIT`／`UAT` 或完整 Docker 整合環境）時執行；**正式發布（`PROD`）前必須完成核心流程 E2E 測試**。
  - 測試覆蓋率初始門檻由首案依實測基線（Baseline）提出，經負責人核准後鎖定為後續門檻。
- **必須留存的交付證據**：每次測試與發布必須綁定並保存**測試報告、精確 `commit SHA`、建置產物結果及發布驗證紀錄**（沿用 [測試與發布通則](testing-and-release.md)）。

## 關聯文件

- [APP 開發規範 v1.0](app-development-standard.md) · [APP 部署規範 v1.1](app-deployment-standard.md) · [測試、交付與發布](testing-and-release.md)

## AI 交付前自檢清單（Testing Checklist）

- [ ] 自動化測試是否同時涵蓋「正常情境」與「錯誤／邊界情境」（無效輸入、權限阻擋、狀態衝突）？
- [ ] 受環境限制無法執行的測試項目（如無 Docker 跑 Testcontainers），是否已在驗收紀錄中誠實標註「未執行與原因」？
- [ ] 測試是否使用獨立測試資料庫與合成資料，未對正式環境執行任何寫入測試？

非 release 分支不執行遠端 CI/CD，安全檢查後可保存 WIP；完整品質門檻與 AQG 依 [XK-DOC-0046 v1.3](development-workflow.md)。不得降低既有高風險測試門檻。
