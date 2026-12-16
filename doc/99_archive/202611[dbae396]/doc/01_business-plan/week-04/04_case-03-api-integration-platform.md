# Case 03 — XK Enterprise Integration Hub

> **狀態：已封存**｜僅供溯源，不作現行規範。

Xplore Kaleidoscope (XK)

Explore Possibilities. Create Digital Value.

Building Digital Solutions with Web, Java & AI.

## 1. 專案概述（Project Overview）

### 1.1 專案名稱

XK Enterprise Integration Hub

### 1.2 專案類型

Enterprise System Integration / API Integration Platform

### 1.3 專案定位

本專案為 Xplore Kaleidoscope（以下簡稱 XK）自行規劃及開發的企業系統整合展示案例。

透過建立一套企業系統整合平台，展示 XK 在 Java、Spring Boot、REST API、Database Integration、System Architecture 及 Workflow Automation 等方面的技術能力。

本案例模擬企業內部不同系統需要交換資料、整合 API、同步業務資訊及管理整合流程的實際情境。

目標是建立具有可維護性、可擴充性及可靠性的 Integration Hub，作為 XK System Architecture & Integration 商業服務的技術展示。

### 1.4 專案目的

- 展示 Java / Spring Boot Backend Development 能力。
- 展示 RESTful API Design。
- 展示 Enterprise System Integration。
- 展示 Database Integration。
- 展示 API Authentication 與 Authorization。
- 展示 Integration Workflow。
- 展示系統錯誤處理及 Logging。
- 展示 API Monitoring。
- 建立可擴充的企業系統整合架構。
- 為未來 AI Integration 及 Workflow Automation 預留擴充能力。

### 1.5 專案性質

本案例為 XK 自行規劃及開發的 Demonstration Project。

不得描述成真實客戶委託專案，也不得虛構客戶評價、營運數據、系統導入成果或實際企業合作紀錄。

## 2. 商業需求情境（Business Scenario）

### 2.1 目標客戶

本案例主要模擬以下企業的系統整合需求：

- 台灣中小企業。
- 傳統企業。
- 製造業。
- 貿易及物流公司。
- 電子商務企業。
- 專業服務公司。
- 已有多套資訊系統的企業。
- 需要進行 Legacy System Integration 的組織。

### 2.2 Business Challenges

企業在數位化過程中，可能同時使用多種獨立系統。

例如：

- ERP：企業資源規劃。
- CRM：客戶關係管理。
- Inventory System：庫存管理。
- Order Management：訂單管理。
- Accounting System：會計系統。
- External Services：第三方服務。

這些系統可能使用不同的資料格式、API 規格及資料庫，造成整合困難。

| Problem | Description |
| --- | --- |
| Data Silos | 各系統資料彼此獨立 |
| Manual Data Transfer | 需要人工重複輸入資料 |
| API Incompatibility | 不同系統 API 規格不一致 |
| Data Synchronization | 資料同步不即時或不一致 |
| Integration Complexity | 系統整合缺乏統一架構 |
| Poor Monitoring | 缺乏整合流程監控 |
| Error Handling | API 失敗後缺乏完善處理機制 |
| Legacy Systems | 舊系統難以直接整合新服務 |

### 2.3 Proposed Solution

建立 XK Enterprise Integration Hub，作為企業不同系統之間的整合層。

主要功能：

- 統一 API Gateway Integration。
- REST API Integration。
- Data Transformation。
- Data Synchronization。
- Integration Workflow。
- API Authentication。
- Error Handling。
- Integration Logging。
- Monitoring Dashboard。
- Integration Status Management。

### 2.4 Expected Business Value

本展示案例希望讓潛在客戶了解 XK 可以提供：

- Enterprise System Integration。
- Java / Spring Boot Backend Development。
- REST API Design。
- Database Integration。
- Legacy System Integration Planning。
- Data Synchronization。
- API Monitoring。
- Workflow Automation。

對應 XK 商業服務：

R03 — System Architecture & Integration

同時支援：

R02 — Java Enterprise Solutions

## 3. Technology Stack

本專案沿用 XK 已確認的技術架構，不任意替換既定技術。

### 3.1 Backend

| Technology | Purpose |
| --- | --- |
| Java | Backend Development |
| Spring Boot | Backend Application Framework |
| Spring Web | REST API |
| Spring Validation | Request Validation |
| Spring Data JPA | Database Access |
| Spring Security | Authentication and Authorization |
| Spring AI | Future AI Integration |

