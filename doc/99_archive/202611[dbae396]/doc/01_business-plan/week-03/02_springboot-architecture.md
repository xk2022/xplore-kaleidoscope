# Spring Boot Architecture

> **狀態：已封存**｜僅供溯源，不作現行規範。

## Xplore Kaleidoscope 後端技術架構規劃

- Project: Xplore Kaleidoscope
- Repository: xplore-kaleidoscope
- Backend Directory: `backend/ai-business-assistant/`
- Language: Java
- Framework: Spring Boot
- AI Framework: Spring AI
- Database: PostgreSQL
- Build Tool: Maven
- Infrastructure: Docker
- Document Version: 1.1
- Status: Architecture Planning

> 本文件已依 [2026-11-20 文件對齊決議](../../decisions/2026-11-20.md) 更新；與決議衝突時以決議為準。
>
> 狀態標記：**Confirmed** 為已核准且有依據；**TODO Pending** 為尚未確認或尚未驗證，實作前須先取得專案負責人同意。

---

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 後端系統的技術架構及開發規範。

後端以 Java Spring Boot 為核心，提供 REST API、資料庫存取、商業邏輯及 AI 服務整合能力。

主要目標：

- 建立標準化 Spring Boot 專案。
- 建立清楚且可維護的分層架構。
- 定義 REST API 設計規範。
- 整合 PostgreSQL。
- 建立資料庫 Migration 機制。
- 建立統一 Exception Handling。
- 建立 Logging 及 Configuration 管理。
- 建立基本 Authentication 與 Authorization 擴充方向。
- 預留 Spring AI 整合能力。
- 支援 XK AI Business Assistant 未來 SaaS 發展。
- 建立 Codex 可直接執行的開發規格。

本架構以一人公司長期維護為考量。

初期採用模組化單體架構（Modular Monolith），避免過早導入 Microservices。

初期產品架構採**單應用（單租戶）**，多租戶列為後續階段（見第 10 節）。

---

## 2. Technology Stack

> 版本基準：Java 21、Spring Boot、Spring AI、PostgreSQL 等版本為 **TODO Pending：文件基準，產品庫建立後驗證**。Maven、Flyway 的選型為 **Confirmed**。

### 2.1 Backend

| Technology | Purpose | 狀態 |
| --- | --- | --- |
| Java | Backend Programming Language | TODO Pending：文件基準，產品庫建立後驗證 |
| Spring Boot | Backend Framework | TODO Pending：文件基準，產品庫建立後驗證 |
| Spring Web | REST API | TODO Pending：文件基準，產品庫建立後驗證 |
| Spring Data JPA | Database Access | TODO Pending：文件基準，產品庫建立後驗證 |
| Spring Validation | Request Validation | TODO Pending：文件基準，產品庫建立後驗證 |
| Spring Security | Authentication / Authorization | TODO Pending：文件基準，產品庫建立後驗證 |
| Spring AI | AI Integration | TODO Pending：文件基準，產品庫建立後驗證 |
| Maven | Build Management | Confirmed |

### 2.2 Database

| Technology | Purpose | 狀態 |
| --- | --- | --- |
| PostgreSQL | Primary Database | TODO Pending：文件基準，產品庫建立後驗證 |
| Hibernate | ORM | TODO Pending：文件基準，產品庫建立後驗證 |
| Flyway | Database Migration | Confirmed |

MySQL 僅依個別專案需求使用，不作為 XK AI Business Assistant 的預設資料庫。

### 2.3 Infrastructure

| Technology | Purpose |
| --- | --- |
| Docker | Containerization |
| Docker Compose | Local Development |
| Cloud VPS | Backend Hosting（備援方案） |
| GitHub | Source Code Management |
| GitHub Actions | CI/CD |

> 正式上線託管 TODO Pending（見決議第 1 節）；Docker Compose 為本機整合與備援範例。Cloud VPS 不再視為正式上線的既定方案。專案負責人要求正式上線一併以 Vercel 佈署後端與資料庫，實作方式尚未決定，且 Spring Boot 長駐 JVM 服務能否在 Vercel 執行須於正式上線前驗證。
>
> GitHub Actions 為 Confirmed。

### 2.4 Development Tools

建議：

- IntelliJ IDEA。
- JDK。
- Maven。
- Postman 或 Bruno。
- Docker Desktop。
- Git。
- GitHub。
- Codex。

以上為開發工具建議，不要求所有工具都成為正式執行環境的依賴。

---

## 3. Architecture Principles

### 3.1 Modular Monolith

初期採用 Modular Monolith。

將不同業務功能分成獨立模組，但部署為單一 Spring Boot Application。

