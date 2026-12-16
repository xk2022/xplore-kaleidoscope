# Week 04 — Website & Java System Portfolio Development

> **狀態：已封存**｜僅供溯源，不作現行規範。

Case 02 保留通用 Java 企業系統方案，第一個展示案例採用 Rotaract。兩年度版本合為同一案例，驗收證據見 [Case 02](03_case-02-java-enterprise-system.md)。 [2026-11-19 決議](../../../doc/decisions/2026-11-19.md)。

> **Xplore Kaleidoscope (XK)**  
> Explore Possibilities. Create Digital Value.

---

## 1. Week 03 專案概述

### 1.1 專案名稱

Website & Java System Portfolio Development

### 1.2 專案目標

Week 03 的主要目標是建立 Xplore Kaleidoscope 的第一批技術作品展示案例（Portfolio Projects）。

透過實際開發三個具有商業應用價值的展示系統，呈現 XK 在以下領域的技術能力：

- Website Development
- Next.js Frontend Development
- Java / Spring Boot Enterprise Development
- RESTful API Development
- Database Design
- System Architecture
- API Integration
- Enterprise Application Development

這些展示案例將整合至 XK 官方網站的 Portfolio 頁面，作為後續客戶開發、商業提案及技術能力展示的重要工具。

### 1.3 本週核心成果

本週預計完成三個展示案例：

| No. | Project                             | Technology                      | Objective            |
| --- | ----------------------------------- | ------------------------------- | -------------------- |
| 01  | Corporate Business Website          | Next.js / React / TypeScript    | 展示企業網站開發能力 |
| 02  | Java Enterprise Management System   | Java / Spring Boot / PostgreSQL | 展示企業系統開發能力 |
| 03  | Enterprise API Integration Platform | Java / Spring Boot / PostgreSQL | 展示企業系統整合能力 |

**本週目標：完成 3 個可展示的技術案例。**

---

## 2. Week 03 執行目標

### 2.1 技術目標

1. 建立 Next.js 企業網站展示專案。
2. 建立 Java Spring Boot 企業管理系統。
3. 建立 Enterprise API Integration Demo。
4. 完成前後端 API 整合。
5. 建立 PostgreSQL 資料庫結構。
6. 建立系統架構文件。
7. 使用 Docker 管理需要容器化的服務。
8. 建立可供展示及測試的執行環境。

### 2.2 商業目標

透過三個展示案例，讓潛在客戶能夠清楚了解 XK 提供的服務。

| 商業服務                              | 對應展示案例                        |
| ------------------------------------- | ----------------------------------- |
| R01 Website Development               | Corporate Business Website          |
| R02 Java Enterprise Solutions         | Java Enterprise Management System   |
| R03 System Architecture & Integration | Enterprise API Integration Platform |

### 2.3 品牌目標

建立 XK 的技術可信度與專業形象。

所有展示案例應遵循既有品牌方向：

- Geometric Kaleidoscope
- XK Brand Identity
- Modern Technology Design
- Professional Enterprise Visual
- International Business Style

展示內容使用一致的品牌名稱：

**Xplore Kaleidoscope (XK)**

---

## 3. 三個展示案例

### 3.1 Case 01 — Corporate Business Website

**Project Name:** XK Corporate Website Showcase

**Project Category:** Website Development

**Project Objective:**

建立一個現代化企業形象網站，展示 XK 使用 Next.js 建置企業網站及 Web Application 的能力。

**主要功能：**

- Corporate Homepage
- Company Profile
- Services Introduction
- Portfolio Showcase
- Contact Form
- Responsive Navigation
- SEO Optimization
- Responsive Layout
- Multilingual Architecture Preparation

**Technology Stack:**

| Category             | Technology   |
| -------------------- | ------------ |
| Framework            | Next.js      |
| Frontend             | React        |
| Programming Language | TypeScript   |
| Styling              | Tailwind CSS |
| UI Components        | shadcn/ui    |
| Icons                | Lucide       |
| Deployment           | Vercel       |

**展示重點：**

- 現代化企業網站設計
- Responsive Web Design
- Component-based Architecture
- SEO 基礎建置
- Next.js App Router
- 前端效能及使用者體驗

**Expected Deliverables:**

- 可瀏覽的企業網站 Demo
- Desktop / Mobile 畫面
- 網站功能展示
- 技術架構說明
- GitHub Source Code

詳細規格：

`case-01-corporate-website.md`

---

### 3.2 Case 02 — Java Enterprise Management System

**Project Name:** XK Enterprise Management System

**Project Category:** Java Enterprise Solutions

**Project Objective:**

建立一套企業管理系統展示平台，以 Customer Management、Product Management 及 Order Management 為核心，呈現 Java Spring Boot 企業系統開發能力。

**主要功能：**

#### Dashboard

