---
id: XK-DOC-0042
kind: document
title: APP 開發規範 v1.0
status: confirmed
version: "1.0"
source: "doc/04_engineering/app-development-standard.md"
decision: "2026-11-25.md"
related:
  - XK-DOC-0023
  - XK-DOC-0040
  - XK-DOC-0041
visibility: internal
indexable: true
---

# APP 開發規範 v1.0

[原始文件](../doc/04_engineering/app-development-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-development-standard.md)

> **AI 架構與開發最高紅線**：
>
> 1. **模組化單體隔離（Modular Monolith）**：後端業務模組依領域（Domain）劃分，**嚴禁跨模組直接呼叫或操作其他模組的資料存取層（Repository / DAO）**，模組間互動必須透過明確定義的公開 Service 接口或事件。
> 2. **防過度設計原則**：**不預設微服務架構**、**單租戶優先**（多租戶架構須另行審議）、**認證方案依個案審議（嚴禁未經確認自行實作 JWT 或自建密碼系統）**。
> 3. **開案骨架優先（Walking Skeleton）**：新案必須先建立可正常啟動的前後端、測試資料庫與 CI 流水線並驗證通過後，才允許開始開發業務功能。
> 4. **範本狀態誠實原則**：`xk-template-app` 僅為後續規劃項目，在其實作與測試正式通過前，**嚴禁宣稱範本已完成或直接引用為已驗證基準**。

---

## 1. 適用範圍與標準技術棧

- **適用對象**：所有 `xk-app-*` 新建專案一律強制套用；既有系統採漸進式導入（依 [2026-11-25 決議](../10_decisions/2026-11-25.md) 執行）。
- **核心技術棧**：
  - **前端**：React + TypeScript + Vite
  - **後端**：Spring Boot + Maven（Java）
  - **資料庫與遷移**：PostgreSQL + Flyway（統一由後端維護唯一資料庫來源）
  - **版本基準**：沿用 [架構選擇與系統分工](architecture.md)，並於首案驗證通過後記錄實際採用版本。

## 2. 標準 Monorepo 目錄結構

所有網站專案沿用[共用首層結構](website-project-readme-template.md)；APP 專案的 Docker Compose 設定統一置於根目錄，前端與後端分別從 `frontend/` 與 `backend/` 獨立建置：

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

## 3. 程式碼、契約與安全規範

- **文件必填項目**：`README.md` 必須完整記錄專案用途、環境需求、本機啟動、測試指令、部署方式與版本資訊。
- **機密隔離**：`.env` 與任何真實憑證、金鑰嚴禁提交至版控（僅提供不含敏感值的 `.env.example`，遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。
- **前後端契約一致**：API 端點與 JSON 回應格式嚴格遵循 [API 契約與資料變更](api-and-data.md)（`XK-DOC-0040`）；前端 TypeScript 型別定義、表單驗證邏輯與錯誤碼處理必須與後端契約完全對齊。
- **協作與審查**：所有功能開發與修改一律依 [任務、分支與合併](development-workflow.md) 透過 Pull Request（PR）進行審查。

## 4. 開案與啟動驗收門檻（Kickoff Gate）

1. **規格確認**：動工前先確認主要業務流程、角色權限邊界、資料模型（ERD）、API 契約、目標環境及驗收條件（Acceptance Criteria）。
2. **基礎骨架驗證**：建立具備 `frontend/`、`backend/`、測試資料庫與 GitHub Actions CI 的最小可運行骨架並通過整合測試後，方可進入正式功能開發。

## 關聯文件與決議

- [APP 測試](app-testing-standard.md) · [APP 部署](app-deployment-standard.md) · [2026-11-25 決議](../10_decisions/2026-11-25.md)

## AI 交付前自檢清單（APP Development Checklist）

- [ ] 後端業務模組是否嚴格遵守 Modular Monolith，無任何跨模組直接呼叫其他模組 Repository／DAO 的行為？
- [ ] 是否維持單租戶優先，且未在未經審議的情況下自行實作微服務或自建 JWT 認證？
- [ ] `.env` 與任何真實 API Key、密碼是否已排除於 Git 版控之外（僅保留 `.env.example`）？
