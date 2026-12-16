---
id: XK-DOC-0042
kind: document
title: APP 開發規範 v1.3
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.3"
source: "XK-DEC-0009; XK-DEC-0006; doc/99_archive/04_engineering/app-development-standard.md"
decision:
  - XK-DEC-0003
  - XK-DEC-0006
  - XK-DEC-0009
related:
  - XK-DOC-0023
  - XK-DOC-0040
  - XK-DOC-0041
  - XK-DOC-0046
  - XK-DOC-0065
  - XK-DOC-0066
---

# APP 開發規範 v1.3

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：技術公版以 [architecture.md](architecture.md) 為準，本檔不另定規則。

[原始文件](../doc/99_archive/04_engineering/app-development-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-development-standard.md)

> **AI 架構與開發最高紅線**：
>
> 1. **模組化單體隔離（Modular Monolith）**：後端業務模組依領域（Domain）劃分，**嚴禁跨模組直接呼叫或操作其他模組的資料存取層（Repository / DAO）**，模組間互動必須透過明確定義的公開 Service 接口或事件。
> 2. **共用底座優先原則（`XK-DOC-0066`）**：新建任何具備權限控管、後台管理或資料庫 CRUD 的 `xk-app-*` 系統時，**嚴禁從零手寫統一回應封裝、RBAC 權限表或後台側邊欄框架**；必須優先沿用 `xk-base`、`xk-upms` 與 `xk-adm` 進行擴充開發。
> 3. **防過度設計原則**：**不預設微服務架構（不拆為多個 Maven 物理子模組）**、**單租戶優先**（多租戶架構須另行審議）、**認證方案依個案審議（嚴禁未經確認自行實作 JWT 或自建密碼系統）**。
> 4. **開案骨架優先（Walking Skeleton）**：新案必須先建立可正常啟動的前後端與測試資料庫，通過適用本機 L0～L2 及整合測試後，才允許開始開發業務功能；release 分支 CI/CD 依對應環境的獨立管理授權執行，不以未核准遠端 CI 作為日常開發前置條件。

---

## 1. 適用範圍與標準技術棧

