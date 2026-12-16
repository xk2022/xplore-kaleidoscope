# System Integration Overview

> **狀態：已封存**｜僅供溯源，不作現行規範。

# Xplore Kaleidoscope 系統整合總覽

- Project: Xplore Kaleidoscope
- Abbreviation: XK
- Repository: xplore-kaleidoscope
- Document: System Integration Overview
- Version: 1.1
- Status: Initial Draft（已套用 2026-11-20 決議）
- Language: Traditional Chinese
- Last Updated: 2026-11-20

> 本文件與 [2026-11-20 文件對齊決議](../../decisions/2026-11-20.md) 衝突時，以決議為準。延續 [2026-11-19 決議](../../decisions/2026-11-19.md)。
>
> 狀態標記：**Confirmed** 表示已核准；**TODO Pending** 表示尚未確認，實作前須取得專案負責人同意。

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 的整體系統整合架構。

主要目的：

- 定義 Frontend、Backend、Database 及 AI Services 的整合方式。
- 定義 Next.js 與 Spring Boot 的 API 溝通方式。
- 定義 Spring Boot 與 PostgreSQL 的資料存取方式。
- 定義 Spring AI 與 OpenAI API 的整合方式。
- 定義 Enterprise RAG 的資料處理流程。
- 定義 n8n 與 Backend 的自動化整合方式。
- 定義 Docker 服務部署及內部網路（本機整合與備援範例）。
- 建立統一的 API、Security 及 Error Handling 規範。
- 提供 Codex 後續實際開發的系統整合依據。

本文件以 XK AI Business Assistant 為未來主要整合應用，同時考慮 XK 官方網站與其他企業專案的共用技術架構。

本文件不代表所有服務均已實際建立或部署。

### 1.1 產品架構範圍：單應用優先

依決議第 4 節，預設採用**單應用（單租戶）**，不預建 `organization`、`membership` 等多租戶資料表。第一版 RAG 以**單一文件問答**為範圍（見 [2026-11-19 決議](../../decisions/2026-11-19.md)）。

本文件中涉及 Organization、Knowledge Base 租戶隔離與 `organization_id` 的內容，均標示為「**後續階段（多租戶採用時）**」。

> **AI 協作備註**：開發過程中，若出現下列任一情況，AI 應主動向專案負責人提出多租戶建議並說明影響。多租戶屬 High Impact，須經專案負責人同意才能實作。
>
> - 兩家以上企業客戶需要同時使用同一部署。
> - 需要企業帳號、成員與角色管理。
> - 客戶合約要求資料隔離。
> - 開始規劃訂閱或用量計費。

## 2. System Architecture Overview

### 2.1 Overall Architecture

XK 採用 Frontend / Backend Separation，Backend 初期採 Modular Monolith。

主要系統：

| Layer | Technology | Responsibility |
| --- | --- | --- |
| Frontend | Next.js | 使用者介面及網站呈現 |
| UI | React | UI Components |
| Styling | Tailwind CSS | UI Styling |
| UI Components | shadcn/ui | 共用元件 |
| Backend | Spring Boot | Business Logic |
| AI Integration | Spring AI | AI Model Integration |
| AI Provider | OpenAI API | LLM 及 Embedding |
| Database | PostgreSQL | 業務資料 |
| Vector Search | pgvector | 向量搜尋，待正式導入 |
| Automation | n8n | Workflow Automation |
| Container | Docker | 服務容器化（本機整合與備援範例） |
| Hosting（官網階段一） | GitHub Pages | 靜態網站快速佈署（Confirmed） |
| Hosting（正式上線） | Vercel | 官網與前端正式上線（Confirmed 方向；實際部署 TODO Pending） |
| Hosting（正式上線後端與資料庫） | Vercel（方式未定） | **TODO Pending**，見 2.3 |
| Hosting（備援） | Cloud VPS | **TODO Pending**，本機整合、staging 或備援方案 |
| Source Control | GitHub | Source Code Management |

### 2.2 High-Level Architecture Diagram

