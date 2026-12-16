# GitHub 開發、測試與發布流程

> **狀態：已封存**｜僅供溯源，不作現行規範。

## 儲存庫與責任

公司庫保存規劃、決議與品牌資產。官網沿用 [xk-website 的 CI 與 Pages 流程](https://github.com/xk2022/xk-website/blob/main/.github/workflows/ci.yml)。本章的雙工作範例供 AI 產品庫採用，目前屬規格範例。

| 變更 | PR 階段 | 發布階段 |
| --- | --- | --- |
| 官網（xk-website） | 沿用該庫現行 CI | 現行流程為 GitHub Actions → GitHub Pages；正式上線將切換 Vercel（TODO Pending 驗收，見[決議第 1 節](../../decisions/2026-11-20.md)） |
| 產品前端 | Node 24、乾淨安裝、lint、型別檢查與 production build | 依目標環境設定 API origin；平台待確認 |
| 產品後端 | Java 21、Maven Wrapper、PostgreSQL 17／pgvector 0.8.5、Flyway 與測試 | 建置映像，記錄 digest，staging 驗收後核准 production |
| 文件 | 檢查相對連結、Markdown、YAML 及跨章設定名稱 | 提交與版本可追溯 |

## 產品 CI 範例

範例假設產品庫有 `frontend/app/` 與 `backend/ai-business-assistant/`。前端提交值為 `24` 的 `.nvmrc`、`package-lock.json`，並提供 `lint`、`typecheck`、`build` 指令；後端提交 Maven Wrapper 與產品 POM。目錄與指令須對照產品庫實際布局。以下 workflow 只驗證，不執行部署。

```yaml
name: Product CI
on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  frontend:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: frontend/app
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version-file: frontend/app/.nvmrc
          cache: npm
          cache-dependency-path: frontend/app/package-lock.json
      - run: npm ci
      - run: npm run lint
      - run: npm run typecheck
      - run: npm run build
        env:
          NEXT_PUBLIC_API_BASE_URL: http://localhost:8080

  backend:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: backend/ai-business-assistant
    services:
      postgres:
        image: pgvector/pgvector:0.8.5-pg17-bookworm
        env:
          POSTGRES_DB: xk_ci
          POSTGRES_USER: xk_ci
          POSTGRES_PASSWORD: ci_only
        ports: ["5432:5432"]
        options: >-
          --health-cmd "pg_isready -U xk_ci -d xk_ci"
          --health-interval 10s --health-timeout 5s --health-retries 5
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: '21'
          cache: maven
          cache-dependency-path: backend/ai-business-assistant/pom.xml
      - run: ./mvnw --batch-mode clean verify
        env:
          SPRING_PROFILES_ACTIVE: test
          DB_URL: jdbc:postgresql://localhost:5432/xk_ci
          DB_USERNAME: xk_ci
          DB_PASSWORD: ci_only
```

## 分支、驗收與版本

- 依產品庫分支規則從整合分支開 feature branch，使用 `feat`、`fix`、`docs` 或 `ci` 描述變更。PR 說明範圍、測試命令、實際結果與尚待確認事項。
- 後端整合測試必須實際啟動 Spring context、執行 Flyway 並查詢 `vector`。AI 測試使用測試替身與合成文件。另行執行真實模型驗收時，由受控環境注入 OpenAI 金鑰。
- 分開建置成功尚不足以驗證瀏覽器整合。在聯合測試環境啟動兩個成品，檢查 `/actuator/health`、瀏覽器呼叫 `/api/v1/status`、CORS 與失敗畫面。`/api/v1/status` 的回應須符合統一格式 `{code, message, data, timestamp}`（[決議第 7 節](../../decisions/2026-11-20.md)）。
- 產品庫採用時將 actions 固定至經審查的 commit SHA，並由維護者定期更新。發版記錄 commit、映像 digest、migration 版本及 staging 驗收結果。部署核准與回復程序見[部署章](04_deployment-architecture.md)。
