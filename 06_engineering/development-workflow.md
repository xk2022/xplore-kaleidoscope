---
id: XK-DOC-0046
kind: document
title: 任務、分支與合併
status: confirmed
version: "1.2"
source: "doc/04_engineering/development-workflow.md"
related:
  - XK-DOC-0008
  - XK-DOC-0017
  - XK-DOC-0023
  - XK-DOC-0041
  - XK-DOC-0047
---

# 任務、分支與合併

[原始文件](../doc/04_engineering/development-workflow.md) · [遷移時版本](https://github.com)

> **AI Git 操作與 CI/CD 節流最高紅線**：
>
> 1. **嚴格遵守授權交付層級**：開始任務前必須確認本次任務被授權到哪一級（`本機預覽`、`推送分支`、`合併` 或 `部署`）。**未獲明確「合併」或「部署」授權前，嚴禁執行 `git merge`、合併 PR 或觸發任何生產部署**。
> 2. **本地優先才准推送（Local-First Gate）**：Codex 與工程師必須先在本地環境跑通 `lint`、`typecheck`、單元測試與 `build`，**確認零錯誤後才允許 `git push`**，嚴禁把 GitHub Actions 當作遠端除錯編譯器反覆試錯。
> 3. **禁止工作分支觸發重型 CI 與定時排程**：工作分支（`feat/*`、`fix/*`）單純 `push` 不觸發完整建置或瀏覽器測試；**全庫嚴禁設定每小時／每 30 分鐘的 `schedule` 定時排程**，跨庫同步一律改用 `workflow_dispatch`（手動觸發）。
> 4. **提交前安全檢查**：每次 `git commit` 前，必須先檢查 `git diff` 確認無憑證、金鑰或真實客戶資料（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。

---

## 1. INFRA-001｜AI-Native CI/CD 治理與五級驗證（2026-12-04 核准方向）

適用所有 XK SYSTEM 現有及新建 Repository、AI/Codex 任務及客戶交付庫。核心目標為**節省遠端運算資源而非減少必要驗證**；既有合約、安全及分支保護要求優先。

### 1.1 五級驗證門檻（L0～L4）

| 層級     | 執行時機                | 強制驗證要求                                                                   |
| :------- | :---------------------- | :----------------------------------------------------------------------------- |
| **`L0`** | 每次本機修改            | 本機語法、Lint、型別檢查（適用項）。                                           |
| **`L1`** | 功能模組修改            | 本機受影響單元測試及 API 契約測試。                                            |
| **`L2`** | 任務卡完成前            | 本機完整適用測試、`build` 建置、整合驗證與證據留存。                           |
| **`L3`** | PR 正式驗收             | 最新 `head SHA` 的必要遠端完整 CI；PR 轉為 Ready for Review 或內容變更後重驗。 |
| **`L4`** | `main` 整合、發布與交付 | 必要整合檢查；發布前完整適用 E2E、安全掃描、Migration、部署與 Smoke 驗收。     |

- **分層執行與高風險保護**：開發分支 `push` 與 Draft PR 預設不觸發完整遠端 CI（僅保留必要輕量檢查）；純文件變更只跑文件驗證；前後端依變更路徑與依賴範圍選擇測試（無法判定影響時擴大驗證）。**涉及付款、退款、庫存、權限、派工、證照、資料庫 Migration、共用模組（`xk-base` / `xk-upms` / `xk-adm`）及安全設定時，嚴禁省略完整適用測試**。
- **誠實與熔斷原則**：不得繞過 `required checks`、偽造成功或以本機結果冒充遠端結果。若 GitHub Actions 額度不足，則標記為 `BLOCKED_CI`，維持 Draft 或待驗收狀態，**嚴禁擅自合併或發布**。

### 1.2 Workflow 節流與 Artifact 保存治理

| 控制面向                | 強制規範與設定標準                                                                                                                                                   | 執行目的                                     |
| :---------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------- |
| **工作分支命名**        | 從指定整合分支（如 `main`）切出獨立工作分支，採 `feat/<主題>`、`fix/<主題>`、`docs/<主題>`、`ci/<主題>` 命名；**嚴禁直接推送主幹**。                                 | 隔離變更範圍，防止誤觸主分支自動部署。       |
| **觸發時機與 Draft PR** | 工作分支一般 `push` 不跑完整 CI；統一於**建立或更新 Pull Request（目標為 `main` 且 `draft == false`）**或手動核准時觸發。                                            | 避免修改過程頻繁推送導致重複跑建置。         |
| **純文件變更忽略**      | 所有程式庫的 CI Workflow 必須設定 `paths-ignore`（排除 `**.md`、`docs/**`、`.gitignore`）。                                                                          | 修改說明文件或驗收紀錄時，零消耗 CI 額度。   |
| **並行自動取消**        | 避免 `push` / `pull_request` 重複觸發；品質驗證（CI）一律設 `cancel-in-progress: true` 取消過時執行，正式部署（CD）一律設 `cancel-in-progress: false` 確保發布完整。 | 消除重複建置消耗，同時保護正式發布不被中斷。 |
| **排程禁令**            | **嚴禁使用 `on: schedule`**，定期同步一律改用 `workflow_dispatch` 手動觸發。                                                                                         | 徹底消除空轉排程消耗。                       |

| Artifact 產物類型             | 預設保存天數         | 治理要求                                                                                                             |
| :---------------------------- | :------------------- | :------------------------------------------------------------------------------------------------------------------- |
| **一般 CI 報告與 build 產物** | `1 天`               | 一般成功執行不重複上傳大型截圖或完整證據包。                                                                         |
| **PR 報告、失敗截圖與 trace** | `3 天`               | 僅上傳排查失敗所需之必要檔案。                                                                                       |
| **正式驗收、UAT、交付證據**   | 依合約及治理要求封存 | 封存至已授權隔離儲存；保留原始失敗與重測、命令、結果、SHA、環境、時間、Checksum 與可讀取位置（先驗證可讀性再清理）。 |

- **成本與基線紀律**：新增現金支出為零；未經核准不得採購或修改計費設定，亦不得擅刪既有證據或將機密／客戶資料提交至公共庫。各庫對齊時應提交對齊 PR，更新 `AGENTS.md` / `README.md`、Workflow 與回滾證據（目標使遠端完整 CI 次數、計費分鐘與儲存 GB-hours 較基線降低至少 80%）。

---

## 2. 標準執行三步驟（Standard Workflow）

1. **啟動環境與授權盤點**：
   - 讀取目標儲存庫的 `README.md`、適用的 `AGENTS.md`、套件設定檔（`package.json` / `pom.xml`）及 `.github/workflows/` CI 設定。
   - 明確核對本次任務的**需求範圍、目標基準分支（Base Branch）、驗收條件（Acceptance Criteria）與授權交付方式**。
2. **本地開發、全綠驗證與規範提交**：
   - 從目標庫指定的整合分支切出工作分支，執行 `L0`～`L2` 本地驗證。
   - Commit Message 統一採用 Conventional Commits 前綴（`feat:`、`fix:`、`docs:`、`ci:`）清楚說明主要變更。
   - **提交與推送前必須完成本地實測**（確認測試通過且版本一致），並檢視 `git diff` 排除無關或敏感檔案。
3. **發起 PR 與審查合併**：
   - 推送分支後建立 Pull Request（未完全就緒前先設為 Draft PR），PR 描述必須完整載明：**變更目的、影響範圍、本地驗證命令與實際結果、尚待確認事項**。
   - 若本輪獲得合併授權，合併前必須再次核對 `base` 分支、`head` 分支與實際檔案差異，並確認 `L3` 必要檢查已通過（留意目標分支合併後是否會觸發 `L4` 自動部署）。

---

## 3. 四級交付方式與完成條件（Delivery Gates）

| 約定交付方式       | 強制完成條件（Definition of Done）                                                                              |
| :----------------- | :-------------------------------------------------------------------------------------------------------------- |
| **本機預覽**       | 提供可重現的本地啟動步驟、本機預覽網址（如 `http://127.0.0.1:3000`）與實際操作／測試紀錄（通過 `L0`～`L2`）。   |
| **推送分支**       | 遠端工作分支可讀取，且最新提交的 `commit SHA` 與本地受測通過版本完全一致（若有開 PR 則附上 PR 連結）。          |
| **合併（Merge）**  | PR 已正式合併（僅限獲得明確合併授權時執行），且目標分支已可讀取預期變更並通過目標分支 `L3` / `L4` 檢查。        |
| **部署（Deploy）** | 核對目標環境、實際發布版本（`commit SHA` / `digest`）、公開或測試可用網址，並完成主要流程 Smoke Test 證據留存。 |

---

## 4. 標準任務完成回報格式

每次任務結束回報時，必須依以下結構填寫實際證據（嚴禁留白或虛構狀態）：

> **回報範例（格式示意）**：調整詢價表單欄位提示；已於本地實測空白與合法輸入通過（`L0`～`L2` 通過）。本地建置與測試結果已填於 PR。提交為 `<SHA>`，合併至 `<目標分支>`（若僅授權推送分支則註明「僅推送分支，未合併」），CI 結果為 `<狀態或連結>`；尚待確認事項為 `<具體項目>`。

---

## 5. 標準低耗能 CI 範本（`.github/workflows/ci.yml`）

以下範本供程式碼儲存庫建立或優化 `L3` CI 時直接套用（純文件知識庫不套用此工作流程）：

```yaml
name: CI Quality Gate

on:
  pull_request:
    branches:
      - main
    types: [opened, synchronize, reopened, ready_for_review]
    paths-ignore:
      - "**.md"
      - "docs/**"
      - ".gitignore"
      - "LICENSE"
  workflow_dispatch:

concurrency:
  group: github.workflow -{{ github.ref }}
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
          node-version: "24"
          cache: "npm"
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
```

---

## 關聯文件與歷史依據

- [工程規範總入口 v1.4](README.md)（`XK-DOC-0008`） · [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`） · [APP 部署規範 v1.1](app-deployment-standard.md)（`XK-DOC-0041`） · [文件維護指引](../AGENTS.md)（`XK-DOC-0017`）
- [Week 03 Git 工作流程](../doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-03/05_github-workflow.md)（僅供歷史溯源，勿直接引用）

## INFRA-002 文件專屬例外

負責人核准 INFRA-002 公司文件的分支、commit、push、PR，僅在必要治理及文件 checks 通過後合併；其他 NO_REMOTE、BLOCKED_CI、工程凍結及發布限制不變。規劃見 [雲端主機與部署平台規範候選](cloud-hosting-standard.md)（`XK-DOC-0067`）。
