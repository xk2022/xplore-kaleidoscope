Implementation Roadmap
Xplore Kaleidoscope 技術實作路線圖
Project: Xplore Kaleidoscope
Abbreviation: XK
Repository: xplore-kaleidoscope
Document: Implementation Roadmap
Version: 1.0
Status: Initial Draft
Language: Traditional Chinese
Last Updated: 2026-11-19

1. 文件目的

本文件定義 Xplore Kaleidoscope 的技術實作順序、開發階段、Codex 工作任務及驗收標準。

Week 03 已完成初步技術架構規劃，接下來需要將架構文件轉換為可實際執行的開發工作。

主要目的：

建立清楚的技術實作順序。
將大型開發工作拆分為可管理的任務。
定義 Codex 每個階段的工作範圍。
定義每階段的驗收標準。
建立一致的 Git 開發流程。
降低一人公司長期維護成本。
避免過早導入不必要的技術複雜度。
為未來 XK AI Business Assistant SaaS 建立技術基礎。

本文件是技術開發執行依據，不代表所有項目已開始實作。

2. Implementation Principles
   2.1 Development Principles

XK 採用以下開發原則：

Incremental Development

採取逐步開發方式。

每個階段完成後，必須確認功能可以正常運作，再進入下一階段。

Modular Monolith

Spring Boot 初期採用 Modular Monolith。

不急於導入 Microservices。

Maintainability First

優先考慮：

程式碼可讀性。
模組責任清楚。
共用元件。
統一錯誤處理。
自動化測試。
簡單部署流程。
AI-Assisted Development

使用 Codex 輔助開發。

但所有程式碼必須經過：

Code Review。
Build。
Lint。
Test。
Type Check。
Documentation-Driven Development

所有重要架構決策及 API Contract 必須先有文件依據。

如果文件互相衝突，先提出問題，不得自行修改既定架構。

3. Overall Development Roadmap

整體開發分成八個階段。

Phase Name Main Objective
0 Repository Preparation Repository 及文件整理
1 Development Environment 開發環境建立
2 Frontend Foundation Next.js 基礎
3 Backend Foundation Spring Boot 基礎
4 Database Integration PostgreSQL 整合
5 Frontend / Backend Integration API 整合
6 AI Integration Spring AI / OpenAI
7 RAG Foundation 企業知識檢索
8 Deployment & Automation 部署及自動化

開發原則：

Phase 0 至 Phase 5 優先建立基本系統。
Phase 6 至 Phase 7 開始建立 AI Business Assistant 核心功能。
Phase 8 建立可重複部署及維護的環境。

官方網站開發與 AI SaaS Backend 可以分開管理，不應為了尚未需要的 AI 功能，讓官方網站承擔不必要的 Backend 複雜度。

4. Phase 0 — Repository Preparation
   4.1 Objective

確認 GitHub Repository 狀態，整理文件及專案目錄。

4.2 Tasks
檢查 Git Repository。
檢查 README.md。
檢查 Week 01 文件。
檢查 Week 02 文件。
檢查 Week 03 文件。
確認 .gitignore。
確認 Git Branch。
確認開發環境。
建立必要的專案目錄。
4.3 Target Structure
text
xplore-kaleidoscope/
├── README.md
├── doc/
│ └── 01_business-plan/
│ ├── week-01/
│ ├── week-02/
│ └── week-03/
├── frontend/
│ └── website/
├── backend/
│ └── ai-business-assistant/
├── projects/
│ └── ai-business-assistant/
├── ai-agents/
├── automation/
├── infrastructure/
└── assets/

以上為目標結構，不要求一次建立所有空目錄。

4.4 Acceptance Criteria
Repository 可以正常 Clone。
Git 工作目錄乾淨。
文件路徑一致。
.gitignore 正確。
沒有 Secret 被提交。
專案目錄規劃確認。
4.5 Codex Task

先檢查 Repository，不要直接建立所有目錄或修改既有文件。

提供：

