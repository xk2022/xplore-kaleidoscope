Spring Boot Architecture
Xplore Kaleidoscope 後端技術架構規劃
Project: Xplore Kaleidoscope
Repository: xplore-kaleidoscope
Backend Directory: backend/ai-business-assistant/
Language: Java
Framework: Spring Boot
AI Framework: Spring AI
Database: PostgreSQL
Build Tool: Maven
Infrastructure: Docker
Document Version: 1.0
Status: Architecture Planning

1. 文件目的

本文件定義 Xplore Kaleidoscope 後端系統的技術架構及開發規範。

後端以 Java Spring Boot 為核心，提供 REST API、資料庫存取、商業邏輯及 AI 服務整合能力。

主要目標：

建立標準化 Spring Boot 專案。
建立清楚且可維護的分層架構。
定義 REST API 設計規範。
整合 PostgreSQL。
建立資料庫 Migration 機制。
建立統一 Exception Handling。
建立 Logging 及 Configuration 管理。
建立基本 Authentication 與 Authorization 擴充方向。
預留 Spring AI 整合能力。
支援 XK AI Business Assistant 未來 SaaS 發展。
建立 Codex 可直接執行的開發規格。

本架構以一人公司長期維護為考量。

初期採用模組化單體架構（Modular Monolith），避免過早導入 Microservices。

2. Technology Stack
   2.1 Backend
   Technology Purpose
   Java Backend Programming Language
   Spring Boot Backend Framework
   Spring Web REST API
   Spring Data JPA Database Access
   Spring Validation Request Validation
   Spring Security Authentication / Authorization
   Spring AI AI Integration
   Maven Build Management
   2.2 Database
   Technology Purpose
   PostgreSQL Primary Database
   Hibernate ORM
   Flyway Database Migration

MySQL 僅依個別專案需求使用，不作為 XK AI Business Assistant 的預設資料庫。

2.3 Infrastructure
Technology Purpose
Docker Containerization
Docker Compose Local Development
Cloud VPS Backend Hosting
GitHub Source Code Management
GitHub Actions CI/CD
2.4 Development Tools

建議：

IntelliJ IDEA。
JDK。
Maven。
Postman 或 Bruno。
Docker Desktop。
Git。
GitHub。
Codex。

以上為開發工具建議，不要求所有工具都成為正式執行環境的依賴。

3. Architecture Principles
   3.1 Modular Monolith

初期採用 Modular Monolith。

將不同業務功能分成獨立模組，但部署為單一 Spring Boot Application。

優點：

降低部署複雜度。
降低雲端維護成本。
方便一人開發。
容易進行整合測試。
保留未來模組拆分能力。

初期不需要 Microservices、Service Discovery 或 Kubernetes。

3.2 Layered Architecture

採用清楚的分層架構：

Controller Layer。
Service Layer。
Repository Layer。
Entity Layer。
DTO Layer。
Configuration Layer。

各層應有明確責任。

3.3 Dependency Management

依賴方向：

Controller → Service → Repository

Controller 不應直接存取 Repository。

Service 不應依賴 Web Controller。

Entity 不應直接作為 API Response。

3.4 Maintainability First

開發原則：

優先使用 Spring Boot 內建功能。
避免不必要的 Framework。
避免過度抽象。
保持 Package 結構清楚。
讓每個 Service 負責明確的業務功能。
優先建立可測試的程式碼。4. Project Structure

專案位置：

backend/ai-business-assistant/

建議目錄：