- Overview Dashboard
- Customer Statistics
- Product Statistics
- Order Statistics

#### Customer Management

- Customer List
- Customer Details
- Create Customer
- Update Customer
- Delete Customer
- Customer Search

#### Product Management

- Product List
- Product Details
- Create Product
- Update Product
- Delete Product

#### Order Management

- Order List
- Order Details
- Create Order
- Update Order Status
- Order Search

#### Backend API

- RESTful API
- Request Validation
- Exception Handling
- Service Layer
- Repository Layer
- Database Integration
- OpenAPI Documentation

**Technology Stack:**

| Category             | Technology        |
| -------------------- | ----------------- |
| Backend              | Java              |
| Framework            | Spring Boot       |
| Frontend             | Next.js           |
| Programming Language | TypeScript        |
| Database             | PostgreSQL        |
| ORM                  | Spring Data JPA   |
| API                  | RESTful API       |
| Documentation        | OpenAPI / Swagger |
| Infrastructure       | Docker            |

**展示重點：**

- Java Enterprise Application
- Spring Boot Architecture
- Layered Architecture
- RESTful API Design
- Database Relationship Design
- Business Logic Implementation
- Frontend / Backend Integration

**Expected Deliverables:**

- Java Spring Boot Backend
- Next.js Management Dashboard
- PostgreSQL Database
- REST API Documentation
- System Architecture Diagram
- GitHub Source Code

詳細規格：

`case-02-java-enterprise-system.md`

---

### 3.3 Case 03 — Enterprise API Integration Platform

**Project Name:** XK Enterprise Integration Hub

**Project Category:** System Architecture & Integration

**Project Objective:**

建立一個企業 API 整合展示平台，模擬 ERP、CRM 與外部系統之間的資料交換流程。

透過此案例展示 XK 在企業系統整合、API Integration、資料轉換及後端系統架構方面的能力。

**主要功能：**

#### Integration Dashboard

- Integration Overview
- Integration Status
- Request Statistics
- Error Statistics

#### API Integration

- External API Configuration
- API Request / Response
- HTTP Client Integration
- Webhook Receiver
- Integration Job Management

#### Data Processing

- Data Transformation
- Data Validation
- Data Mapping
- Integration Result Processing

#### Monitoring

- API Request Logging
- Integration Status Monitoring
- Error Handling
- Retry Mechanism

**Technology Stack:**

| Category       | Technology            |
| -------------- | --------------------- |
| Frontend       | Next.js               |
| Backend        | Java                  |
| Framework      | Spring Boot           |
| Database       | PostgreSQL            |
| API            | RESTful API           |
| Integration    | HTTP Client / Webhook |
| Infrastructure | Docker                |

**展示重點：**

- Enterprise System Integration
- API Integration Architecture
- Webhook Implementation
- Data Transformation
- Integration Error Handling
- Retry Mechanism
- API Logging and Monitoring

**Expected Deliverables:**

- Integration Dashboard
- Spring Boot Integration API
- PostgreSQL Database
- API Integration Demo
- System Architecture Diagram
- GitHub Source Code

詳細規格：

`case-03-api-integration-platform.md`

---

## 4. GitHub Repository Structure

Week 03 方案與展示規劃文件存放於：

`xplore-kaleidoscope`

預計建立以下目錄：

```text
xplore-kaleidoscope/
│
├── README.md
│
├── doc/
│   └── 01_business-plan/
│       ├── week-01/
│       ├── week-02/
│       └── week-03/
│           ├── README.md
│           ├── portfolio-strategy.md
│           ├── case-01-corporate-website.md
│           ├── case-02-java-enterprise-system.md
│           ├── case-03-api-integration-platform.md
│           ├── portfolio-content.md
│           ├── technical-architecture.md
│           └── development-roadmap.md
│
├── frontend/
│   ├── website/
│   ├── corporate-website-demo/
│   └── enterprise-dashboard/
│
├── backend/
│   ├── enterprise-management/
│   └── integration-hub/
│
├── infrastructure/
│
├── assets/
│
└── README.md
```

**注意：**

以上為目標目錄規劃，不代表所有目錄或程式碼已經建立。

實際開發時應依照各專案的完成進度逐步建立目錄。

### 4.1 Frontend Projects

