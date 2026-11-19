Technical Architecture Overview
Xplore Kaleidoscope 整體技術架構總覽
Project: Xplore Kaleidoscope
Abbreviation: XK
Repository: xplore-kaleidoscope
Document: Technical Architecture Overview
Version: 1.0
Status: Architecture Planning
Language: Traditional Chinese
Last Updated: 2026-11-19

1. 文件目的

本文件定義 Xplore Kaleidoscope 的整體技術架構，作為未來官方網站、企業系統、AI 應用及 AI SaaS 產品的共同技術基礎。

本文件整合以下技術規劃：

Next.js Frontend Architecture
Spring Boot Backend Architecture
AI Integration Architecture
Database Architecture
System Integration Architecture
Infrastructure & Deployment Architecture
GitHub Development Workflow

主要目的：

建立統一的技術架構。
明確區分 Frontend、Backend、AI 及 Infrastructure 職責。
定義系統之間的整合方式。
建立可持續擴充的專案結構。
降低未來系統整合及維護成本。
提供 Codex 可遵循的開發依據。
支援未來 XK AI Business Assistant SaaS 產品。

本文件為整體架構基準，不取代各個技術模組的詳細架構文件。

2. Architecture Design Principles

Xplore Kaleidoscope 採用以下架構設計原則。

2.1 Maintainability

優先考慮長期維護。

設計原則：

清楚的模組責任。
一致的命名規範。
避免不必要的複雜架構。
避免過度工程化。
使用成熟且有文件支援的技術。
建立可測試的程式碼。
2.2 Scalability

架構應支援未來擴充。

預期擴充方向：

多個企業網站。
多個 Backend API。
AI Chatbot。
Enterprise RAG。
AI Business Assistant。
Multi-tenant SaaS。
Workflow Automation。
AI Agents。

初期不採用不必要的 Microservices Architecture。

優先使用模組化單體架構（Modular Monolith），在實際需要時再拆分獨立服務。

2.3 Security

系統必須考慮：

HTTPS。
API Authentication。
Authorization。
Secret Management。
Input Validation。
SQL Injection Prevention。
Rate Limiting。
File Upload Validation。
Logging。
Backup and Recovery。
2.4 Cost Efficiency

以一人公司營運為前提。

設計原則：

優先使用成熟的開源技術。
控制 Cloud Infrastructure 成本。
避免不必要的服務。
採用適合初期流量的部署規模。
AI API 依使用量計費及監控。
預留未來 SaaS 擴充空間。
2.5 AI-Assisted Development

使用 OpenAI Codex 協助開發。

Codex 必須：

遵循本文件。
遵循各模組 Architecture 文件。
不擅自更換技術堆疊。
不擅自修改商業規劃。
不任意重構整個 Repository。
先檢查既有程式碼。
分階段交付。
完成測試後等待人工驗收。3. Overall System Architecture
3.1 Architecture Overview

Xplore Kaleidoscope 採用前後端分離架構。

主要技術：

Layer Technology Responsibility
Frontend Next.js Website / Web Application
UI React Component Rendering
Language TypeScript Type Safety
Styling Tailwind CSS UI Styling
UI Components shadcn/ui Reusable Components
Backend Java / Spring Boot Business Logic / API
AI Framework Spring AI AI Integration
Database PostgreSQL Application Data
Vector Search pgvector Vector Retrieval
AI Provider OpenAI API LLM Services
Automation n8n Workflow Automation
Container Docker Application Packaging
Frontend Hosting Vercel Next.js Deployment
Backend Hosting Cloud VPS API / Database / Services
Source Control GitHub Repository Management
CI/CD GitHub Actions Automated Validation
3.2 Logical Architecture Diagram
mermaid
flowchart TB

    USER["Users / Business Customers"]

    subgraph FRONTEND["Frontend Layer - Vercel"]
        NEXT["Next.js"]
        REACT["React Components"]
        UI["Tailwind CSS / shadcn/ui"]
    end

    subgraph BACKEND["Backend Layer - Cloud VPS"]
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

    subgraph INFRA["Infrastructure"]
        DOCKER["Docker"]
        VPS["Cloud VPS"]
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

此圖為邏輯架構，不代表所有元件在初期都必須同時部署。

3.3 Architecture Layers

整體系統分為六個層次：

Presentation Layer
Application Layer
Business Logic Layer
AI Integration Layer
Data Layer
Infrastructure Layer

各層應保持清楚的責任邊界。

4. Frontend Architecture
   4.1 Technology Stack