text
backend/ai-business-assistant/
│
├── src/
│ ├── main/
│ │ ├── java/
│ │ │ └── com/
│ │ │ └── xplorekaleidoscope/
│ │ │ └── aibusinessassistant/
│ │ │
│ │ │ ├── AiBusinessAssistantApplication.java
│ │ │
│ │ │ ├── config/
│ │ │ │ ├── CorsConfig.java
│ │ │ │ ├── SecurityConfig.java
│ │ │ │ └── OpenApiConfig.java
│ │ │
│ │ │ ├── common/
│ │ │ │ ├── exception/
│ │ │ │ ├── response/
│ │ │ │ └── util/
│ │ │
│ │ │ ├── modules/
│ │ │ │
│ │ │ │ ├── health/
│ │ │ │ │ └── HealthController.java
│ │ │ │
│ │ │ │ ├── organization/
│ │ │ │ │ ├── controller/
│ │ │ │ │ ├── service/
│ │ │ │ │ ├── repository/
│ │ │ │ │ ├── entity/
│ │ │ │ │ └── dto/
│ │ │ │
│ │ │ │ ├── user/
│ │ │ │ ├── knowledge/
│ │ │ │ ├── document/
│ │ │ │ ├── conversation/
│ │ │ │ └── ai/
│ │ │ │
│ │ │ └── security/
│ │ │
│ │ └── resources/
│ │ ├── application.yml
│ │ ├── application-local.yml
│ │ ├── application-prod.yml
│ │ └── db/
│ │ └── migration/
│ │
│ └── test/
│ └── java/
│ └── com/
│ └── xplorekaleidoscope/
│ └── aibusinessassistant/
│
├── Dockerfile
├── .dockerignore
├── .env.example
├── pom.xml
├── mvnw
├── mvnw.cmd
└── README.md

注意：

此為目標目錄結構。
不代表所有模組都需要在第一階段建立。
初期先建立 Application、Health、Common 及必要 Configuration。
Organization、User、Knowledge、Document、Conversation、AI 等模組依產品需求逐步開發。
不要預先建立大量空檔案。5. Spring Boot Project Initialization
5.1 Project Configuration

建議使用 Spring Initializr 建立專案。

專案設定：

Setting Value
Project Maven
Language Java
Packaging Jar
Group com.xplorekaleidoscope
Artifact ai-business-assistant
Name ai-business-assistant
Package com.xplorekaleidoscope.aibusinessassistant

Java 版本：

以目前選定的 Spring Boot 穩定版本所支援的 LTS Java 版本為準，初始開發優先採用 Java 21。

Spring Boot 版本應選擇正式穩定版本，不使用 Snapshot 或 Milestone 版本。

實際版本應在專案初始化時明確鎖定。

5.2 Required Dependencies

初期建議依需求加入：

Dependency Purpose
Spring Web REST API
Spring Data JPA Database Access
PostgreSQL Driver PostgreSQL Connection
Spring Validation Request Validation
Flyway Database Migration
Spring Boot Actuator Health Monitoring
Spring Security Security Foundation
Spring Boot Test Testing

Spring AI 依 AI Integration 階段加入，不必在最初的 Health Check 專案中提前導入所有 AI 依賴。

5.3 Maven Configuration

使用 Maven 管理依賴。

基本指令：

bash
./mvnw clean
./mvnw test
./mvnw package
./mvnw spring-boot:run

Windows：

bash
mvnw.cmd clean
mvnw.cmd test
mvnw.cmd package
mvnw.cmd spring-boot:run

應將 Maven Wrapper 一併提交 GitHub，確保不同開發環境使用一致的 Maven 版本。

6. Application Architecture
   6.1 Application Layer

主要負責：

啟動 Spring Boot。
載入 Configuration。
初始化 Application Context。
管理模組整合。

主程式：

AiBusinessAssistantApplication.java

java
@SpringBootApplication
public class AiBusinessAssistantApplication {

    public static void main(String[] args) {
        SpringApplication.run(
            AiBusinessAssistantApplication.class,
            args
        );
    }

}

6.2 Controller Layer

負責：

接收 HTTP Request。
Request Validation。
呼叫 Service。
回傳 HTTP Response。

Controller 不負責商業邏輯。

範例：

java
@RestController
@RequestMapping("/api/v1/health")
public class HealthController {

    @GetMapping
    public Map<String, String> health() {
        return Map.of("status", "UP");
    }

}

正式實作應優先整合 Spring Boot Actuator 的 Health Endpoint，避免自行建立重複的基礎健康檢查功能。

6.3 Service Layer

負責：

Business Logic。
Business Validation。
Transaction Management。
整合 Repository。
整合其他 Service。

範例：

java
@Service
public class OrganizationService {