### 3.2 Database

| Technology | Purpose |
| --- | --- |
| PostgreSQL | Primary Database |
| MySQL | Alternative Database for Project Requirements |

本案例第一階段以 PostgreSQL 為主要資料庫。

### 3.3 Frontend

| Technology | Purpose |
| --- | --- |
| Next.js | Frontend Framework |
| React | UI Components |
| TypeScript | Type Safety |
| Tailwind CSS | Styling |
| shadcn/ui | UI Components |
| Lucide Icons | Icon System |

### 3.4 Infrastructure

| Technology | Purpose |
| --- | --- |
| Docker | Containerization |
| Cloud VPS | Application Hosting |
| GitHub | Source Code Management |
| Git | Version Control |
| Vercel | Frontend Deployment |

### 3.5 Integration & Automation

| Technology | Purpose |
| --- | --- |
| REST API | System Communication |
| JSON | Data Exchange |
| Webhook | Event Notification |
| n8n | Workflow Automation |
| OpenAI API | Future AI Integration |

### 3.6 Architecture Principles

- Modular Architecture。
- API-first Design。
- Separation of Concerns。
- Type-safe Development。
- Secure API Communication。
- Centralized Error Handling。
- Maintainable Integration Services。
- Environment-based Configuration。
- Observability。
- Extensibility。

## 4. System Architecture

### 4.1 High-level Architecture

本案例採用分層式架構，透過 Integration Hub 統一管理不同系統的資料交換。

```text
External Systems
|
+-------------+-------------+
| | |
ERP CRM Inventory
| | |
+-------------+-------------+
|
v
Integration Hub API
|
+-------------+-------------+
| | |
API Layer Service Layer Security
| | |
+-------------+-------------+
|
v
Integration Engine
|
+-------------+-------------+
| | |
Data Mapping Validation Error Handling
| | |
+-------------+-------------+
|
v
PostgreSQL
|
v
Monitoring Layer
|
v
Next.js Dashboard
```

### 4.2 Architecture Layers

| Layer | Responsibility |
| --- | --- |
| Presentation Layer | Integration Dashboard |
| API Layer | REST API Endpoints |
| Security Layer | Authentication / Authorization |
| Service Layer | Business Logic |
| Integration Layer | External System Communication |
| Data Transformation Layer | Data Mapping and Conversion |
| Persistence Layer | Database Access |
| Monitoring Layer | Logs and Integration Status |

### 4.3 Integration Patterns

本案例規劃支援以下整合模式：

#### 1. Request / Response

由來源系統發送 API Request，Integration Hub 處理後回傳結果。

#### 2. Scheduled Synchronization

依照設定的排程執行資料同步。

#### 3. Webhook Integration

當特定事件發生時，接收外部系統通知。

#### 4. Data Transformation

將不同系統的資料格式轉換為統一格式。

#### 5. Retry Handling

對符合重試條件的暫時性失敗進行有限次重試。

正式實作時，應區分可重試錯誤與不可重試錯誤，避免重複執行造成資料不一致。

### 4.4 Integration Design Principles

- Integration Logic 不直接散落於 Controller。
- 外部 API Communication 集中管理。
- 不同系統使用獨立 Adapter。
- 統一處理 Timeout。
- 統一處理 Exception。
- 保留 Integration Execution History。
- 重要操作具備 Audit Trail。
- 支援未來增加新的 Integration Adapter。

## 5. Functional Requirements

### 5.1 Integration Management

管理不同系統的整合設定。

功能：

- 建立 Integration。
- 修改 Integration。
- 停用 Integration。
- 查詢 Integration。
- 查看 Integration Status。
- 設定 Integration Type。
- 設定資料同步方式。

### 5.2 API Management

統一管理內部 Integration API。

功能：

- REST API Endpoint。
- Request Validation。
- Response Formatting。
- API Authentication。
- API Authorization。
- Error Response。
- API Versioning。

### 5.3 Data Synchronization

提供不同系統間的資料同步能力。

功能：

- Manual Synchronization。
- Scheduled Synchronization。
- Synchronization Status。
- Synchronization History。
- Failed Synchronization Records。
- Duplicate Processing Prevention。

### 5.4 Data Transformation

提供資料轉換功能。

例如：

來源系統：