```mermaid
flowchart TB
    USER[User / Customer]

    subgraph FRONTEND["Frontend - GitHub Pages (phase 1) / Vercel (production)"]
        NEXT[Next.js App]
        REACT[React Components]
        UI[shadcn/ui]
    end

    subgraph BACKEND["Backend - hosting TODO Pending"]
        API[Spring Boot REST API]

        AUTH[Authentication / Authorization]
        SERVICE[Business Services]
        AI[Spring AI Integration]
        RAG[RAG Service]
        FILE[Document Processing]
        AUTOMATION[Automation Integration]
    end

    subgraph DATA["Data Layer"]
        DB[(PostgreSQL)]
        VECTOR[(pgvector)]
        STORAGE[Document Storage]
    end

    subgraph EXTERNAL["External Services"]
        OPENAI[OpenAI API]
        N8N[n8n]
    end

    USER --> NEXT
    NEXT --> REACT
    REACT --> UI

    NEXT -->|HTTPS REST API| API

    API --> AUTH
    API --> SERVICE

    SERVICE --> DB
    SERVICE --> RAG
    SERVICE --> FILE
    SERVICE --> AUTOMATION

    RAG --> AI
    AI --> OPENAI
    RAG --> VECTOR

    FILE --> STORAGE
    FILE --> DB

    AUTOMATION --> N8N
    N8N -->|Authenticated Webhook| API
```

說明：

- 使用者透過 Next.js 使用系統。
- Next.js 透過 HTTPS 呼叫 Spring Boot。
- Spring Boot 負責 Business Logic。
- PostgreSQL 儲存業務資料。
- Spring AI 負責 AI Model Integration。
- RAG Service 負責知識檢索及回答。
- n8n 負責 Workflow Automation。
- OpenAI API 提供 AI 模型能力。

### 2.3 託管策略（決議第 1 節）

| 階段 | 託管 | 說明 | 狀態 |
| --- | --- | --- | --- |
| 階段一：快速佈署 | GitHub Pages | 靜態網站。xk-website 以 GitHub Actions 執行 `npm run build:pages`，輸出 `out/`，預設路徑 `/xk-website`。 | Confirmed |
| 階段二：正式上線 | Vercel | Next.js preset、Repository 根目錄 `.`、production branch `main`。Vercel Team／Project 尚未指定。 | Confirmed（方向）；實際部署 TODO Pending |
| 正式上線的後端與資料庫 | Vercel | 專案負責人要求正式上線一併以 Vercel 佈署後端與資料庫。實作方式尚未決定。 | TODO Pending |

備註：

- Vercel Functions 支援的執行環境未列出 Java。Spring Boot 長駐 JVM 服務是否能在 Vercel 執行，須於正式上線前驗證。
- 資料庫可由 Vercel Marketplace 提供（例如 Neon Postgres）。pgvector 支援與 Flyway 相容性待驗證。
- 原規劃的 Cloud VPS（Docker Compose、Nginx）改列為 **TODO Pending**，可作為本機整合、staging 或 Vercel 方案不可行時的備援，不再視為正式上線的既定方案。
- GitHub Pages 為靜態匯出，無法使用 Next.js 的 SSR 與 API routes。切換 Vercel 時須重新驗收。

## 3. System Responsibilities

### 3.1 Frontend — Next.js

主要責任：

- Website Rendering。
- User Interface。
- User Interaction。
- Form Validation。
- API Communication。
- Authentication State Presentation。
- Error State Presentation。
- Responsive Design。
- SEO Metadata。

Frontend 不負責：

- 直接連線 PostgreSQL。
- 保存 OpenAI API Key。
- 執行企業資料的最終權限判斷。
- 直接執行 AI Provider API。
- 儲存 Backend Secret。

Frontend API 呼叫應集中管理，避免每個 Component 各自實作 API Request。

建議初期結構：

```text
frontend/website/src/
├── app/
├── components/
├── config/
├── lib/
│   ├── api/
│   │   ├── client.ts
│   │   ├── endpoints.ts
│   │   └── errors.ts
│   └── utils/
└── types/
```

> 官網目錄（決議第 10 節，**TODO Pending**）：文件規劃的官網原始碼位置為 `frontend/website/`。xk-website 現況以 Repository 根目錄 `.` 為專案根（`package.json`、`src/` 在根目錄）。是否搬入 `frontend/website/`，或在公司庫以此路徑納管，須專案負責人決定。

