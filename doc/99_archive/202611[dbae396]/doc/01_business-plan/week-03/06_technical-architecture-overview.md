# Technical Architecture Overview

> **狀態：已封存**｜僅供溯源，不作現行規範。

## Xplore Kaleidoscope 整體技術架構總覽

- Project: Xplore Kaleidoscope
- Abbreviation: XK
- Repository: xplore-kaleidoscope
- Document: Technical Architecture Overview
- Version: 1.0
- Status: Architecture Planning
- Language: Traditional Chinese
- Last Updated: 2026-11-20

> 本文件已依 [2026-11-20 文件對齊決議](../../decisions/2026-11-20.md) 對齊。若與該決議衝突，以決議為準。
> 狀態標記：**Confirmed** 為已核准且有依據；**TODO Pending** 為尚未確認或尚未驗證，實作前須先取得專案負責人同意。

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 的整體技術架構，作為未來官方網站、企業系統、AI 應用及 AI SaaS 產品的共同技術基礎。

本文件整合以下技術規劃：

- Next.js Frontend Architecture
- Spring Boot Backend Architecture
- AI Integration Architecture
- Database Architecture
- System Integration Architecture
- Infrastructure & Deployment Architecture
- GitHub Development Workflow

主要目的：

- 建立統一的技術架構。
- 明確區分 Frontend、Backend、AI 及 Infrastructure 職責。
- 定義系統之間的整合方式。
- 建立可持續擴充的專案結構。
- 降低未來系統整合及維護成本。
- 提供 Codex 可遵循的開發依據。
- 支援未來 XK AI Business Assistant 產品（單應用優先，SaaS 為後續階段）。

本文件為整體架構基準，不取代各個技術模組的詳細架構文件。

## 2. Architecture Design Principles

Xplore Kaleidoscope 採用以下架構設計原則。

### 2.1 Maintainability

優先考慮長期維護。

設計原則：

- 清楚的模組責任。
- 一致的命名規範。
- 避免不必要的複雜架構。
- 避免過度工程化。
- 使用成熟且有文件支援的技術。
- 建立可測試的程式碼。

### 2.2 Scalability

架構應支援未來擴充。

預期擴充方向：

- 多個企業網站。
- 多個 Backend API。
- AI Chatbot。
- Enterprise RAG。
- AI Business Assistant。
- Multi-tenant SaaS（後續階段，見 8.4）。
- Workflow Automation。
- AI Agents。

初期不採用不必要的 Microservices Architecture。

優先使用模組化單體架構（Modular Monolith），在實際需要時再拆分獨立服務。

### 2.3 Security

系統必須考慮：

- HTTPS。
- API Authentication。
- Authorization。
- Secret Management。
- Input Validation。
- SQL Injection Prevention。
- Rate Limiting。
- File Upload Validation。
- Logging。
- Backup and Recovery。

### 2.4 Cost Efficiency

以一人公司營運為前提，依實際可投入工時安排。

設計原則：

- 優先使用成熟的開源技術。
- 控制 Cloud Infrastructure 成本。
- 避免不必要的服務。
- 採用適合初期流量的部署規模。
- AI API 依使用量計費及監控。
- 預留未來 SaaS 擴充空間。

### 2.5 AI-Assisted Development

使用 OpenAI Codex 協助開發。

Codex 必須：

- 遵循本文件。
- 遵循各模組 Architecture 文件。
- 不擅自更換技術堆疊。
- 不擅自修改商業規劃。
- 不任意重構整個 Repository。
- 先檢查既有程式碼。
- 分階段交付。
- 完成測試後等待人工驗收。

## 3. Overall System Architecture

### 3.1 Architecture Overview

Xplore Kaleidoscope 採用前後端分離架構。

主要技術：

| Layer | Technology | Responsibility |
| --- | --- | --- |
| Frontend | Next.js | Website / Web Application |
| UI | React | Component Rendering |
| Language | TypeScript | Type Safety |
| Styling | Tailwind CSS | UI Styling |
| UI Components | shadcn/ui | Reusable Components |
| Backend | Java / Spring Boot | Business Logic / API |
| AI Framework | Spring AI | AI Integration |
| Database | PostgreSQL | Application Data |
| Vector Search | pgvector | Vector Retrieval |
| AI Provider | OpenAI API | LLM Services |
| Automation | n8n | Workflow Automation |
| Container | Docker | Application Packaging（本機整合與備援，TODO Pending） |
| Frontend Hosting | GitHub Pages（階段一）／Vercel（正式上線） | Next.js Deployment |
| Backend Hosting | TODO Pending | 正式上線的後端與資料庫託管尚未決定（見 9.1） |
| Source Control | GitHub | Repository Management |
| CI/CD | GitHub Actions | Automated Validation |

### 3.2 Logical Architecture Diagram

