Deployment Architecture
Xplore Kaleidoscope 部署架構規劃
Project: Xplore Kaleidoscope
Repository: xplore-kaleidoscope
Domain: xplorekaleidoscope.com
Frontend: Next.js / Vercel
Backend: Java / Spring Boot
Database: PostgreSQL / pgvector
Container: Docker
Reverse Proxy: Nginx
Infrastructure: Cloud VPS
Document Version: 1.0
Status: Architecture Planning

1. 文件目的

本文件定義 Xplore Kaleidoscope 官方網站及後端系統的部署架構，作為後續 Infrastructure 建置、Docker 設定、Vercel Deployment、CI/CD 及 Production Environment 的開發依據。

主要目標：

建立 Next.js 前端部署環境。
建立 Spring Boot 後端部署環境。
規劃 Cloud VPS 基礎設施。
建立 Docker 容器化架構。
建立 PostgreSQL 資料庫部署環境。
建立 Nginx Reverse Proxy。
建立 HTTPS / SSL。
規劃 Domain / DNS。
建立 Development、Staging、Production 環境。
建立 GitHub CI/CD 流程。
建立資料庫備份及復原機制。
建立基本 Monitoring 與 Logging。

設計原則：

架構簡單。
成本可控。
安全性優先。
易於維護。
支援未來 SaaS 擴充。
避免不必要的基礎設施。

初期採用 Hybrid Deployment：

Frontend 使用 Vercel。
Backend 與 Database 使用 Cloud VPS。
Backend 使用 Docker 部署。2. Deployment Architecture Overview
2.1 Overall Architecture
text
Internet
|
|
xplorekaleidoscope.com
|
DNS Provider
|
+-------------+-------------+
| |
v v
Vercel Platform Cloud VPS
| |
v v
Next.js Frontend Nginx Reverse Proxy
| |
| v
| Spring Boot API
| Docker
| |
| +-----------+-----------+
| | |
| v v
| PostgreSQL AI Services
| + pgvector Spring AI
| |
| v
| OpenAI API
|
v
User Browser

2.2 Deployment Responsibilities
Component Platform Responsibility
Frontend Vercel Next.js Website
Backend Cloud VPS Spring Boot API
Reverse Proxy Cloud VPS Nginx
Database Cloud VPS PostgreSQL
Vector Store Cloud VPS pgvector
Container Cloud VPS Docker
Source Code GitHub Version Control
AI Provider OpenAI LLM / Embedding
Domain Domain Registrar Domain Management
2.3 Architecture Principles
前後端分離部署。
前端與後端透過 HTTPS API 通訊。
PostgreSQL 不直接暴露於公網。
Spring Boot 不直接對外開放應用程式 Port。
Nginx 負責對外 Reverse Proxy。
Docker 管理後端服務。
GitHub 管理原始碼及部署流程。
Secret 使用環境變數或安全的 Secret Management。
Production 與 Development 使用不同設定。
所有正式環境變更必須經過確認。3. Domain Architecture
3.1 Primary Domain

正式網域：

xplorekaleidoscope.com

建議子網域：

Domain Purpose
xplorekaleidoscope.com Official Website
www.xplorekaleidoscope.com Website Redirect
api.xplorekaleidoscope.com Backend API
staging.xplorekaleidoscope.com Staging Website
staging-api.xplorekaleidoscope.com Staging API

未來 AI SaaS 可視產品需求增加：

app.xplorekaleidoscope.com

初期不必立即建立所有子網域。

3.2 DNS Planning

DNS 記錄規劃：

Type Name Purpose
A / CNAME @ Vercel Domain
CNAME www Vercel Domain
A api Cloud VPS Public IP
CNAME staging Staging Vercel Deployment
A staging-api Staging VPS IP

注意：

Vercel 官方網域設定可能要求使用指定的 A 或 CNAME Target，應以 Vercel Dashboard 顯示的實際設定為準。

不同 DNS Provider 的 Root Domain 設定方式可能不同，不可直接假設所有網域都使用相同記錄。

DNS 修改前必須確認既有 MX、TXT、SPF、DKIM、DMARC 等電子郵件相關記錄，避免影響郵件服務。