優點：

- 降低部署複雜度。
- 降低雲端維護成本。
- 方便一人開發。
- 容易進行整合測試。
- 保留未來模組拆分能力。

初期不需要 Microservices、Service Discovery 或 Kubernetes。

### 3.2 Layered Architecture

採用清楚的分層架構：

- Controller Layer。
- Service Layer。
- Repository Layer。
- Entity Layer。
- DTO Layer。
- Configuration Layer。

各層應有明確責任。

### 3.3 Dependency Management

依賴方向：

```text
Controller → Service → Repository
```

- Controller 不應直接存取 Repository。
- Service 不應依賴 Web Controller。
- Entity 不應直接作為 API Response。

### 3.4 Maintainability First

開發原則：

- 優先使用 Spring Boot 內建功能。
- 避免不必要的 Framework。
- 避免過度抽象。
- 保持 Package 結構清楚。
- 讓每個 Service 負責明確的業務功能。
- 優先建立可測試的程式碼。

---

## 4. Project Structure

專案位置：

```text
backend/ai-business-assistant/
```

建議目錄（單應用階段，不預建 organization 模組）：

```text
backend/ai-business-assistant/
│
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── com/
│   │   │       └── xk/
│   │   │           └── aibusinessassistant/
│   │   │               │
│   │   │               ├── AiBusinessAssistantApplication.java
│   │   │               │
│   │   │               ├── config/
│   │   │               │   ├── CorsConfig.java
│   │   │               │   ├── SecurityConfig.java
│   │   │               │   └── OpenApiConfig.java
│   │   │               │
│   │   │               ├── common/
│   │   │               │   ├── exception/
│   │   │               │   ├── response/
│   │   │               │   └── util/
│   │   │               │
│   │   │               ├── modules/
│   │   │               │   │
│   │   │               │   ├── status/
│   │   │               │   │   └── StatusController.java
│   │   │               │   │
│   │   │               │   ├── user/
│   │   │               │   ├── knowledge/
│   │   │               │   ├── document/
│   │   │               │   ├── conversation/
│   │   │               │   └── ai/
│   │   │               │
│   │   │               └── security/
│   │   │
│   │   └── resources/
│   │       ├── application.yml
│   │       ├── application-local.yml
│   │       ├── application-prod.yml
│   │       └── db/
│   │           └── migration/
│   │
│   └── test/
│       └── java/
│           └── com/
│               └── xk/
│                   └── aibusinessassistant/
│
├── Dockerfile
├── .dockerignore
├── .env.example
├── pom.xml
├── mvnw
├── mvnw.cmd
└── README.md
```

注意：

- 此為目標目錄結構。
- 不代表所有模組都需要在第一階段建立。
- 初期先建立 Application、Status、Common 及必要 Configuration。健康檢查使用 Spring Boot Actuator，不建立自訂 HealthController。
- 初期目錄與 Migration 不預建 `organization` 模組（單租戶）；多租戶採用時才新增（見第 10 節）。
- User、Knowledge、Document、Conversation、AI 等模組依產品需求逐步開發。
- 不要預先建立大量空檔案。

---

## 5. Spring Boot Project Initialization

### 5.1 Project Configuration

建議使用 Spring Initializr 建立專案。

專案設定：

| Setting | Value |
| --- | --- |
| Project | Maven |
| Language | Java |
| Packaging | Jar |
| Group | com.xk |
| Artifact | ai-business-assistant |
| Name | ai-business-assistant |
| Package | com.xk.aibusinessassistant |

Java 版本：

- 以目前選定的 Spring Boot 穩定版本所支援的 LTS Java 版本為準，初始開發優先採用 Java 21。
- Java 21、Spring Boot（文件基準 3.5.14）、Spring AI（文件基準 1.1.7）、PostgreSQL（文件基準 17）、pgvector（文件基準 0.8.5）：**TODO Pending：文件基準，產品庫建立後驗證**，以實際依賴樹為準。
- Maven、Flyway：**Confirmed**。
- Spring Boot 版本應選擇正式穩定版本，不使用 Snapshot 或 Milestone 版本。
- 實際版本應在專案初始化時明確鎖定。

### 5.2 Required Dependencies

初期建議依需求加入：

| Dependency | Purpose |
| --- | --- |
| Spring Web | REST API |
| Spring Data JPA | Database Access |
| PostgreSQL Driver | PostgreSQL Connection |
| Spring Validation | Request Validation |
| Flyway | Database Migration |
| Spring Boot Actuator | Health Monitoring |
| Spring Security | Security Foundation |
| Spring Boot Test | Testing |