Frontend 採用：

Technology Purpose
Next.js React Framework
React UI Components
TypeScript Static Typing
Tailwind CSS Styling
shadcn/ui UI Components
Lucide Icons Icons
Vercel Deployment

以上技術堆疊已確認，不應任意替換。

4.2 Frontend Responsibilities

Frontend 負責：

官方網站。
Responsive UI。
使用者互動。
表單輸入。
API Requests。
Authentication UI。
AI Chat Interface。
文件上傳介面。
RAG Search Interface。
SaaS Dashboard。

Frontend 不應直接：

存取 Database。
保存 OpenAI API Key。
執行敏感 Business Logic。
決定使用者的最終授權結果。
直接存取 Backend Private Services。

所有需要權限保護的資料操作，必須經由 Backend API。

4.3 Rendering Strategy

依頁面用途選擇適當的 Rendering Strategy。

Page Type Recommended Strategy
Homepage Static / Server Rendering
About Static
Services Static
Solutions Static / Server Rendering
Portfolio Static / Server Rendering
Contact Server-side Validation through API
AI Dashboard Dynamic Rendering
AI Chat Dynamic Rendering

官方網站優先使用適合 SEO 的 Rendering Strategy。

需要登入的 SaaS 功能則依使用者狀態動態載入。

4.4 Frontend Project Structure

建議結構：

text
frontend/
└── website/
├── public/
│ ├── images/
│ └── icons/
│
├── src/
│ ├── app/
│ │ ├── about/
│ │ ├── services/
│ │ ├── solutions/
│ │ ├── portfolio/
│ │ ├── contact/
│ │ ├── privacy/
│ │ ├── layout.tsx
│ │ ├── page.tsx
│ │ └── globals.css
│ │
│ ├── components/
│ │ ├── layout/
│ │ ├── sections/
│ │ ├── ui/
│ │ └── shared/
│ │
│ ├── config/
│ ├── lib/
│ └── types/
│
├── package.json
├── tsconfig.json
└── README.md

此為建議結構，Codex 可以依實際開發需求調整，但應維持模組清晰及可維護性。

5. Backend Architecture
   5.1 Technology Stack

Backend 採用：

Technology Purpose
Java Programming Language
Spring Boot Backend Framework
Spring Web REST API
Spring Security Authentication / Authorization
Spring Data JPA Database Access
Spring AI AI Integration
Maven Build Management
PostgreSQL Database

Java、Spring Boot、Spring AI 為既定技術方向。

具體 Framework Version、Dependency Version 及 Maven Plugin Version，應在建立專案時統一確認並固定。

5.2 Backend Responsibilities

Backend 負責：

REST API。
Business Logic。
Authentication。
Authorization。
Database Operations。
AI Service Integration。
Document Processing。
RAG Retrieval。
Usage Tracking。
Subscription Logic。
External API Integration。
5.3 Architecture Style

初期採用 Modular Monolith。

主要模組：

text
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
├── organization/
├── user/
├── chat/
├── document/
├── knowledge/
├── rag/
├── ai/
├── subscription/
└── usage/

模組職責：

Module Responsibility
config Application Configuration
common Shared Components
security Authentication / Authorization
organization Organization Management
user User Management
chat Chat Management
document Document Upload / Processing
knowledge Knowledge Base
rag Retrieval-Augmented Generation
ai AI Provider Integration
subscription Subscription Management
usage Usage Tracking

初期不需要每個模組獨立部署。

模組之間應透過清楚的 Service Interface 協作，避免直接依賴其他模組的內部實作。

6. API Architecture
   6.1 API Communication

Frontend 與 Backend 透過 HTTPS REST API 溝通。

基本流程：

text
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

6.2 API Base Path

建議：

text
/api/v1

範例：

text
/api/v1/health
/api/v1/auth
/api/v1/users
/api/v1/organizations
/api/v1/chat
/api/v1/documents
/api/v1/knowledge
/api/v1/subscriptions
/api/v1/usage

以上為 API Namespace 規劃，不代表所有 Endpoint 已實作。

6.3 API Design Principles
使用 RESTful API。
使用 JSON。
使用 HTTPS。
使用 HTTP Status Codes。
統一錯誤回應格式。
統一 Request Validation。
統一 API Versioning。
建立 API Documentation。
避免將敏感資料暴露於 Response。
6.4 Error Response

建議格式：

json
{
"timestamp": "2026-11-19T10:00:00Z",
"status": 400,
"code": "VALIDATION_ERROR",
"message": "Request validation failed",
"path": "/api/v1/documents"
}