```mermaid
flowchart TB

    USER["Users / Business Customers"]

    subgraph FRONTEND["Frontend Layer - GitHub Pages (Phase 1) / Vercel (Production)"]
        NEXT["Next.js"]
        REACT["React Components"]
        UI["Tailwind CSS / shadcn/ui"]
    end

    subgraph BACKEND["Backend Layer - Production Hosting TODO Pending"]
        API["Spring Boot REST API"]
        SERVICE["Business Services"]
        SECURITY["Authentication / Authorization"]
        SAI["Spring AI Integration"]
    end

    subgraph DATA["Data Layer"]
        PG[("PostgreSQL")]
        VECTOR[("pgvector")]
    end

    subgraph AI["AI Services"]
        OPENAI["OpenAI API"]
        RAG["RAG Pipeline"]
        AGENT["AI Agents"]
    end

    subgraph AUTOMATION["Automation Layer"]
        N8N["n8n Workflow Automation"]
    end

    subgraph INFRA["Infrastructure - Local Integration / Fallback (TODO Pending)"]
        DOCKER["Docker"]
        VPS["Cloud VPS (Fallback, TODO Pending)"]
    end

    USER --> NEXT
    NEXT --> REACT
    REACT --> UI

    NEXT -->|"HTTPS / REST API"| API

    API --> SECURITY
    API --> SERVICE
    SERVICE --> PG
    SERVICE --> SAI

    SAI --> OPENAI
    SAI --> RAG
    RAG --> VECTOR
    RAG --> PG
    SAI --> AGENT

    SERVICE --> N8N

    API --> DOCKER
    PG --> DOCKER
    N8N --> DOCKER

    DOCKER --> VPS
```

此圖為邏輯架構，不代表所有元件在初期都必須同時部署。正式上線的後端與資料庫託管為 TODO Pending（見 9.1）。

### 3.3 Architecture Layers

整體系統分為六個層次：

- Presentation Layer
- Application Layer
- Business Logic Layer
- AI Integration Layer
- Data Layer
- Infrastructure Layer

各層應保持清楚的責任邊界。

## 4. Frontend Architecture

### 4.1 Technology Stack

Frontend 採用：

| Technology | Purpose |
| --- | --- |
| Next.js | React Framework |
| React | UI Components |
| TypeScript | Static Typing |
| Tailwind CSS | Styling |
| shadcn/ui | UI Components |
| Lucide | Icons |
| GitHub Pages（階段一）／Vercel（正式上線） | Deployment |

以上技術堆疊已確認，不應任意替換。Node.js 24.x 為 Confirmed（xk-website 已使用，產品前端沿用）。

### 4.2 Frontend Responsibilities

Frontend 負責：

- 官方網站。
- Responsive UI。
- 使用者互動。
- 表單輸入。
- API Requests。
- Authentication UI。
- AI Chat Interface。
- 文件上傳介面。
- RAG Search Interface。
- SaaS Dashboard（後續階段）。

Frontend 不應直接：

- 存取 Database。
- 保存 OpenAI API Key。
- 執行敏感 Business Logic。
- 決定使用者的最終授權結果。
- 直接存取 Backend Private Services。

所有需要權限保護的資料操作，必須經由 Backend API。

### 4.3 Rendering Strategy

依頁面用途選擇適當的 Rendering Strategy。

| Page Type | Recommended Strategy |
| --- | --- |
| Homepage | Static / Server Rendering |
| About | Static |
| Services | Static |
| Solutions | Static / Server Rendering |
| Portfolio | Static / Server Rendering |
| Contact | Server-side Validation through API |
| AI Dashboard | Dynamic Rendering |
| AI Chat | Dynamic Rendering |

官方網站優先使用適合 SEO 的 Rendering Strategy。

需要登入的 SaaS 功能則依使用者狀態動態載入。

注意：階段一的 GitHub Pages 為靜態匯出，無法使用 Next.js 的 SSR 與 API routes。切換 Vercel 時須重新驗收。

### 4.4 Frontend Project Structure

官網原始碼規劃路徑統一為 `frontend/website/`。

> TODO Pending（決議第 10 節）：xk-website 目前以 Repository 根目錄 `.` 為專案根（`package.json`、`src/` 位於根目錄）。是否搬入 `frontend/website/`，或在公司庫以此路徑納管，須專案負責人決定。在此之前，本文件以 `frontend/website/` 為規劃路徑。

建議結構：

```text
frontend/
└── website/
    ├── public/
    │   ├── images/
    │   └── icons/
    │
    ├── src/
    │   ├── app/
    │   │   ├── about/
    │   │   ├── services/
    │   │   ├── solutions/
    │   │   ├── portfolio/
    │   │   ├── contact/
    │   │   ├── privacy/
    │   │   ├── layout.tsx
    │   │   ├── page.tsx
    │   │   └── globals.css
    │   │
    │   ├── components/
    │   │   ├── layout/
    │   │   ├── sections/
    │   │   ├── ui/
    │   │   └── shared/
    │   │
    │   ├── config/
    │   ├── lib/
    │   └── types/
    │
    ├── package.json
    ├── tsconfig.json
    └── README.md
```

此為建議結構，Codex 可以依實際開發需求調整，但應維持模組清晰及可維護性。

## 5. Backend Architecture

### 5.1 Technology Stack

Backend 採用：

| Technology | Purpose |
| --- | --- |
| Java | Programming Language |
| Spring Boot | Backend Framework |
| Spring Web | REST API |
| Spring Security | Authentication / Authorization |
| Spring Data JPA | Database Access |
| Spring AI | AI Integration |
| Maven | Build Management |
| PostgreSQL | Database |

Java、Spring Boot、Spring AI 為既定技術方向。

文件基準版本為 TODO Pending：Java 21、Spring Boot 3.5.14、Spring AI 1.1.7、PostgreSQL 17、pgvector 0.8.5。產品庫建立後，以實際依賴樹驗證。Maven Plugin Version 與 Dependency Version 應在建立專案時統一確認並固定。