```json
{
  "customer_id": "C001",
  "customer_name": "Demo Company",
  "contact_email": "demo@example.com"
}
```

Integration Hub Standard Format：

```json
{
  "externalId": "C001",
  "name": "Demo Company",
  "email": "demo@example.com"
}
```

透過統一資料格式，降低不同系統之間的耦合。

### 5.5 Integration Monitoring

提供整合流程的狀態查詢。

展示資訊：

- Total Integrations。
- Active Integrations。
- Successful Executions。
- Failed Executions。
- Last Execution Time。
- Integration Status。
- Error Messages。

上述為系統展示功能，不代表已具備企業級即時監控或 SLA 保證。

### 5.6 Error Management

記錄整合過程中的錯誤。

功能：

- Error Logging。
- Failure Status。
- Error Classification。
- Retry Count。
- Execution History。
- Manual Retry。

### 5.7 Future AI Integration

未來可加入：

- AI-assisted Data Mapping。
- AI Integration Assistant。
- Natural Language API Documentation。
- AI Error Analysis。
- Intelligent Workflow Recommendation。

第一階段不將 AI 功能列為必要交付項目。

## 6. Integration Scenarios

本案例採用三個模擬企業系統作為整合對象。

### 6.1 Scenario A — ERP to CRM

**Business Scenario**

企業需要將 ERP 中的客戶基本資料同步至 CRM。

資料流程：

```text
ERP System
|
v
ERP Adapter
|
v
Data Validation
|
v
Data Transformation
|
v
CRM Adapter
|
v
CRM System
|
v
Synchronization Result
```

主要功能：

- 讀取 ERP Customer Data。
- 驗證資料完整性。
- 轉換資料格式。
- 發送資料至 CRM。
- 儲存同步結果。

### 6.2 Scenario B — Order to Inventory

**Business Scenario**

當企業建立新訂單時，需要更新庫存系統中的相關資料。

資料流程：

```text
Order System
|
v
Order Event
|
v
Integration Hub
|
v
Order Validation
|
v
Inventory Adapter
|
v
Inventory System
|
v
Execution Result
```

主要功能：

- 接收訂單事件。
- 驗證訂單資料。
- 確認必要欄位。
- 呼叫 Inventory API。
- 記錄處理結果。

正式企業應用需進一步處理交易一致性、重複事件及庫存競爭條件。

### 6.3 Scenario C — External API Integration

**Business Scenario**

企業需要串接外部第三方服務。

例如：

- Payment Service。
- Shipping Service。
- Notification Service。
- External CRM API。

資料流程：

```text
Business Application
|
v
Integration Hub
|
v
External API Adapter
|
v
Third-party API
|
v
Response Mapping
|
v
Business Application
```

主要功能：

- External API Connection。
- Authentication。
- Request Mapping。
- Response Mapping。
- Timeout Handling。
- Error Handling。

## 7. Database Design

本案例使用 PostgreSQL 作為主要資料庫。

### 7.1 Core Entities

| Entity | Purpose |
| --- | --- |
| integrations | 整合設定 |
| integration_executions | 整合執行紀錄 |
| integration_logs | 整合事件及錯誤紀錄 |
| integration_mappings | 資料轉換設定 |
| api_clients | API Client 資訊 |

### 7.2 integrations

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Primary Key |
| name | VARCHAR(150) | Integration Name |
| code | VARCHAR(100) | Integration Code |
| type | VARCHAR(50) | Integration Type |
| status | VARCHAR(30) | Integration Status |
| description | TEXT | Description |
| created_at | TIMESTAMP | Created Time |
| updated_at | TIMESTAMP | Updated Time |

### 7.3 integration_executions

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Primary Key |
| integration_id | UUID | Integration Reference |
| execution_code | VARCHAR(100) | Execution Identifier |
| status | VARCHAR(30) | Execution Status |
| started_at | TIMESTAMP | Start Time |
| completed_at | TIMESTAMP | Completion Time |
| retry_count | INTEGER | Retry Count |
| error_message | TEXT | Error Description |

### 7.4 integration_logs

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Primary Key |
| execution_id | UUID | Execution Reference |
| log_level | VARCHAR(20) | Log Level |
| event_type | VARCHAR(100) | Event Type |
| message | TEXT | Log Message |
| created_at | TIMESTAMP | Created Time |

### 7.5 Data Design Principles