    public void createOrganization() {
        // Business logic
    }

}

範例僅用於說明分層概念，實際建立 Organization 模組時應使用完整 DTO、Entity 及 Repository。

6.4 Repository Layer

負責：

Database Access。
Query。
Persistence。

使用 Spring Data JPA。

範例：

java
public interface OrganizationRepository
extends JpaRepository<Organization, UUID> {
}

Repository 不應包含 Controller 或 HTTP 相關邏輯。

6.5 Entity Layer

Entity 對應資料庫資料模型。

原則：

使用明確欄位型別。
定義 Primary Key。
定義必要關聯。
控制 Cascade 行為。
避免不必要的雙向關聯。
不將 Entity 直接暴露為 API Response。
6.6 DTO Layer

DTO 負責 API Request / Response。

例如：

text
organization/
└── dto/
├── CreateOrganizationRequest.java
├── UpdateOrganizationRequest.java
└── OrganizationResponse.java

使用 DTO 可以避免外部 API 與內部資料庫結構直接耦合。

7. API Architecture
   7.1 API Base Path

統一使用：

/api/v1/

範例：

text
/api/v1/health
/api/v1/organizations
/api/v1/users
/api/v1/documents
/api/v1/knowledge-bases
/api/v1/conversations
/api/v1/ai/chat

以上為未來規劃 Endpoint，不代表相關功能已經實作。

7.2 REST API Naming

採用：

Resource-based Naming。
Noun-based URLs。
HTTP Methods。
Consistent Response Format。

範例：

Method Endpoint Purpose
GET /api/v1/organizations 查詢組織
GET /api/v1/organizations/{id} 查詢組織
POST /api/v1/organizations 建立組織
PUT /api/v1/organizations/{id} 完整更新
PATCH /api/v1/organizations/{id} 部分更新
DELETE /api/v1/organizations/{id} 刪除組織
7.3 HTTP Status Code
Status Usage
200 OK
201 Created
204 No Content
400 Bad Request
401 Unauthorized
403 Forbidden
404 Not Found
409 Conflict
422 Unprocessable Content
429 Too Many Requests
500 Internal Server Error
503 Service Unavailable
7.4 Response Format

建議統一 API Response。

成功：

json
{
"success": true,
"data": {
"id": "example-id",
"name": "Example Organization"
},
"message": "Operation completed successfully"
}

失敗：

json
{
"success": false,
"error": {
"code": "RESOURCE_NOT_FOUND",
"message": "Requested resource was not found"
}
}

注意：

Response Format 應保持一致。
不應回傳 Stack Trace。
不應暴露 SQL Exception。
不應暴露 API Key 或內部 Secret。8. Database Architecture
8.1 Primary Database

使用 PostgreSQL。

主要考量：

ACID Transactions。
Relational Data Model。
JSONB Support。
Indexing。
Scalability。
Spring Data JPA Integration。
8.2 Database Naming Convention

資料表：

使用 snake_case。

例如：

text
organizations
users
documents
knowledge_bases
conversations
messages
subscriptions

欄位：

text
id
organization_id
created_at
updated_at
deleted_at

8.3 Primary Key

建議使用 UUID 作為主要資料表 Primary Key。

優點：

不依賴資料庫自動遞增序號作為外部識別碼。
適合多租戶系統。
未來跨系統整合較有彈性。
8.4 Common Fields

依業務需求，主要 Entity 可考慮：

Field Type Description
id UUID Primary Key
created_at TIMESTAMPTZ Creation Time
updated_at TIMESTAMPTZ Last Update Time

需要軟刪除時才加入：

deleted_at

不需要每張資料表都強制加入所有欄位。

8.5 Database Migration

使用 Flyway 管理資料庫版本。

Migration 目錄：

src/main/resources/db/migration/

命名：

text
V1**create_initial_schema.sql
V2**create_organizations.sql
V3**create_users.sql
V4**create_knowledge_bases.sql

原則：

Migration 檔案不可隨意修改已執行的版本。
Schema 變更應新增 Migration。
開發與正式環境使用一致的 Migration。
正式環境執行 Migration 前應有備份與復原策略。9. Initial Database Planning

