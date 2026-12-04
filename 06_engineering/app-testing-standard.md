---
id: XK-DOC-0044
kind: document
title: APP 測試與品質規範 v1.0
status: reference
source: doc/04_engineering/app-testing-standard.md
---

# APP 測試與品質規範 v1.0

文件版本 1.0 · [原始文件](../doc/04_engineering/app-testing-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-testing-standard.md) · 原文待核事項見[遷移報告](../migration-report.md)

| 層級 | 工具 | 驗收重點 |
| --- | --- | --- |
| 後端單元 | JUnit | 領域規則與邊界條件 |
| 後端整合 | Testcontainers + JUnit | PostgreSQL、Flyway、API 契約 |
| 前端單元／元件 | Vitest | 元件、表單、狀態及錯誤呈現 |
| 端到端 | Playwright | 登入（如適用）、主要業務流程、權限與失敗回饋 |
| 部署後 | HTTP / Playwright smoke test | health、status、核心流程 |

## CI 品質門檻

每次 PR 執行前端 lint、型別檢查、測試與 build；後端 Maven verify、整合測試與建置。E2E 於具備完整測試環境時執行，發布前必須完成核心流程測試。必要檢查失敗不得合併；未配置或未執行須明確記錄，不得標為通過。覆蓋率初始門檻由首案依基線提出，待核准。

測試須涵蓋正常及錯誤情境、資料一致性、角色隔離（如適用）、空庫初始化與升級。使用獨立測試資料，避免對正式資料執行寫入測試。保留測試報告、commit SHA、建置結果及發布證據。

沿用 [測試與發布通則](testing-and-release.md)。


## INFRA-001 適用方式

原 CI 品質門檻中的每次 PR 完整驗證，調整為 PR 正式驗收（Ready for Review）及必要重驗；Draft 開發循環採本機 L0–L2。完整測試內容及必要合併關卡不變。依[公司 AI-Native CI/CD 治理](development-workflow.md)執行。
