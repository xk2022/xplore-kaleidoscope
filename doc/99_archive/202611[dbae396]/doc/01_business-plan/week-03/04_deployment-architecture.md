# 部署架構與環境設定

> **狀態：已封存**｜僅供溯源，不作現行規範。

## 發布邊界

| 元件 | 位置與流程 | 現況 |
| --- | --- | --- |
| XK 公司官網 | [獨立官網庫](https://github.com/xk2022/xk-website) 的 Actions 建置；階段一發布至 GitHub Pages，正式上線 Vercel | 階段一依[官網 workflow](https://github.com/xk2022/xk-website/blob/main/.github/workflows/ci.yml)管理；Vercel 實際部署 TODO Pending |
| AI 產品前端 | Node 24 建置 Next.js，建置時指定該環境公開 API origin | 正式平台、網域與發布流程待確認。Vercel 為方向 |
| AI 產品後端 | Maven 驗證 → 容器映像 → registry → VPS staging → 核准 production | 正式上線託管 TODO Pending（[決議第 1 節](../../decisions/2026-11-20.md)）；實際主機、映像與 HTTPS 驗收待確認 |
| 資料庫 | PostgreSQL 17、pgvector 0.8.5（TODO Pending：文件基準，驗證後轉 Confirmed）、持久化 volume；由後端透過內網連線 | 正式上線託管 TODO Pending（[決議第 1 節](../../decisions/2026-11-20.md)）；新環境須驗證實際版本、migration 與備份還原 |

下方 Docker Compose 與 Nginx 為本機整合、staging 與 Vercel 方案不可行時的備援範例，不是正式上線的既定方案。

## Docker Compose

以下是**產品庫未來的設定範例**。假設目錄為 `infrastructure/docker/`，並在同一目錄執行命令。`.env` 提供 `POSTGRES_DB`、`POSTGRES_USER`、`POSTGRES_PASSWORD` 與已建置的 `API_IMAGE`。首次本機驗證可用開發映像；staging 與 production 使用同一個已通過 CI 的映像 digest。AI 階段另外提供三個 OpenAI 環境變數。

```yaml
services:
  postgres:
    image: pgvector/pgvector:0.8.5-pg17-bookworm
    environment:
      POSTGRES_DB: ${POSTGRES_DB:?set POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER:?set POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?set POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U \"$$POSTGRES_USER\" -d \"$$POSTGRES_DB\""]
      interval: 10s
      timeout: 5s
      retries: 5
    networks: [app]
  api:
    image: ${API_IMAGE:?set API_IMAGE}
    environment:
      SPRING_PROFILES_ACTIVE: prod
      DB_URL: jdbc:postgresql://postgres:5432/${POSTGRES_DB:?set POSTGRES_DB}
      DB_USERNAME: ${POSTGRES_USER:?set POSTGRES_USER}
      DB_PASSWORD: ${POSTGRES_PASSWORD:?set POSTGRES_PASSWORD}
      OPENAI_API_KEY: ${OPENAI_API_KEY:-}
      OPENAI_CHAT_MODEL: ${OPENAI_CHAT_MODEL:-}
      OPENAI_EMBEDDING_MODEL: ${OPENAI_EMBEDDING_MODEL:-}
    depends_on:
      postgres:
        condition: service_healthy
    expose: ["8080"]
    networks: [app]
  nginx:
    image: ${NGINX_IMAGE:?set NGINX_IMAGE}
    ports: ["443:443"]
    volumes:
      - ./nginx/api.conf:/etc/nginx/conf.d/default.conf:ro
      - ./tls:/etc/nginx/tls:ro
    depends_on: [api]
    networks: [app]

volumes:
  postgres_data: {}
networks:
  app: {}
```

`NGINX_IMAGE` 指向選定的 Nginx 映像。即使僅啟動資料庫，Compose 仍會解析整份檔案，須先提供所有必填變數。範例共用資料庫帳號供本機整合；正式環境以平台預先建立擴充，分別提供 migration 與應用執行帳號所需權限。金鑰與密碼由環境注入，`.env.example` 只列欄位。

單獨在開發機上跑 Spring Boot 時，透過額外的 `compose.local.yml` 將資料庫綁至 loopback：

```yaml
services:
  postgres:
    ports: ["127.0.0.1:5432:5432"]
```

```bash
docker compose -f compose.yml -f compose.local.yml config --quiet
docker compose -f compose.yml -f compose.local.yml up -d --wait postgres
```

本機 JVM 使用 `local`、`jdbc:postgresql://localhost:5432/xk_ai_assistant` 及與資料庫一致的憑證。容器內的 `prod` 連到 `postgres:5432`。基本 API 可在加入 AI starter 前驗收；啟用 AI 後，部署前須確認三個模型服務變數皆已設定。

## PostgreSQL、pgvector 與持久化

版本 PostgreSQL 17、pgvector 0.8.5 為 TODO Pending：文件基準，驗證後轉 Confirmed。`pgvector/pgvector:0.8.5-pg17-bookworm` 由[上游映像清單](https://github.com/pgvector/pgvector/blob/v0.8.5/README.md#docker)列出。該標籤指定擴充版本及 PostgreSQL 主版本；發布時記錄映像 digest 與執行中的精確版本。Flyway 使用具權限帳號建立擴充，例如 `V1__enable_extensions.sql`（命名見[決議第 8 節](../../decisions/2026-11-20.md)）：

```sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS hstore;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
```

進入 AI 階段時，以 `V3__create_vector_store.sql` 依 Spring AI PgVectorStore 的欄位、metadata、1536 維 embedding 與索引建立 schema。完成 migration 後，連到目標資料庫執行：

```sql
SHOW server_version;
SELECT extname, extversion FROM pg_extension WHERE extname = 'vector';
SELECT '[1,0,0]'::vector <-> '[0,1,0]'::vector AS test_distance;
```

再驗證一次實際模型向量寫入、搜尋與原文讀回。保留 volume 中的資料，使用獨立測試庫驗證空庫 migration。

## HTTPS 與反向代理

`nginx` 與 `api` 位於同一 Compose 網路。先準備有效的主機名稱、DNS 與憑證。以下範例的 `api.example.com`、`fullchain.pem` 和 `privkey.pem` 由部署環境提供。

```nginx
server {
    listen 443 ssl;
    server_name api.example.com;
    ssl_certificate /etc/nginx/tls/fullchain.pem;
    ssl_certificate_key /etc/nginx/tls/privkey.pem;
    client_max_body_size 20m;

    location /api/v1/ {
        proxy_pass http://api:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

健康檢查使用 Actuator `/actuator/health`，在內網檢查；上方 Nginx 範例只代理 `/api/v1/`，`/actuator/` 不對外開放。外部用 `/api/v1/status` 驗證 TLS、Nginx 與應用的完整路徑（見[決議第 6 節](../../decisions/2026-11-20.md)）。資料庫只在內網使用。確認檔案上限與 Spring 上傳設定相符，監測憑證到期、HTTP 錯誤、API 延遲、磁碟與資料庫連線數。

## 發布與回復

1. PR 執行前後端測試、獨立空庫 migration 與建置。合併後，把已驗證的後端映像以 commit SHA 標記並記錄 digest。
2. Staging 注入該環境的 secrets，套用 migration，驗證內網 Actuator、外部 HTTPS 與產品前端的真實請求；AI 階段另驗證模型與檢索。DNS、主機和正式網域依實際設定填入。
3. Production 經環境核准後提升**同一個已測映像**；產品前端因公開 API origin 屬建置參數，依目標環境建置並驗證。
4. 備份 PostgreSQL、文件原檔及復原所需設定，將備份還原至隔離環境並驗證文件、向量與引用。回復應用前先確認舊映像與現行 schema 相容；有破壞性的資料變更須另訂還原步驟。

## 備份頻率與復原目標

| 項目 | 原規劃的起始值 |
| --- | --- |
| 資料庫與文件 | 每日備份並保留異地副本；設定異動後備份 |
| 留存 | 每日 7 天、每週 4 週、每月 3 個月，依合約與成本調整 |
| 演練 | 每月在隔離環境還原資料庫、文件與設定，驗證 API 及 AI Retrieval |
| 營運目標 | RPO 24 小時、RTO 8 小時，需以備份與復原演練記錄確認 |