正式環境不得回傳 Stack Trace、Database Credentials 或內部敏感資訊。

6.5 API Documentation

建議使用 OpenAPI Specification。

Backend 可透過 Spring Boot 整合 OpenAPI 文件。

API 文件應包含：

Endpoint。
HTTP Method。
Request Parameters。
Request Body。
Response Schema。
Authentication。
Error Codes。7. AI Integration Architecture
7.1 AI Technology Stack
Technology Purpose
OpenAI API Large Language Model
Spring AI AI Application Integration
RAG Knowledge Retrieval
PostgreSQL Application Data
pgvector Vector Storage / Search
AI Agents Task Execution
n8n Workflow Automation

Claude 可依專案需求作為其他 AI Provider 整合，不取代既定的主要技術方向。

7.2 AI Integration Principles

AI 功能應由 Backend 統一管理。

Frontend 不應直接持有 Provider API Key。

主要流程：

text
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

7.3 RAG Architecture

XK AI Business Assistant 的知識檢索流程：

text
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

使用者提問：

text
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

7.4 RAG Security

必須考慮：

Organization Data Isolation。
User Authorization。
Document Access Control。
File Type Validation。
File Size Limits。
Malware Scanning Strategy。
Prompt Injection Mitigation。
Retrieval Permission Filtering。
AI Usage Limits。

不可只依賴 Frontend 隱藏資料來達成權限隔離。

所有 Knowledge Retrieval 都必須在 Backend 執行授權檢查。

7.5 AI Cost Management

應追蹤：

Model Usage。
Token Consumption。
API Cost。
Request Count。
Organization Usage。
User Usage。
Failed Requests。

未來可依 Starter、Professional、Business、Enterprise 方案建立使用量限制。

8. Database Architecture
   8.1 Database Technology

主要資料庫：

PostgreSQL。

向量搜尋：

pgvector。

MySQL 仍可依個別客戶專案需求使用，但 XK AI Business Assistant 的主要資料庫規劃以 PostgreSQL 為基礎。

8.2 Database Responsibilities

PostgreSQL 負責：

User Data。
Organization Data。
Authentication Related Data。
Chat History。
Document Metadata。
Knowledge Base Metadata。
AI Usage Records。
Subscription Data。
Billing Records。
Vector Embeddings。
8.3 Initial Data Domains
Domain Main Data
Organization Organizations
User Users
Membership Organization Members
Chat Conversations / Messages
Document Uploaded Documents
Knowledge Knowledge Bases / Chunks
AI Model Usage
Subscription Plans / Subscriptions
Billing Payment Records
Usage Usage Events

以上為初步資料領域，不代表已完成正式 ERD 或 Database Schema。

8.4 Multi-tenant Data Isolation

XK AI Business Assistant 預計採用 Multi-tenant SaaS 架構。

核心原則：

每筆企業相關資料都必須具有明確的 Organization 關聯及存取控制。

例如：

text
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

資料隔離必須同時考慮：

Application Layer。
Database Query Layer。
Vector Retrieval Layer。
File Storage Layer。

未來可評估 PostgreSQL Row-Level Security 作為額外防護，但不得將其視為取代 Application Authorization 的唯一機制。

8.5 Database Migration

正式開發應採用版本化 Database Migration。

建議評估 Flyway。

Migration 應：

可追蹤。
可重現。
有版本編號。
不任意修改已發布的 Migration。
考慮向下相容。
建立備份及 Recovery Strategy。

具體 Migration 工具應於 Backend 專案初始化時確認。

9. Infrastructure Architecture
   9.1 Infrastructure Overview
   Component Hosting
   Next.js Website Vercel
   Spring Boot API Cloud VPS
   PostgreSQL Cloud VPS
   pgvector PostgreSQL Extension
   n8n Cloud VPS / Container
   Docker Cloud VPS
   Git Repository GitHub
   CI/CD GitHub Actions
   9.2 Frontend Deployment

Next.js：

Source Code：GitHub。
Hosting：Vercel。
Domain：xplorekaleidoscope.com。
HTTPS：由正式 Hosting 設定提供。
Deployment：受控 Git Integration / CI 流程。
9.3 Backend Deployment

Spring Boot：

Application：Docker Container。
Hosting：Cloud VPS。
API：HTTPS。
Database：PostgreSQL。
AI Integration：Spring AI。
Logging：Application Logs。
9.4 Docker Architecture