### 3.2 Backend — Spring Boot

Backend 是系統的核心整合層。

主要責任：

- REST API。
- Business Logic。
- Authentication。
- Authorization。
- Database Access。
- AI Integration。
- RAG Processing。
- File Processing。
- Workflow Integration。
- Usage Tracking。
- Error Handling。
- Audit Logging。

建議使用 Modular Monolith。

初期不需要拆分 Microservices。

### 3.3 Database — PostgreSQL

單應用階段主要責任：

- User Data（採用認證後）。
- Document Metadata。
- Conversation Data。
- Usage Records。
- System Configuration。

後續階段（多租戶採用時）：

- Organization Data。
- Knowledge Base Metadata（租戶隔離用）。

> 多租戶屬後續階段。AI 在符合決議第 4 節條件時應主動提出多租戶建議，須經專案負責人同意。

pgvector 可用於：

- Document Embeddings。
- Semantic Search。
- RAG Retrieval。

注意：

pgvector 尚屬建議導入項目，正式使用前必須確認 PostgreSQL、pgvector、Spring AI 及部署環境的相容性。文件基準版本（Java 21、Spring Boot 3.5.14、Spring AI 1.1.7、PostgreSQL 17、pgvector 0.8.5）為 **TODO Pending**，產品庫建立後以實際依賴樹驗證。

### 3.4 AI — Spring AI / OpenAI

主要責任：

- LLM Integration。
- Embedding Generation。
- RAG。
- Prompt Management。
- AI Response Generation。
- Token Usage Tracking。

所有 AI Provider Request 必須由 Backend 發出。

### 3.5 n8n — Workflow Automation

主要責任：

- Scheduled Workflow。
- Notification。
- External API Integration。
- Business Process Automation。
- Document Processing Workflow。
- AI Workflow Orchestration。

n8n 不應取代 Spring Boot 的核心 Business Logic。

核心商業規則仍由 Backend 管理。

## 4. Frontend and Backend Integration

### 4.1 Communication Protocol

Frontend 與 Backend 使用：

- HTTPS。
- REST API。
- JSON。
- UTF-8。

建議 API Prefix（Confirmed）：

```text
/api/v1
```

正式 API Domain 可依部署設定決定。

例如：

```text
https://api.xplorekaleidoscope.com/api/v1
```

此 URL 為建議格式，尚不代表 DNS 已設定。

### 4.2 API Request Flow

```mermaid
sequenceDiagram
    participant U as User
    participant F as Next.js
    participant B as Spring Boot
    participant D as PostgreSQL

    U->>F: Submit Request
    F->>B: HTTPS REST API
    B->>B: Authentication
    B->>B: Authorization
    B->>B: Validate Request
    B->>D: Query / Update
    D-->>B: Database Result
    B-->>F: JSON Response
    F-->>U: Render Result
```

### 4.3 API Client

Frontend 應建立統一 API Client。

範例：

```typescript
const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL;

export async function apiRequest<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  if (!API_BASE_URL) {
    throw new Error("API_BASE_URL is not configured");
  }

  const response = await fetch(
    `${API_BASE_URL}${endpoint}`,
    {
      ...options,
      headers: {
        "Content-Type": "application/json",
        ...options.headers,
      },
    }
  );

  if (!response.ok) {
    throw new Error(`API Error: ${response.status}`);
  }

  return response.json() as Promise<T>;
}
```

注意：

以上為初步範例。回應結構為統一格式 `{code, message, data, timestamp}`（見 10.3），Client 應以 `code` 判斷成功（`"0000"`）或失敗。

正式實作必須額外處理：

- Authentication。
- Cookie / Credential。
- HTTP 204。
- Error Response Parsing。
- Request Timeout。
- Network Failure。
- File Upload。
- Retry Policy。

不得對所有 POST Request 無條件自動 Retry，避免重複建立資料或重複執行操作。

### 4.4 前端整合驗收：`/api/v1/status`

`/api/v1/status` 為**前端整合驗收用的業務 API**，回傳統一回應格式，不取代健康檢查。健康檢查見 5.5。

```http
GET /api/v1/status
```