未來 XK AI Business Assistant 預計需要以下資料模型。

9.1 Organization

組織資料。

可能欄位：

Field Description
id Organization ID
name Organization Name
status Organization Status
created_at Creation Time
updated_at Last Update
9.2 User

使用者資料。

可能欄位：

Field Description
id User ID
email Email
password_hash Password Hash
display_name Display Name
status User Status
9.3 Organization Membership

組織與使用者的關聯。

可能欄位：

Field Description
id Membership ID
organization_id Organization ID
user_id User ID
role Organization Role
9.4 Knowledge Base

知識庫資料。

可能欄位：

Field Description
id Knowledge Base ID
organization_id Organization ID
name Knowledge Base Name
description Description
status Status
9.5 Document

文件資料。

可能欄位：

Field Description
id Document ID
organization_id Organization ID
knowledge_base_id Knowledge Base ID
filename Original Filename
content_type MIME Type
storage_key Storage Reference
processing_status Processing Status

實際文件內容及檔案應依安全性與容量需求存放於適當的檔案儲存系統，不應直接將大型原始檔案全部存入一般資料表。

9.6 Conversation

對話資料。

可能欄位：

Field Description
id Conversation ID
organization_id Organization ID
user_id User ID
title Conversation Title
9.7 Message

對話訊息。

可能欄位：

Field Description
id Message ID
conversation_id Conversation ID
role Message Role
content Message Content
created_at Creation Time

以上為初步資料模型，正式建立前應依 MVP 功能確認關聯、索引、唯一性及資料保留政策。

10. Multi-Tenant Architecture

XK AI Business Assistant 未來可能服務多家企業。

因此資料模型應預留 Multi-Tenant 能力。

初期建議採用：

Shared Database + Shared Schema + organization_id

原則：

每個企業具有獨立 Organization。
使用者可透過 Membership 加入組織。
企業業務資料具有 Organization 關聯。
API 必須驗證使用者的組織存取權限。
不可信任前端傳入的 organization_id。
所有跨組織資料存取必須受到限制。
建立跨租戶隔離測試。

重要：

僅在資料表加入 organization_id 並不足以保證多租戶安全。

所有 Repository 查詢及 Service 業務操作都必須落實租戶範圍限制。

11. Configuration Management
    11.1 application.yml

使用 YAML 管理 Spring Boot 設定。

概念範例：

yaml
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

正式設定應依實際依賴及環境調整。

11.2 Profiles

使用：

local
test
prod

例如：

text
application.yml
application-local.yml
application-test.yml
application-prod.yml

不同環境應分開管理設定。

11.3 Environment Variables

.env.example

env
SPRING_PROFILES_ACTIVE=local

SERVER_PORT=8080

DB_URL=jdbc:postgresql://localhost:5432/xk_ai_assistant
DB_USERNAME=postgres
DB_PASSWORD=change_me

OPENAI_API_KEY=change_me

注意：

.env 不應提交真實密碼。
API Key 不得寫入 Java Source Code。
正式環境應使用安全的環境變數或 Secret 管理機制。
不可將 Secret 寫入 Docker Image。12. Exception Handling

使用統一的 Global Exception Handler。

建議：

common/exception/GlobalExceptionHandler.java

負責：

Validation Exception。
Resource Not Found。
Business Exception。
Access Denied。
Unexpected Exception。

建議自訂：

text
common/exception/
├── GlobalExceptionHandler.java
├── BusinessException.java
├── ResourceNotFoundException.java
└── ErrorCode.java

原則：

使用一致的 Error Response。
HTTP Status 必須合理。
不暴露內部 Stack Trace。
記錄必要的錯誤資訊。
不將敏感資料寫入 Log。13. Security Architecture
13.1 Spring Security

未來使用 Spring Security 管理：

Authentication。
Authorization。
Endpoint Protection。
Role-based Access Control。
13.2 Authentication

未來可依 SaaS 需求採用：

Session-based Authentication。
Token-based Authentication。

若採 JWT，必須明確定義 Token 發行、驗證、更新、撤銷及過期策略。