3.3 DNS Security
啟用 DNSSEC（Provider 支援時）。
啟用 Registrar Domain Lock。
保護 Domain Registrar 帳號。
啟用雙因素驗證。
定期檢查 DNS Records。
不將 DNS Credentials 提交 GitHub。4. Frontend Deployment — Vercel
4.1 Deployment Platform

Frontend 使用 Vercel 部署。

專案位置：

frontend/website/

技術：

Next.js
React
TypeScript
Tailwind CSS
shadcn/ui
Lucide Icons
4.2 Vercel Project Configuration

建議設定：

Setting Value
Framework Preset Next.js
Root Directory frontend/website
Build Command npm run build
Install Command npm install
Output Directory Next.js Default
Production Branch main

實際 Build 與 Install 指令應依專案 package.json 及 Lockfile 調整。

應提交 Lockfile，確保不同環境使用一致的依賴版本。

4.3 Deployment Environment

Vercel 環境：

Environment Purpose
Development Local Development
Preview Pull Request Preview
Production Official Website
4.4 Frontend Environment Variables

範例：

env
NEXT_PUBLIC_APP_NAME=Xplore Kaleidoscope
NEXT_PUBLIC_SITE_URL=https://xplorekaleidoscope.com
NEXT_PUBLIC_API_BASE_URL=https://api.xplorekaleidoscope.com

注意：

NEXT*PUBLIC* 開頭的變數會暴露給瀏覽器。

不可將以下資訊放入前端環境變數：

OpenAI API Key。
Database Password。
JWT Signing Secret。
VPS SSH Private Key。
任何後端專用 Secret。
4.5 Deployment Workflow
text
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
v
Build Validation
|
v
Deployment
|
v
Preview / Production

Production Deployment 應由受控的 GitHub Branch 及 Vercel Production 設定管理。

4.6 Frontend Deployment Requirements
Build 成功。
TypeScript 無錯誤。
Lint 通過。
Responsive Layout 正常。
SEO Metadata 正常。
Open Graph 設定完成。
sitemap.xml 正常。
robots.txt 正常。
API URL 正確。
HTTPS 正常。5. Backend Deployment — Cloud VPS
5.1 Deployment Platform

Spring Boot Backend 部署於 Cloud VPS。

技術：

Java
Spring Boot
Spring AI
Docker
Nginx
PostgreSQL

初期採用單一 VPS 部署，降低基礎設施及維護成本。

正式環境與 Staging Environment 應視預算及資源分配決定是否分開使用 VPS。

5.2 Backend API Domain

正式 API：

https://api.xplorekaleidoscope.com

API Base Path：

/api/v1

範例：

text
https://api.xplorekaleidoscope.com/api/v1/health
https://api.xplorekaleidoscope.com/api/v1/ai/chat
https://api.xplorekaleidoscope.com/api/v1/ai/rag

Health Check Endpoint 不應洩漏資料庫密碼、API Key 或內部系統資訊。

5.3 VPS Initial Specification

初期建議規格：

Resource Initial Recommendation
CPU 2 vCPU
RAM 4 GB
Storage 80 GB SSD
OS Ubuntu LTS
Network Public IPv4
Container Docker
Web Server Nginx

以上為初期評估起點，並非固定需求。

若同一台 VPS 同時運行 PostgreSQL、pgvector、Spring Boot、Nginx 及 AI 文件處理服務，必須監控 RAM、CPU、Disk I/O 及儲存空間。

AI 文件處理量增加時，應重新評估 VPS 規格。

5.4 VPS Responsibilities

Cloud VPS 負責：

Spring Boot Application。
PostgreSQL Database。
pgvector。
Nginx。
Docker。
Application Logs。
Database Backup。
Basic Monitoring。6. Docker Architecture
6.1 Purpose

Docker 用於建立一致的部署環境。

主要優點：

環境一致。
方便部署。
方便版本管理。
降低環境差異。
支援未來擴充。
6.2 Container Architecture

初期規劃：

text
Cloud VPS
|
+-- Docker
|
+-- nginx
|
+-- springboot-api
|
+-- postgresql
|
+-- backup-job

Nginx 可選擇使用 Docker Container 或 VPS 原生套件部署，初期應選擇一種方式並維持一致。