```json
{
  "code": "0000",
  "message": "成功",
  "data": {
    "service": "xk-backend",
    "version": "0.1.0"
  },
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

### 4.5 Environment Variables

Frontend：

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080
```

Production：

```env
NEXT_PUBLIC_API_BASE_URL=https://api.xplorekaleidoscope.com
```

規則：

- `NEXT_PUBLIC_` 變數會暴露給 Browser。
- 不得存放 Secret。
- API Key 不得放在 Frontend。
- 不得將 Production Secret 提交至 GitHub。

## 5. Spring Boot and PostgreSQL Integration

### 5.1 Database Connection

Spring Boot 透過 Spring Data JPA 或 JDBC 存取 PostgreSQL。

初期建議使用 Spring Data JPA。

複雜查詢可依需求使用 JPQL、Native SQL 或 JDBC。

### 5.2 Database Environment Variables

```env
SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/xk_ai_assistant
SPRING_DATASOURCE_USERNAME=xk_app
SPRING_DATASOURCE_PASSWORD=change-me
```

注意：

以上為範例。

正式環境不得使用範例密碼。

### 5.3 Data Access Architecture

```mermaid
flowchart TB
    API[REST Controller]
    SERVICE[Application Service]
    REPOSITORY[Repository]
    JPA[Spring Data JPA]
    DB[(PostgreSQL)]

    API --> SERVICE
    SERVICE --> REPOSITORY
    REPOSITORY --> JPA
    JPA --> DB
```

責任：

- Controller：處理 HTTP Request。
- Service：處理 Business Logic。
- Repository：資料存取介面。
- Entity：資料庫映射。
- DTO：API Request / Response。

避免將 JPA Entity 直接回傳給 Frontend。

### 5.4 Database Migration

Database Schema 必須採版本化管理。

建議使用 Flyway（選型 Confirmed）。

命名規則（決議第 8 節）：

- 格式為 `V<遞增整數>__<動詞_名詞>.sql`，描述使用 snake_case，版本與描述之間為兩個底線。
- 已套用的 migration 不得修改，修正以新版本處理。
- 使用具權限帳號建立擴充，應用帳號只取得必要權限。

建議序列（單應用階段）：

```text
V1__enable_extensions.sql
V2__create_document_tables.sql
V3__create_vector_store.sql
```

| 版本 | 檔名 | 內容 |
| --- | --- | --- |
| V1 | `V1__enable_extensions.sql` | `vector`、`uuid-ossp` 等擴充 |
| V2 | `V2__create_document_tables.sql` | 文件與處理狀態 |
| V3 | `V3__create_vector_store.sql` | Spring AI PgVectorStore（AI 階段） |
| V4 之後 | `V4__create_user_tables.sql` 等 | 使用者與認證（採用後） |
| 後續階段（多租戶採用時） | `V<n>__create_organization_tables.sql` | Organization 相關資料表，見 1.1 |

不得在 Production 直接手動修改 Schema 而不留下 Migration 紀錄。

### 5.5 Health Check

健康檢查統一使用 Spring Boot Actuator 標準路徑：

```text
/actuator/health
/actuator/health/liveness
/actuator/health/readiness
```

- 不使用自訂的健康檢查 API，一律以 Actuator 為準。
- Actuator 於公開環境僅開放 `health`（必要時限制為內網或獨立管理埠），不暴露其他端點。

## 6. AI Integration

### 6.1 Spring AI Architecture

Spring Boot 透過 Spring AI 整合 OpenAI API。

```mermaid
flowchart TB
    API[Spring Boot API]
    SERVICE[AI Application Service]
    SPRINGAI[Spring AI]
    OPENAI[OpenAI API]

    API --> SERVICE
    SERVICE --> SPRINGAI
    SPRINGAI --> OPENAI
    OPENAI --> SPRINGAI
    SPRINGAI --> SERVICE
    SERVICE --> API
```

主要流程：

1. Frontend 傳送 AI Request。
2. Backend 驗證使用者。
3. Backend 檢查權限（Organization 權限檢查為後續階段，多租戶採用時啟用）。
4. AI Service 建立 Prompt。
5. Spring AI 呼叫 OpenAI。
6. Backend 處理 AI Response。
7. Backend 記錄 Usage。
8. Frontend 顯示結果。