現有目錄結構。
已存在文件。
缺少文件。
Git 狀態。
建議新增及修改項目。

等待確認後再修改。

5. Phase 1 — Development Environment
   5.1 Objective

建立一致的 Local Development Environment。

5.2 Technology
Frontend
Node.js LTS
npm
Next.js
TypeScript
Backend
Java LTS
Spring Boot
Maven
Database
PostgreSQL
Docker
Development Tools
Git
GitHub
Codex
VS Code 或 IntelliJ IDEA

實際版本應以專案初始化時的官方支援版本及相容性為準，並記錄在專案文件中。

5.3 Tasks
確認 Node.js 版本。
確認 Java 版本。
確認 Maven 版本。
確認 Docker。
建立 Local Environment 文件。
建立 Environment Variable 範本。
確認 Secret 管理方式。
5.4 Environment Variables

Frontend：

env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8080

Backend：

env
SPRING_PROFILES_ACTIVE=local

SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/xk_ai_assistant
SPRING_DATASOURCE_USERNAME=xk_app
SPRING_DATASOURCE_PASSWORD=change-me

OPENAI_API_KEY=

規則：

提供 .env.example。
真正的 .env 不得提交。
不得將 API Key 寫入 Source Code。
不得將 Production Secret 放在公開設定中。
5.5 Acceptance Criteria
Node.js 正常執行。
Java 正常執行。
Maven 正常執行。
Docker 正常執行。
環境變數範本完成。
Secret 管理原則明確。6. Phase 2 — Frontend Foundation
6.1 Objective

建立 XK 官方網站及後續 AI SaaS 共用的 Frontend 開發基礎。

6.2 Technology
Next.js
React
TypeScript
Tailwind CSS
shadcn/ui
Lucide Icons
6.3 Project Location
text
frontend/website/

6.4 Tasks
Task 2.1 — Next.js Initialization
建立 Next.js 專案。
使用 App Router。
啟用 TypeScript。
設定 Tailwind CSS。
設定 ESLint。
建立基本專案目錄。
Task 2.2 — Design System
建立 Design Tokens。
設定 Brand Colors。
設定 Typography。
設定 Spacing。
設定 Container。
建立 XK Logo Component。
整合 shadcn/ui。
整合 Lucide Icons。

正式 Logo 圖檔尚未定稿，因此必須使用可替換的暫時 Logo Component，不得將臨時圖形標記為正式 Logo。

Task 2.3 — Layout
建立 Root Layout。
建立 Header。
建立 Footer。
建立 Mobile Navigation。
建立 Responsive Container。
Task 2.4 — Homepage
建立 Homepage。
建立 Hero Section。
建立 Core Services Section。
建立 Technology Stack Section。
建立 Contact CTA。
完成基本 Responsive Design。
6.5 Acceptance Criteria
npm install 成功。
npm run dev 成功。
npm run build 成功。
npm run lint 成功。
TypeScript 無錯誤。
Header / Footer 正常。
Mobile Navigation 正常。
首頁可以正常顯示。
品牌視覺符合 Week 02 文件。
6.6 Codex Execution

每次只執行一個 Task Group。

Phase 2 不包含正式部署。

7. Phase 3 — Backend Foundation
   7.1 Objective

建立 Spring Boot Backend 基礎架構。

7.2 Project Location
text
backend/ai-business-assistant/

7.3 Technology
Java
Spring Boot
Maven
Spring Web
Spring Validation
Spring Data JPA
PostgreSQL Driver

實際 Dependency 版本依建立專案時的相容性確認。

7.4 Tasks
Task 3.1 — Project Initialization
建立 Spring Boot 專案。
設定 Java。
設定 Maven。
加入必要 Dependencies。
建立 Application Entry Point。
Task 3.2 — Package Structure

建議：

text
src/main/java/com/xk/aibusinessassistant/
├── AiBusinessAssistantApplication.java
├── config/
├── common/
│ ├── exception/
│ ├── response/
│ └── util/
├── module/
│ ├── system/
│ ├── user/
│ ├── organization/
│ ├── knowledge/
│ └── chat/
└── infrastructure/
├── persistence/
├── ai/
└── storage/