PostgreSQL 資料必須使用 Persistent Volume，不可只存放在容器可拋棄的檔案系統。

6.3 Docker Compose Structure

建議目錄：

text
infrastructure/
└── docker/
├── docker-compose.yml
├── .env.example
├── nginx/
│ └── conf.d/
│ └── api.conf
├── postgres/
│ └── init/
└── scripts/
├── backup.sh
└── restore.sh

實際檔案可依 Repository 現況調整。

6.4 Docker Compose Example

以下為架構示意，正式執行前須確認映像版本、網路、環境變數及健康檢查設定。

yaml
services:
api:
build:
context: ../../backend/ai-business-assistant
container_name: xk-api
restart: unless-stopped
environment:
SPRING_PROFILES_ACTIVE: production
DB_HOST: postgres
DB_PORT: 5432
DB_NAME: ${POSTGRES_DB}
DB_USERNAME: ${POSTGRES_USER}
DB_PASSWORD: ${POSTGRES_PASSWORD}
OPENAI_API_KEY: ${OPENAI_API_KEY}
expose: - "8080"
depends_on:
postgres:
condition: service_healthy
networks: - xk-internal

postgres:
image: pgvector/pgvector:pg17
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
        - pg_isready -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"
interval: 10s
timeout: 5s
retries: 5
networks: - xk-internal

volumes:
postgres_data:

networks:
xk-internal:
driver: bridge

注意事項：

PostgreSQL Image 版本應經過測試後固定。
Spring Boot Dockerfile 必須先建立。
Production 不使用 latest Tag。
PostgreSQL 不應公開對外 Port。
.env 不可提交 GitHub。
正式環境必須配置 CPU、Memory 及 Disk 使用量監控。
PostgreSQL 與 pgvector Extension 必須確認版本相容性。
正式環境應加入明確的資源與健康檢查設定。
6.5 Container Management

管理原則：

使用固定 Image Version。
設定 Restart Policy。
設定 Health Check。
設定 Persistent Volume。
設定 Log Rotation。
定期更新安全修補。
定期清理不再使用的 Docker Image。7. Nginx Reverse Proxy
7.1 Purpose

Nginx 作為外部 HTTP / HTTPS Request 的入口。

主要負責：

Reverse Proxy。
HTTPS Termination。
Request Routing。
Request Size Limits。
Basic Security Headers。
Access Logs。
7.2 Request Flow
text
Internet
|
v
HTTPS :443
|
v
Nginx
|
v
Spring Boot API :8080

Spring Boot 應只在內部 Docker Network 提供服務，不直接公開應用程式 Port。

7.3 Nginx Configuration Example
nginx
server {
listen 443 ssl;
server_name api.xplorekaleidoscope.com;

    ssl_certificate
        /etc/letsencrypt/live/api.xplorekaleidoscope.com/fullchain.pem;

    ssl_certificate_key
        /etc/letsencrypt/live/api.xplorekaleidoscope.com/privkey.pem;

    client_max_body_size 20M;

    location / {
        proxy_pass http://api:8080;

        proxy_http_version 1.1;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        proxy_connect_timeout 30s;
        proxy_send_timeout 120s;
        proxy_read_timeout 120s;
    }

}

以上為設定範例。

正式部署時應依實際 Docker Network、憑證路徑及上傳需求調整。

若未來使用 Streaming AI Response，必須另外評估 Nginx Buffering、Timeout 及 Streaming 設定。

7.4 Security Headers

建議評估：

Strict-Transport-Security。
X-Content-Type-Options。
Referrer-Policy。
Content-Security-Policy。

CSP 應依實際網站資源及第三方服務設定，不應直接套用可能造成網站功能失效的嚴格規則。

8. HTTPS / SSL
   8.1 SSL Strategy

正式網站及 API 必須使用 HTTPS。

Service Protocol
Official Website HTTPS
Backend API HTTPS
Staging Website HTTPS
Staging API HTTPS
8.2 Certificate Management

Frontend：

由 Vercel 管理網域 SSL Certificate。

Backend：

可使用 Let's Encrypt 搭配 Certbot 或其他相容的憑證管理方式。