| Directory                                                 | Description                |
| --------------------------------------------------------- | -------------------------- |
| [xk2022/xk-website](https://github.com/xk2022/xk-website) | XK 官方網站（獨立儲存庫）  |
| frontend/corporate-website-demo/                          | Case 01 展示網站           |
| frontend/enterprise-dashboard/                            | Case 02 / Case 03 管理介面 |

### 4.2 Backend Projects

| Directory                      | Description                      |
| ------------------------------ | -------------------------------- |
| backend/enterprise-management/ | Case 02 Java 企業管理系統        |
| backend/integration-hub/       | Case 03 API Integration Platform |

---

## 5. Technical Architecture

### 5.1 Frontend Architecture

統一使用既有技術堆疊：

- Next.js
- React
- TypeScript
- Tailwind CSS
- shadcn/ui
- Lucide Icons

主要負責：

- User Interface
- Responsive Layout
- Dashboard
- Data Presentation
- API Communication
- Form Validation

### 5.2 Backend Architecture

統一使用：

- Java
- Spring Boot
- Spring Data JPA
- RESTful API

主要負責：

- Business Logic
- API Endpoints
- Data Processing
- Validation
- Exception Handling
- Database Access

### 5.3 Database Architecture

主要資料庫：

PostgreSQL

Case 02 預計使用：

- customers
- products
- orders
- order_items

Case 03 預計使用：

- integration_configs
- integration_jobs
- integration_logs
- webhook_events

實際 Schema 以各案例的資料庫設計文件為準。

### 5.4 Infrastructure

使用既有基礎架構：

- GitHub：Source Code Management
- Docker：Containerization
- Cloud VPS：Backend Deployment
- Vercel：Frontend Deployment
- PostgreSQL：Database

不在本階段引入不必要的複雜基礎架構。

---

## 6. Development Schedule

本週預計投入約 42 小時。

| Day       | Tasks                                | Estimated Hours |
| --------- | ------------------------------------ | --------------: |
| Day 1     | Portfolio Planning & Architecture    |               6 |
| Day 2     | Case 01 Corporate Website            |               8 |
| Day 3     | Case 02 Java Enterprise System       |              10 |
| Day 4     | Case 03 API Integration Platform     |              10 |
| Day 5     | Integration, Testing & Documentation |               8 |
| **Total** |                                      |          **42** |

以上為工作順序，交期依創辦人正職之外可投入的工時及開發複雜度確認。

### Day 1 — Planning

- 確認三個案例的功能範圍。
- 完成技術架構。
- 建立 GitHub 文件。
- 規劃開發順序。

### Day 2 — Corporate Website

- 建立展示網站。
- 建立主要頁面。
- 建立 Responsive Layout。
- 完成主要展示內容。

### Day 3 — Java Enterprise System

- 建立 Spring Boot 專案。
- 建立 PostgreSQL Schema。
- 建立 Customer API。
- 建立 Product API。
- 建立 Order API。
- 建立管理介面。

### Day 4 — API Integration Platform

- 建立 Spring Boot Integration Service。
- 建立 API Configuration。
- 建立 Webhook Endpoint。
- 建立 Integration Job。
- 建立 Logging。
- 建立 Retry Mechanism。
- 建立 Integration Dashboard。

### Day 5 — Integration & Delivery

- 完成前後端整合。
- 執行功能測試。
- 修正主要問題。
- 整理操作畫面。
- 更新 GitHub README。
- 準備 Portfolio 展示內容。

---

## 7. Development Principles

### 7.1 Solo Founder Development

XK 初期採與正職並行的一人經營模式。

開發時遵循：

1. 優先完成可展示的核心功能。
2. 避免不必要的技術複雜度。
3. 採用模組化及可維護架構。
4. 避免過度設計。
5. 優先使用已確認的技術堆疊。
6. 先完成 MVP，再逐步擴充。

### 7.2 Code Quality

所有專案應遵循：

- Consistent Naming Convention
- Modular Architecture
- Separation of Concerns
- Reusable Components
- API Documentation
- Error Handling
- Environment Configuration
- Git Version Control

### 7.3 Security

基本安全要求：

- 不將 API Keys 提交至 GitHub。
- 使用 Environment Variables。
- 驗證 API Request。
- 限制不必要的外部 API 存取。
- 避免公開資料庫連線資訊。
- 不在 Log 中記錄密碼、Token 或敏感個人資料。
- Demo 不使用真實客戶或敏感企業資料。

### 7.4 Demo Data

三個案例初期使用自行建立的虛擬展示資料。

所有案例均應明確標示為：

**Concept Project / Demonstration Project**

不可將虛構資料描述為真實客戶成果或實際營運績效。

---

## 8. Portfolio Website Integration

三個案例完成後，將整合至 XK 官方網站：

[xk2022/xk-website](https://github.com/xk2022/xk-website)

Portfolio 頁面：

`/portfolio/`

### 8.1 Portfolio Overview

展示三個案例：

| Project                         | Category                          |
| ------------------------------- | --------------------------------- |
| XK Corporate Website Showcase   | Website Development               |
| XK Enterprise Management System | Java Enterprise Solutions         |
| XK Enterprise Integration Hub   | System Architecture & Integration |

### 8.2 Portfolio Detail Page

每個案例應包含：

1. Project Overview
2. Business Challenge
3. Proposed Solution
4. Key Features
5. Technology Stack
6. System Architecture
7. Screenshots
8. Demo Information
9. Contact CTA

### 8.3 Business CTA

每個案例頁面應加入聯繫按鈕。

建議文案：

**Have a Similar Project in Mind?**

讓我們一起討論如何透過網站、Java 系統及 AI 技術，協助企業創造數位價值。

CTA：

**Contact XK**

---

## 9. Week 03 KPI

### 9.1 Development KPI

| Item                    |            Target |
| ----------------------- | ----------------: |
| Portfolio Projects      |                 3 |
| Technical Documentation |       8 Documents |
| Corporate Website Demo  |                 1 |
| Java Enterprise Demo    |                 1 |
| API Integration Demo    |                 1 |
| Architecture Diagrams   |                 3 |
| Portfolio Screenshots   | 每個案例至少 3 張 |
| GitHub Source Code      |          3 個案例 |

### 9.2 Quality KPI

| Item                | Target               |
| ------------------- | -------------------- |
| Application Startup | 三個案例均可啟動     |
| Core Features       | 核心展示流程可操作   |
| API Integration     | 主要 API 正常運作    |
| Database            | PostgreSQL 正常連線  |
| Responsive Design   | Case 01 支援主要裝置 |
| Documentation       | 開發及操作說明完整   |
| GitHub              | 程式碼及文件完成提交 |

上述 KPI 為本週驗收目標，不代表已經完成。

---

## 10. Week 03 Deliverables Checklist

### Documentation

- [ ] README.md
- [ ] portfolio-strategy.md
- [ ] case-01-corporate-website.md
- [ ] case-02-java-enterprise-system.md
- [ ] case-03-api-integration-platform.md
- [ ] portfolio-content.md
- [ ] technical-architecture.md
- [ ] development-roadmap.md

### Case 01 — Corporate Website

- [ ] Next.js Project
- [ ] Homepage
- [ ] Navigation
- [ ] Responsive Layout
- [ ] Portfolio Section
- [ ] Contact Section
- [ ] SEO Metadata
- [ ] Screenshots

### Case 02 — Java Enterprise System

- [ ] Spring Boot Project
- [ ] PostgreSQL Database
- [ ] Customer Management API
- [ ] Product Management API
- [ ] Order Management API
- [ ] Dashboard
- [ ] CRUD Operations
- [ ] API Documentation
- [ ] Screenshots

### Case 03 — API Integration Platform

- [ ] Spring Boot Integration Service
- [ ] API Configuration
- [ ] Webhook Endpoint
- [ ] Integration Job
- [ ] Request / Response Logging
- [ ] Error Handling
- [ ] Retry Mechanism
- [ ] Integration Dashboard
- [ ] Screenshots

### Final Delivery

- [ ] Three Projects Can Run
- [ ] Core Features Tested
- [ ] Architecture Documentation Completed
- [ ] Portfolio Content Completed
- [ ] Official Website Portfolio Updated
- [ ] GitHub Source Code Committed
- [ ] Project README Updated

---

## 11. Week 04 Preparation

Week 03 完成後，進入：

**Week 04 — Customer Acquisition & Lead Generation**

主要工作：

1. 建立潛在客戶名單。
2. 研究台灣中小企業及專業服務公司。
3. 建立 LinkedIn 開發策略。
4. 建立 Facebook 商業社群開發策略。
5. 準備企業開發信件。
6. 使用 Portfolio 案例進行客戶溝通。
7. 安排 Discovery Meetings。
8. 建立 Lead Tracking 流程。

Week 03 的三個展示案例將成為 Week 04 客戶開發的重要素材。

---

## 12. Project Success Criteria

Week 03 的完成標準不是單純建立三個 GitHub Repository 或完成程式碼。

真正的完成標準是：

1. 三個案例均有明確的商業應用情境。
2. 三個案例均有可閱讀的技術文件。
3. 三個案例均有實際可展示的系統畫面。
4. 主要功能可以實際操作。
5. 技術架構及使用技術清楚。
6. 案例能整合至 XK 官方網站 Portfolio。
7. 潛在客戶可以透過案例理解 XK 的服務能力。

---

## 13. Conclusion

Week 03 是 Xplore Kaleidoscope 從品牌及商業規劃走向實際技術交付的重要階段。

透過三個展示案例，建立 XK 在網站開發、Java 企業系統及企業 API 整合方面的技術可信度。

這些作品除了作為技術展示，也將成為未來客戶開發、商業提案及服務銷售的重要資產。

初期以技術服務創造現金流，中期將 AI 服務標準化，長期發展自有 AI SaaS 產品。

所有開發工作均應以一人公司可持續經營為前提，優先完成具有實際展示價值及商業轉換能力的成果。

---

**Xplore Kaleidoscope (XK)**

_Building Digital Solutions with Web, Java & AI._

**Explore Possibilities. Create Digital Value.**