- **適用對象**：所有 `xk-app-*` 新建專案一律強制套用；既有系統採漸進式導入（依 [2026-11-25 決議](../10_decisions/2026-11-25.md) `XK-DEC-0003` 執行）。
- **核心技術棧**：
  - **前端**：依 [XK SYSTEM 前端技術治理政策 V1.0](architecture.md)（董事長 2026-12-16 核定）：React + TypeScript 為預設生態系；管理後台及操作型系統優先 React + Vite（Tailwind CSS + shadcn/ui + Lucide），公開網站、品牌官網、電商及 SEO 導向產品優先 Next.js；Vue 3 為核准例外技術，Angular 為指定型技術。
  - **後端**：Java 21 + **Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31；2026-12-12 董事長裁示固定為後續所有專案標準版本，取代已於 2026/06/30 結束免費支援的 3.5.x）** + Maven（單一專案內以 Package 邏輯分層）
  - **資料庫與遷移**：PostgreSQL + Flyway（統一由後端維護唯一資料庫來源）
  - **版本基準**：沿用 [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`），後端版本固定 Spring Boot 4.2.x，並於各案驗證通過後記錄實際採用版本。

## 2. 標準 Monorepo 目錄結構

程式分支（非 main）沿用[共用首層結構](website-project-readme-template.md)；APP 專案的 Docker Compose 設定統一置於根目錄，前端與後端分別從 `frontend/` 與 `backend/` 獨立建置：

```text
xk-app-<topic>/
├── README.md
├── AGENTS.md
├── .editorconfig
├── frontend/
├── backend/
│   └── src/main/resources/db/migration/
├── infrastructure/
├── tests/e2e/
├── docs/
├── .github/workflows/        # 選配：骨架階段可省略，授權後由 ci/* 加入（XK-DEC-0009 R4）
├── compose.yaml
├── compose.dev.yaml
├── compose.prod.yaml
└── .env.example
```

## 3. 後端單體分層 Package 與設定管理規範

為兼顧乾淨架構依賴隔離與 AI 協作低認知負擔，單一 Spring Boot 專案內不拆分為多個 Maven 物理子模組，統一於 `com.xk.<專案名>` 下按領域與職責劃分 Package：

| Package 層級                                           | 類別命名後綴                            | 核心職責與依賴邊界                                                                                                                            |
| :----------------------------------------------------- | :-------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------- |
| `config/`                                              | `*Config` / `*Properties`               | 應用程式組裝、Bean 設定與環境屬性綁定。**業務程式碼內嚴禁散落 `@Value` 硬編碼**，一律透過 `@ConfigurationProperties` 強型別類別集中讀取設定。 |
| `domain.<領域>.controller/`                            | `*Controller`                           | 僅處理 HTTP 路由、參數驗證（Jakarta Validation）、呼叫對應 Service 並回傳 `ApiResponse<T>`。                                                  |
| `domain.<領域>.dto/`                                   | `*Request` / `*Query` / `*Response`     | 定義不可變 Java `record` 契約物件，與資料庫 Entity 徹底隔離。                                                                                 |
| `domain.<領域>.service/`                               | `*Service`                              | 核心業務邏輯與 `@Transactional` 交易邊界；跨領域協作僅能呼叫其他領域的公開 `*Service` 接口。                                                  |
| `domain.<領域>.repository/`<br>`domain.<領域>.entity/` | `*Repository`<br>`*Entity`              | Spring Data JPA 資料存取與資料庫實體映射（**僅限同領域 `*Service` 內部呼叫**）。                                                              |
| `client.<外部系統>/`                                   | `*Client`（介面）<br>`*Adapter`（實作） | 外部第三方服務串接（如 LLM、金流、LINE 通知）統一透過介面與實作類隔離外部協定細節。                                                           |

## 4. 程式碼、契約與安全規範

- **文件必填項目**：`README.md` 必須完整記錄專案用途、環境需求、本機啟動、測試指令、部署方式與版本資訊。
- **機密隔離**：`.env` 與任何真實憑證、金鑰嚴禁提交至版控（僅提供不含敏感值的 `.env.example`，遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。
- **前後端契約與風格一致**：API 端點與 JSON 回應格式嚴格遵循 [API 契約與資料變更 v1.1](api-and-data.md)（`XK-DOC-0040`）；命名與排版遵循 [前後端程式碼風格與命名規範 v1.1](code-style.md)（`XK-DOC-0065`）。
- **協作與審查**：所有功能開發與修改一律依 [任務、分支與合併 v1.8](development-workflow.md)（`XK-DOC-0046`）透過 Pull Request（PR）審查。以 GitHub 已保存來源開發；每次任務結束、暫停、交接及重要里程碑前，強制安全 Commit／Push 工作分支及遠端 SHA／Tree 讀回，不逐案要求一般保存核准。符合 V8 適用本機 L0～L2、獨立覆核、固定 Base／Head／候選 Merge Tree 且無適用整合阻擋者，開 PR 至 dev，經 GATE 1 後由工程開發部以標準 Merge Commit（`--merge`）合併（XK-DOC-0046 §2.1 合併權限規範）；必要測試、安全及明確整合禁令不因此解除。日常保存與 DEV 整合不得觸發 CI/CD 或部署。

## 5. 開案與啟動驗收門檻（Kickoff Gate）

1. **規格確認**：動工前先確認主要業務流程、角色權限邊界、資料模型（ERD）、API 契約、目標環境及驗收條件（Acceptance Criteria）。
2. **基礎骨架驗證**：建立具備 `frontend/`、`backend/` 與測試資料庫的最小可運行骨架，通過適用本機 L0～L2 及整合測試後，方可進入正式功能開發。release 分支低耗能 GitHub Actions CI/CD 的執行仍須依 V8 對應環境授權；此條取代舊文要求先執行 release CI 才可開發的歧義，不降低骨架、產品測試或發布門檻。

## 關聯文件與決議

- [APP 測試](app-testing-standard.md)（`XK-DOC-0044`） · [APP 部署](app-deployment-standard.md)（`XK-DOC-0041`） · [前後端程式碼風格 v1.1](code-style.md)（`XK-DOC-0065`） · [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`） · [2026-11-25 決議](../10_decisions/2026-11-25.md)（`XK-DEC-0003`）
- [INFRA-002 V8 管理決議](../10_decisions/2026-12-08-infra-002-v8.md)（`XK-DEC-0006`）；舊版條文與原授權紀錄由 Git 歷史保留。

## AI 交付前自檢清單（APP Development Checklist）

- [ ] 後端業務模組是否嚴格遵守 Modular Monolith，無任何跨模組直接呼叫其他模組 Repository／DAO 的行為？
- [ ] 是否優先沿用 `xk-base`、`xk-upms` 與 `xk-adm` 底座，且業務程式碼內無散落的 `@Value` 硬編碼？
- [ ] 是否維持單租戶優先，且未在未經審議的情況下自行實作微服務或自建 JWT 認證？
- [ ] `.env` 與任何真實 API Key、密碼是否已排除於 Git 版控之外（僅保留 `.env.example`）？

## 版本修訂紀錄｜v1.3（2026-12-11）

- 依董事長 2026-12-11 拍板（[XK-DEC-0009](../10_decisions/2026-12-11-git-governance-fixes.md) R4）：第 2 節目錄結構中 `.github/workflows/` 改為骨架階段選配（可省略，授權後由 `ci/*` 加入），並依 [XK-DOC-0048 v1.3 §2.1](website-project-readme-template.md) 專案類型目錄適用表辦理；其餘不變。