- 使用 UUID 作為主要識別碼。
- 建立適當的 Foreign Key。
- 建立必要的 Database Index。
- 使用適當的 Transaction。
- 敏感資訊不得以明文儲存。
- 外部系統 Secret 應使用安全設定管理。
- 避免儲存不必要的個人資料。
- Integration Logs 應定義保存期限。

## 8. REST API Specification

### 8.1 API Base Path

```text
/api/v1
```

### 8.2 Integration Management APIs

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /integrations | 查詢整合列表 |
| GET | /integrations/{id} | 查詢整合詳細資訊 |
| POST | /integrations | 建立整合設定 |
| PUT | /integrations/{id} | 更新整合設定 |
| PATCH | /integrations/{id}/status | 更新整合狀態 |
| POST | /integrations/{id}/execute | 執行整合流程 |

### 8.3 Execution APIs

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /executions | 查詢執行紀錄 |
| GET | /executions/{id} | 查詢執行詳細資訊 |
| GET | /executions/{id}/logs | 查詢執行日誌 |
| POST | /executions/{id}/retry | 重新執行失敗流程 |

### 8.4 API Request Example

建立 Integration：

```http
POST /api/v1/integrations
Content-Type: application/json
```

Request：

```json
{
  "name": "ERP Customer Sync",
  "code": "ERP_CUSTOMER_SYNC",
  "type": "REST_API",
  "description": "Synchronize ERP customer data to CRM"
}
```

Success Response：

```json
{
  "success": true,
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "ERP Customer Sync",
    "code": "ERP_CUSTOMER_SYNC",
    "status": "ACTIVE"
  }
}
```

### 8.5 Execution Request Example

```http
POST /api/v1/integrations/{id}/execute
```

Request：

```json
{
  "executionMode": "MANUAL",
  "parameters": {
    "source": "ERP",
    "target": "CRM"
  }
}
```

Response：

```json
{
  "success": true,
  "data": {
    "executionId": "execution-001",
    "status": "ACCEPTED",
    "message": "Integration execution has been accepted."
  }
}
```

如果未來改為非同步執行，應明確定義任務狀態查詢及完成通知機制。

### 8.6 Standard Error Response

```json
{
  "success": false,
  "error": {
    "code": "INTEGRATION_NOT_FOUND",
    "message": "Integration not found."
  }
}
```

以上為初步 API 契約，實際欄位及錯誤格式應由 Frontend 與 Backend 一致定義。

## 9. Backend Project Architecture

### 9.1 Package Structure

採用清楚的模組化架構。

```text
backend/
└── enterprise-integration-hub/
├── src/
│ ├── main/
│ │ ├── java/
│ │ │ └── com/
│ │ │ └── xk/
│ │ │ └── integrationhub/
│ │ │ ├── IntegrationHubApplication.java
│ │ │ │
│ │ │ ├── config/
│ │ │ ├── controller/
│ │ │ ├── service/
│ │ │ ├── repository/
│ │ │ ├── entity/
│ │ │ ├── dto/
│ │ │ ├── mapper/
│ │ │ ├── integration/
│ │ │ │ ├── adapter/
│ │ │ │ ├── client/
│ │ │ │ └── transformer/
│ │ │ ├── exception/
│ │ │ ├── security/
│ │ │ └── monitoring/
│ │ │
│ │ └── resources/
│ │ ├── application.yml
│ │ └── db/
│ │ └── migration/
│ │
│ └── test/
│ └── java/
│
├── Dockerfile
├── compose.yaml
├── pom.xml
└── README.md
```

以上為目標架構，實際目錄及檔案應隨開發逐步建立。

### 9.2 Module Responsibilities

| Module | Responsibility |
| --- | --- |
| config | Application Configuration |
| controller | REST API Endpoints |
| service | Business Logic |
| repository | Database Access |
| entity | Database Entities |
| dto | Request / Response Objects |
| mapper | Object Mapping |
| integration | Integration Processing |
| adapter | External System Adapters |
| client | External API Clients |
| transformer | Data Transformation |
| exception | Exception Handling |
| security | Authentication / Authorization |
| monitoring | Execution Monitoring |

### 9.3 Integration Adapter Design

不同外部系統透過 Adapter 隔離差異。

例如：

```text
Integration Service
|
v
Integration Adapter
|
+---- ERP Adapter
|
+---- CRM Adapter
|
+---- Inventory Adapter
|
+---- External API Adapter
```