8.3 SSL Requirements
使用有效 SSL Certificate。
自動續期。
HTTP Redirect to HTTPS。
定期檢查憑證有效期限。
不使用過期憑證。
不將 Private Key 提交 GitHub。9. Database Deployment
9.1 Database Platform

PostgreSQL 作為主要資料庫。

pgvector 作為向量搜尋擴充。

主要用途：

Organization Data。
User Data。
Conversation Data。
Document Metadata。
Knowledge Base Data。
AI Usage Records。
Vector Embeddings。
9.2 Database Deployment

初期使用 Docker PostgreSQL。

要求：

Persistent Volume。
Database Password。
Internal Network。
Automated Backup。
Database Migration。
Access Control。
9.3 Database Security
PostgreSQL 不公開公網 Port。
僅允許內部服務存取。
使用專用 Database User。
限制 Database Permissions。
不使用預設弱密碼。
不將 Database Credentials 提交 GitHub。
9.4 Database Migration

使用 Flyway 管理 Schema。

Migration 檔案建議：

text
src/main/resources/db/migration/
├── V1**create_initial_schema.sql
├── V2**create_organization_tables.sql
├── V3**create_knowledge_base_tables.sql
└── V4**create_document_tables.sql

版本編號應依實際 Migration 歷史持續遞增，不得任意修改已經套用於正式環境的 Migration。

10. Environment Management
    10.1 Environment Types

初期規劃：

Environment Purpose
Local Local Development
Staging Integration Testing
Production Official Service
10.2 Local Environment

開發者電腦：

Next.js。
Spring Boot。
PostgreSQL。
Docker Compose。
Local Environment Variables。
10.3 Staging Environment

用途：

API Integration Testing。
Frontend Testing。
AI Integration Testing。
Database Migration Testing。
Deployment Testing。

Staging 應使用獨立資料庫及獨立 Secret，不得直接使用正式客戶資料作為測試資料。

10.4 Production Environment

正式環境：

Vercel Production。
Cloud VPS。
Docker。
PostgreSQL。
Nginx。
OpenAI API。

正式環境的 Secret 不得與 Development 或 Staging 共用。

10.5 Environment Variables

Backend 範例：

env
SPRING_PROFILES_ACTIVE=production

SERVER_PORT=8080

DB_HOST=postgres
DB_PORT=5432
DB_NAME=xk_production
DB_USERNAME=xk_app
DB_PASSWORD=change_me

OPENAI_API_KEY=change_me

OPENAI_CHAT_MODEL=change_me
OPENAI_EMBEDDING_MODEL=change_me

正式環境應使用安全的 Secret 管理方式。

.env.example 只能包含示意值，不可包含真實憑證。

11. CI/CD Architecture
    11.1 CI/CD Goals

使用 GitHub Actions 建立自動化驗證流程。

主要目標：

自動 Build。
自動 Test。
自動 Lint。
驗證程式碼品質。
建立 Docker Image。
控制 Production Deployment。
11.2 Frontend CI/CD
text
Git Push / Pull Request
|
v
GitHub Actions
|
v
Install Dependencies
|
v
Lint
|
v
TypeScript Check
|
v
Build
|
v
Vercel Preview / Production

11.3 Backend CI/CD
text
Git Push / Pull Request
|
v
GitHub Actions
|
v
Setup Java
|
v
Maven Build
|
v
Unit Tests
|
v
Docker Build
|
v
Image Registry
|
v
Staging Deployment
|
v
Production Approval
|
v
Production Deployment

11.4 Deployment Strategy

初期採用：

Pull Request 執行 CI。
Merge 至 main 後執行受控部署流程。
Staging 優先驗證。
Production 需要明確核准。

正式部署應具備：

可追蹤的 Image Tag。
Deployment Logs。
Health Check。
Rollback Procedure。

不得在未經同意下自動修改 DNS 或部署正式環境。

12. Backup and Recovery
    12.1 Backup Strategy

資料庫是 SaaS 系統的重要資產。

必須建立定期備份機制。

建議初期：

Item Frequency
PostgreSQL Backup Daily
Document Backup Daily
Configuration Backup After Changes
Backup Verification Monthly

正式環境應另外保留異地備份，不可只將備份放在同一台 VPS。

12.2 Backup Scope