### 6.2 API Key Management

OpenAI API Key 必須：

- 存放於 Backend Environment。
- 不得暴露於 Browser。
- 不得提交至 GitHub。
- 不得寫入一般 Application Log。

範例：

```env
OPENAI_API_KEY=your-api-key
```

正式環境應使用安全的 Secret Configuration。

### 6.3 AI Usage Tracking

建議記錄：

| Field | Description |
| --- | --- |
| organization_id | Organization（後續階段，多租戶採用時） |
| user_id | User |
| provider | AI Provider |
| model | Model Name |
| prompt_tokens | Prompt Tokens |
| completion_tokens | Completion Tokens |
| total_tokens | Total Tokens |
| request_status | Request Status |
| created_at | Request Time |

Usage Records 可用於：

- 成本分析。
- 使用量限制。
- SaaS 訂閱方案（驗證後再排入）。
- 客戶帳單。
- AI 使用報表。

不得記錄不必要的敏感 Prompt 或企業文件原文。

## 7. RAG Integration Architecture

### 7.1 RAG Overview

XK AI Business Assistant 的核心功能之一是文件知識檢索。第一版 RAG 以**單一文件問答**為範圍（見 [2026-11-19 決議](../../decisions/2026-11-19.md)）。

主要流程：

```mermaid
flowchart TB
    UPLOAD[Document Upload]
    VALIDATE[File Validation]
    EXTRACT[Text Extraction]
    CHUNK[Document Chunking]
    EMBED[Embedding Generation]
    STORE[(PostgreSQL + pgvector)]

    QUESTION[User Question]
    QUERY[Query Embedding]
    SEARCH[Vector Retrieval]
    CONTEXT[Context Assembly]
    LLM[LLM Generation]
    ANSWER[Answer + Source References]

    UPLOAD --> VALIDATE
    VALIDATE --> EXTRACT
    EXTRACT --> CHUNK
    CHUNK --> EMBED
    EMBED --> STORE

    QUESTION --> QUERY
    QUERY --> SEARCH
    STORE --> SEARCH
    SEARCH --> CONTEXT
    CONTEXT --> LLM
    LLM --> ANSWER
```

### 7.2 Document Ingestion

文件匯入流程：

1. User Upload Document。
2. Backend 驗證檔案。
3. 儲存原始檔案。
4. 建立 Document Metadata。
5. 擷取文件文字。
6. 切分 Document Chunks。
7. 建立 Embeddings。
8. 儲存 Embeddings。
9. 更新 Processing Status。

### 7.3 Document Metadata

建議欄位：

| Field | Description |
| --- | --- |
| document_id | Document ID |
| organization_id | Organization ID（後續階段，多租戶採用時） |
| knowledge_base_id | Knowledge Base ID（後續階段，多租戶採用時） |
| filename | File Name |
| mime_type | File Type |
| file_size | File Size |
| storage_key | Storage Reference |
| processing_status | Processing Status |
| created_at | Created Time |

### 7.4 Chunk Metadata

建議欄位：

| Field | Description |
| --- | --- |
| chunk_id | Chunk ID |
| document_id | Source Document |
| organization_id | Organization（後續階段，多租戶採用時） |
| chunk_index | Chunk Order |
| content | Extracted Text |
| embedding | Vector |
| metadata | Additional Metadata |

正式 Schema 以 Database Design 文件為準。

> **後續階段（多租戶採用時）**：`organization_id`、`knowledge_base_id` 與租戶隔離屬後續階段。AI 在符合決議第 4 節條件時應主動提出多租戶建議，須經專案負責人同意。

### 7.5 Retrieval

單應用階段，使用者提問時：

1. 驗證 User Identity。
2. 建立 Query Embedding。
3. 執行相似度搜尋（範圍為所選文件）。
4. 組合相關 Context。
5. 傳送給 LLM。
6. 回傳回答及來源引用。

後續階段（多租戶採用時）須額外：

1. 確認 Organization Membership。
2. 確認 Knowledge Base Access。
3. 過濾無權限存取的資料。

重要：