新增系統時，優先透過新增 Adapter 擴充，不應任意修改核心業務流程。

## 10. Frontend Dashboard Specification

### 10.1 Dashboard Positioning

Frontend Dashboard 用於展示 Integration Hub 的管理介面。

主要使用者：

- System Administrator。
- IT Administrator。
- Integration Manager。
- Technical Operator。

### 10.2 Main Pages

| Page | Objective |
| --- | --- |
| Dashboard | 整合平台總覽 |
| Integrations | 整合設定管理 |
| Integration Details | 整合詳細資訊 |
| Executions | 執行紀錄 |
| Execution Details | 執行結果及錯誤資訊 |
| Logs | 系統日誌 |
| Settings | 系統設定 |

### 10.3 Dashboard Components

| Component | Responsibility |
| --- | --- |
| DashboardLayout | Dashboard Layout |
| Sidebar | Navigation |
| Topbar | Header |
| StatCard | Statistics |
| IntegrationTable | Integration List |
| StatusBadge | Status Display |
| ExecutionTable | Execution History |
| LogViewer | Log Information |
| FilterBar | Search and Filtering |

### 10.4 Dashboard Overview

首頁建議展示：

- Total Integrations。
- Active Integrations。
- Successful Executions。
- Failed Executions。
- Recent Executions。
- Integration Status。

所有數據應來自實際 API 或明確標示的 Demo Data。

不得將模擬資料描述成真實企業營運數據。

### 10.5 Responsive Design

- Desktop：完整 Sidebar 及 Dashboard。
- Tablet：可收合 Sidebar。
- Mobile：採用適合小螢幕的 Navigation 及卡片式資訊呈現。

## 11. Security Specification

企業系統整合涉及不同系統之間的資料交換，安全性是重要設計要求。

### 11.1 Authentication

建議採用：

- Spring Security。
- OAuth 2.0 / OpenID Connect（依整合需求）。
- API Key（適用於受控的服務整合情境）。

### 11.2 Authorization

採用 Role-based Access Control（RBAC）。

初步角色：

| Role | Permission |
| --- | --- |
| ADMIN | 完整管理權限 |
| OPERATOR | 執行及查詢整合流程 |
| VIEWER | 僅能檢視資訊 |

### 11.3 API Security

- 正式環境使用 HTTPS。
- 驗證所有外部輸入。
- 限制 API 存取權限。
- 實作 Rate Limiting。
- 設定適當的 CORS。
- 保護 API Credentials。
- 防止未授權存取。
- 避免暴露內部系統資訊。

### 11.4 Secret Management

不得將以下資訊寫入 Git Repository：

- Database Password。
- API Key。
- Access Token。
- Private Key。
- External System Credentials。

開發環境使用 Environment Variables，正式環境應使用適當的 Secret Management 機制。

### 11.5 Data Protection

- 敏感資料應適當遮罩。
- 不在一般 Log 中記錄 Secret。
- 限制個人資料的存取。
- 定義資料保存期限。
- 建立必要的 Audit Trail。
- 依實際整合需求執行資料加密。

## 12. Reliability & Error Handling

### 12.1 Timeout

外部 API 呼叫必須設定合理 Timeout。

避免單一外部系統異常影響整個 Integration Hub。

### 12.2 Retry Policy

對暫時性錯誤採用有限次重試。

例如：

- Network Timeout。
- Temporary Service Unavailable。
- Temporary Rate Limit。

對於資料格式錯誤、認證失敗及其他不可重試錯誤，不應無條件重試。

### 12.3 Idempotency

重要的整合操作應考慮 Idempotency。

避免因重複 Request 或 Retry 導致：

- 重複建立資料。
- 重複扣款。
- 重複更新庫存。
- 重複觸發業務事件。

### 12.4 Failure Management

應記錄：

- Execution ID。
- Integration ID。
- Execution Status。
- Error Code。
- Error Message。
- Retry Count。
- Execution Time。

### 12.5 Observability

初期建立基本 Logging 及 Monitoring。

未來可視實際需求擴充 Metrics、Distributed Tracing 及集中式 Log Management。

## 13. Testing Strategy

### 13.1 Unit Testing

使用 JUnit 進行：

- Service Testing。
- Validation Testing。
- Data Transformation Testing。
- Error Handling Testing。
- Business Logic Testing。