建議初期使用 Docker Compose 管理相關服務。

text
Cloud VPS
│
├── Docker Compose
│ │
│ ├── springboot-api
│ │
│ ├── postgresql
│ │
│ └── n8n
│
└── Persistent Volumes
│
├── postgres-data
│
└── n8n-data

此為初期部署規劃。

正式部署前，應確認：

Container Network。
Port Exposure。
Persistent Volumes。
Database Backup。
Secret Management。
Reverse Proxy。
HTTPS。
Monitoring。
Recovery Procedures。

PostgreSQL 不應直接暴露於 Public Internet。

10. Security Architecture
    10.1 Security Layers

系統採用分層安全設計。

Layer Security
Network HTTPS / Firewall
Frontend Secure Session Handling
Backend Authentication / Authorization
API Input Validation / Rate Limiting
Database Least Privilege / Access Control
AI Prompt Injection Mitigation
Storage File Access Control
Infrastructure Secret Management / Backup
10.2 Authentication

Backend 採用 Spring Security。

Authentication Strategy 應依正式產品需求確認。

可能採用：

Session-based Authentication。
Secure Cookie。
OAuth 2.0 / OpenID Connect。
JWT（依適用場景）。

不得在尚未完成安全設計前，自行將 JWT 當作所有服務的預設解法。

10.3 Authorization

必須支援：

User Authentication。
Role-Based Access Control。
Organization-Level Access Control。
Resource-Level Authorization。

SaaS 多租戶資料必須驗證 Organization Membership 及資源擁有權。

10.4 Secret Management

禁止將以下資料提交至 GitHub：

OpenAI API Key。
Database Password。
JWT Secret。
VPS Credentials。
SSH Private Key。
Payment Gateway Secret。
OAuth Client Secret。

使用：

Local Environment Variables。
.env。
GitHub Actions Secrets。
Hosting Environment Variables。
VPS Secret Configuration。

.env.example 僅能包含變數名稱及非敏感範例。

11. Monitoring & Logging
    11.1 Application Logging

Backend 應記錄：

Request ID。
Request Path。
HTTP Status。
Execution Time。
Application Errors。
AI Request Status。
AI Usage。
Database Errors。

不得記錄：

Password。
API Key。
Authentication Token。
不必要的個人敏感資料。
完整且未經保護的企業機密文件內容。
11.2 Health Check

建議建立：

text
GET /api/v1/health

Health Check 應區分：

Application Health。
Database Connectivity。
Dependency Health。

對外公開的 Health Endpoint 不應暴露內部環境細節。

11.3 Monitoring Roadmap

初期：

Application Logs。
VPS Resource Monitoring。
Database Health。
Container Status。

未來依需求增加：

Error Tracking。
Metrics。
Centralized Logging。
Alerting。
AI Usage Dashboard。12. Development Environment
12.1 Development Tools
Tool Purpose
Git Version Control
GitHub Repository
Codex AI Development
VS Code / IDE Code Editing
Node.js Frontend Runtime
npm Frontend Package Management
Java Backend Runtime
Maven Backend Build
Docker Local Infrastructure
PostgreSQL Local Database
12.2 Local Development Architecture
text
Developer Machine
│
├── frontend/website
│ └── Next.js Development Server
│
├── backend/ai-business-assistant
│ └── Spring Boot Application
│
└── Docker Compose
│
├── PostgreSQL
│
└── n8n (Optional)

初期可在本機分別啟動 Frontend 與 Backend，Database 使用 Docker Compose 管理。

12.3 Environment Separation

建議區分：

Environment Purpose
local Local Development
test Automated Testing
staging Pre-production Validation
production Production Service

不同環境應使用獨立的設定及 Credentials。

13. Repository Architecture

GitHub Repository：

xplore-kaleidoscope

目標目錄：

text
xplore-kaleidoscope/
│
├── README.md
│
├── .github/
│ └── workflows/
│
├── doc/
│ └── 01_business-plan/
│ ├── week-01/
│ ├── week-02/
│ └── week-03/
│
├── frontend/
│ └── website/
│
├── backend/
│ └── ai-business-assistant/
│
├── projects/
│ └── ai-business-assistant/
│
├── ai-agents/
│
├── automation/
│
├── assets/
│
└── infrastructure/

目錄用途：

Directory Responsibility
doc Project Documentation
frontend Frontend Applications
backend Backend Applications
projects Product-Specific Resources
ai-agents AI Agent Resources
automation Workflow Automation
assets Shared Assets
infrastructure Docker / Deployment