### 5.2 Backend Responsibilities

Backend 負責：

- REST API。
- Business Logic。
- Authentication。
- Authorization。
- Database Operations。
- AI Service Integration。
- Document Processing。
- RAG Retrieval。
- Usage Tracking。
- Subscription Logic（後續階段）。
- External API Integration。

### 5.3 Architecture Style

初期採用 Modular Monolith，預設為單應用（單租戶）。

主要模組：

```text
backend/
└── ai-business-assistant/
    └── src/
        └── main/
            └── java/
                └── com/
                    └── xk/
                        └── assistant/
                            ├── config/
                            ├── common/
                            ├── security/
                            ├── organization/    # 後續階段（多租戶採用時）
                            ├── user/
                            ├── chat/
                            ├── document/
                            ├── knowledge/
                            ├── rag/
                            ├── ai/
                            ├── subscription/    # 後續階段
                            └── usage/
```

模組職責：

| Module | Responsibility |
| --- | --- |
| config | Application Configuration |
| common | Shared Components |
| security | Authentication / Authorization |
| organization | Organization Management（後續階段，多租戶採用時） |
| user | User Management |
| chat | Chat Management |
| document | Document Upload / Processing |
| knowledge | Knowledge Base |
| rag | Retrieval-Augmented Generation |
| ai | AI Provider Integration |
| subscription | Subscription Management（後續階段） |
| usage | Usage Tracking |

初期不需要每個模組獨立部署。

模組之間應透過清楚的 Service Interface 協作，避免直接依賴其他模組的內部實作。

## 6. API Architecture

### 6.1 API Communication

Frontend 與 Backend 透過 HTTPS REST API 溝通。

基本流程：

```text
Browser
   |
   v
Next.js Application
   |
   v
HTTPS Request
   |
   v
Spring Boot REST API
   |
   v
Business Service
   |
   v
Database / AI Services
```

### 6.2 API Base Path

`/api/v1` 為 Confirmed 的 API 版本前綴。

範例：

```text
/api/v1/status          # 前端整合驗收用的業務 API
/api/v1/auth            # TODO Pending（認證方案未定，見 10.2）
/api/v1/users
/api/v1/organizations   # 後續階段（多租戶採用時）
/api/v1/chat
/api/v1/documents
/api/v1/knowledge
/api/v1/subscriptions   # 後續階段
/api/v1/usage
```

以上為 API Namespace 規劃，不代表所有 Endpoint 已實作。

健康檢查不使用 `/api/v1`，統一使用 Spring Boot Actuator 的 `/actuator/health`（見 11.2）。`/api/v1/status` 保留為前端整合驗收用的業務 API，回傳統一回應格式，不取代健康檢查。

### 6.3 API Design Principles

- 使用 RESTful API。
- 使用 JSON。
- 使用 HTTPS。
- 使用 HTTP Status Codes。
- 統一回應格式（見 6.4）。
- 統一 Request Validation。
- 統一 API Versioning。
- 建立 API Documentation。
- 避免將敏感資料暴露於 Response。

### 6.4 Unified Response Format

所有 JSON 回應（成功與錯誤）使用相同結構：

| 欄位 | 型別 | 說明 |
| --- | --- | --- |
| `code` | string | 成功為 `"0000"`；失敗為 `E` 開頭的四位數 |
| `message` | string | 可顯示的繁體中文說明，不得含 stack trace 或內部資訊 |
| `data` | object、array 或 null | 成功時為資料；失敗時為 `null`（驗證錯誤可放欄位明細） |
| `timestamp` | string | ISO 8601，含 `+08:00` 時區 |

成功回應範例（HTTP 200）：