### 13.2 Integration Testing

測試：

- Repository Integration。
- PostgreSQL Integration。
- REST API Integration。
- External API Adapter。
- Transaction Handling。

可使用 Testcontainers 建立可重複的資料庫整合測試環境。

### 13.3 API Testing

使用 Postman 或其他 API Testing 工具。

測試：

- HTTP Status。
- Request Validation。
- Response Format。
- Authentication。
- Authorization。
- Error Handling。

### 13.4 Frontend Testing

確認：

- Dashboard 正常顯示。
- Integration List 正常載入。
- Search / Filter 正常。
- Execution History 正常。
- Error Message 正常呈現。
- Responsive Layout 正常。

### 13.5 Reliability Testing

確認：

- 外部 API Timeout 可正確處理。
- 失敗流程可以記錄。
- Retry 不會造成不必要的重複操作。
- 非授權請求受到拒絕。
- 系統可以正常恢復。

## 14. Development Milestones

採用 MVP First 開發方式。

### Milestone 1 — Backend Project Initialization

工作內容：

- 建立 Spring Boot 專案。
- 設定 Java。
- 設定 Maven。
- 設定 PostgreSQL。
- 設定基本 Application Configuration。
- 建立 Git Repository。

驗收：

- Spring Boot 正常啟動。
- PostgreSQL 可以連線。
- 基本 REST API 可以正常回應。

### Milestone 2 — Database & Core Modules

工作內容：

- 建立 Integration Entity。
- 建立 Execution Entity。
- 建立 Integration Repository。
- 建立 Database Migration。
- 建立 Service Layer。

驗收：

- Database Schema 建立完成。
- Repository 正常運作。
- 基本 CRUD 正常。

### Milestone 3 — Integration API

工作內容：

- Integration Management API。
- Execution API。
- Request Validation。
- Standard Response。
- Exception Handling。

驗收：

- API 可以正常呼叫。
- 驗證錯誤可以正確回傳。
- API Response 格式一致。

### Milestone 4 — Integration Adapter

工作內容：

- 建立 Adapter Interface。
- 建立 Demo ERP Adapter。
- 建立 Demo CRM Adapter。
- 建立 Data Transformer。
- 建立 Integration Service。

驗收：

- 可以模擬 ERP 至 CRM 的資料整合。
- 可以完成資料轉換。
- 可以記錄整合結果。

### Milestone 5 — Execution Monitoring

工作內容：

- Execution History。
- Integration Logs。
- Execution Status。
- Error Handling。
- Retry Mechanism。

驗收：

- 可以查詢執行紀錄。
- 可以查看失敗資訊。
- 可以追蹤重試次數。

### Milestone 6 — Frontend Dashboard

工作內容：

- 建立 Next.js Dashboard。
- 建立 Dashboard Layout。
- 建立 Integration List。
- 建立 Execution History。
- 串接 Spring Boot API。

驗收：

- Dashboard 正常顯示。
- API 資料正常載入。
- 狀態及錯誤資訊正常呈現。

### Milestone 7 — Security & Deployment

工作內容：

- Spring Security。
- API Authentication。
- Authorization。
- Docker。
- Environment Variables。
- Cloud VPS Deployment。
- Frontend Vercel Deployment。

驗收：

- API 安全設定完成。
- Docker 可以正常啟動服務。
- PostgreSQL 可以正常連線。
- 前後端部署完成。

## 15. Development Commands

### 15.1 Spring Boot Project Initialization

可透過 Spring Initializr 建立 Spring Boot 專案。

建議設定：

| Setting | Value |
| --- | --- |
| Project | Maven |
| Language | Java |
| Packaging | Jar |
| Java | 採用相容的 LTS 版本 |
| Build Tool | Maven |

Dependencies：

- Spring Web。
- Spring Data JPA。
- Spring Validation。
- Spring Security。
- PostgreSQL Driver。
- Flyway Migration。
- Spring Boot Actuator。

測試依賴：

- Spring Boot Test。
- JUnit。
- Testcontainers。

### 15.2 Run Backend

```bash
cd backend/enterprise-integration-hub

./mvnw spring-boot:run
```

Windows：

```bash
mvnw.cmd spring-boot:run
```

### 15.3 Build Backend

```bash
./mvnw clean package
```

### 15.4 Run Tests

```bash
./mvnw test
```