多租戶採用後，Organization Isolation 必須在 Backend Retrieval Layer 強制執行。不可先搜尋所有企業資料，再只依 Frontend 過濾結果。

### 7.6 Source References

AI 回答應盡可能提供來源，使用統一回應格式（見 10.3）：

```json
{
  "code": "0000",
  "message": "成功",
  "data": {
    "answer": "根據文件內容，...",
    "references": [
      {
        "documentId": "doc-001",
        "filename": "company-policy.pdf",
        "page": 3,
        "chunkId": "chunk-001"
      }
    ]
  },
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

文件缺少依據時，仍屬成功回應：`code` 為 `"0000"`，`data.answer` 為「待確認」，`data.references` 為空陣列。

以上為建議 API Response 格式。正式欄位及引用方式應依文件解析能力確認。

## 8. n8n Integration

### 8.1 Integration Principle

n8n 是 Workflow Automation Layer。

Spring Boot 是 Business Logic Layer。

兩者不應互相取代。

### 8.2 Integration Flow

```mermaid
flowchart LR
    API[Spring Boot]
    N8N[n8n]
    EXT[External Services]

    API -->|Authenticated Webhook| N8N
    N8N --> EXT
    EXT --> N8N
    N8N -->|Authenticated Callback| API
```

### 8.3 Suitable Automation Scenarios

初期可考慮：

- Contact Form Notification。
- New Customer Notification。
- Document Processing Notification。
- Scheduled Reports。
- Email Notification。
- CRM Integration。
- Internal Workflow Automation。

### 8.4 Integration Security

- Webhook 必須具備身份驗證。
- 不得公開不必要的內部 Webhook。
- 不得將 Secret 寫在 Workflow Source。
- 必須限制 Webhook 存取。
- 必須記錄 Workflow Execution Status。
- 必須考慮重複事件。
- 重要操作必須具備 Idempotency。

## 9. Docker Integration

> 本節 Docker／VPS 內容保留，作為**本機整合與備援範例**。正式上線的後端與資料庫託管為 **TODO Pending**（見 2.3）。

### 9.1 Local Development Environment

建議初期使用 Docker Compose 管理 Backend 及 Database。

```mermaid
flowchart TB
    DEV[Developer Machine]

    subgraph DOCKER["Docker Compose"]
        BACKEND[Spring Boot]
        DB[(PostgreSQL)]
        N8N[n8n]
    end

    DEV --> BACKEND
    BACKEND --> DB
    BACKEND --> N8N