Spring AI 依 AI Integration 階段加入，不必在最初的基礎專案中提前導入所有 AI 依賴。

### 5.3 Maven Configuration

使用 Maven 管理依賴。

基本指令：

```bash
./mvnw clean
./mvnw test
./mvnw package
./mvnw spring-boot:run
```

Windows：

```bash
mvnw.cmd clean
mvnw.cmd test
mvnw.cmd package
mvnw.cmd spring-boot:run
```

應將 Maven Wrapper 一併提交 GitHub，確保不同開發環境使用一致的 Maven 版本。

---

## 6. Application Architecture

### 6.1 Application Layer

主要負責：

- 啟動 Spring Boot。
- 載入 Configuration。
- 初始化 Application Context。
- 管理模組整合。

主程式：`AiBusinessAssistantApplication.java`

```java
@SpringBootApplication
public class AiBusinessAssistantApplication {

    public static void main(String[] args) {
        SpringApplication.run(
            AiBusinessAssistantApplication.class,
            args
        );
    }

}
```

### 6.2 Controller Layer

負責：

- 接收 HTTP Request。
- Request Validation。
- 呼叫 Service。
- 回傳 HTTP Response。

Controller 不負責商業邏輯。

健康檢查與狀態 API：

- 健康檢查統一使用 Spring Boot Actuator：`/actuator/health`，可用 `/actuator/health/liveness` 與 `/actuator/health/readiness` 細分。
- 不建立自訂 `HealthController`，移除自訂的健康檢查 API 路徑。
- `/api/v1/status` 為前端整合驗收用的業務 API，回傳統一回應格式（見第 7.4 節），不取代健康檢查。
- Actuator 於公開環境僅開放 `health`（必要時限制為內網或獨立管理埠），不暴露其他端點。

範例：

```java
@RestController
@RequestMapping("/api/v1/status")
public class StatusController {

    @GetMapping
    public ApiResponse<Map<String, String>> status() {
        return ApiResponse.ok(Map.of("service", "ai-business-assistant"));
    }

}
```

`ApiResponse` 為統一回應包裝（`code`、`message`、`data`、`timestamp`），放置於 `common/response/`。

### 6.3 Service Layer

負責：

- Business Logic。
- Business Validation。
- Transaction Management。
- 整合 Repository。
- 整合其他 Service。

範例：

```java
@Service
public class DocumentService {

    public void createDocument() {
        // Business logic
    }

}
```

範例僅用於說明分層概念，實際建立模組時應使用完整 DTO、Entity 及 Repository。

### 6.4 Repository Layer

負責：

- Database Access。
- Query。
- Persistence。

使用 Spring Data JPA。

範例：

```java
public interface DocumentRepository
        extends JpaRepository<Document, UUID> {
}
```

Repository 不應包含 Controller 或 HTTP 相關邏輯。

### 6.5 Entity Layer

Entity 對應資料庫資料模型。

原則：

- 使用明確欄位型別。
- 定義 Primary Key。
- 定義必要關聯。
- 控制 Cascade 行為。
- 避免不必要的雙向關聯。
- 不將 Entity 直接暴露為 API Response。

### 6.6 DTO Layer

DTO 負責 API Request / Response。

例如：

```text
document/
└── dto/
    ├── CreateDocumentRequest.java
    ├── UpdateDocumentRequest.java
    └── DocumentResponse.java
```

使用 DTO 可以避免外部 API 與內部資料庫結構直接耦合。

---

## 7. API Architecture

### 7.1 API Base Path

統一使用：`/api/v1/`（Confirmed）

範例：

```text
/api/v1/status
/api/v1/users
/api/v1/documents
/api/v1/knowledge-bases
/api/v1/conversations
/api/v1/ai/chat
```

- 以上為未來規劃 Endpoint，不代表相關功能已經實作（`/api/v1/status` 為初期前端整合驗收用）。
- `/api/v1/organizations` 等多租戶 Endpoint 屬後續階段（多租戶採用時）。
- 健康檢查不在 `/api/v1/` 之下，使用 `/actuator/health`。

### 7.2 REST API Naming

採用：

- Resource-based Naming。
- Noun-based URLs。
- HTTP Methods。
- Consistent Response Format。