初期不必建立尚未使用的所有 Class。

Task 3.3 — Basic API

建立：

text
GET /api/v1/health

回傳基本服務狀態。

健康檢查不得暴露敏感環境資訊。

Task 3.4 — Exception Handling
建立 Global Exception Handler。
建立統一 Error Response。
建立 Request Validation。
建立 Logging 規則。
7.5 Acceptance Criteria
Maven Build 成功。
Spring Boot 正常啟動。
Health API 正常。
Exception Handling 正常。
Request Validation 正常。
沒有 Secret 寫入 Source Code。8. Phase 4 — Database Integration
8.1 Objective

建立 PostgreSQL 資料庫及 Backend Database Integration。

8.2 Technology
PostgreSQL
Spring Data JPA
Flyway（待技術決策確認後導入）
Docker
8.3 Tasks
Task 4.1 — PostgreSQL
建立 PostgreSQL Container。
建立 Database。
建立 Application Database User。
設定 Environment Variables。
確認 Backend Database Connection。
Task 4.2 — Migration
確認 Migration Tool。
建立 Initial Migration。
建立 Migration Naming Convention。
測試 Migration。
Task 4.3 — Initial Data Model

依實際產品需求逐步建立：

Organization
User
Organization Membership
Knowledge Base
Document
Conversation
Message
AI Usage

注意：

正式資料表、關聯、索引及 Tenant Isolation 規格，必須先完成 Database Design 文件及必要安全決策，不應直接依本清單推測完整 Schema。

8.4 Acceptance Criteria
PostgreSQL 正常啟動。
Backend 能連線。
Database Migration 成功。
Repository 可以正常存取資料。
Database Credentials 使用環境變數。
資料庫不對 Public Internet 開放。9. Phase 5 — Frontend / Backend Integration
9.1 Objective

建立 Next.js 與 Spring Boot 的正式 API 整合。

9.2 Tasks
確認 API Base URL。
建立 Frontend API Client。
設定 CORS。
建立統一 Error Handling。
建立 Request / Response DTO。
建立 API Documentation。
建立 Frontend API Integration Test。
9.3 Initial API
text
GET /api/v1/health

Frontend 呼叫 Backend Health API，顯示基本連線狀態。

後續依需求增加：

text
/api/v1/auth
/api/v1/users
/api/v1/organizations
/api/v1/knowledge-bases
/api/v1/documents
/api/v1/chat
/api/v1/usage

以上為規劃 Endpoint，不代表已實作。

9.4 Acceptance Criteria
Frontend 可以呼叫 Backend。
CORS 設定正確。
API Response 格式一致。
Error Response 可以正確處理。
API Base URL 可透過環境變數設定。
不存在 Frontend Secret Exposure。10. Phase 6 — AI Integration
10.1 Objective

建立 XK AI Business Assistant 的 AI Chat 基礎功能。

10.2 Technology
Spring AI
OpenAI API
Spring Boot
10.3 Tasks
Task 6.1 — Spring AI Integration
確認 Spring AI 版本相容性。
加入必要 Dependencies。
設定 OpenAI API。
建立 AI Service。
建立 Prompt 管理方式。
Task 6.2 — Chat API

建立：

text
POST /api/v1/chat

初期提供：

User Question。
AI Response。
Request Validation。
Error Handling。
Timeout Handling。
Task 6.3 — Usage Tracking
記錄 AI Provider。
記錄 Model。
記錄 Token Usage。
記錄 Request Status。
評估使用量限制。
Task 6.4 — AI Safety and Reliability
限制 Request Size。
設定 Timeout。
設定 Rate Limit。
防止 API Key 洩漏。
避免記錄敏感 Prompt。
建立 AI Provider Failure Handling。
10.4 Acceptance Criteria
Backend 能正常呼叫 OpenAI API。
Frontend 能透過 Backend 使用 Chat API。
AI API Key 不暴露於 Browser。
AI Error Handling 正常。
Usage Tracking 可運作。
AI Request 有適當限制。11. Phase 7 — RAG Foundation
11.1 Objective