```json
{
  "code": "0000",
  "message": "成功",
  "data": {
    "userId": 1001,
    "userName": "王小明"
  },
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

錯誤回應範例（HTTP 400）：

```json
{
  "code": "E0400",
  "message": "參數驗證失敗",
  "data": null,
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

錯誤碼範圍與 HTTP 狀態對應（建議值，實作時維護於錯誤碼清單）：

| 範圍 | 用途 | 範例 | HTTP |
| --- | --- | --- | --- |
| `0000` | 成功 | | 200、201 |
| `E04xx` | 通用請求錯誤 | `E0400` 參數驗證失敗、`E0401` 未認證、`E0403` 無權限、`E0404` 資源不存在、`E0409` 衝突、`E0429` 請求過多 | 對應 400、401、403、404、409、429 |
| `E05xx` | 系統錯誤 | `E0500` 系統錯誤、`E0503` 服務暫時不可用 | 500、503 |
| `E1xxx` | 業務邏輯錯誤 | `E1001` 範例 | 400 |
| `E2xxx` | AI 與外部服務 | `E2001` 模型逾時、`E2002` 供應商限流、`E2003` 供應商認證失敗 | 502、503、504 |

AI 文件問答在文件缺少依據時，仍屬成功回應：`code` 為 `"0000"`，`data.answer` 為「待確認」，`data.references` 為空陣列。

正式環境不得回傳 Stack Trace、Database Credentials 或內部敏感資訊。

### 6.5 API Documentation

建議使用 OpenAPI Specification。

Backend 可透過 Spring Boot 整合 OpenAPI 文件。

API 文件應包含：

- Endpoint。
- HTTP Method。
- Request Parameters。
- Request Body。
- Response Schema。
- Authentication。
- Error Codes。

## 7. AI Integration Architecture

### 7.1 AI Technology Stack

| Technology | Purpose |
| --- | --- |
| OpenAI API | Large Language Model |
| Spring AI | AI Application Integration |
| RAG | Knowledge Retrieval |
| PostgreSQL | Application Data |
| pgvector | Vector Storage / Search |
| AI Agents | Task Execution |
| n8n | Workflow Automation |

Claude 可依專案需求作為其他 AI Provider 整合，不取代既定的主要技術方向。

### 7.2 AI Integration Principles

AI 功能應由 Backend 統一管理。

Frontend 不應直接持有 Provider API Key。

主要流程：

```text
User
  |
  v
Next.js
  |
  v
Spring Boot API
  |
  v
Spring AI
  |
  v
OpenAI API
  |
  v
AI Response
  |
  v
Spring Boot
  |
  v
Next.js
  |
  v
User
```

### 7.3 RAG Architecture

XK AI Business Assistant 的知識檢索流程：

```text
Document Upload
  |
  v
File Validation
  |
  v
Document Extraction
  |
  v
Text Chunking
  |
  v
Embedding Generation
  |
  v
Vector Storage
  |
  v
PostgreSQL / pgvector
```

使用者提問：

```text
User Question
  |
  v
Query Embedding
  |
  v
Vector Search
  |
  v
Relevant Chunks
  |
  v
Context Assembly
  |
  v
LLM Generation
  |
  v
Answer + Source References
```

### 7.4 RAG Security

必須考慮：

- Organization Data Isolation（後續階段，多租戶採用時；單應用階段以使用者與文件層級控制）。
- User Authorization。
- Document Access Control。
- File Type Validation。
- File Size Limits。
- Malware Scanning Strategy。
- Prompt Injection Mitigation。
- Retrieval Permission Filtering。
- AI Usage Limits。

不可只依賴 Frontend 隱藏資料來達成權限隔離。

所有 Knowledge Retrieval 都必須在 Backend 執行授權檢查。

### 7.5 AI Cost Management

應追蹤：

- Model Usage。
- Token Consumption。
- API Cost。
- Request Count。
- Organization Usage（後續階段，多租戶採用時）。
- User Usage。
- Failed Requests。

未來可依 Starter、Professional、Business、Enterprise 方案建立使用量限制。

## 8. Database Architecture

### 8.1 Database Technology

主要資料庫：

- PostgreSQL。

向量搜尋：

- pgvector。

MySQL 仍可依個別客戶專案需求使用，但 XK AI Business Assistant 的主要資料庫規劃以 PostgreSQL 為基礎。

### 8.2 Database Responsibilities

PostgreSQL 負責：

- User Data。
- Organization Data（後續階段，多租戶採用時）。
- Authentication Related Data。
- Chat History。
- Document Metadata。
- Knowledge Base Metadata。
- AI Usage Records。
- Subscription Data（後續階段）。
- Billing Records（後續階段）。
- Vector Embeddings。

### 8.3 Initial Data Domains

預設為單應用（單租戶），不預建 `organization`、`membership` 等多租戶資料表。

| Domain | Main Data | 階段 |
| --- | --- | --- |
| Organization | Organizations | 後續階段（多租戶採用時） |
| User | Users | 單應用階段 |
| Membership | Organization Members | 後續階段（多租戶採用時） |
| Chat | Conversations / Messages | 單應用階段 |
| Document | Uploaded Documents | 單應用階段 |
| Knowledge | Knowledge Bases / Chunks | 單應用階段 |
| AI | Model Usage | 單應用階段 |
| Subscription | Plans / Subscriptions | 後續階段 |
| Billing | Payment Records | 後續階段 |
| Usage | Usage Events | 單應用階段 |

以上為初步資料領域，不代表已完成正式 ERD 或 Database Schema。

### 8.4 Multi-tenant Data Isolation（後續階段，多租戶採用時）

本節為後續階段內容。XK AI Business Assistant 預設採用單應用（單租戶），多租戶（以 Organization 為隔離單位）列為後續階段，採用前不實作。

> **AI 協作備註（決議第 4 節）**：開發過程中，若出現下列任一情況，AI 應主動向專案負責人提出多租戶建議並說明影響。多租戶屬 High Impact，須經專案負責人同意才能實作。
>
> - 兩家以上企業客戶需要同時使用同一部署。
> - 需要企業帳號、成員與角色管理。
> - 客戶合約要求資料隔離。
> - 開始規劃訂閱或用量計費。

採用多租戶時的核心原則：

每筆企業相關資料都必須具有明確的 Organization 關聯及存取控制。

例如：

```text
organizations
|
+-- users / memberships
|
+-- conversations
|
+-- documents
|
+-- knowledge_bases
|
+-- usage_records
|
+-- subscriptions
```

資料隔離必須同時考慮：

- Application Layer。
- Database Query Layer。
- Vector Retrieval Layer。
- File Storage Layer。

未來可評估 PostgreSQL Row-Level Security 作為額外防護，但不得將其視為取代 Application Authorization 的唯一機制。

### 8.5 Database Migration

正式開發應採用版本化 Database Migration，工具選型為 Flyway（Confirmed）。

Migration 應：

- 可追蹤。
- 可重現。
- 有版本編號。
- 不任意修改已發布的 Migration。
- 考慮向下相容。
- 建立備份及 Recovery Strategy。

命名建議：`V<遞增整數>__<動詞_名詞>.sql`，版本與描述之間為兩個底線，描述使用 snake_case。多租戶採用時才新增 `V<n>__create_organization_tables.sql`。

## 9. Infrastructure Architecture

### 9.1 Infrastructure Overview

| Component | Hosting | 狀態 |
| --- | --- | --- |
| Next.js Website（階段一：快速佈署） | GitHub Pages（靜態網站，GitHub Actions 執行 `npm run build:pages`） | Confirmed |
| Next.js Website（階段二：正式上線） | Vercel | Confirmed（方向）；實際部署 TODO Pending |
| Spring Boot API（正式上線） | TODO Pending | 專案負責人要求一併以 Vercel 佈署，實作方式尚未決定 |
| PostgreSQL（正式上線） | TODO Pending | 可由 Vercel Marketplace 提供（例如 Neon Postgres），待驗證 |
| pgvector | PostgreSQL Extension | 支援與 Flyway 相容性待驗證 |
| n8n | TODO Pending | 本機整合時可用 Container |
| Docker | 本機整合與備援範例 | TODO Pending |
| Cloud VPS | 備援方案 | TODO Pending |
| Git Repository | GitHub | Confirmed |
| CI/CD | GitHub Actions | Confirmed |

備註：

- Vercel Functions 支援的執行環境未列出 Java。Spring Boot 長駐 JVM 服務是否能在 Vercel 執行，須於正式上線前驗證。
- 原規劃的 Cloud VPS（Docker Compose、Nginx）改列為 TODO Pending，可作為本機整合、staging 或 Vercel 方案不可行時的備援，不再視為正式上線的既定方案。

### 9.2 Frontend Deployment

Next.js：

- Source Code：GitHub。
- 階段一：GitHub Pages（靜態匯出，預設路徑 `/xk-website`）。
- 階段二（正式上線）：Vercel（Next.js preset、Repository 根目錄 `.`、production branch `main`）。Vercel Team／Project 尚未指定。
- Domain：xplorekaleidoscope.com。
- HTTPS：由正式 Hosting 設定提供。
- Deployment：受控 Git Integration / CI 流程。

### 9.3 Backend Deployment

Spring Boot：

- Application：Docker Container（本機整合與備援範例）。
- Hosting：正式上線的後端託管為 TODO Pending（Cloud VPS 僅為備援選項）。
- API：HTTPS。
- Database：PostgreSQL。
- AI Integration：Spring AI。
- Logging：Application Logs。

### 9.4 Docker Architecture

以下 Docker Compose 範例用於本機整合與備援（Cloud VPS）情境，不代表正式上線的既定方案（TODO Pending）。

```text
Cloud VPS（備援範例）
│
├── Docker Compose
│   │
│   ├── springboot-api
│   │
│   ├── postgresql
│   │
│   └── n8n
│
└── Persistent Volumes
    │
    ├── postgres-data
    │
    └── n8n-data
```

此為初期部署規劃範例。

採用前，應確認：

- Container Network。
- Port Exposure。
- Persistent Volumes。
- Database Backup。
- Secret Management。
- Reverse Proxy。
- HTTPS。
- Monitoring。
- Recovery Procedures。

PostgreSQL 不應直接暴露於 Public Internet。

## 10. Security Architecture

### 10.1 Security Layers

系統採用分層安全設計。

| Layer | Security |
| --- | --- |
| Network | HTTPS / Firewall |
| Frontend | Secure Session Handling |
| Backend | Authentication / Authorization |
| API | Input Validation / Rate Limiting |
| Database | Least Privilege / Access Control |
| AI | Prompt Injection Mitigation |
| Storage | File Access Control |
| Infrastructure | Secret Management / Backup |

### 10.2 Authentication

Backend 採用 Spring Security。

認證方案為 **TODO Pending**，應依正式產品需求確認。候選方案：

- Secure Cookie Session。
- OAuth 2.0 / OpenID Connect。
- JWT（依適用場景）。

單應用階段建議優先評估 Secure Cookie Session。

不得在尚未完成安全設計前，自行將 JWT 當作所有服務的預設解法。

### 10.3 Authorization

必須支援：

- User Authentication。
- Role-Based Access Control。
- Resource-Level Authorization。
- Organization-Level Access Control（後續階段，多租戶採用時）。

多租戶採用後，資料必須驗證 Organization Membership 及資源擁有權。

### 10.4 Secret Management

禁止將以下資料提交至 GitHub：

- OpenAI API Key。
- Database Password。
- JWT Secret（若採用 JWT）。
- VPS Credentials。
- SSH Private Key。
- Payment Gateway Secret。
- OAuth Client Secret。

使用：

- Local Environment Variables。
- `.env`。
- GitHub Actions Secrets。
- Hosting Environment Variables。
- VPS Secret Configuration（若採用 VPS）。

`.env.example` 僅能包含變數名稱及非敏感範例。

## 11. Monitoring & Logging

### 11.1 Application Logging

Backend 應記錄：

- Request ID。
- Request Path。
- HTTP Status。
- Execution Time。
- Application Errors。
- AI Request Status。
- AI Usage。
- Database Errors。

不得記錄：

- Password。
- API Key。
- Authentication Token。
- 不必要的個人敏感資料。
- 完整且未經保護的企業機密文件內容。

### 11.2 Health Check

健康檢查統一使用 Spring Boot Actuator 標準路徑：

```text
GET /actuator/health
```

可用 `/actuator/health/liveness` 與 `/actuator/health/readiness` 細分。不再使用自訂的健康檢查 API。`/api/v1/status` 為前端整合驗收用的業務 API，不取代健康檢查。

Health Check 應區分：

- Application Health。
- Database Connectivity。
- Dependency Health。

Actuator 於公開環境僅開放 `health`（必要時限制為內網或獨立管理埠），不暴露其他端點。對外公開的 Health Endpoint 不應暴露內部環境細節。

### 11.3 Monitoring Roadmap

初期：

- Application Logs。
- Resource Monitoring（依實際託管環境）。
- Database Health。
- Container Status（若使用 Container）。

未來依需求增加：

- Error Tracking。
- Metrics。
- Centralized Logging。
- Alerting。
- AI Usage Dashboard。

## 12. Development Environment

### 12.1 Development Tools

| Tool | Purpose |
| --- | --- |
| Git | Version Control |
| GitHub | Repository |
| Codex | AI Development |
| VS Code / IDE | Code Editing |
| Node.js 24.x | Frontend Runtime |
| npm | Frontend Package Management |
| Java | Backend Runtime（版本 TODO Pending） |
| Maven | Backend Build |
| Docker | Local Infrastructure |
| PostgreSQL | Local Database |

### 12.2 Local Development Architecture

```text
Developer Machine
│
├── frontend/website
│   └── Next.js Development Server
│
├── backend/ai-business-assistant
│   └── Spring Boot Application
│
└── Docker Compose
    │
    ├── PostgreSQL
    │
    └── n8n (Optional)
```

初期可在本機分別啟動 Frontend 與 Backend，Database 使用 Docker Compose 管理。

### 12.3 Environment Separation

建議區分（TODO Pending）：

| Environment | Purpose |
| --- | --- |
| local | Local Development |
| test | Automated Testing |
| staging | Pre-production Validation |
| production | Production Service |

不同環境應使用獨立的設定及 Credentials。

## 13. Repository Architecture

GitHub Repository：

- xplore-kaleidoscope

目標目錄：

```text
xplore-kaleidoscope/
│
├── README.md
│
├── .github/
│   └── workflows/
│
├── doc/
│   └── 01_business-plan/
│       ├── week-01/
│       ├── week-02/
│       └── week-03/
│
├── frontend/
│   └── website/
│
├── backend/
│   └── ai-business-assistant/
│
├── projects/
│   └── ai-business-assistant/
│
├── ai-agents/
│
├── automation/
│
├── assets/
│
└── infrastructure/
```

目錄用途：

| Directory | Responsibility |
| --- | --- |
| doc | Project Documentation |
| frontend | Frontend Applications（官網為 `frontend/website/`） |
| backend | Backend Applications |
| projects | Product-Specific Resources |
| ai-agents | AI Agent Resources |
| automation | Workflow Automation |
| assets | Shared Assets |
| infrastructure | Docker / Deployment |

注意：

- 此為目標 Repository 結構，不代表所有目錄已建立。
- xk-website 目前以 Repository 根目錄為專案根，搬入 `frontend/website/` 為 TODO Pending（決議第 10 節）。
- Codex 必須先檢查實際 Repository，再進行新增及修改。

## 14. System Integration

### 14.1 Integration Overview

系統整合方式：

| Source | Target | Protocol |
| --- | --- | --- |
| Next.js | Spring Boot | HTTPS / REST |
| Spring Boot | PostgreSQL | JDBC |
| Spring Boot | OpenAI | HTTPS API |
| Spring Boot | n8n | HTTPS / Webhook |
| GitHub Actions | GitHub Pages | Static Site Deployment（階段一） |
| GitHub Actions | Vercel | Deployment Integration（正式上線，TODO Pending） |
| GitHub Actions | GHCR | Container Registry（TODO Pending） |
| GitHub Actions | Cloud VPS | Controlled Deployment（備援，TODO Pending） |

### 14.2 Integration Principles

- 所有外部 API 均應設定 Timeout。
- API 呼叫必須處理失敗。
- AI API 不應阻塞無關的核心交易。
- 避免同步呼叫造成長時間等待。
- 重要操作應具有明確的錯誤處理。
- Webhook 必須驗證來源及簽章。
- 外部服務應具備適當的 Retry Policy。
- 不可對所有失敗情境無限制重試。
- 重要流程應保留可追蹤的 Request ID。

### 14.3 CORS

Frontend 與 Backend 可能部署於不同網域。

Backend 必須明確設定允許的 Origin。

Production 不應使用：

```text
Access-Control-Allow-Origin: *
```

搭配需要 Credentials 的認證流程。

應依實際前端網域設定 CORS Policy。

若使用 Cookie Authentication，還必須確認：

- Secure。
- HttpOnly。
- SameSite。
- CSRF Protection。
- Credentialed CORS。

## 15. Scalability Strategy

### 15.1 Initial Stage

初期採用：

- Single Next.js Application。
- Single Spring Boot Application（單應用、單租戶）。
- PostgreSQL。
- Docker Compose（本機整合）。
- 正式上線託管：TODO Pending（Cloud VPS 為備援）。
- OpenAI API。

目標：

降低部署及維護成本，優先完成產品功能。

### 15.2 Growth Stage

當服務需求增加時，可考慮：

- Backend Resource Scaling。
- Database Optimization。
- Background Job Processing。
- Redis。
- Dedicated Vector Retrieval Optimization。
- Separate AI Worker。
- Object Storage。
- Centralized Monitoring。

以上均為未來選項，不代表目前需要導入。

### 15.3 SaaS Stage（後續階段）

XK AI Business Assistant 在驗證後，可逐步支援（須經專案負責人同意）：

- Multi-tenancy（見 8.4）。
- Organization Management。
- User Management。
- Role-Based Access Control。
- Usage Limits。
- Subscription Management。
- Payment Integration。
- Audit Logs。
- Data Isolation。
- Backup and Recovery。

## 16. Development Roadmap

依照架構規劃，建議分階段實作。

### Phase 1 — Development Foundation

工作：

- Repository 檢查。
- Next.js 初始化。
- Spring Boot 初始化。
- Docker Compose。
- PostgreSQL。
- Environment Configuration。
- GitHub Actions CI。

驗收：

- Frontend 可正常啟動。
- Backend 可正常啟動。
- PostgreSQL 可連線。
- Docker Compose 正常。
- CI Build 通過。

### Phase 2 — Frontend Development

工作：

- Design Tokens。
- Shared Components。
- Header / Footer。
- Homepage。
- About。
- Services。
- Solutions。
- Portfolio。
- Contact。
- SEO。

驗收：

- Responsive Layout。
- Navigation 正常。
- Build 成功。
- Lint 通過。
- TypeScript 通過。

### Phase 3 — Backend Development

工作：

- Spring Boot Configuration。
- REST API。
- Exception Handling。
- Logging。
- Health Check（`/actuator/health`）。
- Database Integration。
- API Documentation。

驗收：

- API 正常。
- Database 連線正常。
- Unit Tests 通過。
- Integration Tests 通過。

### Phase 4 — Frontend / Backend Integration

工作：

- API Client。
- API Error Handling。
- CORS。
- Contact Form Integration。
- Authentication Foundation（TODO Pending，見 10.2）。

驗收：

- Frontend 可以呼叫 Backend（例如 `/api/v1/status`）。
- API Error Handling 正常。
- Validation 正常。
- Security Policy 正常。

### Phase 5 — AI Integration

工作：

- Spring AI。
- OpenAI API。
- AI Chat。
- Document Upload。
- Document Processing。
- Embedding。
- pgvector。
- RAG Retrieval。
- Source References。

驗收：

- AI API 正常。
- RAG Retrieval 正常。
- 回答可以提供來源參考。
- 使用量可追蹤。
- 權限隔離正常。

### Phase 6 — Infrastructure & Deployment

工作：

- Docker Image。
- Docker Compose。
- 正式上線託管方案驗證（Vercel 後端／資料庫可行性；Cloud VPS 為備援，TODO Pending）。
- Reverse Proxy（TODO Pending）。
- HTTPS。
- Database Backup。
- Monitoring。
- Staging Deployment。

驗收：

- Staging 正常。
- API 可透過 HTTPS 存取。
- Database Backup 可執行。
- Container Restart 正常（若使用 Container）。
- Recovery Procedure 完整。

### Phase 7 — Production Readiness

工作：

- Security Review。
- Performance Testing。
- Error Handling。
- Logging。
- Backup Verification。
- Deployment Validation。
- Documentation Review。

驗收：

- Critical Tests 通過。
- Security Review 完成。
- Rollback Procedure 完成。
- Production Configuration 已驗證。
- 正式部署取得人工授權。

## 17. Technical Decisions Status

本節區分既定技術方向與仍待實作確認的細節，依 2026-11-20 決議第 5 節整理。

### 17.1 Confirmed

| Category | Technology | Status | 備註 |
| --- | --- | --- | --- |
| Frontend | Next.js | Confirmed | 版本以 xk-website 實際為準 |
| UI Framework | React | Confirmed | |
| Language | TypeScript | Confirmed | |
| Styling | Tailwind CSS | Confirmed | |
| UI Components | shadcn/ui | Confirmed | |
| Runtime | Node.js 24.x | Confirmed | xk-website 已使用；產品前端沿用 |
| Backend | Java | Confirmed | 技術方向；版本見 17.2 |
| Backend Framework | Spring Boot | Confirmed | 技術方向；版本見 17.2 |
| AI Framework | Spring AI | Confirmed | 技術方向；版本見 17.2 |
| Database | PostgreSQL | Confirmed | 技術方向；版本見 17.2 |
| Vector Search | pgvector | Confirmed | 以選型計；版本見 17.2 |
| Build Tool | Maven | Confirmed | |
| Database Migration | Flyway | Confirmed | |
| API Versioning | `/api/v1` 前綴 | Confirmed | |
| API Response | `{code, message, data, timestamp}` | Confirmed | 決議第 7 節 |
| Health Check | `/actuator/health` | Confirmed | 決議第 6 節 |
| AI Provider | OpenAI API | Confirmed | Claude 為 Optional |
| Automation | n8n | Confirmed | |
| CI/CD | GitHub Actions | Confirmed | xk-website 已使用 |
| Source Control | GitHub | Confirmed | |
| Website Hosting（階段一） | GitHub Pages | Confirmed | 靜態網站 |
| Website Hosting（正式上線） | Vercel | Confirmed（方向） | 實際部署 TODO Pending |
| Alternative Database | MySQL | Project-dependent | 依個別客戶專案 |

### 17.2 TODO Pending

以下項目需要在對應模組實作前確認：

| Item | Status | 備註 |
| --- | --- | --- |
| Java 21 | TODO Pending | 文件基準版本 |
| Spring Boot 3.5.14 | TODO Pending | 文件基準版本 |
| Spring AI 1.1.7 | TODO Pending | 文件基準版本 |
| PostgreSQL 17 | TODO Pending | 文件基準版本 |
| pgvector 0.8.5 | TODO Pending | 文件基準版本；產品庫建立後以實際依賴樹驗證 |
| 正式上線的後端與資料庫託管 | TODO Pending | 見 9.1 |
| Cloud VPS（Docker Compose、Nginx） | TODO Pending | 本機整合、staging 或備援 |
| Authentication Strategy | TODO Pending | 候選：Secure Cookie Session、OAuth 2.0 / OIDC、JWT；單應用階段建議優先評估 Secure Cookie Session |
| AI Provider Abstraction | TODO Pending | |
| Environment Separation | TODO Pending | |
| Docker Compose | TODO Pending | |
| Reverse Proxy | TODO Pending | |
| Object Storage | TODO Pending | |
| Monitoring Solution | TODO Pending | |
| Backup Retention Policy | TODO Pending | |
| Payment Gateway | TODO Pending | 後續階段 |
| Multi-tenancy | 後續階段 | 見 8.4，須經專案負責人同意 |
| 官網目錄 `frontend/website/` | TODO Pending | xk-website 目前以 Repo 根目錄為專案根（決議第 10 節） |

TODO Pending 表示尚未定案，不代表技術方向需要重新選擇。

Codex 不得自行將待確認項目視為正式架構決策。

如實作必須先選定其中一項，應提出建議、說明影響並等待確認。

## 18. Architecture Governance

### 18.1 Documentation Priority

當不同文件出現不一致時，依照以下原則處理：

1. 已確認的專案技術決策（含 `doc/decisions/` 決議）。
2. 對應模組的正式 Architecture 文件。
3. 本文件的整體架構規範。
4. Development Guide。
5. Codex 的實作建議。

若文件互相衝突：

- 不得自行重新定義品牌或技術方向。
- 不得擅自替換既定技術。
- 必須指出衝突檔案及段落。
- 提出具體差異。
- 等待專案負責人確認。

### 18.2 Architecture Changes

若未來需要調整架構，應記錄：

- Change Description。
- Reason。
- Impact。
- Migration Strategy。
- Cost Impact。
- Security Impact。
- Backward Compatibility。

重要架構決策建議另行建立 Architecture Decision Record（ADR）。

### 18.3 Codex Development Restrictions

Codex 執行時：

- 先讀取本文件。
- 讀取相關模組 Architecture 文件。
- 檢查實際 Repository。
- 確認工作範圍。
- 分階段修改。
- 不任意刪除檔案。
- 不任意修改商業規劃。
- 不擅自修改 DNS。
- 不擅自部署 Production。
- 不提交 Secret。
- 完成後提供測試結果。
- 等待人工驗收。

## 19. Definition of Done

整體技術架構初版完成時，應符合：

- Frontend Architecture 已定義。
- Backend Architecture 已定義。
- AI Integration Architecture 已定義。
- Database Architecture 已規劃。
- API Integration 已規劃。
- Infrastructure Architecture 已定義。
- Security Architecture 已規劃。
- Repository Structure 已規劃。
- Development Environment 已規劃。
- Deployment Strategy 已規劃。
- Technical Decisions 已分類。
- Pending Items 已標示。
- Codex Development Roadmap 已建立。
- 各模組文件不存在未解決的重大架構衝突。

注意：

- 文件完成不代表系統已實作或驗證。
- 實際技術驗收必須於各開發階段執行。

## 20. Conclusion

Xplore Kaleidoscope 採用以 Next.js、React、TypeScript、Java、Spring Boot、Spring AI、PostgreSQL 為核心的技術架構，Docker 作為本機整合與備援範例。

初期以模組化單體架構（單應用）及前後端分離方式開發。官網階段一以 GitHub Pages 快速佈署，正式上線採用 Vercel。正式上線的後端與資料庫託管為 TODO Pending，Cloud VPS 僅為備援選項。

AI 功能由 Spring AI 統一整合 OpenAI API，並以 PostgreSQL / pgvector 作為企業知識檢索的資料基礎。

整體架構優先考慮：

- Maintainability。
- Security。
- Cost Efficiency。
- Modularity。
- Scalability。
- AI Integration。
- SaaS Readiness（後續階段）。

所有開發工作應以本文件及各模組 Architecture 文件為依據，透過 Codex 分階段實作，並由專案負責人進行驗收。

最終目標是建立一套可持續維護、可服務企業客戶，並能在驗證後逐步發展 XK AI Business Assistant SaaS 產品的技術平台。

---

**Xplore Kaleidoscope**

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