```

### 9.2 Suggested Services

| Service | Container | Purpose |
| --- | --- | --- |
| Backend | spring-boot | REST API |
| Database | postgres | Primary Database |
| Automation | n8n | Workflow Automation |

n8n 可以依實際需求延後啟用。

### 9.3 Docker Network

服務之間使用 Docker Network 通訊。

範例：

```env
SPRING_DATASOURCE_URL=jdbc:postgresql://postgres:5432/xk_ai_assistant
```

Docker Compose 中的 Service Name 可作為內部 DNS Hostname。

注意：

若採用 Docker／VPS 部署（本機整合、staging 或備援），必須區分：

- Container Port。
- Host Port。
- Internal Network。
- Public Access。

PostgreSQL 不應直接暴露至 Public Internet。

## 10. API Integration Standards

### 10.1 REST API Naming

建議：

```text
/api/v1/auth
/api/v1/users
/api/v1/status
/api/v1/documents
/api/v1/chat
/api/v1/usage
```

後續階段（多租戶採用時）：

```text
/api/v1/organizations
/api/v1/knowledge-bases
```

以上是未來 AI Business Assistant 的 API 規劃，不代表所有 Endpoint 已實作。`/api/v1/status` 為前端整合驗收用業務 API；健康檢查使用 `/actuator/health`。

### 10.2 HTTP Status Codes

| Code | Meaning |
| --- | --- |
| 200 | Success |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 409 | Conflict |
| 422 | Validation Error |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### 10.3 Standard Response Format

所有 JSON 回應使用相同結構（決議第 7 節）：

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

Production Response 不得包含：

- Stack Trace。
- Database Credentials。
- Internal Server Paths。
- Secret Values。
- 不必要的內部實作資訊。

## 11. Security Integration

### 11.1 Security Boundaries

| Component | Security Responsibility |
| --- | --- |
| Next.js | 安全呈現及使用者互動 |
| Spring Boot | Authentication / Authorization |
| PostgreSQL | Data Access Control |
| OpenAI API | External AI Processing |
| n8n | Workflow Access Control |
| Docker | Network Isolation（本機整合與備援） |
| Cloud VPS | Infrastructure Security（備援，TODO Pending） |

### 11.2 Core Security Requirements

- 全部公開 API 使用 HTTPS。
- API 必須驗證身份。
- Backend 必須執行權限檢查。
- Organization Data 必須隔離（後續階段，多租戶採用時）。
- AI API Key 必須保護。
- Database 不得直接公開。
- File Upload 必須驗證。
- Webhook 必須驗證。
- Log 不得包含 Secret。
- 必須具備 Backup 與 Recovery Strategy。

### 11.3 Authentication（TODO Pending）

認證方案尚未決定。候選方案：

- Secure Cookie Session。
- OAuth 2.0／OIDC。
- JWT。

單應用階段建議優先評估 Secure Cookie Session。定案前須取得專案負責人同意。

### 11.4 Cross-Origin Resource Sharing

若 Frontend 與 Backend 使用不同 Origin：

Spring Boot 必須設定 CORS。

規則：

- 僅允許必要的 Frontend Origin。
- 不使用不受限制的 `*` 搭配 Credential。
- 正式與開發環境分別設定。
- 只開放必要 HTTP Methods。
- 只開放必要 Headers。

## 12. Error Handling and Reliability

所有整合服務都必須考慮失敗情況。

| Component | Potential Failure | Handling |
| --- | --- | --- |
| Next.js | API Timeout | 顯示錯誤及重試選項 |
| Spring Boot | Internal Error | 統一 Exception Handling |
| PostgreSQL | Connection Failure | Logging、健康檢查（`/actuator/health`） |
| OpenAI | Rate Limit | Backoff、限制請求 |
| OpenAI | Timeout | Timeout Handling |
| RAG | No Relevant Context | 明確回覆無足夠資料（`data.answer` 為「待確認」） |
| n8n | Workflow Failure | Execution Log、告警 |
| File Processing | Unsupported File | 顯示處理失敗 |
| Docker | Container Failure | Health Check、Restart Policy |

重要原則：

- 不可無限制重試。
- 不可將失敗偽裝成成功。
- 必須區分使用者錯誤與系統錯誤。
- 不得在錯誤訊息暴露敏感資訊。
- 非同步工作必須提供可查詢的處理狀態。

## 13. Environment Configuration

### 13.1 Environment Separation

| Environment | Purpose |
| --- | --- |
| Local | Developer Environment |
| Test | Automated Testing |
| Staging | Pre-production |
| Production | Live Service |

環境分離方案為 **TODO Pending**。

### 13.2 Configuration Examples

Frontend：

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080
```

Backend：

```env
SPRING_PROFILES_ACTIVE=local

SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/xk_ai_assistant
SPRING_DATASOURCE_USERNAME=xk_app
SPRING_DATASOURCE_PASSWORD=change-me

OPENAI_API_KEY=your-api-key
```

n8n：

```env
N8N_ENCRYPTION_KEY=change-me
```

注意：

以上僅供開發環境設定參考。

實際變數名稱應以各模組正式設定為準。

`.env`、`.env.local` 及包含 Secret 的設定檔不得提交至 GitHub。

## 14. Integration Development Roadmap

建議依以下順序逐步實作。與商業 Week 的對應見 [09 技術實作路線圖](09_implementation-roadmap.md)。

### Phase 1 — Basic Infrastructure

工作：

- 建立 Next.js 專案。
- 建立 Spring Boot 專案。
- 建立 PostgreSQL。
- 建立 Docker Compose（本機整合）。
- 建立 Frontend / Backend API Communication。
- 建立基本 Health Check（`/actuator/health`）與 `/api/v1/status`。

驗收：

- Frontend 正常啟動。
- Backend 正常啟動。
- Backend 可以連線 PostgreSQL。
- Frontend 可以呼叫 Backend `/api/v1/status`。
- Docker Compose 可以啟動必要服務。

