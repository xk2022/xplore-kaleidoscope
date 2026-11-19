# Case 02 — XK Enterprise Management System

Case 02 保留為通用 Java 企業系統的方案規格。這一類的第一個展示案例採用 Rotaract，以同一案例呈現[歷年版本](https://github.com/xk2022/xkRotaract)與[新版](https://github.com/xk2022/codex-xk-rotaract)的演進。展示入社申請、審核與名冊時分別附上[工程驗證](https://github.com/xk2022/codex-xk-rotaract/blob/e3b8d3b678635541c157e4dd12aba46f57656fb0/docs/BRANCH_INTEGRATION_2026_10_21.md)與[使用者驗收](https://github.com/xk2022/codex-xk-rotaract/blob/e3b8d3b678635541c157e4dd12aba46f57656fb0/docs/2027/43-user-acceptance-walkthrough.md)，並標出實際驗收狀態。通用規格中的客戶管理、專案管理等功能，各自取得實作證據後才能列為已交付。 [2026-11-19 決議](../../../doc/decisions/2026-11-19.md)。

Xplore Kaleidoscope (XK)

Explore Possibilities. Create Digital Value.

Building Digital Solutions with Web, Java & AI.

## 1. 專案概述（Project Overview）

### 1.1 專案名稱

XK Enterprise Management System

### 1.2 專案類型

Enterprise Management System / Business Management Application

### 1.3 專案定位

本專案為 Xplore Kaleidoscope（以下簡稱 XK）自行規劃及開發的企業管理系統展示案例。

透過建立一套具備企業管理功能的 Web Application，展示 XK 在 Java Enterprise Development、Spring Boot Backend Architecture、Database Design、REST API、Authentication、Authorization 及企業系統開發方面的技術能力。

本專案模擬中小企業日常營運管理需求，建立可擴充、可維護及具備良好資料管理能力的企業管理平台。

同時，本案例作為 XK Java Enterprise Solutions 商業服務的技術展示基礎。

### 1.4 專案目的

- 展示 Java 企業系統開發能力。
- 展示 Spring Boot 應用程式架構。
- 展示 RESTful API 設計能力。
- 展示 PostgreSQL 資料庫設計能力。
- 展示企業使用者及權限管理。
- 展示企業資料 CRUD 操作。
- 展示 Authentication 與 Authorization。
- 展示前後端分離架構。
- 展示 Docker Containerization。
- 建立可持續擴充的企業系統基礎。
- 作為 XK Java Enterprise Solutions 商業服務展示案例。

### 1.5 專案性質

本案例為 XK 自行開發的 Demonstration Project。

必須遵守以下原則：

- 不描述為真實客戶委託專案。
- 不虛構企業導入案例。
- 不虛構客戶評價。
- 不宣稱尚未實作的功能已經完成。
- 不使用虛構的營收成長或效率改善數據。
- 所有功能及技術成果以實際開發及測試結果為準。

## 2. 商業需求情境（Business Scenario）

### 2.1 目標客戶

本案例主要模擬以下企業的系統管理需求：

- 台灣中小企業。
- 傳統企業。
- 批發及零售業。
- 專業服務公司。
- 企業內部行政部門。
- 需要整合既有系統的企業。
- 需要開發客製化管理系統的企業。

### 2.2 Business Challenges

企業在日常營運過程中，可能面臨以下問題：

| 問題 | 說明 |
| --- | --- |
| Fragmented Data | 企業資料分散在不同 Excel 或系統 |
| Manual Operations | 大量依賴人工處理日常作業 |
| Poor Data Visibility | 缺乏統一的管理資訊介面 |
| Access Control Issues | 使用者權限管理不完善 |
| Duplicate Records | 資料重複或不一致 |
| Difficult Reporting | 缺乏有效的資料查詢及統計功能 |
| Legacy Systems | 既有系統難以維護及擴充 |
| Integration Challenges | 不同系統之間缺乏有效整合 |

### 2.3 Proposed Solution

使用 Java、Spring Boot 及 PostgreSQL 建立企業管理系統，提供：

- Dashboard 管理首頁。
- 使用者管理。
- 部門管理。
- 員工管理。
- 客戶管理。
- 專案管理。
- 任務管理。
- 角色及權限管理。
- 資料查詢及篩選。
- 基礎報表。
- RESTful API。
- 操作紀錄。
- Docker 部署。

### 2.4 Expected Business Value

本展示案例希望讓潛在客戶了解 XK 可以提供：

- Java Enterprise Application Development。
- Spring Boot Backend Development。
- Enterprise Database Design。
- Business Process Management。
- REST API Development。
- Role-based Access Control。
- Legacy System Refactoring。
- Enterprise System Integration。
- Custom Business Application Development。

對應 XK 商業服務：

### R02 — Java Enterprise Solutions

### R03 — System Architecture & Integration

## 3. Technology Stack

本專案沿用 XK 已確認的技術架構，不替換既定技術。

### 3.1 Frontend

| Technology | Purpose |
| --- | --- |
| Next.js | Frontend Framework |
| React | UI Components |
| TypeScript | Type Safety |
| Tailwind CSS | Styling |
| shadcn/ui | UI Components |
| Lucide Icons | Icon System |

### 3.2 Backend

| Technology | Purpose |
| --- | --- |
| Java | Backend Development |
| Spring Boot | Application Framework |
| Spring Web | REST API |
| Spring Data JPA | Data Persistence |
| Spring Security | Authentication / Authorization |
| Bean Validation | Request Validation |
| Maven | Dependency Management |

### 3.3 Database

| Technology | Purpose |
| --- | --- |
| PostgreSQL | Primary Database |
| MySQL | Alternative Database when required |
| JPA / Hibernate | ORM |
| Flyway | Database Migration |

本展示案例第一階段使用 PostgreSQL。

### 3.4 Infrastructure

| Technology | Purpose |
| --- | --- |
| Docker | Containerization |
| Cloud VPS | Backend Hosting |
| GitHub | Source Code Management |
| Git | Version Control |

### 3.5 Architecture Principles

- Layered Architecture。
- Separation of Concerns。
- RESTful API Design。
- Domain-oriented Business Logic。
- DTO-based Data Transfer。
- Centralized Exception Handling。
- Database Transaction Management。
- Role-based Access Control。
- Environment-based Configuration。
- Maintainable Code Structure。

## 4. System Architecture

### 4.1 Overall Architecture

採用前後端分離架構。

```text
User
|
v
Next.js Frontend
|
v
REST API
|
v
Spring Boot Backend
|
+----------+----------+
| | |
v v v
Controller Service Security
| | |
+----------+----------+
|
v
Repository
|
v
JPA / ORM
|
v
PostgreSQL
```

### 4.2 Architecture Responsibilities

| Layer | Responsibility |
| --- | --- |
| Frontend | User Interface |
| Controller | HTTP Request Handling |
| Service | Business Logic |
| Security | Authentication / Authorization |
| Repository | Data Access |
| Entity | Database Mapping |
| DTO | API Data Transfer |
| Database | Persistent Data Storage |

### 4.3 Frontend Architecture

Frontend 使用 Next.js App Router。

主要負責：

- Dashboard。
- Navigation。
- Data Tables。
- Forms。
- Search and Filter。
- Pagination。
- User Interaction。
- API Integration。
- Authentication State。

前端不得直接存取 PostgreSQL。

所有資料操作均透過 Spring Boot REST API。

### 4.4 Backend Architecture

Backend 使用 Spring Boot。

採用 Controller、Service、Repository 分層設計。

主要原則：

- Controller 僅負責 Request / Response。
- Service 負責商業邏輯。
- Repository 負責資料存取。
- DTO 作為 API 資料交換格式。
- Entity 負責資料庫映射。
- Security 負責身分驗證及存取控制。
- Global Exception Handler 統一處理例外。

### 4.5 Deployment Architecture

```text
Internet
|
v
HTTPS Access
|
+-----------+-----------+
| |
v v
Vercel Frontend Cloud VPS
| |
| v
+----------------> Spring Boot API
|
v
PostgreSQL
```

實際部署時，Frontend 與 Backend 使用 HTTPS 通訊。

PostgreSQL 不直接公開至 Internet。

## 5. System Modules

本系統第一階段規劃以下管理模組。

### 5.1 Dashboard Management

功能：

- 系統首頁。
- 使用者數量摘要。
- 部門數量摘要。
- 客戶數量摘要。
- 專案數量摘要。
- 任務狀態摘要。
- 最近活動紀錄。

Dashboard 數據必須來自實際資料，不使用虛構統計成果。

### 5.2 User Management

功能：

- 使用者列表。
- 使用者新增。
- 使用者資料修改。
- 使用者停用。
- 使用者狀態查詢。
- 使用者角色指派。
- 使用者基本資料管理。

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | User ID |
| username | VARCHAR | Login Username |
| email | VARCHAR | Email |
| password_hash | VARCHAR | Password Hash |
| full_name | VARCHAR | Display Name |
| status | VARCHAR | Account Status |
| created_at | TIMESTAMP | Created Time |
| updated_at | TIMESTAMP | Updated Time |

密碼不得以明文儲存。

### 5.3 Department Management

功能：

- 部門列表。
- 新增部門。
- 修改部門。
- 停用部門。
- 部門主管設定。
- 部門員工查詢。

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Department ID |
| department_code | VARCHAR | Department Code |
| department_name | VARCHAR | Department Name |
| description | TEXT | Description |
| status | VARCHAR | Status |
| created_at | TIMESTAMP | Created Time |
| updated_at | TIMESTAMP | Updated Time |

### 5.4 Employee Management

功能：

- 員工列表。
- 新增員工。
- 修改員工資料。
- 員工狀態管理。
- 部門關聯。
- 職稱管理。
- 員工搜尋。

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Employee ID |
| employee_no | VARCHAR | Employee Number |
| full_name | VARCHAR | Employee Name |
| email | VARCHAR | Email |
| phone | VARCHAR | Phone |
| department_id | UUID | Department ID |
| job_title | VARCHAR | Job Title |
| status | VARCHAR | Employment Status |
| created_at | TIMESTAMP | Created Time |

### 5.5 Customer Management

功能：

- 客戶列表。
- 新增客戶。
- 修改客戶資料。
- 客戶狀態管理。
- 客戶聯絡資訊。
- 客戶搜尋。
- 客戶詳細資料。

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Customer ID |
| customer_code | VARCHAR | Customer Code |
| company_name | VARCHAR | Company Name |
| contact_name | VARCHAR | Contact Person |
| email | VARCHAR | Email |
| phone | VARCHAR | Phone |
| address | TEXT | Address |
| status | VARCHAR | Status |
| created_at | TIMESTAMP | Created Time |

### 5.6 Project Management

功能：

- 專案列表。
- 建立專案。
- 修改專案。
- 指派負責人。
- 關聯客戶。
- 專案狀態管理。
- 預計開始日期。
- 預計結束日期。

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Project ID |
| project_code | VARCHAR | Project Code |
| project_name | VARCHAR | Project Name |
| customer_id | UUID | Customer ID |
| description | TEXT | Description |
| start_date | DATE | Start Date |
| end_date | DATE | End Date |
| status | VARCHAR | Project Status |
| created_at | TIMESTAMP | Created Time |

### 5.7 Task Management

功能：

- 任務列表。
- 新增任務。
- 修改任務。
- 指派任務負責人。
- 任務優先級。
- 任務狀態。
- 截止日期。
- 專案關聯。

主要欄位：

| Field | Type | Description |
| --- | --- | --- |
| id | UUID | Task ID |
| task_name | VARCHAR | Task Name |
| project_id | UUID | Project ID |
| assignee_id | UUID | Assigned Employee |
| description | TEXT | Description |
| priority | VARCHAR | Priority |
| status | VARCHAR | Task Status |
| due_date | DATE | Due Date |
| created_at | TIMESTAMP | Created Time |

### 5.8 Role & Permission Management

功能：

- 角色管理。
- 權限管理。
- 使用者角色指派。
- API 存取控制。
- 管理者權限。
- 一般使用者權限。

初期角色：

| Role | Description |
| --- | --- |
| ADMIN | 系統管理者 |
| MANAGER | 部門或專案管理者 |
| USER | 一般使用者 |

初期採用 Role-based Access Control（RBAC）。

### 5.9 Activity Log

功能：

- 記錄重要操作。
- 記錄操作使用者。
- 記錄操作時間。
- 記錄操作類型。
- 查詢操作紀錄。

不得將密碼、Token 或其他敏感資訊寫入 Log。

## 6. Business Rules

### 6.1 User Rules

- Username 必須唯一。
- Email 必須符合格式。
- 停用使用者不可登入。
- 密碼必須使用安全雜湊演算法儲存。
- 使用者只能執行授權範圍內的操作。

### 6.2 Department Rules

- Department Code 必須唯一。
- 停用部門不得接受新的員工指派。
- 已關聯員工的部門不得直接刪除。
- 部門資料變更必須保留一致性。

### 6.3 Customer Rules

- Customer Code 必須唯一。
- Email 格式必須正確。
- 停用客戶不得建立新的關聯專案。
- 已有交易或專案關聯的客戶應採用停用而非直接刪除。

### 6.4 Project Rules

- Project Code 必須唯一。
- 專案必須關聯有效客戶。
- 結束日期不得早於開始日期。
- 已完成專案不可任意恢復為進行中。
- 專案狀態必須符合定義的轉換規則。

### 6.5 Task Rules

- Task 必須關聯有效專案。
- Assignee 必須為有效員工。
- 已完成任務不可直接進入不合理的狀態。
- 任務截止日期應符合業務規則。

## 7. Database Design

### 7.1 Database

Primary Database：

PostgreSQL

### 7.2 Core Tables

第一階段規劃：

| Table | Purpose |
| --- | --- |
| users | 使用者 |
| roles | 角色 |
| permissions | 權限 |
| user_roles | 使用者角色關聯 |
| role_permissions | 角色權限關聯 |
| departments | 部門 |
| employees | 員工 |
| customers | 客戶 |
| projects | 專案 |
| tasks | 任務 |
| activity_logs | 操作紀錄 |

### 7.3 Entity Relationship

```text
users
|
+------ user_roles ------ roles
|
+------ role_permissions ------ permissions

departments
|
+------ employees
|
+------ users (optional account association)

customers
|
+------ projects
|
+------ tasks
|
+------ employees (assignee)

users
|
+------ activity_logs
```

### 7.4 Database Design Principles

- 使用 UUID 作為主要識別碼。
- 建立必要的 Primary Key。
- 建立 Foreign Key。
- 建立 Unique Constraint。
- 建立適當的 Index。
- 避免不必要的資料重複。
- 使用 Timestamp 記錄建立及更新時間。
- 使用 Migration 管理資料庫版本。
- 重要資料使用 Transaction 保持一致性。
- 依照實際查詢需求建立索引。

### 7.5 Data Integrity

必須確保：

- 關聯資料完整。
- 不允許無效 Foreign Key。
- 必要欄位不可為 NULL。
- Unique 欄位不可重複。
- 狀態欄位必須符合定義。
- 刪除資料時遵守關聯規則。

## 8. REST API Specification

### 8.1 API Base Path

```text
/api/v1
```

### 8.2 API Modules

| Module | Endpoint | Method |
| --- | --- | --- |
| Authentication | `/auth/login` | POST |
| Authentication | `/auth/logout` | POST |
| Authentication | `/auth/me` | GET |
| Users | `/users` | GET |
| Users | `/users` | POST |
| Users | `/users/{id}` | GET |
| Users | `/users/{id}` | PUT |
| Users | `/users/{id}` | DELETE |
| Departments | `/departments` | GET |
| Departments | `/departments` | POST |
| Employees | `/employees` | GET |
| Employees | `/employees` | POST |
| Customers | `/customers` | GET |
| Customers | `/customers` | POST |
| Customers | `/customers/{id}` | GET |
| Customers | `/customers/{id}` | PUT |
| Projects | `/projects` | GET |
| Projects | `/projects` | POST |
| Projects | `/projects/{id}` | GET |
| Projects | `/projects/{id}` | PUT |
| Tasks | `/tasks` | GET |
| Tasks | `/tasks` | POST |
| Tasks | `/tasks/{id}` | GET |
| Tasks | `/tasks/{id}` | PUT |
| Dashboard | `/dashboard/summary` | GET |

以上為第一階段 API 規劃，實際實作依 MVP 範圍逐步完成。

### 8.3 API Response Format

建議統一 API Response。

Success Response：

```json
{
  "success": true,
  "message": "Request completed successfully.",
  "data": {
    "id": "00000000-0000-0000-0000-000000000001",
    "name": "Demo Department"
  }
}
```

Error Response：

```json
{
  "success": false,
  "message": "Validation failed.",
  "errors": [
    {
      "field": "departmentName",
      "message": "Department name is required."
    }
  ]
}
```

以上為初步 API 契約範例，正式格式應由 Frontend 與 Backend 共同遵守。

### 8.4 Pagination

列表 API 建議支援：

- page
- size
- sort
- keyword
- status

Request Example：

```text
GET /api/v1/customers?page=0&size=20&sort=createdAt,desc
```

### 8.5 API Documentation

建議使用 OpenAPI / Swagger 文件描述：

- API Endpoint。
- HTTP Method。
- Request Parameters。
- Request Body。
- Response Schema。
- Authentication Requirements。
- Error Responses。

API 文件應與實際程式碼保持一致。

## 9. Authentication & Authorization

### 9.1 Authentication

第一階段建立基本登入功能。

功能：

- Login。
- Logout。
- Current User。
- Password Hashing。
- Account Status Validation。

密碼採用安全的 Password Hashing，不可使用明文儲存。

### 9.2 Authorization

採用 RBAC。

| Role | Access |
| --- | --- |
| ADMIN | 完整系統管理權限 |
| MANAGER | 管理授權範圍內的業務資料 |
| USER | 使用一般業務功能 |

### 9.3 Security Requirements

- 使用 Spring Security。
- 所有受保護 API 均執行授權檢查。
- 不信任前端傳入的角色資訊。
- 密碼使用 BCrypt 或其他適當的安全雜湊方式。
- 使用 HTTPS。
- 避免將 Access Token 暴露於不安全的儲存位置。
- Cookie-based Authentication 應設定 Secure、HttpOnly 及適當的 SameSite。
- 設定 CORS Allowed Origins。
- 實作登入失敗限制及適當的 Rate Limiting。
- 不公開資料庫連線資訊。
- 不將 Secret 寫入 Git Repository。
- 避免使用過度寬鬆的 API 權限設定。

### 9.4 Data Access Control

所有業務資料均應執行適當的存取控制。

例如：

- USER 不得管理其他使用者帳號。
- MANAGER 僅能操作授權管理範圍。
- ADMIN 才能執行系統管理操作。

實際資料範圍應依業務需求定義，不能只依前端隱藏按鈕實現權限控制。

## 10. Frontend UI / UX Specification

### 10.1 Design Direction

本專案採用 XK 品牌視覺方向：

- Modern Technology。
- Professional Enterprise Style。
- Clean and Minimal Layout。
- Geometric Visual Elements。
- Consistent Typography。
- Clear Information Hierarchy。

管理系統應優先考慮可用性及資訊清晰度。

### 10.2 Main Layout

```text
Enterprise Management System
|
+-- Sidebar Navigation
| |
| +-- Dashboard
| +-- Users
| +-- Departments
| +-- Employees
| +-- Customers
| +-- Projects
| +-- Tasks
| +-- Settings
|
+-- Header
| |
| +-- Page Title
| +-- Notifications
| +-- User Profile
|
+-- Main Content
|
+-- Breadcrumb
+-- Page Heading
+-- Search / Filters
+-- Data Table
+-- Pagination
```

### 10.3 Main Pages

| Page | Objective |
| --- | --- |
| `/login` | 使用者登入 |
| `/dashboard` | 管理儀表板 |
| `/users` | 使用者管理 |
| `/departments` | 部門管理 |
| `/employees` | 員工管理 |
| `/customers` | 客戶管理 |
| `/projects` | 專案管理 |
| `/tasks` | 任務管理 |
| `/settings` | 系統設定 |

### 10.4 UI Components

| Component | Responsibility |
| --- | --- |
| AdminLayout | 管理系統版面 |
| Sidebar | 側邊導覽 |
| Header | 頁面標頭 |
| Breadcrumb | 頁面路徑 |
| DataTable | 資料表格 |
| SearchInput | 搜尋 |
| FilterPanel | 條件篩選 |
| Pagination | 分頁 |
| StatusBadge | 狀態顯示 |
| ConfirmDialog | 操作確認 |
| FormDialog | 表單對話框 |
| FormField | 表單欄位 |
| LoadingState | 載入狀態 |
| EmptyState | 無資料狀態 |
| ErrorState | 錯誤狀態 |

### 10.5 Interaction States

主要操作元件應支援：

- Default。
- Hover。
- Focus。
- Active。
- Disabled。
- Loading。
- Success。
- Error。

### 10.6 Responsive Design

管理系統優先支援 Desktop 使用情境，同時確保 Tablet 及 Mobile 可正常操作。

| Breakpoint | Layout |
| --- | --- |
| Mobile | 單欄及可收合側邊選單 |
| Tablet | 彈性版面 |
| Desktop | 完整 Sidebar |
| Large Desktop | 多欄管理介面 |

## 11. Project Directory Structure

建議 Repository 位置：

```text
projects/
└── enterprise-management-system/
```

若採用前後端分離及獨立部署，建議實際程式碼位置如下：

```text
frontend/
└── enterprise-management/
├── public/
├── src/
│ ├── app/
│ │ ├── login/
│ │ ├── dashboard/
│ │ ├── users/
│ │ ├── departments/
│ │ ├── employees/
│ │ ├── customers/
│ │ ├── projects/
│ │ ├── tasks/
│ │ └── settings/
│ │
│ ├── components/
│ │ ├── layout/
│ │ ├── dashboard/
│ │ ├── users/
│ │ ├── customers/
│ │ ├── projects/
│ │ └── ui/
│ │
│ ├── services/
│ ├── hooks/
│ ├── lib/
│ ├── types/
│ └── config/
│
├── .env.example
├── package.json
└── README.md

backend/
└── enterprise-management/
├── src/
│ ├── main/
│ │ ├── java/
│ │ │ └── com/
│ │ │ └── xk/
│ │ │ └── enterprise/
│ │ │ ├── config/
│ │ │ ├── common/
│ │ │ │ ├── exception/
│ │ │ │ ├── response/
│ │ │ │ └── util/
│ │ │ ├── security/
│ │ │ ├── auth/
│ │ │ ├── user/
│ │ │ ├── department/
│ │ │ ├── employee/
│ │ │ ├── customer/
│ │ │ ├── project/
│ │ │ ├── task/
│ │ │ └── dashboard/
│ │ │
│ │ └── resources/
│ │ ├── application.yml
│ │ ├── application-dev.yml
│ │ └── db/
│ │ └── migration/
│ │
│ └── test/
│
├── Dockerfile
├── pom.xml
└── README.md

infrastructure/
└── enterprise-management/
├── docker-compose.yml
└── README.md
```

上述為目標架構，實際目錄及程式碼應隨開發逐步建立，不代表目前已存在。

## 12. Development Milestones

採用 MVP First 開發方式。

### Milestone 1 — Backend Project Initialization

工作內容：

- 建立 Spring Boot 專案。
- 設定 Java。
- 設定 Maven。
- 設定 Spring Web。
- 設定 Spring Data JPA。
- 設定 PostgreSQL。
- 設定 Bean Validation。
- 建立基本分層架構。
- 設定 Flyway。

驗收：

- Spring Boot 正常啟動。
- PostgreSQL 正常連線。
- API 可以正常回應。
- Flyway Migration 正常執行。

### Milestone 2 — Database Design

工作內容：

- 建立資料庫 Schema。
- 建立 Users。
- 建立 Roles。
- 建立 Departments。
- 建立 Employees。
- 建立 Customers。
- 建立 Projects。
- 建立 Tasks。
- 建立 Foreign Keys。
- 建立必要 Index。

驗收：

- Database Schema 建立完成。
- Migration 正常執行。
- 資料關聯正確。
- 基本 CRUD 正常。

### Milestone 3 — Authentication & Authorization

工作內容：

- Spring Security。
- Login API。
- Logout API。
- Password Hashing。
- Role Management。
- Access Control。

驗收：

- 使用者可以登入。
- 停用帳號無法登入。
- 未授權使用者無法存取受保護 API。
- 角色權限符合規格。

### Milestone 4 — Core Business Modules

工作內容：

- User Management。
- Department Management。
- Employee Management。
- Customer Management。
- Project Management。
- Task Management。

驗收：

- CRUD 正常。
- Request Validation 正常。
- Business Rules 正常。
- Database Transaction 正常。

### Milestone 5 — Frontend Development

工作內容：

- Next.js 專案建立。
- Dashboard Layout。
- Sidebar。
- Header。
- DataTable。
- Forms。
- Search。
- Pagination。
- API Integration。

驗收：

- 前端可正常連線 Backend。
- 主要管理頁面正常。
- CRUD 操作正常。
- Loading / Error / Empty State 正常。

### Milestone 6 — Dashboard & Reporting

工作內容：

- Dashboard Summary API。
- 統計卡片。
- 最近活動。
- 專案狀態摘要。
- 任務狀態摘要。

驗收：

- 統計資料來自實際資料庫。
- 查詢結果正確。
- 不使用虛構統計資料。

### Milestone 7 — Docker & Deployment

工作內容：

- Backend Dockerfile。
- PostgreSQL Container。
- Docker Compose。
- Environment Variables。
- Cloud VPS Deployment。
- HTTPS Configuration。

驗收：

- Docker Build 成功。
- Backend 正常啟動。
- Database 正常連線。
- Production API 正常運作。

### Milestone 8 — Testing & Documentation

工作內容：

- Unit Testing。
- Integration Testing。
- API Testing。
- Frontend Testing。
- Security Testing。
- API Documentation。
- README 更新。

驗收：

- 核心功能測試完成。
- API 文件與實際實作一致。
- Build 成功。
- 主要功能正常。

## 13. Development Commands

### 13.1 Create Spring Boot Project

使用 Spring Initializr 建立專案：

https://start.spring.io/

建議設定：

| Setting | Value |
| --- | --- |
| Project | Maven |
| Language | Java |
| Packaging | Jar |
| Java | 依目前 Spring Boot 相容版本選擇 |
| Group | com.xk |
| Artifact | enterprise-management |
| Name | enterprise-management |
| Package | com.xk.enterprise |

Dependencies：

- Spring Web。
- Spring Data JPA。
- Spring Security。
- Validation。
- PostgreSQL Driver。
- Flyway Migration。
- Spring Boot Actuator。

### 13.2 Run Backend

進入 Backend 專案：

```bash
cd backend/enterprise-management
```

使用 Maven 啟動：

```bash
./mvnw spring-boot:run
```

Windows：

```bash
mvnw.cmd spring-boot:run
```

### 13.3 Build Backend

```bash
./mvnw clean package
```

### 13.4 Run Tests

```bash
./mvnw test
```

### 13.5 Create Frontend

從 Repository Root 執行：

```bash
npx create-next-app@latest frontend/enterprise-management
```

建議選擇：

- TypeScript：Yes
- ESLint：Yes
- Tailwind CSS：Yes
- src/ directory：Yes
- App Router：Yes
- Import alias：`@/*`

### 13.6 Install Frontend Dependencies

```bash
cd frontend/enterprise-management

npm install

npm install lucide-react
```

### 13.7 Initialize shadcn/ui

```bash
npx shadcn@latest init
```

### 13.8 Run Frontend

```bash
npm run dev
```

預設網址：

```text
http://localhost:3000
```

### 13.9 Frontend Production Build

```bash
npm run build
```

### 13.10 Frontend Code Quality

```bash
npx eslint .
npx tsc --noEmit
```

## 14. Environment Variables

### 14.1 Backend Configuration

Backend 使用環境變數管理資料庫及安全設定。

application.yml 範例：

```yaml
spring:
  application:
    name: enterprise-management

  datasource:
    url: ${DB_URL}
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}

  jpa:
    hibernate:
      ddl-auto: validate
    open-in-view: false

  flyway:
    enabled: true

server:
  port: ${SERVER_PORT:8080}
```

環境變數範例：

```env
DB_URL=jdbc:postgresql://localhost:5432/xk_enterprise
DB_USERNAME=xk_app
DB_PASSWORD=change_me
SERVER_PORT=8080
```

以上僅供本機開發參考，正式環境應使用安全的 Secret Management。

正式環境不可直接使用範例密碼。

### 14.2 Frontend Configuration

`.env.example`

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080/api/v1
```

正式環境依實際 API 網域設定。

注意：

- `.env.local` 不得提交 Git。
- 不得在 `NEXT_PUBLIC_` 變數中存放 Secret。
- Database Credentials 必須留在 Backend。
- 正式環境使用 HTTPS。
- API 網址應依部署環境管理。

## 15. Docker & Infrastructure

### 15.1 Container Architecture

```text
Docker Environment
|
+-- Spring Boot API
| |
| +-- Java Application
|
+-- PostgreSQL
|
+-- Persistent Volume
```

### 15.2 Docker Requirements

- Backend 使用 Docker Image。
- PostgreSQL 使用獨立 Container。
- Database 使用 Persistent Volume。
- Environment Variables 外部化。
- 不將密碼寫入 Docker Image。
- 設定 Health Check。
- 正式環境限制 Database Network Access。

### 15.3 Deployment Strategy

初期採用：

- Frontend：Vercel。
- Backend：Cloud VPS。
- Database：Cloud VPS 上的 PostgreSQL。
- Container：Docker。
- Source Code：GitHub。

初期不導入不必要的 Kubernetes 或微服務架構。

以一人可維護的單體式 Spring Boot Application 為主。

## 16. Testing Strategy

### 16.1 Backend Testing

| Test | Purpose |
| --- | --- |
| Unit Test | 測試 Service Business Logic |
| Repository Test | 測試資料存取 |
| Controller Test | 測試 API |
| Integration Test | 測試系統整合 |
| Security Test | 測試權限控制 |

建議工具：

- JUnit 5。
- Mockito。
- Spring Boot Test。
- Spring Security Test。
- Testcontainers（視測試環境需求）。

### 16.2 Frontend Testing

測試項目：

- Navigation。
- Dashboard。
- DataTable。
- Search。
- Pagination。
- Create Form。
- Update Form。
- Delete Confirmation。
- API Integration。
- Error Handling。

### 16.3 Functional Testing

| Feature | Test |
| --- | --- |
| Login | 登入及錯誤密碼 |
| Users | 使用者 CRUD |
| Departments | 部門 CRUD |
| Employees | 員工 CRUD |
| Customers | 客戶 CRUD |
| Projects | 專案 CRUD |
| Tasks | 任務 CRUD |
| Permissions | 角色權限 |
| Dashboard | 統計資料 |
| API | Request / Response |

### 16.4 Security Testing

確認：

- 未登入無法存取受保護 API。
- 未授權使用者無法執行管理操作。
- 輸入資料有適當驗證。
- 密碼不以明文儲存。
- SQL Injection 防護。
- CORS 設定正確。
- 不暴露 Secret。
- 不洩漏敏感資訊。
- 不存在不必要的公開 API。

## 17. Security & Privacy

企業管理系統涉及員工、客戶及企業營運資料，因此必須重視安全及隱私。

基本要求：

- 使用 HTTPS。
- 採用 Spring Security。
- 實作 RBAC。
- 密碼安全雜湊。
- 後端驗證所有輸入資料。
- 防止 SQL Injection。
- 限制 API 存取權限。
- 設定適當 CORS。
- 使用環境變數管理 Secret。
- 不公開資料庫服務。
- 記錄重要操作。
- 不記錄密碼及 Token。
- 定期備份 PostgreSQL。
- 定義資料保存及刪除政策。
- 正式部署前執行安全檢查。

若未來處理真實企業個資，應依實際營運方式及適用法規制定資料處理政策。

## 18. Estimated Development Effort

本專案預估開發工時：

80–120 Hours

| Milestone | Estimated Hours |
| --- | --- |
| Project Initialization | 5–8 |
| Database Design | 8–12 |
| Authentication & Authorization | 10–15 |
| Core Backend Modules | 20–28 |
| Frontend Development | 15–22 |
| Dashboard | 5–8 |
| Docker & Deployment | 5–8 |
| Testing & Documentation | 12–19 |
| Total | 80–120 |

以上為初步估算。

實際開發時間會依照：

- 權限複雜度。
- 資料模型數量。
- UI 設計程度。
- API 整合範圍。
- 測試深度。
- 部署環境。

進行調整。

此估算不包含完整 ERP、會計、薪資及進階報表系統。

## 19. Acceptance Criteria

### 19.1 Backend

- Spring Boot 專案建立完成。
- Maven Build 成功。
- PostgreSQL 連線正常。
- Flyway Migration 正常。
- REST API 正常。
- Controller / Service / Repository 分層完成。
- Global Exception Handling 完成。

### 19.2 Database

- 核心資料表建立完成。
- Primary Key 正常。
- Foreign Key 正常。
- Unique Constraint 正常。
- Index 設定完成。
- Migration 可重複部署。

### 19.3 Authentication

- Login 正常。
- Logout 正常。
- Password Hashing 完成。
- Role Management 完成。
- API Authorization 正常。

### 19.4 Business Modules

- User Management。
- Department Management。
- Employee Management。
- Customer Management。
- Project Management。
- Task Management。

### 19.5 Frontend

- Next.js 專案建立完成。
- Dashboard 完成。
- Sidebar 完成。
- Header 完成。
- DataTable 完成。
- CRUD Forms 完成。
- API Integration 完成。
- Responsive Layout 完成。

### 19.6 Deployment

- Docker Build 成功。
- Backend 正常啟動。
- PostgreSQL 正常運作。
- Cloud VPS 部署完成。
- HTTPS 正常。
- Environment Variables 設定完成。

以上為目標驗收項目，不代表目前已完成。

## 20. Future Enhancements

第一階段完成後，再依照實際商業需求擴充。

### Phase 2 — Advanced Management

- Advanced Reporting。
- Excel Export。
- Advanced Search。
- Notification Center。
- Approval Workflow。
- File Management。

### Phase 3 — Enterprise Integration

- External API Integration。
- Third-party System Integration。
- ERP Integration。
- CRM Integration。
- Webhook。
- Scheduled Jobs。

### Phase 4 — AI Integration

- AI Business Assistant。
- Enterprise Knowledge Base。
- RAG Integration。
- AI Report Generation。
- AI Workflow Automation。
- Spring AI Integration。

### Phase 5 — SaaS Transformation

- Organization Management。
- Multi-tenant Architecture。
- Subscription Management。
- Usage Limits。
- Payment Integration。
- Tenant Data Isolation。

未來若發展為 SaaS，應重新評估 Tenant Isolation、資料安全及訂閱管理架構，不應直接將單一企業版本視為已具備多租戶能力。

## 21. Commercial Service Mapping

本案例對應 XK 商業服務：

### R02 — Java Enterprise Solutions

可展示的技術服務：

- Java / Spring Boot Development。
- Enterprise Backend Development。
- REST API Development。
- Database Integration。
- Custom Management Systems。
- Legacy System Refactoring。

### R03 — System Architecture & Integration

可展示的技術服務：

- System Architecture。
- Database Architecture。
- API Design。
- Enterprise System Integration。
- Backend System Planning。
- Business Process Analysis。

### R05 — Maintenance Services

可延伸的服務：

- Backend Maintenance。
- API Monitoring。
- Database Maintenance。
- System Troubleshooting。
- Cloud Deployment Support。

### Potential Commercial Pricing

沿用 XK 初期定價策略：

| Service | Initial Price |
| --- | --- |
| Java API Module | NT$30,000–80,000 |
| Java Backend Module | NT$50,000–150,000 |
| System Architecture | NT$30,000–80,000 |
| Backend Maintenance | NT$5,000–15,000 / Month |

實際報價依需求分析、開發工時、系統複雜度及風險調整。

## 22. Portfolio Presentation Strategy

本案例完成後，應整理成 XK 官方網站 Portfolio 展示內容。

### 22.1 Project Information

| Item | Value |
| --- | --- |
| Project Name | XK Enterprise Management System |
| Category | Enterprise Application |
| Project Type | Demonstration Project |
| Frontend | Next.js / React / TypeScript |
| Backend | Java / Spring Boot |
| Database | PostgreSQL |
| Infrastructure | Docker / Cloud VPS |

### 22.2 Portfolio Screenshots

建議製作以下展示畫面：

- Dashboard Overview。
- User Management。
- Department Management。
- Employee Management。
- Customer Management。
- Project Management。
- Task Management。
- API Documentation。

所有截圖應來自實際完成的系統。

### 22.3 Portfolio Description

建議英文展示文案：

XK Enterprise Management System

A demonstration enterprise management application built with Next.js, Java, Spring Boot, and PostgreSQL.

Designed to showcase enterprise backend architecture, RESTful API development, database design, user management, and role-based access control.

The project demonstrates XK's capabilities in developing maintainable and scalable business applications.

繁體中文展示文案：

XK Enterprise Management System 是 Xplore Kaleidoscope 自行規劃及開發的企業管理系統展示案例。

本系統採用 Next.js、Java、Spring Boot 及 PostgreSQL，展示企業後端架構、RESTful API、資料庫設計、使用者管理及角色權限控制等技術能力。

透過實際系統開發，呈現 XK 在 Java 企業系統及客製化商業應用開發方面的技術能力。

## 23. Project Development Priorities

考量 XK 為與正職並行的一人經營，應避免一次開發過多企業功能。

建議依照以下順序執行：

| Priority | Module | Importance |
| --- | --- | --- |
| P0 | Project Initialization | 必要 |
| P0 | Database Design | 必要 |
| P0 | Authentication | 必要 |
| P0 | User Management | 必要 |
| P1 | Department Management | 高 |
| P1 | Employee Management | 高 |
| P1 | Customer Management | 高 |
| P1 | Project Management | 高 |
| P1 | Task Management | 高 |
| P2 | Dashboard | 中 |
| P2 | Activity Log | 中 |
| P3 | Advanced Reporting | 後續 |
| P3 | AI Integration | 後續 |

第一階段應先完成一個功能完整、可以實際操作及展示的核心系統。

不需要在第一版開發完整 ERP。

## 24. Conclusion

XK Enterprise Management System 是 Xplore Kaleidoscope Week 03 的第二個核心展示案例。

本專案透過 Next.js、React、TypeScript、Java、Spring Boot 及 PostgreSQL，建立具備企業管理功能的 Web Application。

透過本案例，展示 XK 在以下領域的技術能力：

- Java Enterprise Development。
- Spring Boot Application Architecture。
- RESTful API Design。
- PostgreSQL Database Design。
- Authentication & Authorization。
- Enterprise Business Logic。
- Frontend / Backend Integration。
- Docker Deployment。

本案例同時作為 XK Java Enterprise Solutions 商業服務的展示基礎，協助潛在客戶了解 XK 能夠提供的企業系統規劃及開發服務。

開發過程以 MVP First、Maintainability、Security、Scalability 及 Business Value 為主要原則。

Xplore Kaleidoscope (XK)

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