範例：

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/api/v1/status` | 前端整合驗收用狀態查詢 |
| GET | `/api/v1/documents` | 查詢文件列表 |
| GET | `/api/v1/documents/{id}` | 查詢文件 |
| POST | `/api/v1/documents` | 建立文件 |
| PUT | `/api/v1/documents/{id}` | 完整更新 |
| PATCH | `/api/v1/documents/{id}` | 部分更新 |
| DELETE | `/api/v1/documents/{id}` | 刪除文件 |

### 7.3 HTTP Status Code

| Status | Usage | 對應錯誤碼 |
| --- | --- | --- |
| 200 | OK | `0000` |
| 201 | Created | `0000` |
| 204 | No Content | 無回應本文 |
| 400 | Bad Request（參數驗證、業務邏輯錯誤） | `E0400`、`E1xxx` |
| 401 | Unauthorized | `E0401` |
| 403 | Forbidden | `E0403` |
| 404 | Not Found | `E0404` |
| 409 | Conflict | `E0409` |
| 422 | Unprocessable Content（保留，預設以 400 處理驗證錯誤） | `E0400` |
| 429 | Too Many Requests | `E0429` |
| 500 | Internal Server Error | `E0500` |
| 502 | Bad Gateway（AI 與外部服務錯誤） | `E2xxx` |
| 503 | Service Unavailable | `E0503`、`E2xxx` |
| 504 | Gateway Timeout（AI 與外部服務逾時） | `E2xxx` |

### 7.4 Response Format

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
    "id": "example-id",
    "name": "Example Document"
  },
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

業務邏輯錯誤範例（HTTP 400）：

```json
{
  "code": "E1001",
  "message": "餘額不足，無法完成交易",
  "data": null,
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

資源不存在範例（HTTP 404）：

```json
{
  "code": "E0404",
  "message": "找不到指定的資源",
  "data": null,
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

錯誤碼範圍與 HTTP 狀態對應（建議值，實作時維護於錯誤碼清單，即 `ErrorCode`）：

| 範圍 | 用途 | 範例 | HTTP |
| --- | --- | --- | --- |
| `0000` | 成功 | | 200、201 |
| `E04xx` | 通用請求錯誤 | `E0400` 參數驗證失敗、`E0401` 未認證、`E0403` 無權限、`E0404` 資源不存在、`E0409` 衝突、`E0429` 請求過多 | 對應 400、401、403、404、409、429 |
| `E05xx` | 系統錯誤 | `E0500` 系統錯誤、`E0503` 服務暫時不可用 | 500、503 |
| `E1xxx` | 業務邏輯錯誤 | `E1001` 範例 | 400 |
| `E2xxx` | AI 與外部服務 | `E2001` 模型逾時、`E2002` 供應商限流、`E2003` 供應商認證失敗 | 502、503、504 |

AI 文件問答在文件缺少依據時，仍屬成功回應：`code` 為 `"0000"`，`data.answer` 為「待確認」，`data.references` 為空陣列。

注意：

- Response Format 應保持一致。
- 不應回傳 Stack Trace。
- 不應暴露 SQL Exception。
- 不應暴露 API Key 或內部 Secret。
- Actuator 端點（`/actuator/health`）使用 Spring Boot 標準格式，不套用統一回應格式。

---

## 8. Database Architecture

### 8.1 Primary Database

使用 PostgreSQL。

主要考量：

- ACID Transactions。
- Relational Data Model。
- JSONB Support。
- Indexing。
- Scalability。
- Spring Data JPA Integration。

### 8.2 Database Naming Convention

資料表：使用 snake_case。

例如：

```text
users
documents
knowledge_bases
conversations
messages
subscriptions
```

欄位：

```text
id
created_at
updated_at
deleted_at
```

後續階段（多租戶採用時）才加入 `organizations` 資料表與 `organization_id` 欄位（見第 10 節）。

### 8.3 Primary Key

建議使用 UUID 作為主要資料表 Primary Key。

優點：

- 不依賴資料庫自動遞增序號作為外部識別碼。
- 適合未來多租戶系統。
- 未來跨系統整合較有彈性。

### 8.4 Common Fields

依業務需求，主要 Entity 可考慮：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Primary Key |
| created_at | TIMESTAMPTZ | Creation Time |
| updated_at | TIMESTAMPTZ | Last Update Time |

需要軟刪除時才加入：`deleted_at`

不需要每張資料表都強制加入所有欄位。

### 8.5 Database Migration

使用 Flyway 管理資料庫版本（Confirmed）。

Migration 目錄：

```text
src/main/resources/db/migration/
```

命名規則：

- 格式為 `V<遞增整數>__<動詞_名詞>.sql`，描述使用 snake_case，版本與描述之間為兩個底線。
- 已套用的 Migration 不得修改，修正以新版本處理。
- 使用具權限帳號建立擴充，應用帳號只取得必要權限。

建議序列（單應用階段）：

| 版本 | 檔名 | 內容 |
| --- | --- | --- |
| V1 | `V1__enable_extensions.sql` | `vector`、`uuid-ossp` 等擴充 |
| V2 | `V2__create_document_tables.sql` | 文件與處理狀態 |
| V3 | `V3__create_vector_store.sql` | Spring AI PgVectorStore（AI 階段） |
| V4 之後 | `V4__create_user_tables.sql` 等 | 使用者與認證（採用後） |
| 多租戶採用時 | `V<n>__create_organization_tables.sql` | 後續階段，見第 10 節 |

原則：

- Migration 檔案不可隨意修改已執行的版本。
- Schema 變更應新增 Migration。
- 開發與正式環境使用一致的 Migration。
- 正式環境執行 Migration 前應有備份與復原策略。
- 原先規劃的 organizations / users 遷移改為後續階段，初期 Migration 不預建 organization 相關資料表。

---

## 9. Initial Database Planning

未來 XK AI Business Assistant 預計需要以下資料模型。單應用階段以 User、Knowledge Base、Document、Conversation、Message 為主；Organization 與 Organization Membership 為後續階段（多租戶採用時）。

### 9.1 Organization（後續階段，多租戶採用時）

組織資料。初期不建立。

可能欄位：

| Field | Description |
| --- | --- |
| id | Organization ID |
| name | Organization Name |
| status | Organization Status |
| created_at | Creation Time |
| updated_at | Last Update |

### 9.2 User

使用者資料。

可能欄位：

| Field | Description |
| --- | --- |
| id | User ID |
| email | Email |
| password_hash | Password Hash（視認證方案而定，見第 13.2 節） |
| display_name | Display Name |
| status | User Status |

### 9.3 Organization Membership（後續階段，多租戶採用時）

組織與使用者的關聯。初期不建立。

可能欄位：

| Field | Description |
| --- | --- |
| id | Membership ID |
| organization_id | Organization ID |
| user_id | User ID |
| role | Organization Role |

### 9.4 Knowledge Base

知識庫資料。

可能欄位：

| Field | Description |
| --- | --- |
| id | Knowledge Base ID |
| organization_id | Organization ID（後續階段，多租戶採用時） |
| name | Knowledge Base Name |
| description | Description |
| status | Status |

### 9.5 Document

文件資料。

可能欄位：

| Field | Description |
| --- | --- |
| id | Document ID |
| organization_id | Organization ID（後續階段，多租戶採用時） |
| knowledge_base_id | Knowledge Base ID |
| filename | Original Filename |
| content_type | MIME Type |
| storage_key | Storage Reference |
| processing_status | Processing Status |

實際文件內容及檔案應依安全性與容量需求存放於適當的檔案儲存系統，不應直接將大型原始檔案全部存入一般資料表。

### 9.6 Conversation

對話資料。

可能欄位：

| Field | Description |
| --- | --- |
| id | Conversation ID |
| organization_id | Organization ID（後續階段，多租戶採用時） |
| user_id | User ID |
| title | Conversation Title |

### 9.7 Message

對話訊息。

可能欄位：

| Field | Description |
| --- | --- |
| id | Message ID |
| conversation_id | Conversation ID |
| role | Message Role |
| content | Message Content |
| created_at | Creation Time |

以上為初步資料模型，正式建立前應依 MVP 功能確認關聯、索引、唯一性及資料保留政策。

---

## 10. Multi-Tenant Architecture（後續階段，多租戶採用時）

> **決議第 4 節**：預設採用單應用（單租戶），不預建 `organization`、`membership` 等多租戶資料表。本章內容為後續階段（多租戶採用時）的設計方向。
>
> **AI 協作備註**：開發過程中，若出現下列任一情況，AI 應主動向專案負責人提出多租戶建議，並說明影響。多租戶屬 High Impact，須經專案負責人同意才能實作。
>
> - 兩家以上企業客戶需要同時使用同一部署。
> - 需要企業帳號、成員與角色管理。
> - 客戶合約要求資料隔離。
> - 開始規劃訂閱或用量計費。

XK AI Business Assistant 未來可能服務多家企業。採用多租戶時，建議採用：

```text
Shared Database + Shared Schema + organization_id
```

原則：

- 每個企業具有獨立 Organization。
- 使用者可透過 Membership 加入組織。
- 企業業務資料具有 Organization 關聯。
- API 必須驗證使用者的組織存取權限。
- 不可信任前端傳入的 `organization_id`。
- 所有跨組織資料存取必須受到限制。
- 建立跨租戶隔離測試。

重要：

- 僅在資料表加入 `organization_id` 並不足以保證多租戶安全。
- 所有 Repository 查詢及 Service 業務操作都必須落實租戶範圍限制。

---

## 11. Configuration Management

### 11.1 application.yml

使用 YAML 管理 Spring Boot 設定。

概念範例：

```yaml
spring:
  application:
    name: ai-business-assistant

  datasource:
    url: ${DB_URL}
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}

  jpa:
    open-in-view: false
    hibernate:
      ddl-auto: validate