### 15.5 Package Application

```bash
./mvnw clean package -DskipTests
```

### 15.6 Frontend Development

```bash
cd frontend/enterprise-integration-hub

npm install

npm run dev
```

以上 Frontend 路徑為本案例的目標位置，應在實際建立專案時再新增。

## 16. Environment Variables

### 16.1 Backend Configuration

建議透過 Spring Boot Environment Variables 管理：

```env
SPRING_PROFILES_ACTIVE=dev

DB_HOST=localhost
DB_PORT=5432
DB_NAME=xk_integration_hub
DB_USERNAME=xk_app
DB_PASSWORD=change_me

SERVER_PORT=8080
```

### 16.2 Database Configuration

`application.yml` 範例：

```yaml
spring:
  application:
    name: xk-enterprise-integration-hub

  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:${DB_PORT:5432}/${DB_NAME:xk_integration_hub}
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}

  jpa:
    hibernate:
      ddl-auto: validate
    open-in-view: false

server:
  port: ${SERVER_PORT:8080}
```

正式環境應使用 Database Migration 管理 Schema，不應依賴 Hibernate 自動修改正式資料庫結構。

### 16.3 Frontend Configuration

`.env.example`

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080/api/v1
```

正式環境：

```env
NEXT_PUBLIC_API_BASE_URL=https://api.example.com/api/v1
```

注意：

- `.env.local` 不得提交 Git。
- 不得在前端存放 API Secret。
- `NEXT_PUBLIC_` 開頭的變數會公開至瀏覽器。
- 正式環境必須使用 HTTPS。

## 17. Docker & Deployment

### 17.1 Docker Architecture

```text
Internet
|
v
Next.js Frontend
Vercel
|
v
Spring Boot API
Cloud VPS
|
v
Docker
|
+------+------+
| |
v v
PostgreSQL Backend API
|
v
Persistent Volume
```

### 17.2 Deployment Strategy

**Frontend：**

- 使用 Vercel。
- 連接 GitHub Repository。
- 設定 Environment Variables。

**Backend：**

- 使用 Cloud VPS。
- 使用 Docker Container。
- 設定 Spring Boot Profile。
- 設定 HTTPS。
- 設定 API Domain。

**Database：**

- 使用 PostgreSQL。
- 建立定期備份。
- 設定資料存取權限。
- 限制外部連線。

### 17.3 Production Considerations

正式部署前應確認：

- Database Backup。
- API Security。
- Environment Variables。
- HTTPS。
- Application Logging。
- Health Check。
- Resource Monitoring。
- Database Connection。
- Firewall Rules。

## 18. Git Workflow

### 18.1 Branch Strategy

初期採用簡單的 Git Workflow。

```text
main
|
└── develop
|
├── feature/backend-setup
├── feature/integration-api
├── feature/database-design
├── feature/integration-adapter
├── feature/execution-monitoring
└── feature/dashboard
```

一人開發初期可直接使用 main 搭配短期 Feature Branch，避免不必要的流程負擔。

### 18.2 Commit Convention

採用 Conventional Commits。

| Type | Usage |
| --- | --- |
| feat | 新功能 |
| fix | 問題修正 |
| docs | 文件更新 |
| refactor | 程式重構 |
| test | 測試 |
| chore | 設定及維護 |

範例：

```bash
git add .

git commit -m "feat: initialize enterprise integration hub"

git commit -m "feat: implement integration management api"

git commit -m "feat: add integration adapter architecture"

