# Xplore Kaleidoscope — 網域、DNS、主機與部署架構規劃

> **狀態：已封存**｜僅供溯源，不作現行規範。

本文是公司規劃文件。官網程式、專案根目錄與實際部署設定以 [xk2022/xk-website](https://github.com/xk2022/xk-website) 為準。 官網現階段以 GitHub Actions 發布 GitHub Pages 靜態站，正式上線採用 Vercel，詳見 [2026-11-20 決議](../../decisions/2026-11-20.md)。本文件中的 Vercel 設定屬正式上線階段的規劃。

- 文件名稱： 網域、DNS、主機與部署架構規劃（Domain & Hosting Strategy）
- 品牌名稱： Xplore Kaleidoscope
- 品牌簡稱： XK
- 文件版本： 1.0
- 文件狀態： 初版規劃
- 建立日期： 2026-11-18
- 主要語言： 繁體中文

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 官方網站、後端 API、資料庫及相關服務的網域與主機部署架構。

建立一套符合一人公司初期需求的基礎設施，兼顧：

- 部署成本。
- 系統穩定性。
- 維護便利性。
- 網站效能。
- 資料安全。
- 未來擴展能力。

本階段不追求複雜的雲端架構，而是以簡單、可靠、可維護為主要原則。

## 2. 已確認技術決策

以下為本專案已確認的技術方向，不重新變更。

| 項目 | 正式決策 |
| --- | --- |
| 品牌網域 | xplorekaleidoscope.com |
| 官網 Repository | xk2022/xk-website |
| 前端框架 | Next.js |
| 前端語言 | TypeScript |
| UI | Tailwind CSS / shadcn/ui |
| 前端部署 | 階段一：GitHub Pages 靜態站（GitHub Actions）；正式上線：Vercel |
| 後端語言 | Java |
| 後端框架 | Spring Boot |
| AI 整合 | Spring AI |
| 後端部署 | 正式上線託管 TODO Pending（專案負責人要求一併以 Vercel 佈署，見決議第 1 節）；Cloud VPS 為本機整合、staging 與備援範例 |
| 資料庫 | PostgreSQL / MySQL |
| 容器化 | Docker |
| 原始碼管理 | GitHub |

### 2.1 基礎設施設計原則

- 官網階段一以 GitHub Actions 發布 GitHub Pages 靜態站；正式上線部署於 Vercel。
- Spring Boot API 與資料庫的正式上線託管為 TODO Pending（要求一併以 Vercel 佈署，實作方式未定）；Cloud VPS 為本機整合、staging 與備援方案。
- 使用 Docker 管理後端及相關服務（VPS 方案）。
- 正式網站及 API 全面使用 HTTPS。
- GitHub 作為程式碼及版本管理中心。
- 所有密碼、API Keys 及憑證不得提交至 GitHub。
- 保留未來資料庫獨立部署及服務擴展能力。

## 3. 整體部署架構

### 3.1 系統架構圖

> 圖示標示：Vercel 為正式上線階段的官網託管（階段一為 GitHub Pages，使用預設網址）；Cloud VPS 為本機整合、staging 與備援範例，正式上線的後端與資料庫託管 TODO Pending（見決議第 1 節）。

```text
Internet
|
|
xplorekaleidoscope.com
|
DNS Provider
|
+------------+------------+
| |
| |
Vercel Hosting Cloud VPS
(正式上線階段) (staging / 備援範例，
| 正式上線 TODO Pending)
Next.js Website Nginx Reverse Proxy
| |
| Spring Boot API
| |
| Spring AI
| |
| +--------+--------+
| | |
| PostgreSQL MySQL
| | |
| +--------+--------+
| |
| Docker
|
GitHub Repository
|
CI / CD Workflow
```

### 3.2 部署架構說明

#### Frontend

階段一：以 GitHub Actions 執行 `npm run build:pages`，將靜態匯出發布至 GitHub Pages（預設路徑 `/xk-website`）。GitHub Pages 無法使用 Next.js 的 SSR 與 API routes，切換 Vercel 時須重新驗收。

正式上線：使用 Vercel 部署 Next.js 官方網站。

Vercel 優點：

- 支援 Next.js。
- GitHub 整合。
- 自動建置及部署。
- HTTPS 自動設定。
- 支援 Preview Deployment。
- CDN 與全球邊緣網路。

#### Backend

> 正式上線託管 TODO Pending（見決議第 1 節）；以下 VPS 設定為本機整合、staging 與備援範例。專案負責人要求正式上線一併以 Vercel 佈署後端與資料庫，實作方式未定。Vercel Functions 官方列出的執行環境為 Node.js、Python、Ruby、Go 等，未列 Java，Spring Boot 能否於 Vercel 執行須驗證。

使用 Cloud VPS 部署 Java Spring Boot API（備援／staging 方案）。

優點：

- 可自行管理 Java Runtime。
- 可使用 Docker。
- 可自行管理資料庫。
- 可部署 AI 相關服務。
- 能控制系統架構及部署方式。

#### Database

本機整合與 staging 採用 Cloud VPS 上的 PostgreSQL（正式上線的資料庫託管 TODO Pending；可能由 Vercel Marketplace 提供，pgvector 與 Flyway 相容性待驗證）。

MySQL 保留給需要相容既有系統或專案需求的情境。

正式環境不建議同一個業務系統同時維護 PostgreSQL 與 MySQL，除非有明確需求。

## 4. 網域規劃

### 4.1 正式網域

主要網域：

xplorekaleidoscope.com

品牌網站：

https://xplorekaleidoscope.com

建議將不含 www 的網域作為主要正式網址。

另一個網址：

https://www.xplorekaleidoscope.com

透過永久重新導向（301 Redirect）導向主要網址。

### 4.2 子網域規劃

| 子網域 | 用途 | 部署位置 | 優先級 |
| --- | --- | --- | --- |
| www.xplorekaleidoscope.com | 官方網站別名 | 正式上線：Vercel（階段一不使用） | P0 |
| api.xplorekaleidoscope.com | 後端 API | TODO Pending（VPS 為 staging／備援範例） | P0 |
| app.xplorekaleidoscope.com | AI SaaS 應用程式 | 未來規劃 | P2 |
| admin.xplorekaleidoscope.com | 管理介面 | 未來規劃 | P2 |
| dev.xplorekaleidoscope.com | 開發測試環境 | 視需求建立 | P2 |

初期不需要一次建立所有子網域。

先完成：

- 主網域。
- www。
- api。

### 4.3 網域命名原則

- 使用小寫英文。
- 使用具有明確用途的名稱。
- 避免過多子網域。
- 正式與測試環境分離。
- 不將內部管理服務直接公開。

## 5. DNS 規劃

### 5.1 DNS 管理

建議由網域註冊商或 Cloudflare 等 DNS 服務商管理 DNS。

DNS 管理平台與網站主機可以分開。

初期建議：

- 網域註冊：選擇支援 DNS 管理及網域轉移的註冊商。
- DNS：可使用 Cloudflare DNS。
- 前端：階段一 GitHub Pages（使用預設網址）；正式上線 Vercel。
- 後端：正式上線託管 TODO Pending；VPS 為 staging／備援範例。

使用 Cloudflare 時，應依 Vercel 與 VPS 的官方 DNS 指引設定記錄，不要直接套用未經確認的 IP。

### 5.2 DNS Record 規劃

以下是規劃範例，實際記錄值必須以服務商提供的資料為準。

階段一使用 GitHub Pages 預設網址，不變更 DNS，也不使用品牌正式網域。正式上線時才將 `@`、`www` 指向 Vercel。下表為正式上線階段的規劃。

| Type | Name | Value | 用途 |
| --- | --- | --- | --- |
| A | @ | Vercel 指定 IP（正式上線時才設定） | 根網域 |
| CNAME | www | Vercel 指定目標（正式上線時才設定） | www 網域 |
| A | api | VPS 公開 IPv4（TODO Pending：僅在採用 VPS 時設定） | API Server |
| AAAA | api | VPS IPv6 | 選用 |
| TXT | @ | 驗證資訊 | 網域驗證 |
| MX | @ | 郵件服務商提供 | 電子郵件 |

注意：

- 不可自行猜測 Vercel IP。
- 不可自行猜測 VPS IP。
- AAAA 記錄只有在 VPS 確實支援 IPv6 時才設定。
- MX 記錄依實際採用的郵件服務設定。
- SPF、DKIM、DMARC 應在正式使用品牌電子郵件前完成。

### 5.3 DNS TTL

建議：

| 情境 | TTL |
| --- | --- |
| 初次設定 | 300 秒或服務商允許的較低值 |
| 正式穩定後 | 3600 秒 |
| 長期穩定 | 依 DNS 服務商建議 |

更換 DNS 記錄前，應先確認現有設定及相關服務。

### 5.4 DNS 驗證

Linux / macOS：

```bash
dig xplorekaleidoscope.com
dig www.xplorekaleidoscope.com
dig api.xplorekaleidoscope.com
```

Windows：

```powershell
nslookup xplorekaleidoscope.com
nslookup www.xplorekaleidoscope.com
nslookup api.xplorekaleidoscope.com
```

確認：

- 網域解析正確。
- www 正確指向網站。
- api 正確指向 VPS。
- HTTPS 憑證正常。

## 6. Vercel 前端部署（正式上線階段）

階段一以 GitHub Pages 發布，使用預設網址。本章為正式上線階段的規劃。

### 6.1 部署目標

正式網站：

https://xplorekaleidoscope.com

部署平台：

Vercel（Vercel Team／Project 尚未指定，TODO Pending）

原始碼：

GitHub Repository：

xk2022/xk-website

Next.js 專案位置：

[xk2022/xk-website](https://github.com/xk2022/xk-website) 根目錄

### 6.2 正式上線階段（Vercel）設定

Vercel Team／Project 尚未指定（TODO Pending）。以下專案名稱與設定為建議值，建立前須取得專案負責人同意。

建立 Vercel Project：

Project Name（建議，TODO Pending）：

xplore-kaleidoscope-website

設定：

| 設定 | 值 |
| --- | --- |
| Framework Preset | Next.js |
| Root Directory | `.` |
| Build Command | npm run build |
| Install Command | npm install |
| Output Directory | Next.js 預設 |
| Production Branch | main |

如果未來使用 npm lockfile，應依專案實際套件管理工具調整 Install Command，並提交 lockfile。

### 6.3 GitHub 自動部署

建議流程：

```text
Developer
|
v
Git Push
|
v
GitHub Repository
|
v
Vercel Build
|
+-------------------+
| |
v v
Preview Deployment Production
|
v
xplorekaleidoscope.com
```

分支規劃：

| Branch | 用途 |
| --- | --- |
| main | 正式環境 |
| develop | 開發整合 |
| feature/_ | 功能開發 |
| fix/_ | 問題修復 |

初期也可以直接透過 Pull Request 將 feature 分支合併至 main，避免維護過多分支。

### 6.4 環境變數

建議在 Vercel Dashboard 設定：

```env
NEXT_PUBLIC_SITE_URL=https://xplorekaleidoscope.com
NEXT_PUBLIC_API_BASE_URL=https://api.xplorekaleidoscope.com
```

注意：

`NEXT_PUBLIC_` 開頭的變數會暴露給瀏覽器，不得放入 API Secret、資料庫密碼或其他敏感資料。

## 7. Cloud VPS 後端部署

> 正式上線託管 TODO Pending（見決議第 1 節）；以下 VPS 設定為本機整合、staging 與備援範例。專案負責人要求正式上線一併以 Vercel 佈署後端與資料庫，實作方式未定。Vercel Functions 官方列出的執行環境為 Node.js、Python、Ruby、Go 等，未列 Java，Spring Boot 能否於 Vercel 執行須驗證。

### 7.1 部署目標

API 網址（規劃範例）：

`https://api.xplorekaleidoscope.com`

部署平台：

Cloud VPS

後端技術：

- Java。
- Spring Boot。
- Spring AI。
- Docker。
- Nginx。
- PostgreSQL。

### 7.2 VPS 規格建議

初期建議以以下規格作為評估起點：

| 項目 | 建議 |
| --- | --- |
| CPU | 2–4 vCPU |
| RAM | 4–8 GB |
| Storage | 80–120 GB SSD |
| OS | Ubuntu Server LTS |
| Architecture | x86_64 |
| Network | 固定公開 IPv4 |
| Backup | 異地備份 |

這是初期評估規格，不是固定採購要求。

如果同一台 VPS 同時執行 Spring Boot、PostgreSQL、Nginx 及 AI 相關服務，建議優先評估 4 vCPU / 8 GB RAM。

若 AI 工作負載增加，應優先將資料庫或高耗用服務分離，而不是持續堆疊在同一台主機。

### 7.3 作業系統

建議：

Ubuntu Server LTS。

原因：

- Docker 支援成熟。
- Java 生態系完整。
- Nginx 支援成熟。
- 文件與社群資源豐富。
- 適合一人公司維護。

### 7.4 VPS 初期服務

```text
Cloud VPS
│
├── Ubuntu Server LTS
│
├── Docker Engine
│
├── Docker Compose
│
├── Nginx
│
├── Spring Boot API
│
├── PostgreSQL
│
└── Monitoring / Backup
```

### 7.5 Linux 基礎環境

更新套件：

```bash
sudo apt update
sudo apt upgrade -y
```

安裝基本工具：

```bash
sudo apt install -y \
 curl \
 wget \
 git \
 unzip \
 vim \
 ufw \
 ca-certificates
```

Docker 應使用官方安裝文件提供的方法安裝，並依 Ubuntu 版本確認相容性。

官方文件：

https://docs.docker.com/engine/install/ubuntu/

Docker Compose：

https://docs.docker.com/compose/

## 8. Docker 部署架構

> 正式上線託管 TODO Pending（見決議第 1 節）；以下 VPS 設定為本機整合、staging 與備援範例。Vercel Functions 官方列出的執行環境未列 Java，Spring Boot 能否於 Vercel 執行須驗證。

### 8.1 容器化原則

後端系統採用 Docker 容器化部署。

初期服務：

| Container | 服務 |
| --- | --- |
| nginx | Reverse Proxy |
| backend | Spring Boot API |
| postgres | PostgreSQL |

未來視需求增加：

- Redis。
- n8n。
- AI Worker。
- Monitoring。
- Logging。

### 8.2 部署目錄

建議 VPS 目錄：

```text
/opt/xplore-kaleidoscope/
│
├── backend/
│ ├── Dockerfile
│ └── application-prod.yml
│
├── nginx/
│ └── conf.d/
│ └── api.conf
│
├── docker-compose.yml
│
├── .env
│
└── backups/
```

注意：

.env 及備份資料不得提交至 GitHub。

### 8.3 Docker Compose 範例

檔案：

`infrastructure/docker/docker-compose.yml`

```yaml
services:
  backend:
    image: ${BACKEND_IMAGE}
    container_name: xk-backend
    restart: unless-stopped
    environment:
      SPRING_PROFILES_ACTIVE: prod
      SPRING_DATASOURCE_URL: jdbc:postgresql://postgres:5432/${POSTGRES_DB}
      SPRING_DATASOURCE_USERNAME: ${POSTGRES_USER}
      SPRING_DATASOURCE_PASSWORD: ${POSTGRES_PASSWORD}
    depends_on:
      postgres:
        condition: service_healthy
    expose:
      - "8080"
    networks:
      - xk-internal

  postgres:
    image: postgres:16
    container_name: xk-postgres
    restart: unless-stopped
    environment:
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test:
        - CMD-SHELL
        - pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - xk-internal

  nginx:
    image: nginx:stable
    container_name: xk-nginx
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/conf.d:/etc/nginx/conf.d:ro
      - ./nginx/certbot/conf:/etc/letsencrypt:ro
      - ./nginx/certbot/www:/var/www/certbot:ro
    depends_on:
      - backend
    networks:
      - xk-internal

volumes:
  postgres_data:

networks:
  xk-internal:
    driver: bridge
```

注意事項：

- PostgreSQL 不直接對公網開放。
- Backend 只在 Docker 內部網路提供服務。
- Nginx 負責對外接收 HTTP / HTTPS。
- 正式部署應固定 PostgreSQL 映像版本及版本升級策略。範例的 `postgres:16` 僅為示例；文件基準版本（PostgreSQL 17、pgvector 等）為 TODO Pending：文件基準，產品庫建立後再驗證。
- BACKEND_IMAGE 應使用明確版本標籤，不使用 latest。
- .env 必須設定高強度密碼。
- 上述範例尚未包含正式憑證簽發與更新程序。

## 9. Nginx Reverse Proxy

> 正式上線託管 TODO Pending（見決議第 1 節）；以下 VPS 設定為本機整合、staging 與備援範例。Vercel Functions 官方列出的執行環境未列 Java，Spring Boot 能否於 Vercel 執行須驗證。

### 9.1 架構

```text
Internet
|
v
api.xplorekaleidoscope.com
|
v
Nginx
|
v
Spring Boot
|
v
PostgreSQL
```

### 9.2 Nginx 設定範例

檔案：

`infrastructure/docker/nginx/conf.d/api.conf`

```nginx
server {
listen 80;
server_name api.xplorekaleidoscope.com;

    location /.well-known/acme-challenge/ {
        root /var/www/certbot;
    }

    location / {
        return 301 https://$host$request_uri;
    }

}

server {
listen 443 ssl;
http2 on;

    server_name api.xplorekaleidoscope.com;

    ssl_certificate
        /etc/letsencrypt/live/api.xplorekaleidoscope.com/fullchain.pem;

    ssl_certificate_key
        /etc/letsencrypt/live/api.xplorekaleidoscope.com/privkey.pem;

    # /actuator/ 不對外開放；對外驗證使用 /api/v1/status
    location /actuator/ {
        return 404;
    }

    location / {
        proxy_pass http://backend:8080;

        proxy_http_version 1.1;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        proxy_connect_timeout 30s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

}
```

正式上線前應確認 Nginx 版本支援設定的 HTTP/2 語法，並完成憑證簽發。

健康檢查使用 Spring Boot Actuator 的 `/actuator/health`（可用 `/actuator/health/liveness`、`/actuator/health/readiness` 細分），僅供內網或容器健康檢查。上例 Nginx 不對外開放 `/actuator/`，對外驗證使用 `/api/v1/status`。

## 10. HTTPS / SSL 憑證

### 10.1 HTTPS 規劃

| 網域 | SSL 管理 |
| --- | --- |
| xplorekaleidoscope.com | Vercel（正式上線階段） |
| www.xplorekaleidoscope.com | Vercel（正式上線階段） |
| api.xplorekaleidoscope.com | VPS（TODO Pending，見決議第 1 節） |

### 10.2 Vercel SSL

Vercel 綁定正式網域後，依照平台提供的 DNS 驗證及憑證設定完成 HTTPS。

### 10.3 VPS SSL

API 使用 Let's Encrypt 憑證。

建議使用 Certbot 搭配 Nginx。

官方文件：

https://certbot.eff.org/

憑證應具備：

- 自動續期。
- 續期失敗通知。
- 憑證有效期限監控。
- 正確的 HTTPS Redirect。

不可將私鑰提交至 GitHub。

## 11. Firewall 與伺服器安全

### 11.1 對外開放 Port

| Port | Protocol | 用途 |
| --- | --- | --- |
| 22 | TCP | SSH |
| 80 | TCP | HTTP |
| 443 | TCP | HTTPS |

PostgreSQL 的 5432 不應直接開放至公網。

Spring Boot 的 8080 也不應直接對外開放。

### 11.2 UFW 設定

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing

sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
```

SSH 應先依實際管理 IP 設定允許來源，再啟用防火牆，避免鎖住遠端管理連線。

例如：

```bash
sudo ufw allow from YOUR_ADMIN_IP to any port 22 proto tcp
```

確認規則：

```bash
sudo ufw status verbose
```

### 11.3 SSH 安全

建議：

- 使用 SSH Key。
- 停用密碼登入前，先確認金鑰登入正常。
- 限制 SSH 管理來源 IP。
- 避免使用 root 直接進行日常管理。
- 定期更新系統。
- 保護 SSH Private Key。

### 11.4 Secret Management

以下資料不得提交至 GitHub：

- VPS SSH Private Key。
- Database Password。
- OpenAI API Key。
- Claude API Key。
- SMTP Password。
- JWT Secret。
- SSL Private Key。

建議使用：

- VPS 環境變數。
- Vercel Environment Variables。
- .env。
- 未來需要時導入 Secret Manager。

## 12. Email 與品牌電子郵件

### 12.1 建議電子郵件

正式聯絡信箱：

contact@xplorekaleidoscope.com

未來可增加：

- hello@xplorekaleidoscope.com
- support@xplorekaleidoscope.com
- sales@xplorekaleidoscope.com

初期先建立一個正式對外聯絡信箱即可。

### 12.2 Email DNS 設定

郵件服務商提供：

- MX。
- SPF。
- DKIM。
- DMARC。

建議使用成熟的企業郵件服務，而不是在初期自行架設 Mail Server。

### 12.3 郵件用途

- 客戶專案詢問。
- Discovery Meeting 通知。
- Proposal 相關往來。
- 系統通知。
- AI SaaS 未來使用者通知。

## 13. 開發、測試及正式環境

### 13.1 環境分類

| Environment | 用途 | 部署方式 |
| --- | --- | --- |
| Local | 本機開發 | Docker / Local |
| Preview | 前端功能預覽 | Vercel Preview |
| Staging | 整合測試 | 獨立測試環境 |
| Production | 正式服務 | 前端 Vercel；後端與資料庫 TODO Pending |

### 13.2 初期環境策略

一人公司初期不需要維護大量主機。

建議：

#### Local

本機執行 Next.js、Spring Boot 及 PostgreSQL。

#### Preview

透過 Vercel 自動建立 Preview Deployment。

#### Production

- Frontend：Vercel Production。
- Backend：TODO Pending（要求以 Vercel 佈署；Cloud VPS 為備援）。
- Database：TODO Pending（Cloud VPS PostgreSQL 為 staging／備援）。

Staging 可在正式部署流程穩定後再建立獨立環境。

### 13.3 環境變數管理

Local：

`.env.local`

Backend：

VPS 環境變數或受保護的 .env。

Vercel：

Dashboard Environment Variables。

正式與測試環境不得共用正式資料庫密碼及 AI API Keys。

## 14. 備份與資料復原

### 14.1 備份目標

資料庫及系統設定必須有可復原的備份。

備份項目：

- PostgreSQL。
- MySQL（實際使用時）。
- 使用者上傳文件。
- Docker 設定。
- Nginx 設定。
- 部署設定。
- 必要的系統設定。

### 14.2 建議備份策略

| 項目 | 頻率 |
| --- | --- |
| PostgreSQL | 每日 |
| 使用者文件 | 每日或依變更頻率 |
| Docker 設定 | 每次重要變更 |
| Nginx 設定 | 每次重要變更 |
| 系統設定 | 每月及重大變更後 |

備份應存放於 VPS 以外的獨立儲存空間。

不能只將資料備份在同一台 VPS，否則主機故障可能同時造成正式資料與備份遺失。

### 14.3 PostgreSQL 備份範例

```bash
docker exec xk-postgres \
  pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB" \
  > backup.sql
```

正式腳本應將密碼透過安全環境變數或受保護的認證檔提供，避免出現在命令列或日誌。

### 14.4 備份驗收

- 每日備份正常。
- 備份上傳至異地儲存。
- 備份保留期限明確。
- 備份檔案具有存取控制。
- 定期測試資料還原。
- 確認備份不會暴露敏感資料。

### 14.5 復原目標

初期建議規劃：

- RPO：24 小時以內。
- RTO：8 小時以內。

以上為營運目標，必須透過實際備份及復原測試驗證，不代表現有架構已經達成。

## 15. 監控與維運

### 15.1 基本監控項目

| 類別 | 監控項目 |
| --- | --- |
| VPS | CPU、RAM、Disk |
| Backend | API Availability |
| Database | Connection、Storage |
| Network | Network Traffic |
| SSL | Certificate Expiration |
| Backup | Backup Success |
| Application | Error Logs |

### 15.2 初期監控策略

初期以簡單可維護為原則：

- VPS 提供的系統監控。
- Docker Container 狀態。
- Spring Boot Actuator Health Endpoint。
- 外部 HTTP Availability Monitoring。
- 定期檢查備份結果。

Spring Boot Actuator 應限制敏感端點的公開存取。

### 15.3 維護週期

#### 每日：

- 確認網站及 API 可正常使用。
- 確認資料庫與備份狀態。

#### 每週：

- 檢查系統資源。
- 檢查應用程式錯誤。
- 檢查部署紀錄。

#### 每月：

- 更新安全套件。
- 檢查磁碟使用量。
- 測試資料還原。
- 檢查憑證續期。
- 檢查 API 使用量及費用。

## 16. GitHub 與 CI/CD 部署流程

### 16.1 Repository 結構

原規劃的目錄示意；官網已獨立管理。`frontend/website/` 為規劃路徑（決議第 10 節）。xk-website 現況以 Repository 根目錄 `.` 為專案根（TODO Pending：是否搬入 `frontend/website/` 須專案負責人決定）。

```text
xplore-kaleidoscope/
│
├── frontend/
│ └── website/
│
├── backend/
│ └── ai-business-assistant/
│
├── infrastructure/
│ ├── docker/
│ │ ├── docker-compose.yml
│ │ └── nginx/
│ │
│ └── scripts/
│
└── docs/
```

### 16.2 Frontend CI/CD

```text
GitHub Push
|
v
Pull Request
|
v
Vercel Preview
|
v
Review
|
v
Merge to main
|
v
Vercel Production
```

### 16.3 Backend CI/CD

```text
GitHub Push
|
v
Build & Test
|
v
Build Docker Image
|
v
Push to Container Registry
|
v
Deploy to VPS
|
v
Health Check
|
v
Production
```

### 16.4 部署原則

- 所有正式變更經過版本管理。
- 建置與測試成功才允許部署。
- Docker Image 使用版本標籤。
- 正式環境不得直接使用未測試程式碼。
- 保留上一個可用版本以便回滾。
- 部署失敗時不得直接覆蓋正常運作的服務。

初期可先採用半自動部署，由開發者確認後執行部署腳本，不必立即建立複雜的 CI/CD 平台。

## 17. 成本管理

### 17.1 初期成本項目

| 項目 | 費用類型 |
| --- | --- |
| 網域 | 年繳 |
| DNS | 免費或依方案收費 |
| Vercel | 免費方案或付費方案 |
| Cloud VPS | 月繳 |
| Object Storage | 依使用量 |
| Email Service | 免費額度或月費 |
| SSL | Let's Encrypt 可免費使用 |
| AI API | 依使用量 |

### 17.2 成本控制原則

- 初期以單一 VPS 為主。
- 前端優先使用 Vercel。
- 不過早購買大型雲端服務。
- 避免閒置主機。
- 定期檢查 AI API 使用量。
- 資料庫容量及備份容量納入監控。
- 當客戶專案需要獨立環境時，再增加資源。

### 17.3 資源擴展條件

| 情況 | 建議處理方式 |
| --- | --- |
| RAM 長期不足 | 升級 VPS |
| CPU 長期高負載 | 優化程式或升級 CPU |
| 資料庫負載增加 | 資料庫獨立部署 |
| AI 工作負載增加 | 拆分 AI Worker |
| 客戶資料需要隔離 | 建立獨立資料庫或環境 |
| 備份容量增加 | 擴充異地儲存 |

## 18. 第一階段正式上線檢查清單

### 網域

- 完成 xplorekaleidoscope.com 註冊。
- 完成 DNS 管理。
- 設定根網域。
- 設定 www。
- 設定 api 子網域。
- 確認 DNS 解析。

### Vercel

- 建立 Vercel Account。
- 連結 GitHub。
- 建立 Next.js Project。
- 設定 Root Directory。
- 設定 Production Branch。
- 綁定正式網域。
- 確認 HTTPS。
- 測試 Preview Deployment。

### Cloud VPS

- 完成 VPS 申請。
- 安裝 Ubuntu Server LTS。
- 設定 SSH Key。
- 設定 Firewall。
- 安裝 Docker。
- 安裝 Docker Compose。
- 設定 Nginx。
- 部署 Spring Boot。
- 部署 PostgreSQL。
- 設定 API 子網域。
- 完成 HTTPS。

### Security

- 檢查 SSH 安全設定。
- 限制資料庫對外存取。
- 確認 Secret 不在 GitHub。
- 設定環境變數。
- 確認 HTTPS。
- 建立異地備份。

### Operations

- 完成網站部署。
- 完成 API Health Check。
- 完成資料庫連線測試。
- 完成備份測試。
- 完成還原測試。
- 完成基本監控。

## 19. 後續工作

完成網域與主機規劃後，接續建立：

- website-architecture.md：Next.js 官網技術架構。
- website-mvp.md：官網 MVP 開發規格。

後續進入實際程式開發：

### Frontend

- 初始化 Next.js。
- 設定 TypeScript。
- 設定 Tailwind CSS。
- 安裝 shadcn/ui。
- 建立 Design Tokens。
- 建立 Header / Footer。
- 開發 Homepage。
- 建立各服務頁面。

### Infrastructure

- 建立 Docker 設定。
- 建立 VPS 部署目錄。
- 設定 Nginx。
- 設定 DNS。
- 設定 SSL。
- 完成 Vercel 部署。

## 20. 結論

Xplore Kaleidoscope 原部署提案採用 Vercel + Cloud VPS 的分離式部署架構。依 2026-11-20 決議，官網階段一為 GitHub Pages，正式上線為 Vercel；後端與資料庫的正式上線託管 TODO Pending（要求一併以 Vercel 佈署），Cloud VPS 列為本機整合、staging 與備援方案。

原提案中，前端由 Vercel 負責 Next.js 網站部署，後端由 Cloud VPS 負責 Spring Boot API、資料庫及相關服務。

透過 Docker、Nginx、HTTPS、GitHub 及自動化部署流程，建立容易維護且能逐步擴展的技術基礎。

初期以控制成本、確保安全及降低維運複雜度為主要目標。

未來隨著客戶數量、AI SaaS 使用量及系統負載增加，再逐步擴充資料庫、AI Worker、監控與雲端基礎設施。

Xplore Kaleidoscope

Explore Possibilities. Create Digital Value.