不應只因為 JWT 常見，就在 MVP 階段提前建立不必要的複雜機制。

13.3 Authorization

預計角色：

Role Description
SUPER_ADMIN Platform Administrator
OWNER Organization Owner
ADMIN Organization Administrator
MEMBER Organization Member

實際角色及權限以正式產品需求為準。

13.4 Security Requirements
Password 必須使用適當的安全雜湊演算法。
API 必須進行權限驗證。
不信任前端傳入的使用者身分。
避免 SQL Injection。
驗證上傳檔案。
限制檔案大小。
管理 CORS。
保護敏感 API。
防止跨租戶資料存取。
敏感資訊不可寫入 Log。14. Logging and Monitoring
14.1 Logging

使用 Spring Boot Logging。

需要記錄：

Application Startup。
API Errors。
Database Errors。
AI Service Errors。
External API Failures。
Important Business Events。

不得記錄：

Password。
API Key。
Access Token。
完整敏感客戶文件。
不必要的個人資料。
14.2 Health Monitoring

使用 Spring Boot Actuator。

建議：

/actuator/health

必要時可提供：

Application Health。
Database Health。

正式環境應限制 Actuator Endpoint 的公開範圍，避免暴露不必要的系統資訊。

14.3 Future Monitoring

未來可依營運需求增加：

Error Tracking。
Metrics。
Log Aggregation。
Uptime Monitoring。

初期以簡單且低成本的監控方式為主。

15. Spring AI Integration Preparation

Spring AI 將作為 XK AI Business Assistant 的主要 AI 整合框架。

預計模組：

text
modules/
└── ai/
├── controller/
├── service/
├── dto/
├── config/
└── prompt/

未來功能：

AI Chat。
LLM Integration。
Prompt Management。
Embedding。
Document Processing。
Vector Retrieval。
RAG Question Answering。
Source References。

AI 模組應與一般 Organization、User、Document 模組保持適當的責任分離。

實際 Spring AI 依賴及 Vector Store 選擇由 ai-integration-architecture.md 定義。

16. File Upload Architecture

XK AI Business Assistant MVP 需要 Document Upload。

初期規劃：

text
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

基本要求：

驗證檔案類型。
限制上傳大小。
產生安全的檔案識別碼。
不直接信任原始檔名。
限制未授權存取。
記錄處理狀態。
處理失敗時提供適當錯誤。
防止惡意檔案及資源耗盡。
建立檔案保存與刪除政策。

原始檔案儲存位置應由 Deployment Architecture 定義。

17. Transaction Management

使用 Spring Transaction Management。

必要時在 Service Layer 使用：

@Transactional

原則：

交易範圍應明確。
避免長時間資料庫交易。
不要在長時間 AI API 呼叫期間持有不必要的資料庫交易。
多資料表更新應考慮一致性。
失敗時應具備適當 Rollback 行為。

AI 外部服務呼叫與資料庫交易應盡量分離。

18. Testing Strategy
    18.1 Unit Testing

使用：

JUnit 5。
Mockito。

測試：

Service Logic。
Business Rules。
Validation。
Error Handling。
18.2 Integration Testing

使用 Spring Boot Test。

測試：

Controller。
Service。
Repository。
PostgreSQL Integration。
Security。
API Response。

需要測試真實 PostgreSQL 相容行為時，可依需求使用 Testcontainers。

18.3 API Testing

測試：

HTTP Status。
Request Validation。
Response Format。
Error Handling。
Authentication。
Authorization。
18.4 Minimum Testing Requirements

每個重要功能至少應涵蓋：

正常情境。
錯誤輸入。
不存在的資料。
未授權存取。
邊界條件。

多租戶功能另外驗證跨 Organization 存取隔離。

19. Docker Architecture

後端使用 Docker 部署。

預計：

text
backend/ai-business-assistant/
├── Dockerfile
└── .dockerignore

Docker Compose 可放在：

infrastructure/docker/

未來服務：

text
Docker Compose
│
├── Spring Boot API
│
└── PostgreSQL