建立企業知識庫及 RAG Question Answering 基礎。

11.2 Technology
Spring AI
PostgreSQL
pgvector（正式導入前確認相容性）
OpenAI Embeddings
11.3 Tasks
Task 7.1 — Document Management
建立 Document Metadata。
建立 Document Upload API。
建立 File Validation。
建立檔案儲存機制。
建立 Processing Status。
Task 7.2 — Document Processing
建立 Text Extraction。
建立 Document Chunking。
建立 Embedding Generation。
建立 Processing Error Handling。
Task 7.3 — Vector Retrieval
評估 pgvector。
建立 Vector Storage。
建立 Similarity Search。
建立 Metadata Filtering。
建立 Organization Isolation。
Task 7.4 — RAG Question Answering
建立 Retrieval Service。
建立 Context Assembly。
建立 RAG Prompt。
建立 Source References。
建立 No Relevant Context Handling。
11.4 Acceptance Criteria
可以上傳支援格式的文件。
可以完成文件解析。
可以建立 Embeddings。
可以執行 Vector Search。
AI 回答可以附上來源。
無相關資料時不應捏造來源。
不同 Organization 的資料不可互相存取。

Organization Isolation 必須透過 Backend 權限檢查及資料層約束驗證，不可只依賴 Frontend。

12. Phase 8 — Deployment & Automation
    12.1 Objective

建立可維護的部署環境及自動化工作流程。

12.2 Technology
Vercel
Cloud VPS
Docker
Docker Compose
GitHub
n8n
12.3 Tasks
Task 8.1 — Docker Deployment
建立 Backend Dockerfile。
建立 Docker Compose。
建立 PostgreSQL Service。
建立 Internal Network。
設定 Persistent Volume。
設定 Health Check。
Task 8.2 — Frontend Deployment
整合 GitHub。
設定 Vercel Project。
設定 Environment Variables。
設定 Domain。
測試 Preview Deployment。
Task 8.3 — Backend Deployment
準備 Cloud VPS。
設定 Docker Environment。
設定 HTTPS。
設定 Reverse Proxy。
設定 Database Backup。
建立 Health Monitoring。
Task 8.4 — Automation
評估 n8n 部署。
建立 Authenticated Webhook。
建立 Notification Workflow。
建立 Scheduled Workflow。
建立 Execution Monitoring。
12.4 Acceptance Criteria
Frontend 可以部署至 Vercel。
Backend 可以部署至 VPS。
HTTPS 正常。
Database 不直接暴露至 Public Internet。
Backup / Restore 流程經過測試。
Docker Services 可以正常重啟。
部署流程有文件紀錄。

正式 DNS 修改、正式環境部署及可能造成服務中斷的操作，必須經創辦人明確同意。

13. Git Workflow
    13.1 Branch Strategy

初期採用簡單 Git Workflow。

text
main
├── feature/frontend-foundation
├── feature/backend-foundation
├── feature/database-integration
├── feature/ai-integration
└── feature/rag-foundation

main 作為穩定分支。

功能開發在 Feature Branch 執行，驗收後再合併。

13.2 Commit Convention

採用 Conventional Commits。

格式：

text
<type>(<scope>): <description>

例如：

text
feat(frontend): initialize nextjs project

feat(backend): initialize spring boot project

feat(database): add initial database migration

feat(ai): integrate spring ai with openai

feat(rag): implement document retrieval

fix(api): handle invalid request parameters

docs(week-03): add implementation roadmap

chore(infrastructure): add docker compose configuration

13.3 Commit Rules
每個功能完成後建立 Commit。
不要將無關變更混在同一 Commit。
不提交 Secret。
不直接覆蓋未驗收的穩定版本。
Commit Message 必須描述實際變更。
不可宣稱未執行的測試已通過。14. Codex Execution Strategy
14.1 General Rules