注意：

此為目標 Repository 結構，不代表所有目錄已建立。

Codex 必須先檢查實際 Repository，再進行新增及修改。

14. System Integration
    14.1 Integration Overview

系統整合方式：

Source Target Protocol
Next.js Spring Boot HTTPS / REST
Spring Boot PostgreSQL JDBC
Spring Boot OpenAI HTTPS API
Spring Boot n8n HTTPS / Webhook
GitHub Actions Vercel Deployment Integration
GitHub Actions GHCR Container Registry
GitHub Actions Cloud VPS Controlled Deployment
14.2 Integration Principles
所有外部 API 均應設定 Timeout。
API 呼叫必須處理失敗。
AI API 不應阻塞無關的核心交易。
避免同步呼叫造成長時間等待。
重要操作應具有明確的錯誤處理。
Webhook 必須驗證來源及簽章。
外部服務應具備適當的 Retry Policy。
不可對所有失敗情境無限制重試。
重要流程應保留可追蹤的 Request ID。
14.3 CORS

Frontend 與 Backend 可能部署於不同網域。

Backend 必須明確設定允許的 Origin。

Production 不應使用：

text
Access-Control-Allow-Origin: \*

搭配需要 Credentials 的認證流程。

應依實際前端網域設定 CORS Policy。

若使用 Cookie Authentication，還必須確認：

Secure。
HttpOnly。
SameSite。
CSRF Protection。
Credentialed CORS。15. Scalability Strategy
15.1 Initial Stage

初期採用：

Single Next.js Application。
Single Spring Boot Application。
PostgreSQL。
Docker Compose。
Cloud VPS。
OpenAI API。

目標：

降低部署及維護成本，優先完成產品功能。

15.2 Growth Stage

當服務需求增加時，可考慮：

Backend Resource Scaling。
Database Optimization。
Background Job Processing。
Redis。
Dedicated Vector Retrieval Optimization。
Separate AI Worker。
Object Storage。
Centralized Monitoring。

以上均為未來選項，不代表目前需要導入。

15.3 SaaS Stage

XK AI Business Assistant 正式商業版本應逐步支援：

Multi-tenancy。
Organization Management。
User Management。
Role-Based Access Control。
Usage Limits。
Subscription Management。
Payment Integration。
Audit Logs。
Data Isolation。
Backup and Recovery。16. Development Roadmap

依照架構規劃，建議分階段實作。

Phase 1 — Development Foundation

工作：

Repository 檢查。
Next.js 初始化。
Spring Boot 初始化。
Docker Compose。
PostgreSQL。
Environment Configuration。
GitHub Actions CI。

驗收：

Frontend 可正常啟動。
Backend 可正常啟動。
PostgreSQL 可連線。
Docker Compose 正常。
CI Build 通過。
Phase 2 — Frontend Development

工作：

Design Tokens。
Shared Components。
Header / Footer。
Homepage。
About。
Services。
Solutions。
Portfolio。
Contact。
SEO。

驗收：

Responsive Layout。
Navigation 正常。
Build 成功。
Lint 通過。
TypeScript 通過。
Phase 3 — Backend Development

工作：

Spring Boot Configuration。
REST API。
Exception Handling。
Logging。
Health Check。
Database Integration。
API Documentation。

驗收：

API 正常。
Database 連線正常。
Unit Tests 通過。
Integration Tests 通過。
Phase 4 — Frontend / Backend Integration

工作：

API Client。
API Error Handling。
CORS。
Contact Form Integration。
Authentication Foundation。

驗收：

Frontend 可以呼叫 Backend。
API Error Handling 正常。
Validation 正常。
Security Policy 正常。
Phase 5 — AI Integration

工作：

Spring AI。
OpenAI API。
AI Chat。
Document Upload。
Document Processing。
Embedding。
pgvector。
RAG Retrieval。
Source References。

驗收：

AI API 正常。
RAG Retrieval 正常。
回答可以提供來源參考。
使用量可追蹤。
權限隔離正常。
Phase 6 — Infrastructure & Deployment

工作：

Docker Image。
Docker Compose。
Cloud VPS。
Reverse Proxy。
HTTPS。
Database Backup。
Monitoring。
Staging Deployment。

驗收：

Staging 正常。
API 可透過 HTTPS 存取。
Database Backup 可執行。
Container Restart 正常。
Recovery Procedure 完整。
Phase 7 — Production Readiness

工作：

Security Review。
Performance Testing。
Error Handling。
Logging。
Backup Verification。
Deployment Validation。
Documentation Review。

