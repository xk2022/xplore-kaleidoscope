---
id: XK-DOC-0008
kind: document
title: 工程規範
status: confirmed
version: "1.1"
source: "XK-DOC-0001 探索萬象科技公司知識庫"
---

# 工程規範

本目錄為探索萬象科技（XK SYSTEM）所有程式碼儲存庫（`xk-website`、`xk-website-showcase`、`xk-app-*` 等）之最高技術與開發準則。**所有 AI Agent（如 Codex）在執行開發、重構、CI 設定或發布任務前，必須依下方路由讀取對應規範並嚴格遵守。**

> **AI 工程執行最高紅線**：
>
> 1. **本地優先才准推送（Local-First Gate）**：必須先在本地完成 `lint`、`typecheck`、測試與 `build` 並確認全綠，**才允許執行 `git push`**；嚴禁把 GitHub Actions 當作遠端除錯編譯器。
> 2. **CI/CD 額度節流紅線**：**嚴禁設定 `on: schedule` 定時排程**；工作分支推送不觸發重型 CI，統一於 PR（非 Draft）或 `workflow_dispatch` 觸發，並排除純文件變更（詳見 `XK-DOC-0046` v1.1）。
> 3. **授權邊界隔離**：通過本地測試或 CI **不等於授權合併或部署**；未獲明確授權前，一律僅交付工作分支或 PR。
> 4. **誠實證據原則**：未實際執行並留存證據的測試項目，嚴禁標記為通過。

## 1. AI 任務快速路由（依當前工作讀取）

| 當前開發任務                | 必讀規範（SSOT）                                                                                                                                                                                 | 核心檢查重點                                                                            |
| :-------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------- |
| **開新專案與建立 Repo**     | [Repo 命名規範](website-repository-naming.md)（`XK-DOC-0049`）<br>[README 範本](website-project-readme-template.md)（`XK-DOC-0048`）                                                             | 確認五種前綴分類、統一首層結構（`frontend/`），既有舊庫不觸發改名。                     |
| **技術選型與系統分工**      | [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）<br>[APP 開發規範 v1.0](app-development-standard.md)（`XK-DOC-0042`）                                                                      | SEO 公開頁用 Next.js、權限互動系統用 React + Vite + Spring Boot；單應用與模組隔離優先。 |
| **後端 API 與資料庫變更**   | [API 契約與資料變更](api-and-data.md)（`XK-DOC-0040`）                                                                                                                                           | `/api/v1`、統一 JSON 四欄位封裝、Flyway 不可修改已套用版本。                            |
| **AI 文件問答與整合**       | [文件問答整合與驗收](ai-integration.md)（`XK-DOC-0039`）                                                                                                                                         | 單文件檢索隔離、缺依據回傳 `code: "0000"` 與「待確認」。                                |
| **Git 分支、PR 與 CI 設定** | [任務、分支與合併 v1.1](development-workflow.md)（`XK-DOC-0046`）                                                                                                                                | 分支命名、Draft PR 隔離、低耗能 `ci.yml` 範本與標準回報格式。                           |
| **測試驗收、頁尾與部署**    | [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）<br>[APP 測試規範 v1.0](app-testing-standard.md)（`XK-DOC-0044`）<br>[APP 部署規範 v1.1](app-deployment-standard.md)（`XK-DOC-0041`） | 正式版移除展示標記、頁尾署名規則、四環境隔離與鎖定 `commit SHA` 部署。                  |

## 2. 完整工程文件清冊

- [工程文件索引](overview.md)（`XK-DOC-0038`）
- [文件問答整合與驗收](ai-integration.md)（`XK-DOC-0039`）
- [API 契約與資料變更](api-and-data.md)（`XK-DOC-0040`）
- [APP 部署規範 v1.1](app-deployment-standard.md)（`XK-DOC-0041`）
- [APP 開發規範 v1.0](app-development-standard.md)（`XK-DOC-0042`）
- [APP 測試與品質規範 v1.0](app-testing-standard.md)（`XK-DOC-0044`）
- [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）
- [任務、分支與合併 v1.1](development-workflow.md)（`XK-DOC-0046`）
- [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）
- [XK SYSTEM 網站專案 README 範本](website-project-readme-template.md)（`XK-DOC-0048`）
- [XK SYSTEM 網站專案 Repo 命名規範](website-repository-naming.md)（`XK-DOC-0049`）