server:
  port: 8080
```

正式設定應依實際依賴及環境調整。

### 11.2 Profiles

使用：

- local
- test
- prod

例如：

```text
application.yml
application-local.yml
application-test.yml
application-prod.yml
```

不同環境應分開管理設定。

### 11.3 Environment Variables

`.env.example`

```env
SPRING_PROFILES_ACTIVE=local

SERVER_PORT=8080

DB_URL=jdbc:postgresql://localhost:5432/xk_ai_assistant
DB_USERNAME=postgres
DB_PASSWORD=change_me

OPENAI_API_KEY=change_me
```

注意：

- `.env` 不應提交真實密碼。
- API Key 不得寫入 Java Source Code。
- 正式環境應使用安全的環境變數或 Secret 管理機制。
- 不可將 Secret 寫入 Docker Image。

---

## 12. Exception Handling

使用統一的 Global Exception Handler，所有錯誤回應皆採用第 7.4 節的統一格式 `{code, message, data, timestamp}`。

建議：`common/exception/GlobalExceptionHandler.java`

負責：

- Validation Exception（`E0400`，`data` 可放欄位明細）。
- Resource Not Found（`E0404`）。
- Business Exception（`E1xxx`）。
- Access Denied（`E0403`）。
- AI 與外部服務錯誤（`E2xxx`）。
- Unexpected Exception（`E0500`）。

建議自訂：

```text
common/exception/
├── GlobalExceptionHandler.java
├── BusinessException.java
├── ResourceNotFoundException.java
└── ErrorCode.java
```

`ErrorCode` 維護錯誤碼清單，每個錯誤碼對應 HTTP 狀態與繁體中文訊息。

原則：

- 使用一致的 Error Response（統一回應格式）。
- HTTP Status 必須合理，並符合第 7.3 節對應。
- 不暴露內部 Stack Trace。
- 記錄必要的錯誤資訊。
- 不將敏感資料寫入 Log。

---

## 13. Security Architecture

### 13.1 Spring Security

未來使用 Spring Security 管理：

- Authentication。
- Authorization。
- Endpoint Protection。
- Role-based Access Control。

### 13.2 Authentication

**TODO Pending**：認證方案尚未確認，實作前須先取得專案負責人同意。

候選方案：

- Secure Cookie Session。
- OAuth 2.0 / OIDC。
- JWT。

單應用階段建議優先評估 Secure Cookie Session。

若採 JWT，必須明確定義 Token 發行、驗證、更新、撤銷及過期策略。

不應只因為 JWT 常見，就在 MVP 階段提前建立不必要的複雜機制。

### 13.3 Authorization

預計角色：

| Role | Description |
| --- | --- |
| SUPER_ADMIN | Platform Administrator |
| OWNER | Organization Owner（後續階段，多租戶採用時） |
| ADMIN | Administrator |
| MEMBER | Member |

實際角色及權限以正式產品需求為準。

### 13.4 Security Requirements

- Password 必須使用適當的安全雜湊演算法（若採用密碼認證）。
- API 必須進行權限驗證。
- 不信任前端傳入的使用者身分。
- 避免 SQL Injection。
- 驗證上傳檔案。
- 限制檔案大小。
- 管理 CORS。
- 保護敏感 API。
- 多租戶採用時，防止跨租戶資料存取。
- 敏感資訊不可寫入 Log。

---

## 14. Logging and Monitoring

### 14.1 Logging

使用 Spring Boot Logging。

需要記錄：

- Application Startup。
- API Errors。
- Database Errors。
- AI Service Errors。
- External API Failures。
- Important Business Events。

不得記錄：

- Password。
- API Key。
- Access Token。
- 完整敏感客戶文件。
- 不必要的個人資料。

### 14.2 Health Monitoring

使用 Spring Boot Actuator。

健康檢查統一路徑：

```text
/actuator/health
/actuator/health/liveness
/actuator/health/readiness
```

必要時可提供：

- Application Health。
- Database Health。

正式環境應限制 Actuator Endpoint 的公開範圍：公開環境僅開放 `health`（必要時限制為內網或獨立管理埠），不暴露其他端點。

### 14.3 Future Monitoring

未來可依營運需求增加（Monitoring 選型為 TODO Pending）：

- Error Tracking。
- Metrics。
- Log Aggregation。
- Uptime Monitoring。

初期以簡單且低成本的監控方式為主。

---

## 15. Spring AI Integration Preparation

Spring AI 將作為 XK AI Business Assistant 的主要 AI 整合框架。

預計模組：

```text
modules/
└── ai/
    ├── controller/
    ├── service/
    ├── dto/
    ├── config/
    └── prompt/