Codex 每次任務必須：

先讀取相關 Architecture 文件。
檢查 Repository 現況。
確認工作範圍。
僅修改本次任務必要檔案。
執行適當測試。
回報修改內容。
回報測試結果。
列出待處理問題。

不得一次要求 Codex 完成所有 Phase。

14.2 Standard Codex Task Template

每次交付 Codex 的工作指令應包含：

Objective

本次工作目標。

References

需要閱讀的 Markdown 文件。

Scope

允許修改的目錄及檔案。

Requirements

具體技術要求。

Restrictions

禁止修改的項目。

Acceptance Criteria

完成標準。

Testing

需要執行的測試指令。

Deliverables

需要回報的檔案清單、測試結果及問題。

14.3 Codex Completion Report

每個 Task 完成後，要求 Codex 回報：

text
Task Name:

1. Implementation Summary

2. Files Created

3. Files Modified

4. Dependencies Added

5. Commands Executed

6. Test Results

7. Build Results

8. Known Issues

9. Pending Decisions

10. Recommended Next Task

11. Priority and Workload Management

XK 為一人全職創業，必須控制同時進行的工作數量。

建議：

同一時間只進行一個主要開發 Phase。
每次 Codex 任務以一個明確交付成果為主。
優先完成可以實際運作的功能。
暫緩非必要功能。
避免過早建立複雜的 Microservices。
避免過早導入完整訂閱與付款系統。
優先建立可重複使用的共用元件。

建議開發優先順序：

官方網站。
Backend 基礎。
Database。
Frontend / Backend Integration。
AI Chat。
RAG。
SaaS Management。
Subscription / Payment。
Workflow Automation 擴充。

實際優先順序應依官方網站上線、客戶專案及產品驗證需求調整。

16. Risk Management
    Risk Impact Mitigation
    Architecture Drift 系統方向不一致 依架構文件開發
    Scope Creep 開發時間失控 限制每次任務範圍
    AI Cost API 成本增加 Usage Tracking
    Data Leakage 企業資料外洩 Organization Isolation
    Secret Exposure API Key 洩漏 Environment Variables
    Database Failure 資料遺失 Backup / Restore
    Deployment Failure 服務中斷 Staging / Rollback
    Dependency Conflict Build 失敗 Version Compatibility Check
    Solo Founder Overload 維護負擔增加 Incremental Development
17. Definition of Done

每個 Phase 必須符合以下原則：

功能符合規格。
程式碼已完成 Review。
Build 成功。
Lint 成功（適用時）。
Type Check 成功（適用時）。
Automated Tests 通過（適用時）。
Environment Variables 已文件化。
Secret 未提交。
README 或相關文件已更新。
Git Changes 已整理。
已取得創辦人驗收。

文件中的驗收清單完成，只代表相應開發工作通過驗收，不可將規劃文件的完成誤認為程式實作完成。

18. Final Milestones
    Milestone Deliverable
    M0 Repository Ready
    M1 Development Environment Ready
    M2 XK Website Foundation
    M3 Spring Boot Foundation
    M4 PostgreSQL Integration
    M5 Frontend / Backend Integration
    M6 AI Chat MVP
    M7 RAG MVP
    M8 Deployment Foundation

完成 M2 後，即可先讓 XK 官方網站持續推進，不必等待 AI SaaS 全部完成。

完成 M6、M7 後，再安排企業 Pilot Customer 驗證。

19. Conclusion

Xplore Kaleidoscope 的技術實作採取漸進式開發策略。

核心原則：

先建立穩定的基礎架構。
再建立 Frontend / Backend 整合。
接著導入 AI。
最後擴充 RAG、SaaS 及自動化能力。

每個階段都必須有明確的交付成果及驗收標準。

Codex 是開發協作工具，不應取代架構審核及創辦人的最終決策。

初期以可運作、可維護、可交付為優先。

長期逐步發展 XK AI Business Assistant，建立可持續營運的 AI SaaS 產品。

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