必須備份：

PostgreSQL Database。
pgvector Data。
Uploaded Documents。
必要的 Application Configuration。
必要的 Infrastructure Configuration。

Vector Data 若已完整包含於 PostgreSQL 備份中，不需要另外重複備份。

12.3 Backup Retention

初期建議：

Backup Type Retention
Daily 7 Days
Weekly 4 Weeks
Monthly 3 Months

實際保留時間應依儲存成本、客戶合約及資料保護需求調整。

12.4 Recovery Strategy

復原程序：

確認系統故障原因。
確認可用備份。
建立或準備復原環境。
還原 PostgreSQL。
還原文件儲存資料。
驗證資料一致性。
驗證 API。
驗證 AI Retrieval。
恢復正式服務。
12.5 Recovery Objectives

初期營運目標：

RPO：24 小時以內。
RTO：8 小時以內。

上述是初期服務目標，不代表現有架構已保證達成。

必須透過備份頻率、異地備份、復原演練及實際復原時間驗證。

13. Monitoring and Logging
    13.1 Monitoring Goals

初期建立基本監控：

VPS CPU。
VPS Memory。
Disk Usage。
Docker Container Status。
API Availability。
Database Availability。
SSL Certificate Expiration。
Application Error Rate。
13.2 Application Logging

Spring Boot 使用標準 Logging Framework。

建議記錄：

Request ID。
API Endpoint。
Response Status。
Execution Time。
Error Message。
AI Usage Metadata。

不可記錄：

OpenAI API Key。
Database Password。
JWT Secret。
完整的敏感文件內容。
不必要的個人資料。
13.3 Health Check

建議使用 Spring Boot Actuator。

Endpoint：

text
/actuator/health

正式環境應限制管理型 Actuator Endpoint 的對外存取。

Health Check 不應公開內部系統資訊。

13.4 Initial Monitoring Tools

初期可採用：

Docker Health Check。
Spring Boot Actuator。
VPS Provider Monitoring。
Nginx Access Logs。
Application Logs。

當服務及客戶規模增加，再評估 Prometheus、Grafana 或其他監控平台。

14. Infrastructure Security
    14.1 VPS Security
    使用 SSH Key Authentication。
    停用不必要的服務。
    限制 SSH 存取。
    設定 Firewall。
    定期更新 OS。
    啟用必要的安全防護。
    定期檢查系統 Log。
    14.2 Firewall

初期對外開放：

Port Purpose Access
22 SSH Restricted
80 HTTP Public
443 HTTPS Public

以下 Port 不應直接對公網開放：

5432：PostgreSQL。
8080：Spring Boot。
任何 Docker Internal Service Port。

SSH 建議限制來源 IP 或透過安全的管理方式存取。

14.3 Docker Security
使用官方可信任 Image。
固定 Image Version。
不使用 Privileged Container。
限制 Container 權限。
不將 Secret 寫入 Dockerfile。
定期更新 Image。
不公開不必要的 Port。
14.4 Application Security
API Authentication。
Authorization。
CORS Policy。
Input Validation。
Rate Limiting。
Secure Headers。
SQL Injection Prevention。
File Upload Validation。

正式環境不得將 Development Security Configuration 直接沿用。

15. Deployment Directory Structure

建議 Repository：

text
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
│ │ ├── .env.example
│ │ ├── nginx/
│ │ └── scripts/
│ │
│ ├── deployment/
│ │ ├── staging/
│ │ └── production/
│ │
│ └── backup/
│
├── .github/
│ └── workflows/
│ ├── frontend-ci.yml
│ ├── backend-ci.yml
│ └── deployment.yml
│
└── doc/
└── 01_business-plan/
└── week-03/

此為目標結構，應依實際專案進度逐步建立。

16. Deployment Roadmap
    Phase 1 — Local Infrastructure

工作：

建立 Docker。
建立 Docker Compose。
建立 PostgreSQL。
啟用 pgvector。
建立 Environment Configuration。
確認 Spring Boot 可以連接資料庫。

驗收：

Docker Container 正常啟動。
PostgreSQL 正常運作。
pgvector Extension 正常。
Spring Boot 成功連線。
Secret 未提交 GitHub。
Phase 2 — Backend Deployment