```

未來功能：

- AI Chat。
- LLM Integration。
- Prompt Management。
- Embedding。
- Document Processing。
- Vector Retrieval。
- RAG Question Answering。
- Source References。

AI 模組應與一般 User、Document 模組保持適當的責任分離。

實際 Spring AI 依賴及 Vector Store 選擇由 ai-integration-architecture.md 定義。

---

## 16. File Upload Architecture

XK AI Business Assistant MVP 需要 Document Upload。

初期規劃：

```text
Frontend
   |
   v
Spring Boot API
   |
   v
File Validation
   |
   v
Document Storage
   |
   v
Document Processing
   |
   v
Knowledge Base
```

基本要求：

- 驗證檔案類型。
- 限制上傳大小。
- 產生安全的檔案識別碼。
- 不直接信任原始檔名。
- 限制未授權存取。
- 記錄處理狀態。
- 處理失敗時提供適當錯誤。
- 防止惡意檔案及資源耗盡。
- 建立檔案保存與刪除政策。

原始檔案儲存位置應由 Deployment Architecture 定義（Object Storage 為 TODO Pending）。

---

## 17. Transaction Management

使用 Spring Transaction Management。

必要時在 Service Layer 使用：`@Transactional`

原則：

- 交易範圍應明確。
- 避免長時間資料庫交易。
- 不要在長時間 AI API 呼叫期間持有不必要的資料庫交易。
- 多資料表更新應考慮一致性。
- 失敗時應具備適當 Rollback 行為。

AI 外部服務呼叫與資料庫交易應盡量分離。

---

## 18. Testing Strategy

### 18.1 Unit Testing

使用：

- JUnit 5。
- Mockito。

測試：

- Service Logic。
- Business Rules。
- Validation。
- Error Handling。

### 18.2 Integration Testing

使用 Spring Boot Test。

測試：

- Controller。
- Service。
- Repository。
- PostgreSQL Integration。
- Security。
- API Response。

需要測試真實 PostgreSQL 相容行為時，可依需求使用 Testcontainers。

### 18.3 API Testing

測試：

- HTTP Status。
- Request Validation。
- Response Format（統一格式 `{code, message, data, timestamp}`）。
- Error Handling（錯誤碼與 HTTP 狀態對應）。
- Authentication。
- Authorization。

### 18.4 Minimum Testing Requirements

每個重要功能至少應涵蓋：

- 正常情境。
- 錯誤輸入。
- 不存在的資料。
- 未授權存取。
- 邊界條件。

多租戶功能（採用時）另外驗證跨 Organization 存取隔離。

---

## 19. Docker Architecture

> 正式上線託管 TODO Pending（見決議第 1 節）；Docker Compose 為本機整合與備援範例。

後端可使用 Docker 容器化（本機整合、staging 或備援）。

預計：

```text
backend/ai-business-assistant/
├── Dockerfile
└── .dockerignore
```

Docker Compose 可放在：

```text
infrastructure/docker/
```

未來服務：

```text
Docker Compose
│
├── Spring Boot API
│
└── PostgreSQL
```

初期開發可以使用 Docker Compose 啟動 PostgreSQL，再由本機執行 Spring Boot。

正式環境的容器、網路、Volume、Secret 及 Reverse Proxy 設定（TODO Pending），應依 deployment-architecture.md 執行。

---

## 20. Development Workflow

### 20.1 Local Development

啟動 PostgreSQL（Docker Compose 為本機整合範例）：

```bash
docker compose up -d postgres
```

啟動 Spring Boot：

```bash
./mvnw spring-boot:run
```

測試：

```bash
./mvnw test
```

打包：

```bash
./mvnw clean package
```

以上指令須依實際建立的 Docker Compose Service 名稱及 Maven 專案設定調整。

### 20.2 API Testing

使用 Postman 或 Bruno。

健康檢查：

```http
GET http://localhost:8080/actuator/health
```

預期：

```json
{
  "status": "UP"
}
```

實際回應依 Spring Boot Actuator 設定而定。

前端整合驗收（業務 API，統一回應格式）：

```http
GET http://localhost:8080/api/v1/status
```

預期（HTTP 200）：

```json
{
  "code": "0000",
  "message": "成功",
  "data": {
    "service": "ai-business-assistant"
  },
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

### 20.3 Git Commit

建議：

```text
feat(backend): initialize spring boot project

feat(backend): add actuator health and status api

feat(backend): integrate postgresql

feat(backend): add database migration

feat(backend): add global exception handling

feat(backend): establish api response structure

test(backend): add integration tests
```

---

## 21. Codex Development Rules

Codex 必須遵守：

- 先讀取 Week 02 及 Week 03 相關文件。
- 先檢查 Repository。
- 確認 Java 與 Spring Boot 版本。
- 確認既有專案狀態。
- 不覆蓋未提交的修改。
- 不擅自更換技術堆疊。
- 採用清楚的分層架構。
- 不提前建立所有預計模組。
- 不將 Entity 直接回傳給 API。
- 不將 Secret 寫入程式碼。
- 每個階段執行必要測試。
- 提供修改檔案清單。
- 提供 Build 與 Test 結果。
- 遇到架構衝突先詢問。
- 未經同意不得部署正式環境。
- 符合決議第 4 節所列條件時，主動提出多租戶建議，須經專案負責人同意後才能實作。

---

## 22. Development Roadmap

### Phase 1 — Spring Boot Foundation

工作：

- 初始化 Spring Boot。
- 設定 Java。
- 設定 Maven。
- 建立 Package Structure。
- 設定基本 Configuration。
- 啟用 Actuator Health Check（`/actuator/health`）。
- 建立前端整合驗收用 `/api/v1/status`。

驗收：

- Spring Boot 正常啟動。
- `/actuator/health` 回應 `UP`（含 liveness / readiness）。
- `/api/v1/status` 回傳統一格式，`code` 為 `"0000"`。
- Maven Build 成功。
- 基本測試通過。

### Phase 2 — PostgreSQL Integration

工作：

- 整合 PostgreSQL。
- 設定 Spring Data JPA。
- 整合 Flyway。
- 建立第一份 Migration（`V1__enable_extensions.sql`）。
- 設定資料庫環境變數。

驗收：

- PostgreSQL 連線正常。
- Flyway Migration 成功。
- JPA Validation 正常。
- 測試資料庫可正常運作。

### Phase 3 — API Foundation

工作：

- 建立 API Response（`{code, message, data, timestamp}`）。
- 建立 DTO。
- 建立 Global Exception Handler 與 `ErrorCode`。
- 建立 Validation。
- 建立 API Versioning。
- 建立基本 API 測試。

驗收：

- Response Format 一致。
- 錯誤處理正常，錯誤碼與 HTTP 狀態對應正確。
- Request Validation 正常。
- API 測試通過。

### Phase 4 — Security Foundation

工作：

- 整合 Spring Security。
- 評估並決定 Authentication 方案（TODO Pending，建議優先評估 Secure Cookie Session）。
- 建立 Authorization 基礎。
- 設定 CORS。
- 建立安全測試。

驗收：

- 未授權請求受到保護。
- 權限檢查有效。
- CORS 設定符合前端需求。

### Phase 5 — Business Modules

依產品需求逐步建立：

- User。
- Document。
- Knowledge Base。
- Conversation。
- Organization、Membership（後續階段，多租戶採用時）。

驗收：

- Entity 與 Migration 一致。
- Service Layer 分工清楚。
- API 可正常運作。
- 多租戶隔離測試通過（多租戶採用時）。

### Phase 6 — AI Integration

工作：

- 整合 Spring AI。
- 建立 AI Service。
- 整合 OpenAI API。
- 建立 AI Chat API。
- 建立 Vector Store Migration（`V3__create_vector_store.sql`）。
- 預留 RAG 功能。

驗收：

- AI API 正常運作。
- Secret 管理正確。
- 外部 API 錯誤處理正常（`E2xxx`）。
- 基本使用量與成本追蹤可行。

---

## 23. Final Architecture Principles

Xplore Kaleidoscope 後端架構以以下原則為核心：

- Java + Spring Boot。
- Spring AI。
- PostgreSQL。
- Spring Data JPA。
- Flyway Migration。
- Modular Monolith。
- Layered Architecture。
- RESTful API。
- Secure Configuration。
- Docker。
- Automated Testing。

初期優先完成穩定的 Spring Boot 基礎專案。

接著建立 PostgreSQL、API、Security 及 AI Integration。

不為尚未驗證的商業需求建立過度複雜的系統。

以實際可運作、可維護、可測試及未來可擴充為主要設計原則。

---

**Xplore Kaleidoscope**

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