驗收：

Critical Tests 通過。
Security Review 完成。
Rollback Procedure 完成。
Production Configuration 已驗證。
正式部署取得人工授權。17. Technical Decisions Status

本節區分既定技術方向與仍待實作確認的細節。

17.1 Confirmed Technology Stack
Category Technology Status
Frontend Next.js Confirmed
UI Framework React Confirmed
Language TypeScript Confirmed
Styling Tailwind CSS Confirmed
UI Components shadcn/ui Confirmed
Backend Java Confirmed
Backend Framework Spring Boot Confirmed
AI Framework Spring AI Confirmed
Database PostgreSQL Confirmed
Alternative Database MySQL Project-dependent
AI Provider OpenAI API Confirmed
AI Provider Claude Optional
Vector Search RAG / pgvector Planned
Automation n8n Confirmed
Infrastructure Docker Confirmed
Frontend Hosting Vercel Confirmed
Backend Hosting Cloud VPS Confirmed
Source Control GitHub Confirmed
17.2 Pending Technical Decisions

以下項目需要在對應模組實作前確認：

Item Status
Exact Next.js Version Pending
Exact Node.js Version Pending
Exact Java Version Pending
Exact Spring Boot Version Pending
Exact Spring AI Version Pending
PostgreSQL Version Pending
pgvector Version Pending
Authentication Strategy Pending
API Response Standard Pending
Database Migration Tool Pending
Object Storage Pending
Reverse Proxy Pending
Monitoring Solution Pending
Backup Retention Policy Pending
Payment Gateway Pending

Pending 表示尚未定案，不代表技術方向需要重新選擇。

Codex 不得自行將待確認項目視為正式架構決策。

如實作必須先選定其中一項，應提出建議、說明影響並等待確認。

18. Architecture Governance
    18.1 Documentation Priority

當不同文件出現不一致時，依照以下原則處理：

已確認的專案技術決策。
對應模組的正式 Architecture 文件。
本文件的整體架構規範。
Development Guide。
Codex 的實作建議。

若文件互相衝突：

不得自行重新定義品牌或技術方向。
不得擅自替換既定技術。
必須指出衝突檔案及段落。
提出具體差異。
等待專案負責人確認。
18.2 Architecture Changes

若未來需要調整架構，應記錄：

Change Description。
Reason。
Impact。
Migration Strategy。
Cost Impact。
Security Impact。
Backward Compatibility。

重要架構決策建議另行建立 Architecture Decision Record（ADR）。

18.3 Codex Development Restrictions

Codex 執行時：

先讀取本文件。
讀取相關模組 Architecture 文件。
檢查實際 Repository。
確認工作範圍。
分階段修改。
不任意刪除檔案。
不任意修改商業規劃。
不擅自修改 DNS。
不擅自部署 Production。
不提交 Secret。
完成後提供測試結果。
等待人工驗收。19. Definition of Done

整體技術架構初版完成時，應符合：

Frontend Architecture 已定義。
Backend Architecture 已定義。
AI Integration Architecture 已定義。
Database Architecture 已規劃。
API Integration 已規劃。
Infrastructure Architecture 已定義。
Security Architecture 已規劃。
Repository Structure 已規劃。
Development Environment 已規劃。
Deployment Strategy 已規劃。
Technical Decisions 已分類。
Pending Items 已標示。
Codex Development Roadmap 已建立。
各模組文件不存在未解決的重大架構衝突。

注意：

文件完成不代表系統已實作或驗證。

實際技術驗收必須於各開發階段執行。

20. Conclusion

Xplore Kaleidoscope 採用以 Next.js、React、TypeScript、Java、Spring Boot、Spring AI、PostgreSQL 及 Docker 為核心的技術架構。

初期以模組化單體架構及前後端分離方式開發，透過 Vercel 部署 Frontend，使用 Cloud VPS 部署 Backend 及相關服務。

AI 功能由 Spring AI 統一整合 OpenAI API，並以 PostgreSQL / pgvector 作為企業知識檢索的資料基礎。

整體架構優先考慮：

Maintainability。
Security。
Cost Efficiency。
Modularity。
Scalability。
AI Integration。
SaaS Readiness。

所有開發工作應以本文件及各模組 Architecture 文件為依據，透過 Codex 分階段實作，並由專案負責人進行驗收。

最終目標是建立一套可持續維護、可服務企業客戶，並能逐步發展 XK AI Business Assistant SaaS 產品的技術平台。

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