### Phase 2 — Core Backend Integration

工作：

- 建立 REST API。
- 建立 Database Schema。
- 建立 Repository / Service。
- 建立 API Error Handling。
- 建立 Logging。
- 建立 API Documentation。

驗收：

- API 正常運作。
- Database Migration 可執行。
- Request Validation 正常。
- Error Response 一致（`{code, message, data, timestamp}`）。

### Phase 3 — AI Integration

工作：

- 整合 Spring AI。
- 整合 OpenAI API。
- 建立 Chat API。
- 建立 AI Usage Tracking。
- 建立 Timeout 及 Error Handling。

驗收：

- Backend 能呼叫 OpenAI。
- API Key 不暴露至 Frontend。
- 能記錄 AI Usage。
- AI Service 失敗時有明確處理。

### Phase 4 — RAG Integration

工作：

- 建立 Document Upload。
- 建立 Document Processing。
- 整合 Embeddings。
- 導入 PostgreSQL Vector Search。
- 建立 Knowledge Retrieval（第一版為單一文件問答）。
- 建立 Source References。

驗收：

- 可以上傳文件。
- 文件能完成處理。
- 可以執行知識檢索。
- AI 回答可以提供來源。
- Organization Data Isolation 正常（後續階段，多租戶採用時）。

### Phase 5 — Workflow Automation

工作：

- 部署 n8n。
- 建立 Webhook Integration。
- 建立 Notification Workflow。
- 建立 Scheduled Workflow。
- 建立 Workflow Monitoring。

驗收：

- Backend 可以觸發 Workflow。
- Webhook 具備驗證。
- Workflow Execution 可以追蹤。
- 失敗時有處理機制。

## 15. Codex Development Guidelines

Codex 開發時必須：

- 先讀取 Week 03 README。
- 讀取 technical-architecture-overview.md。
- 讀取 technical-decisions.md。
- 讀取對應 Architecture 文件。
- 檢查 Repository 實際狀態。
- 不得假設文件中提及的程式碼已經存在。
- 不得擅自替換已確認技術。
- 不得自行定案 Pending 技術決策。
- 不得一次建立所有尚未需要的系統模組。
- 每階段完成後執行測試。
- 提供修改檔案清單。
- 回報尚未完成事項。

遇到以下問題必須先提出：

- Architecture 文件互相衝突。
- API Contract 尚未確認。
- Authentication 尚未決定。
- Database Schema 涉及重大變更。
- Multi-tenant Security 設計不明確，或符合決議第 4 節的多租戶建議條件。
- Production Infrastructure 需要修改。

初期應優先建立可以實際執行的最小系統整合，不應為未來可能出現的需求過度設計。

## 16. Definition of Done

本文件完成標準：

- 已定義整體系統架構。
- 已定義 Frontend / Backend Integration。
- 已定義 Backend / Database Integration。
- 已定義 Spring AI / OpenAI Integration。
- 已定義 RAG 流程。
- 已定義 n8n Integration。
- 已定義 Docker Integration。
- 已定義 API Standards。
- 已定義 Security Boundaries。
- 已規劃 Integration Development Roadmap。
- 已建立 Codex 開發原則。

注意：

本文件完成代表整合規格已有初版，不代表各項整合已經完成實作或通過測試。

## 17. Conclusion

Xplore Kaleidoscope 採用 Next.js + Spring Boot + PostgreSQL + Spring AI 作為主要系統技術架構。

系統整合原則：

- Frontend 與 Backend 分離。
- Backend 統一管理 Business Logic。
- PostgreSQL 儲存核心業務資料。
- Spring AI 統一管理 AI Integration。
- RAG 提供文件知識檢索。
- n8n 負責 Workflow Automation。
- Docker 提供一致的本機整合環境。
- GitHub 管理程式碼及開發流程。

初期以簡單、穩定、可維護為優先，預設採單應用（單租戶）。

未來再依據實際客戶需求，逐步增加 SaaS 所需的 Organization Management、User Management、Usage Limits、Subscription Management 及 Payment Integration（後續階段，多租戶採用時，須經專案負責人同意）。

**Xplore Kaleidoscope**

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