初期開發可以使用 Docker Compose 啟動 PostgreSQL，再由本機執行 Spring Boot。

正式環境的容器、網路、Volume、Secret 及 Reverse Proxy 設定，應依 deployment-architecture.md 執行。

20. Development Workflow
    20.1 Local Development

啟動 PostgreSQL：

bash
docker compose up -d postgres

啟動 Spring Boot：

bash
./mvnw spring-boot:run

測試：

bash
./mvnw test

打包：

bash
./mvnw clean package

以上指令須依實際建立的 Docker Compose Service 名稱及 Maven 專案設定調整。

20.2 API Testing

使用 Postman 或 Bruno。

測試：

http
GET http://localhost:8080/actuator/health

預期：

json
{
"status": "UP"
}

實際回應依 Spring Boot Actuator 設定而定。

20.3 Git Commit

建議：

text
feat(backend): initialize spring boot project

feat(backend): add health endpoint

feat(backend): integrate postgresql

feat(backend): add database migration

feat(backend): add global exception handling

feat(backend): establish api response structure

test(backend): add integration tests

21. Codex Development Rules

Codex 必須遵守：

先讀取 Week 02 及 Week 03 相關文件。
先檢查 Repository。
確認 Java 與 Spring Boot 版本。
確認既有專案狀態。
不覆蓋未提交的修改。
不擅自更換技術堆疊。
採用清楚的分層架構。
不提前建立所有預計模組。
不將 Entity 直接回傳給 API。
不將 Secret 寫入程式碼。
每個階段執行必要測試。
提供修改檔案清單。
提供 Build 與 Test 結果。
遇到架構衝突先詢問。
未經同意不得部署正式環境。22. Development Roadmap
Phase 1 — Spring Boot Foundation

工作：

初始化 Spring Boot。
設定 Java。
設定 Maven。
建立 Package Structure。
設定基本 Configuration。
建立 Health Check。

驗收：

Spring Boot 正常啟動。
Health Check 正常。
Maven Build 成功。
基本測試通過。
Phase 2 — PostgreSQL Integration

工作：

整合 PostgreSQL。
設定 Spring Data JPA。
整合 Flyway。
建立第一份 Migration。
設定資料庫環境變數。

驗收：

PostgreSQL 連線正常。
Flyway Migration 成功。
JPA Validation 正常。
測試資料庫可正常運作。
Phase 3 — API Foundation

工作：

建立 API Response。
建立 DTO。
建立 Global Exception Handler。
建立 Validation。
建立 API Versioning。
建立基本 API 測試。

驗收：

Response Format 一致。
錯誤處理正常。
Request Validation 正常。
API 測試通過。
Phase 4 — Security Foundation

工作：

整合 Spring Security。
規劃 Authentication。
建立 Authorization 基礎。
設定 CORS。
建立安全測試。

驗收：

未授權請求受到保護。
權限檢查有效。
CORS 設定符合前端需求。
Phase 5 — Business Modules

依產品需求逐步建立：

Organization。
User。
Membership。
Document。
Knowledge Base。
Conversation。

驗收：

Entity 與 Migration 一致。
Service Layer 分工清楚。
API 可正常運作。
多租戶隔離測試通過。
Phase 6 — AI Integration

工作：

整合 Spring AI。
建立 AI Service。
整合 OpenAI API。
建立 AI Chat API。
預留 RAG 功能。

驗收：

AI API 正常運作。
Secret 管理正確。
外部 API 錯誤處理正常。
基本使用量與成本追蹤可行。23. Final Architecture Principles

Xplore Kaleidoscope 後端架構以以下原則為核心：

Java + Spring Boot。
Spring AI。
PostgreSQL。
Spring Data JPA。
Flyway Migration。
Modular Monolith。
Layered Architecture。
RESTful API。
Secure Configuration。
Docker。
Automated Testing。

初期優先完成穩定的 Spring Boot 基礎專案。

接著建立 PostgreSQL、API、Security 及 AI Integration。

不為尚未驗證的商業需求建立過度複雜的系統。

以實際可運作、可維護、可測試及未來可擴充為主要設計原則。

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
