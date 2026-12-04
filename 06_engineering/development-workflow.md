---
id: XK-DOC-0046
kind: document
title: 任務、分支與合併
status: confirmed
version: "1.1"
source: "doc/04_engineering/development-workflow.md"
related:
  - XK-DOC-0017
  - XK-DOC-0023
  - XK-DOC-0041
  - XK-DOC-0047
visibility: internal
indexable: true
---

# 任務、分支與合併

[原始文件](../doc/04_engineering/development-workflow.md) · [遷移時版本](https://github.com) · 原文待核事項見[遷移報告](../migration-report.md)

> **AI Git 操作與 CI/CD 節流最高紅線**：
>
> 1. **嚴格遵守授權交付層級**：開始任務前必須確認本次任務被授權到哪一級（`本機預覽`、`推送分支`、`合併` 或 `部署`）。**未獲明確「合併」或「部署」授權前，嚴禁執行 `git merge`、合併 PR 或觸發任何生產部署**。
> 2. **本地優先才准推送（Local-First Gate）**：Codex 與工程師必須先在本地環境跑通 `lint`、`typecheck`、單元測試與 `build`，**確認零錯誤後才允許 `git push`**，嚴禁把 GitHub Actions 當作遠端除錯編譯器反覆試錯。
> 3. **禁止工作分支觸發重型 CI 與定時排程**：工作分支（`feat/*`、`fix/*`）單純 `push` 不觸發完整建置或瀏覽器測試；**全庫嚴禁設定每小時／每 30 分鐘的 `schedule` 定時排程**，跨庫同步一律改用 `workflow_dispatch`（手動觸發）。
> 4. **提交前安全檢查**：每次 `git commit` 前，必須先檢查 `git diff` 確認無憑證、金鑰或真實客戶資料（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。

---

## 1. 分支策略與 CI/CD 額度節流規範（Cost & Quota Control）

為避免私有儲存庫（Private Repo）及多專案並發開發耗盡 GitHub Actions 額度，所有儲存庫的分支操作與 `.github/workflows/` 必須嚴格遵守以下配置：

| 控制面向                   | 強制規範與設定標準                                                                                                                                                                                                              | 執行目的                                       |
| :------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :--------------------------------------------- |
| **工作分支命名**           | 從指定整合分支（如 `main`）切出獨立工作分支，採 `feat/<主題>`、`fix/<主題>`、`docs/<主題>`、`ci/<主題>` 命名；**嚴禁直接推送主幹**。                                                                                            | 隔離變更範圍，防止誤觸主分支自動部署。         |
| **觸發時機與 Draft PR**    | 工作分支一般 `push` 不跑完整 CI；統一於**建立或更新 Pull Request（目標為 `main`）**時觸發。AI 仍在反覆修改階段時一律開為 **Draft PR**（Workflow 應略過 `draft == true`），確認完成並轉為 **Ready for Review** 後才執行雲端 CI。 | 避免修改過程頻繁推送導致重複跑建置。           |
| **純文件變更忽略**         | 所有程式庫的 CI Workflow 必須設定 `paths-ignore`（排除 `**.md`、`docs/**`、`.gitignore`）。                                                                                                                                     | 修改說明文件或驗收紀錄時，零消耗 CI 額度。     |
| **並行自動取消**           | 所有 Workflow 必須設定 `concurrency`（`group: ${{ github.workflow }}-${{ github.ref }}`，`cancel-in-progress: true`）。                                                                                                         | 同一分支連續推送時，自動中斷未跑完的舊任務。   |
| **排程禁令與重型測試分層** | **嚴禁使用 `on: schedule`**（一律改為 `workflow_dispatch` 手動觸發）；PR 階段僅跑輕量檢查與單元測試，耗時的 Playwright 多尺寸瀏覽器測試僅於合併前最終確認或發布前手動執行。                                                     | 徹底消除空轉排程與 Private Repo 重型容器耗時。 |

---

## 2. 標準執行三步驟（Standard Workflow）

1. **啟動環境與授權盤點**：
   - 讀取目標儲存庫的 `README.md`、適用的 `AGENTS.md`、套件設定檔（`package.json` / `pom.xml`）及 `.github/workflows/` CI 設定。
   - 明確核對本次任務的**需求範圍、目標基準分支（Base Branch）、驗收條件（Acceptance Criteria）與授權交付方式**。
2. **本地開發、全綠驗證與規範提交**：
   - 從目標庫指定的整合分支切出工作分支。
   - Commit Message 統一採用 Conventional Commits 前綴（`feat:`、`fix:`、`docs:`、`ci:`）清楚說明主要變更。
   - **提交與推送前必須完成本地實測**（確認測試通過且版本一致），並檢視 `git diff` 排除無關或敏感檔案。
3. **發起 PR 與審查合併**：
   - 推送分支後建立 Pull Request（未完全就緒前先設為 Draft PR），PR 描述必須完整載明：**變更目的、影響範圍、本地驗證命令與實際結果、尚待確認事項**。
   - 若本輪獲得合併授權，合併前必須再次核對 `base` 分支、`head` 分支與實際檔案差異，並確認必要檢查已通過（留意目標分支合併後是否會觸發自動部署）。

---

## 3. 四級交付方式與完成條件（Delivery Gates）

| 約定交付方式       | 強制完成條件（Definition of Done）                                                                              |
| :----------------- | :-------------------------------------------------------------------------------------------------------------- |
| **本機預覽**       | 提供可重現的本地啟動步驟、本機預覽網址（如 `http://127.0.0.1:3000`）與實際操作／測試紀錄。                      |
| **推送分支**       | 遠端工作分支可讀取，且最新提交的 `commit SHA` 與本地受測通過版本完全一致（若有開 PR 則附上 PR 連結）。          |
| **合併（Merge）**  | PR 已正式合併（僅限獲得明確合併授權時執行），且目標分支已可讀取預期變更並通過目標分支 CI。                      |
| **部署（Deploy）** | 核對目標環境、實際發布版本（`commit SHA` / `digest`）、公開或測試可用網址，並完成主要流程 Smoke Test 證據留存。 |

---

## 4. 標準任務完成回報格式

每次任務結束回報時，必須依以下結構填寫實際證據（嚴禁留白或虛構狀態）：

> **回報範例（格式示意）**：調整詢價表單欄位提示；已於本地實測空白與合法輸入通過。本地建置與測試結果已填於 PR。提交為 `<SHA>`，合併至 `<目標分支>`（若僅授權推送分支則註明「僅推送分支，未合併」），CI 結果為 `<狀態或連結>`；尚待確認事項為 `<具體項目>`。

## 關聯文件與歷史依據

- [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`） · [APP 部署規範 v1.1](app-deployment-standard.md)（`XK-DOC-0041`） · [文件維護指引](../AGENTS.md)（`XK-DOC-0017`）
- [Week 03 Git 工作流程](../doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-03/05_github-workflow.md)（僅供歷史溯源，勿直接引用）

標準低耗能 .github/workflows/ci.yml（前端 Next.js / React + Vite 適用）

yaml
name: CI Quality Gate

on:
pull_request:
branches: - main
types: [opened, synchronize, reopened, ready_for_review]
paths-ignore: - '**.md' - 'docs/**' - '.gitignore' - 'LICENSE'
workflow_dispatch:

concurrency:
group: ${{ github.workflow }}-${{ github.ref }}
cancel-in-progress: true

permissions:
contents: read

jobs:
verify:
if: github.event_name == 'workflow_dispatch' || github.event.pull_request.draft == false
runs-on: ubuntu-latest
timeout-minutes: 10
defaults:
run:
working-directory: frontend

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Setup Node.js 24
        uses: actions/setup-node@v4
        with:
          node-version: '24'
          cache: 'npm'
          cache-dependency-path: frontend/package-lock.json

      - name: Install dependencies
        run: npm ci

      - name: Typecheck
        run: npm run typecheck

      - name: Lint
        run: npm run lint

      - name: Unit tests
        run: npm test

      - name: Production build
        run: npm run build

💡 給 Codex 批次改造其他 Repo 的派工提示詞（可直接複製使用）

如果你想直接請 Codex 幫你把現有的私有儲存庫（例如 xk-website-showcase 或各個展示專案）統一改成這個低耗能模式，可以直接貼上這段指令：
請依照 xplore-kaleidoscope 知識庫的 06_engineering/development-workflow.md（XK-DOC-0046 v1.1）檢查並優化本儲存庫的 .github/workflows/：

1. 移除所有 on: schedule 定時排程，改為 workflow_dispatch 手動觸發。
2. 工作分支一般 push 不觸發重型建置，改為針對 main 的 pull_request（且 draft == false）時才觸發。
3. 補齊 paths-ignore（排除 **.md、docs/**、.gitignore）、concurrency（cancel-in-progress: true）與 timeout-minutes: 10。
4. 本次僅在工作分支修改並提交 Draft PR，先在本地驗證 YAML 語法正確，勿直接合併。
   這份範本與派工指令可以直接幫你大幅壓低 GitHub Actions 用量！接下來你需要：