工作：

建立 Spring Boot Dockerfile。
建立 VPS。
安裝 Docker。
建立 Nginx。
部署 Spring Boot。
設定 API Domain。
建立 HTTPS。

驗收：

API 可以透過 HTTPS 存取。
Nginx Reverse Proxy 正常。
Database 不對公網開放。
API Health Check 正常。
Phase 3 — Frontend Deployment

工作：

建立 Vercel Project。
設定 Root Directory。
設定 Environment Variables。
綁定正式 Domain。
設定 www Redirect。
驗證 Frontend / Backend API Integration。

驗收：

官方網站正常開啟。
HTTPS 正常。
API 正常連線。
Mobile Layout 正常。
SEO Metadata 正常。
Phase 4 — CI/CD

工作：

建立 GitHub Actions。
建立 Frontend CI。
建立 Backend CI。
建立 Docker Image Build。
建立 Staging Deployment。
設定 Production Approval。

驗收：

Pull Request 自動測試。
Build 失敗可以阻止發布。
Docker Image 可追蹤。
Production Deployment 受控。
Phase 5 — Production Readiness

工作：

建立 Database Backup。
建立 Document Backup。
建立 Monitoring。
建立 Logging。
建立 Recovery Procedure。
執行 Restore Test。
驗證 SSL Renewal。

驗收：

備份可以正常產生。
異地備份存在。
資料庫可成功還原。
API 狀態可監控。
系統具備基本故障復原能力。17. Codex Development Instructions

Codex 執行部署相關工作時，必須遵守：

先閱讀 Week 03 所有技術架構文件。
檢查 Repository 現況。
不假設 Infrastructure 目錄已經存在。
不更換既有技術堆疊。
不擅自建立 Kubernetes。
不擅自導入額外 Cloud Services。
不將 PostgreSQL Port 暴露至公網。
不將 Secret 提交 GitHub。
不擅自修改 DNS。
不擅自部署正式環境。
不刪除既有 Docker Volume。
不執行可能破壞正式資料的操作。
所有 Docker Configuration 必須先經過檢查。
每個 Phase 完成後執行測試。
提供完整修改檔案清單。
說明部署所需環境變數。
說明執行及復原方式。
遇到架構衝突時先提出問題。

Codex 初期應優先完成 Local Infrastructure，而不是直接操作正式 VPS。

18. Production Readiness Checklist
    Frontend
    Next.js Build 成功。
    TypeScript Check 通過。
    Lint 通過。
    Responsive Design 正常。
    SEO Metadata 完成。
    Vercel Environment Variables 正確。
    Domain 綁定完成。
    HTTPS 正常。
    Backend
    Spring Boot Build 成功。
    Docker Image 建立成功。
    API Health Check 正常。
    Environment Variables 正確。
    OpenAI API 正常。
    API Authentication 完成。
    CORS 設定正確。
    Database
    PostgreSQL 正常。
    pgvector Extension 正常。
    Flyway Migration 正常。
    Database 不對公網開放。
    Backup 正常。
    Restore Test 通過。
    Infrastructure
    VPS Firewall 完成。
    SSH Security 完成。
    Nginx Reverse Proxy 正常。
    HTTPS 正常。
    Docker Restart Policy 正常。
    Monitoring 完成。
    Logging 完成。
    CI/CD
    Frontend CI 正常。
    Backend CI 正常。
    Docker Build 正常。
    Staging Deployment 正常。
    Production Approval 完成。
    Rollback Procedure 完成。
19. Final Deployment Principles

Xplore Kaleidoscope 採用：

Vercel：Frontend Hosting。
Cloud VPS：Backend Hosting。
Spring Boot：Backend Application。
Docker：Containerization。
PostgreSQL：Primary Database。
pgvector：Vector Storage。
Nginx：Reverse Proxy。
GitHub Actions：CI/CD。
OpenAI API：AI Services。

初期採用單一 VPS 搭配 Vercel 的 Hybrid Deployment，降低維運複雜度及固定成本。

未來依客戶數量、AI 使用量、資料量及服務需求逐步擴充。

部署架構應以穩定、安全、可維護及可復原為優先，而不是過早追求大型企業級基礎設施。

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
