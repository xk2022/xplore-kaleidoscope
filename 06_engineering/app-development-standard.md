---
id: XK-DOC-0042
kind: document
title: APP 開發規範 v1.0
status: reference
source: doc/04_engineering/app-development-standard.md
---

# APP 開發規範 v1.0

文件版本 1.0 · [原始文件](../doc/04_engineering/app-development-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-development-standard.md)

適用於 `xk-app-*` 新案；既有系統採漸進導入。依 [2026-11-25 決議](../10_decisions/2026-11-25.md) 執行。

## 架構

採 Monorepo + Modular Monolith：React + TypeScript + Vite 前端、Spring Boot + Maven 後端、PostgreSQL、Flyway。業務模組依領域劃分，禁止跨模組直接操作其他模組資料存取層；先保留清楚接口，不預設微服務。單租戶優先；多租戶另行審議。版本基準沿用 [架構規範](architecture.md)，在首案驗證後記錄實際版本。認證方案依個案審議，不預設 JWT。

## Repo 基準

所有網站沿用[共用首層結構](website-project-readme-template.md)。APP 的 Compose 設定放在根目錄，前端與後端分別從 `frontend/`、`backend/` 建置。

```text
xk-app-<topic>/
├── README.md
├── AGENTS.md
├── frontend/
├── backend/
│   └── src/main/resources/db/migration/
├── infrastructure/
├── tests/e2e/
├── docs/
├── .github/workflows/
├── compose.yaml
├── compose.dev.yaml
├── compose.prod.yaml
└── .env.example
```

README 須記錄用途、環境、啟動、測試、部署及版本。機密配置不得提交；migration 以後端唯一來源維護。API 遵循 [API 與資料規範](api-and-data.md)。前端型別、表單驗證及錯誤處理需與 API 契約一致。依 [開發流程](development-workflow.md) 進行 PR。

## 開案驗收

確認主要業務流程、角色權限、資料模型、API 契約、環境及驗收條件。首案建立可啟動的前後端、測試資料庫與 CI 後，才開始擴充功能。

後續建立 `xk-template-app`；實作與測試通過前不得宣稱範本已完成。
