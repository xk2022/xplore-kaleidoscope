---
id: XK-DOC-0008
kind: document
title: 工程規範
status: confirmed
version: "1.2"
source: "doc/04_engineering/README.md"
decision:
  - XK-DEC-0002
  - XK-DEC-0003
---

# 工程規範

[原始文件](../doc/04_engineering/README.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/README.md) · 原文待核事項見[遷移報告](../migration-report.md)

本目錄為探索萬象科技（XK SYSTEM）所有程式碼儲存庫（`xk-website`、`xk-website-showcase`、`xk-app-*` 等）之最高技術與開發準則。**所有 AI Agent（如 Codex）在執行開發、重構、CI 設定或發布任務前，必須依下方順序與路由讀取對應規範並嚴格遵守。**

> **AI 工程執行與 CI/CD 節流最高紅線**：
>
> 1. **先讀目標庫環境**：動手寫程式前，**必須先讀取目標儲存庫（Target Repo）根目錄的 `README.md` 與 `AGENTS.md`**，確認啟動指令、技術棧版本、分支保護規則與本地驗證指令。
> 2. **本地優先才准推送（Local-First Gate）**：必須先在本地完成 `lint`、`typecheck`、測試與 `build` 並確認全綠，**才允許執行 `git push`**；嚴禁把 GitHub Actions 當作遠端除錯編譯器。
> 3. **CI/CD 額度節流紅線**：**嚴禁設定 `on: schedule` 定時排程**；工作分支推送不觸發重型 CI，統一於 PR（非 Draft）或 `workflow_dispatch` 觸發，並排除純文件變更（詳見 `XK-DOC-0046` v1.1）。
> 4. **授權邊界與狀態隔離**：通過本地測試或 CI **不等於授權合併或部署**；規範內標註 `Confirmed` 為核准依據，`TODO Pending` 為待驗證方向（嚴禁當成定案實作）；未實際執行並留存證據的項目嚴禁標記為通過（產品庫實際版本與驗收紀錄由該庫自行維護）。

---

## 1. 依開發任務類型的強制閱讀順序（開案與全流程）

| 開發任務類型                  | 強制閱讀順序（SSOT）                                                                                                                                                                                                                                                                                          |
| :---------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **靜態網站或提案展示**        | 1. [網站 Repo 命名](website-repository-naming.md)（`XK-DOC-0049`）<br>2. [任務、分支與合併 v1.1](development-workflow.md)（`XK-DOC-0046`）<br>3. [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）                                                                                                  |
| **有收件或資料庫的業務系統**  | 1. [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）<br>2. [API 契約與資料變更](api-and-data.md)（`XK-DOC-0040`）<br>3. [任務、分支與合併 v1.1](development-workflow.md)（`XK-DOC-0046`）<br>4. [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）                                              |
| **APP Web 應用系統**          | 1. [APP 開發規範 v1.0](app-development-standard.md)（`XK-DOC-0042`）<br>2. [APP 部署規範 v1.1](app-deployment-standard.md)（`XK-DOC-0041`）<br>3. [APP 測試與品質規範 v1.0](app-testing-standard.md)（`XK-DOC-0044`）<br>4. [APP 維運規範 v1.0](../07_operations/app-operations-standard.md)（`XK-DOC-0043`） |
| **文件問答（RAG / AI 應用）** | 1. [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）<br>2. [文件問答整合與驗收](ai-integration.md)（`XK-DOC-0039`）<br>3. [API 契約與資料變更](api-and-data.md)（`XK-DOC-0040`）<br>4. [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）                                                       |

---

## 2. AI 單次任務快速路由（依當前工作讀取）

| 當前開發工作                | 必讀規範（SSOT）                                                                                                                                                                                 | 核心檢查重點                                                                            |
| :-------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------- |
| **開新專案與建立 Repo**     | [Repo 命名規範](website-repository-naming.md)（`XK-DOC-0049`）<br>[README 範本](website-project-readme-template.md)（`XK-DOC-0048`）                                                             | 確認五種前綴分類、統一首層結構（`frontend/`），既有舊庫不觸發改名。                     |
| **技術選型與系統分工**      | [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）<br>[APP 開發規範 v1.0](app-development-standard.md)（`XK-DOC-0042`）                                                                      | SEO 公開頁用 Next.js、權限互動系統用 React + Vite + Spring Boot；單應用與模組隔離優先。 |
| **後端 API 與資料庫變更**   | [API 契約與資料變更](api-and-data.md)（`XK-DOC-0040`）                                                                                                                                           | `/api/v1`、統一 JSON 四欄位封裝、Flyway 不可修改已套用版本。                            |
| **AI 文件問答與整合**       | [文件問答整合與驗收](ai-integration.md)（`XK-DOC-0039`）                                                                                                                                         | 單文件檢索隔離、缺依據回傳 `code: "0000"` 與「待確認」。                                |
| **Git 分支、PR 與 CI 設定** | [任務、分支與合併 v1.1](development-workflow.md)（`XK-DOC-0046`）                                                                                                                                | 分支命名、Draft PR 隔離、低耗能 `ci.yml` 範本與標準回報格式。                           |
| **測試驗收、頁尾與部署**    | [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）<br>[APP 測試規範 v1.0](app-testing-standard.md)（`XK-DOC-0044`）<br>[APP 部署規範 v1.1](app-deployment-standard.md)（`XK-DOC-0041`） | 正式版移除展示標記、頁尾署名規則、四環境隔離與鎖定 `commit SHA` 部署。                  |

---

## 3. 完整工程文件清冊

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

## 關聯決議與歷史依據

- **現行技術決議**：[2026-11-20 文件對齊決議](../10_decisions/2026-11-20.md)（`XK-DEC-0002`） · [2026-11-25 APP 工程規範決議](../10_decisions/2026-11-25.md)（`XK-DEC-0003`）
- **歷史原稿（僅供溯源，勿直接引用）**：[Week 03 技術原稿](../doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-03)