git commit -m "feat: implement execution monitoring"
```

## 19. Estimated Development Effort

本專案初步採用 MVP 範圍估算。

| Milestone | Estimated Hours |
| --- | --- |
| Backend Project Setup | 4–6 |
| Database Design | 5–8 |
| Integration Management API | 8–12 |
| Integration Adapter | 10–15 |
| Execution Monitoring | 6–10 |
| Frontend Dashboard | 10–15 |
| Security & Deployment | 5–8 |
| Testing & Fixes | 5–10 |
| Total | 53–84 |

以上為初步估算。

實際開發工時會依整合系統數量、外部 API 複雜度、資料轉換需求、安全性要求及部署環境調整。

此估算以 Demonstration MVP 為範圍，不包含完整企業級 ESB、複雜 Message Broker Cluster 或大型分散式交易平台。

## 20. Acceptance Criteria

### 20.1 Backend

- Spring Boot 專案建立完成。
- Java 設定完成。
- PostgreSQL 整合完成。
- Integration Management API 完成。
- Execution API 完成。
- Request Validation 完成。
- Exception Handling 完成。

### 20.2 Integration

- ERP Demo Adapter 完成。
- CRM Demo Adapter 完成。
- Data Transformation 完成。
- Integration Execution 完成。
- Execution History 完成。
- Error Logging 完成。

### 20.3 Frontend

- Next.js Dashboard 完成。
- Integration List 完成。
- Integration Details 完成。
- Execution History 完成。
- Status Display 完成。
- Responsive Layout 完成。

### 20.4 Security

- API Authentication 完成。
- 基本 Authorization 完成。
- Environment Variables 設定完成。
- Secret 不進入 Git。
- HTTPS 部署完成。

### 20.5 Deployment

- Backend Docker Image 建置成功。
- PostgreSQL 正常運作。
- Spring Boot API 正常啟動。
- Frontend 部署完成。
- API Integration 正常。
- 基本 Monitoring 可用。

以上為目標驗收項目，不代表目前已完成。

## 21. Future Enhancements

第一階段完成後，再依實際商業需求擴充。

### Phase 2 — Advanced Integration

- Scheduled Integration。
- Advanced Retry Policy。
- Webhook Management。
- Advanced Data Mapping。
- Integration Templates。
- API Usage Statistics。

### Phase 3 — Workflow Automation

- n8n Integration。
- Visual Workflow Management。
- Event-driven Integration。
- Multi-step Business Workflow。
- Notification Integration。

### Phase 4 — AI Integration

- AI-assisted Data Mapping。
- AI Integration Assistant。
- AI Error Analysis。
- Natural Language API Documentation。
- Intelligent Workflow Recommendation。

### Phase 5 — Enterprise Platform

- Multi-organization Support。
- User Management。
- Role Management。
- Integration Usage Management。
- Advanced Monitoring。
- Subscription Management。

不在第一階段提前開發完整企業級 Integration Platform。

## 22. Portfolio Presentation Strategy

本案例完成後，可作為 XK 對外展示的技術作品。

### 22.1 Portfolio Title

XK Enterprise Integration Hub

### 22.2 Portfolio Description

企業系統整合展示平台，透過 Java、Spring Boot 及 REST API 建立統一的系統整合架構，展示資料交換、API Integration、Data Transformation 及 Integration Monitoring 等技術能力。

### 22.3 Technologies

- Java。
- Spring Boot。
- Spring Security。
- PostgreSQL。
- Next.js。
- React。
- TypeScript。
- Docker。
- REST API。

### 22.4 Demonstration Materials

建議完成以下展示素材：

- System Architecture Diagram。
- Database ER Diagram。
- API Documentation。
- Integration Dashboard Screenshot。
- Integration Workflow Diagram。
- Demo API。
- GitHub Source Code。

### 22.5 Business Services Mapping

| XK Service | Demonstrated Capability |
| --- | --- |
| R02 Java Enterprise Solutions | Java / Spring Boot |
| R03 System Architecture & Integration | System Integration |
| R04 AI Business Solutions | Future AI Integration |
| R05 Maintenance Services | API Monitoring |

所有 Portfolio 內容必須明確標示為 XK 自行開發的 Demonstration Project。

## 23. Conclusion

XK Enterprise Integration Hub 是 Xplore Kaleidoscope Week 03 的第三個核心展示案例。

本專案透過 Java、Spring Boot、PostgreSQL、REST API 及 Next.js 建立企業系統整合展示平台。

透過 ERP、CRM 及 Inventory 等模擬整合情境，展示 XK 在企業後端開發、系統架構、API 整合、資料轉換及整合流程管理方面的技術能力。

本案例與另外兩個 Week 03 展示案例共同形成 XK 初期 Portfolio：

| Case | Project | Main Technology |
| --- | --- | --- |
| Case 01 | XK Corporate Website Showcase | Next.js |
| Case 02 | XK Enterprise Management System | Java / Spring Boot |
| Case 03 | XK Enterprise Integration Hub | Java / Spring Boot / API Integration |

三個案例分別展示：

- Website Development。
- Enterprise System Development。
- System Architecture & Integration。

這三項能力構成 XK 初期對外提供技術服務的重要基礎。

Xplore Kaleidoscope (XK)

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
