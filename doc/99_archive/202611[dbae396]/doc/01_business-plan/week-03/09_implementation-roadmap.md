# Implementation Roadmap

> **狀態：已封存**｜僅供溯源，不作現行規範。

# Xplore Kaleidoscope 技術實作路線圖

- Project: Xplore Kaleidoscope
- Abbreviation: XK
- Repository: xplore-kaleidoscope
- Document: Implementation Roadmap
- Version: 1.1
- Status: Initial Draft（已套用 2026-11-20 決議）
- Language: Traditional Chinese
- Last Updated: 2026-11-20

> 本文件與 [2026-11-20 文件對齊決議](../../decisions/2026-11-20.md) 衝突時，以決議為準。延續 [2026-11-19 決議](../../decisions/2026-11-19.md)。
>
> 狀態標記：**Confirmed** 表示已核准；**TODO Pending** 表示尚未確認，實作前須取得專案負責人同意。

## 1. 文件目的

本文件定義 Xplore Kaleidoscope 的技術實作順序、開發階段、Codex 工作任務及驗收標準。

Week 03 已完成初步技術架構規劃，接下來需要將架構文件轉換為可實際執行的開發工作。

主要目的：

- 建立清楚的技術實作順序。
- 將大型開發工作拆分為可管理的任務。
- 定義 Codex 每個階段的工作範圍。
- 定義每階段的驗收標準。
- 建立一致的 Git 開發流程。
- 降低一人公司長期維護成本。
- 避免過早導入不必要的技術複雜度。
- 為未來 XK AI Business Assistant SaaS 建立技術基礎。

本文件是技術開發執行依據，不代表所有項目已開始實作。

### 1.1 與 Week Roadmap 的對應

本文件的 Phase 0–8 是**技術實作階段**，不等同於商業 Week。依決議第 3 節，Week 是一個工作階段（Milestone），不是七天期限。

商業 Week Roadmap（最終版）：

| Week | 主題 | 完成條件 |
| --- | --- | --- |
| Week 03 | Technical Architecture & Portfolio Planning（技術架構與作品集規劃） | 每個展示案例有功能範圍、技術選型與驗收標準 |
| Week 04 | Official Website Development（官網開發） | 官網上線；開發中的展示案例誠實標示狀態 |
| Week 05 | AI MVP（XK AI Business Assistant） | 上傳文件、依文件回答並附來源、基本錯誤處理 |
| Week 06 | Business Validation（商業驗證） | 客戶訪談、Pilot、付費意願與收入 |

Phase 與 Week 的對應（建議，實際排程依可投入工時調整）：

| Phase | 技術階段 | 對應 Week | 說明 |
| --- | --- | --- | --- |
| 0 | Repository Preparation | Week 03 | 技術架構與作品集規劃的前置整理 |
| 1 | Development Environment | Week 03 | 確認開發環境與版本基準 |
| 2 | Frontend Foundation | Week 04 | 官網開發；階段一以 GitHub Pages 佈署 |
| 3 | Backend Foundation | Week 05 | AI MVP 所需的後端基礎 |
| 4 | Database Integration | Week 05 | AI MVP 所需的資料庫整合 |
| 5 | Frontend / Backend Integration | Week 05 | 以 `/api/v1/status` 驗收前後端整合 |
| 6 | AI Integration | Week 05 | AI Chat 基礎功能 |
| 7 | RAG Foundation | Week 05 | 第一版為單一文件問答，見 [2026-11-19 決議](../../decisions/2026-11-19.md) |
| 8 | Deployment & Automation | Week 04 起（前端）；後端 TODO Pending | 前端 Week 04 上線；後端與資料庫託管待定；n8n 自動化於 AI MVP 之後 |

備註：

- Week 06 Business Validation 不新增技術 Phase，使用 Phase 6–7 的 MVP 成果進行客戶訪談與 Pilot。
- Phase 之間的成果驗收維持各 Phase 所列內容。
- 以上對應為建議，Phase 3–5 與 Week 04 的前後端整合時程須專案負責人確認。

## 2. Implementation Principles

### 2.1 Development Principles

XK 採用以下開發原則：

#### Incremental Development

採取逐步開發方式。

每個階段完成後，必須確認功能可以正常運作，再進入下一階段。

#### Modular Monolith

Spring Boot 初期採用 Modular Monolith。

不急於導入 Microservices。

#### Maintainability First

優先考慮：

- 程式碼可讀性。
- 模組責任清楚。
- 共用元件。
- 統一錯誤處理。
- 自動化測試。
- 簡單部署流程。

#### AI-Assisted Development

使用 Codex 輔助開發。

但所有程式碼必須經過：

- Code Review。
- Build。
- Lint。
- Test。
- Type Check。

#### Documentation-Driven Development

所有重要架構決策及 API Contract 必須先有文件依據。

如果文件互相衝突，先提出問題，不得自行修改既定架構。

### 2.2 產品架構：單應用優先

依決議第 4 節，預設採用**單應用（單租戶）**，不預建 `organization`、`membership` 等多租戶資料表。第一版 RAG 以**單一文件問答**為範圍（見 [2026-11-19 決議](../../decisions/2026-11-19.md)）。

本文件中涉及 Organization、Knowledge Base 租戶隔離與 `organization_id` 的內容，均標示為「**後續階段（多租戶採用時）**」。

> **AI 協作備註**：開發過程中，若出現下列任一情況，AI 應主動向專案負責人提出多租戶建議並說明影響。多租戶屬 High Impact，須經專案負責人同意才能實作。
>
> - 兩家以上企業客戶需要同時使用同一部署。
> - 需要企業帳號、成員與角色管理。
> - 客戶合約要求資料隔離。
> - 開始規劃訂閱或用量計費。

### 2.3 統一 API 約定

- 版本前綴：`/api/v1`（Confirmed）。
- 健康檢查：統一使用 Spring Boot Actuator `/actuator/health`，不使用自訂的健康檢查 API。
- `/api/v1/status`：前端整合驗收用的業務 API，不取代健康檢查。
- 回應格式：所有 JSON 回應使用 `{code, message, data, timestamp}`。成功 `code` 為 `"0000"`；失敗為 `E` 開頭的四位數。
- 認證：**TODO Pending**。候選為 Secure Cookie Session、OAuth 2.0／OIDC、JWT；單應用階段建議優先評估 Secure Cookie Session。

## 3. Overall Development Roadmap

整體開發分成八個階段。

| Phase | Name | Main Objective |
| --- | --- | --- |
| 0 | Repository Preparation | Repository 及文件整理 |
| 1 | Development Environment | 開發環境建立 |
| 2 | Frontend Foundation | Next.js 基礎 |
| 3 | Backend Foundation | Spring Boot 基礎 |
| 4 | Database Integration | PostgreSQL 整合 |
| 5 | Frontend / Backend Integration | API 整合 |
| 6 | AI Integration | Spring AI / OpenAI |
| 7 | RAG Foundation | 文件知識檢索（第一版為單一文件問答） |
| 8 | Deployment & Automation | 部署及自動化 |

開發原則：

- Phase 0 至 Phase 5 優先建立基本系統。
- Phase 6 至 Phase 7 開始建立 AI Business Assistant 核心功能。
- Phase 8 建立可重複部署及維護的環境。

官方網站開發與 AI SaaS Backend 可以分開管理，不應為了尚未需要的 AI 功能，讓官方網站承擔不必要的 Backend 複雜度。

## 4. Phase 0 — Repository Preparation

### 4.1 Objective

確認 GitHub Repository 狀態，整理文件及專案目錄。

### 4.2 Tasks

- 檢查 Git Repository。
- 檢查 README.md。
- 檢查 Week 01 文件。
- 檢查 Week 02 文件。
- 檢查 Week 03 文件。
- 確認 .gitignore。
- 確認 Git Branch。
- 確認開發環境。
- 建立必要的專案目錄。

### 4.3 Target Structure

```text
xplore-kaleidoscope/
├── README.md
├── doc/
│   └── 01_business-plan/
│       ├── week-01/
│       ├── week-02/
│       └── week-03/
├── frontend/
│   └── website/
├── backend/
│   └── ai-business-assistant/
├── projects/
│   └── ai-business-assistant/
├── ai-agents/
├── automation/
├── infrastructure/
└── assets/
```

以上為目標結構，不要求一次建立所有空目錄。

> 官網目錄（決議第 10 節，**TODO Pending**）：文件規劃的官網原始碼位置為 `frontend/website/`。xk-website 目前以 Repository 根目錄 `.` 為專案根（`package.json`、`src/` 在根目錄）。是否搬入 `frontend/website/`，或在公司庫以此路徑納管，須專案負責人決定。

### 4.4 Acceptance Criteria

- Repository 可以正常 Clone。
- Git 工作目錄乾淨。
- 文件路徑一致。
- .gitignore 正確。
- 沒有 Secret 被提交。
- 專案目錄規劃確認。

### 4.5 Codex Task

先檢查 Repository，不要直接建立所有目錄或修改既有文件。

提供：

- 現有目錄結構。
- 已存在文件。
- 缺少文件。
- Git 狀態。
- 建議新增及修改項目。

等待確認後再修改。

## 5. Phase 1 — Development Environment

### 5.1 Objective

建立一致的 Local Development Environment。

### 5.2 Technology

Frontend：

- Node.js（24.x，Confirmed，xk-website 已使用）
- npm
- Next.js
- TypeScript

Backend：

- Java LTS
- Spring Boot
- Maven（Confirmed）

Database：

- PostgreSQL
- Docker（本機整合）

Development Tools：

- Git
- GitHub
- Codex
- VS Code 或 IntelliJ IDEA

實際版本應以專案初始化時的官方支援版本及相容性為準，並記錄在專案文件中。文件基準版本（Java 21、Spring Boot 3.5.14、Spring AI 1.1.7、PostgreSQL 17、pgvector 0.8.5）為 **TODO Pending**，產品庫建立後以實際依賴樹驗證。

### 5.3 Tasks

- 確認 Node.js 版本。
- 確認 Java 版本。
- 確認 Maven 版本。
- 確認 Docker。
- 建立 Local Environment 文件。
- 建立 Environment Variable 範本。
- 確認 Secret 管理方式。

### 5.4 Environment Variables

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

OPENAI_API_KEY=
```

規則：

- 提供 .env.example。
- 真正的 .env 不得提交。
- 不得將 API Key 寫入 Source Code。
- 不得將 Production Secret 放在公開設定中。

### 5.5 Acceptance Criteria

- Node.js 正常執行。
- Java 正常執行。
- Maven 正常執行。
- Docker 正常執行。
- 環境變數範本完成。
- Secret 管理原則明確。

## 6. Phase 2 — Frontend Foundation

### 6.1 Objective

建立 XK 官方網站及後續 AI SaaS 共用的 Frontend 開發基礎。

### 6.2 Technology

- Next.js
- React
- TypeScript
- Tailwind CSS
- shadcn/ui
- Lucide Icons

### 6.3 Project Location

```text
frontend/website/
```

> 規劃路徑為 `frontend/website/`。xk-website 現況為 Repository 根目錄（決議第 10 節，**TODO Pending**）。

### 6.4 Tasks

#### Task 2.1 — Next.js Initialization

- 建立 Next.js 專案。
- 使用 App Router。
- 啟用 TypeScript。
- 設定 Tailwind CSS。
- 設定 ESLint。
- 建立基本專案目錄。

#### Task 2.2 — Design System

- 建立 Design Tokens。
- 設定 Brand Colors。
- 設定 Typography。
- 設定 Spacing。
- 設定 Container。
- 建立 XK Logo Component。
- 整合 shadcn/ui。
- 整合 Lucide Icons。

正式 Logo 圖檔尚未定稿，因此必須使用可替換的暫時 Logo Component，不得將臨時圖形標記為正式 Logo。

#### Task 2.3 — Layout

- 建立 Root Layout。
- 建立 Header。
- 建立 Footer。
- 建立 Mobile Navigation。
- 建立 Responsive Container。

#### Task 2.4 — Homepage

- 建立 Homepage。
- 建立 Hero Section。
- 建立 Core Services Section。
- 建立 Technology Stack Section。
- 建立 Contact CTA。
- 完成基本 Responsive Design。

### 6.5 Acceptance Criteria

- npm install 成功。
- npm run dev 成功。
- npm run build 成功。
- npm run lint 成功。
- TypeScript 無錯誤。
- Header / Footer 正常。
- Mobile Navigation 正常。
- 首頁可以正常顯示。
- 品牌視覺符合 Week 02 文件。

### 6.6 Codex Execution

每次只執行一個 Task Group。

Phase 2 不包含正式部署。

## 7. Phase 3 — Backend Foundation

### 7.1 Objective

建立 Spring Boot Backend 基礎架構。

### 7.2 Project Location

```text
backend/ai-business-assistant/
```

### 7.3 Technology

- Java
- Spring Boot
- Maven
- Spring Web
- Spring Validation
- Spring Data JPA
- Spring Boot Actuator
- PostgreSQL Driver

實際 Dependency 版本依建立專案時的相容性確認。

### 7.4 Tasks

#### Task 3.1 — Project Initialization

- 建立 Spring Boot 專案。
- 設定 Java。
- 設定 Maven。
- 加入必要 Dependencies。
- 建立 Application Entry Point。

#### Task 3.2 — Package Structure

建議：

```text
src/main/java/com/xk/aibusinessassistant/
├── AiBusinessAssistantApplication.java
├── config/
├── common/
│   ├── exception/
│   ├── response/
│   └── util/
├── module/
│   ├── system/
│   ├── user/
│   ├── document/
│   ├── chat/
│   ├── organization/   # 後續階段（多租戶採用時）
│   └── knowledge/      # 後續階段（多租戶採用時）
└── infrastructure/
    ├── persistence/
    ├── ai/
    └── storage/
```

初期不必建立尚未使用的所有 Class。`organization`、`knowledge` 模組屬後續階段，單應用階段不預建。

#### Task 3.3 — Health Check and Status API

健康檢查使用 Actuator 標準路徑：

```text
GET /actuator/health
```

- 可用 `/actuator/health/liveness` 與 `/actuator/health/readiness` 細分。
- 公開環境僅開放 `health`，不暴露其他 Actuator 端點。
- 健康檢查不得暴露敏感環境資訊。

建立前端整合驗收用的業務 API：

```text
GET /api/v1/status
```

回傳統一回應格式：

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

#### Task 3.4 — Exception Handling

- 建立 Global Exception Handler。
- 建立統一 Response 與 Error Response（`{code, message, data, timestamp}`，錯誤碼表照決議第 7 節）。
- 建立 Request Validation。
- 建立 Logging 規則。

錯誤碼範圍（建議值）：

| 範圍 | 用途 | 範例 | HTTP |
| --- | --- | --- | --- |
| `0000` | 成功 | | 200、201 |
| `E04xx` | 通用請求錯誤 | `E0400` 參數驗證失敗、`E0401` 未認證、`E0403` 無權限、`E0404` 資源不存在、`E0409` 衝突、`E0429` 請求過多 | 對應 400、401、403、404、409、429 |
| `E05xx` | 系統錯誤 | `E0500` 系統錯誤、`E0503` 服務暫時不可用 | 500、503 |
| `E1xxx` | 業務邏輯錯誤 | `E1001` 範例 | 400 |
| `E2xxx` | AI 與外部服務 | `E2001` 模型逾時、`E2002` 供應商限流、`E2003` 供應商認證失敗 | 502、503、504 |

錯誤回應範例（HTTP 400）：

```json
{
  "code": "E0400",
  "message": "參數驗證失敗",
  "data": null,
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

### 7.5 Acceptance Criteria

- Maven Build 成功。
- Spring Boot 正常啟動。
- `/actuator/health` 正常。
- `/api/v1/status` 回傳統一回應格式。
- Exception Handling 正常。
- Request Validation 正常。
- 沒有 Secret 寫入 Source Code。

## 8. Phase 4 — Database Integration

### 8.1 Objective

建立 PostgreSQL 資料庫及 Backend Database Integration。

### 8.2 Technology

- PostgreSQL
- Spring Data JPA
- Flyway（選型 Confirmed）
- Docker（本機整合）

### 8.3 Tasks

#### Task 4.1 — PostgreSQL

- 建立 PostgreSQL Container（本機整合）。
- 建立 Database。
- 建立 Application Database User。
- 設定 Environment Variables。
- 確認 Backend Database Connection。

#### Task 4.2 — Migration

- 建立 Initial Migration。
- 套用 Migration Naming Convention（決議第 8 節）。
- 測試 Migration。

命名規則：

- 格式為 `V<遞增整數>__<動詞_名詞>.sql`，描述使用 snake_case，版本與描述之間為兩個底線。
- 已套用的 migration 不得修改，修正以新版本處理。
- 使用具權限帳號建立擴充，應用帳號只取得必要權限。

建議序列（單應用階段）：

| 版本 | 檔名 | 內容 |
| --- | --- | --- |
| V1 | `V1__enable_extensions.sql` | `vector`、`uuid-ossp` 等擴充 |
| V2 | `V2__create_document_tables.sql` | 文件與處理狀態 |
| V3 | `V3__create_vector_store.sql` | Spring AI PgVectorStore（AI 階段） |
| V4 之後 | `V4__create_user_tables.sql` 等 | 使用者與認證（採用後） |
| 後續階段（多租戶採用時） | `V<n>__create_organization_tables.sql` | Organization 相關資料表 |

#### Task 4.3 — Initial Data Model

單應用階段，依實際產品需求逐步建立：

- Document
- Conversation
- Message
- AI Usage
- User（採用認證後）

後續階段（多租戶採用時）：

- Organization
- Organization Membership
- Knowledge Base

> 多租戶屬後續階段。AI 在符合決議第 4 節條件時應主動提出多租戶建議，須經專案負責人同意。

注意：

正式資料表、關聯、索引及後續多租戶的 Tenant Isolation 規格，必須先完成 Database Design 文件及必要安全決策，不應直接依本清單推測完整 Schema。

### 8.4 Acceptance Criteria

- PostgreSQL 正常啟動。
- Backend 能連線。
- Database Migration 成功。
- Repository 可以正常存取資料。
- Database Credentials 使用環境變數。
- 資料庫不對 Public Internet 開放。

## 9. Phase 5 — Frontend / Backend Integration

### 9.1 Objective

建立 Next.js 與 Spring Boot 的正式 API 整合。

### 9.2 Tasks

- 確認 API Base URL。
- 建立 Frontend API Client。
- 設定 CORS。
- 建立統一 Error Handling（依 `{code, message, data, timestamp}` 解析）。
- 建立 Request / Response DTO。
- 建立 API Documentation。
- 建立 Frontend API Integration Test。

### 9.3 Initial API

```text
GET /api/v1/status
```

Frontend 呼叫 Backend `/api/v1/status`，顯示基本連線狀態。服務存活與否由 `/actuator/health` 判斷，不屬於此 API 的職責。

後續依需求增加：

```text
/api/v1/auth
/api/v1/users
/api/v1/documents
/api/v1/chat
/api/v1/usage
```

後續階段（多租戶採用時）：

```text
/api/v1/organizations
/api/v1/knowledge-bases
```

以上為規劃 Endpoint，不代表已實作。認證方案為 **TODO Pending**（候選：Secure Cookie Session、OAuth 2.0／OIDC、JWT；單應用階段建議優先評估 Secure Cookie Session）。

### 9.4 Acceptance Criteria

- Frontend 可以呼叫 Backend `/api/v1/status`。
- CORS 設定正確。
- API Response 格式一致（`{code, message, data, timestamp}`）。
- Error Response 可以正確處理。
- API Base URL 可透過環境變數設定。
- 不存在 Frontend Secret Exposure。

## 10. Phase 6 — AI Integration

### 10.1 Objective

建立 XK AI Business Assistant 的 AI Chat 基礎功能。

### 10.2 Technology

- Spring AI
- OpenAI API
- Spring Boot

### 10.3 Tasks

#### Task 6.1 — Spring AI Integration

- 確認 Spring AI 版本相容性。
- 加入必要 Dependencies。
- 設定 OpenAI API。
- 建立 AI Service。
- 建立 Prompt 管理方式。

#### Task 6.2 — Chat API

建立：

```text
POST /api/v1/chat
```

初期提供：

- User Question。
- AI Response。
- Request Validation。
- Error Handling。
- Timeout Handling。

#### Task 6.3 — Usage Tracking

- 記錄 AI Provider。
- 記錄 Model。
- 記錄 Token Usage。
- 記錄 Request Status。
- 評估使用量限制。

#### Task 6.4 — AI Safety and Reliability

- 限制 Request Size。
- 設定 Timeout。
- 設定 Rate Limit。
- 防止 API Key 洩漏。
- 避免記錄敏感 Prompt。
- 建立 AI Provider Failure Handling（使用 `E2xxx` 錯誤碼）。

### 10.4 Acceptance Criteria

- Backend 能正常呼叫 OpenAI API。
- Frontend 能透過 Backend 使用 Chat API。
- AI API Key 不暴露於 Browser。
- AI Error Handling 正常。
- Usage Tracking 可運作。
- AI Request 有適當限制。

## 11. Phase 7 — RAG Foundation

### 11.1 Objective

建立文件知識庫及 RAG Question Answering 基礎。第一版 RAG 以**單一文件問答**為範圍（見 [2026-11-19 決議](../../decisions/2026-11-19.md)）。

### 11.2 Technology

- Spring AI
- PostgreSQL
- pgvector（選型 Confirmed；版本 0.8.5 為 TODO Pending，正式導入前確認相容性）
- OpenAI Embeddings

### 11.3 Tasks

#### Task 7.1 — Document Management

- 建立 Document Metadata。
- 建立 Document Upload API。
- 建立 File Validation。
- 建立檔案儲存機制。
- 建立 Processing Status。

#### Task 7.2 — Document Processing

- 建立 Text Extraction。
- 建立 Document Chunking。
- 建立 Embedding Generation。
- 建立 Processing Error Handling。

#### Task 7.3 — Vector Retrieval

- 評估 pgvector。
- 建立 Vector Storage。
- 建立 Similarity Search。
- 建立 Metadata Filtering（單一文件範圍）。

後續階段（多租戶採用時）：

- 建立 Organization Isolation。

#### Task 7.4 — RAG Question Answering

- 建立 Retrieval Service。
- 建立 Context Assembly。
- 建立 RAG Prompt。
- 建立 Source References（`data.references`）。
- 建立 No Relevant Context Handling。

文件缺少依據時，仍屬成功回應：`code` 為 `"0000"`，`data.answer` 為「待確認」，`data.references` 為空陣列。

### 11.4 Acceptance Criteria

- 可以上傳支援格式的文件。
- 可以完成文件解析。
- 可以建立 Embeddings。
- 可以執行 Vector Search。
- AI 回答可以附上來源。
- 無相關資料時不應捏造來源。

後續階段（多租戶採用時）：

- 不同 Organization 的資料不可互相存取。

> Organization Isolation 採用後，必須透過 Backend 權限檢查及資料層約束驗證，不可只依賴 Frontend。AI 在符合決議第 4 節條件時應主動提出多租戶建議，須經專案負責人同意。

## 12. Phase 8 — Deployment & Automation

### 12.1 Objective

建立可維護的部署環境及自動化工作流程。

### 12.2 Technology

- GitHub Pages（官網階段一，Confirmed）
- Vercel（正式上線，Confirmed 方向；實際部署 TODO Pending）
- Docker、Docker Compose（本機整合與備援範例）
- Cloud VPS（**TODO Pending**，備援）
- GitHub
- n8n

### 12.3 託管策略（決議第 1 節）

| 階段 | 託管 | 說明 | 狀態 |
| --- | --- | --- | --- |
| 階段一：快速佈署 | GitHub Pages | 靜態網站。xk-website 以 GitHub Actions 執行 `npm run build:pages`，輸出 `out/`，預設路徑 `/xk-website`。 | Confirmed |
| 階段二：正式上線 | Vercel | Next.js preset、Repository 根目錄 `.`、production branch `main`。Vercel Team／Project 尚未指定。 | Confirmed（方向）；實際部署 TODO Pending |
| 正式上線的後端與資料庫 | Vercel | 專案負責人要求一併以 Vercel 佈署。實作方式尚未決定。 | TODO Pending |

備註：

- Vercel Functions 支援的執行環境未列出 Java。Spring Boot 長駐 JVM 服務是否能在 Vercel 執行，須於正式上線前驗證。
- 資料庫可由 Vercel Marketplace 提供（例如 Neon Postgres）。pgvector 支援與 Flyway 相容性待驗證。
- Cloud VPS（Docker Compose、Nginx）可作為本機整合、staging 或 Vercel 方案不可行時的備援，不再視為正式上線的既定方案。
- GitHub Pages 為靜態匯出，無法使用 Next.js 的 SSR 與 API routes。切換 Vercel 時須重新驗收。

### 12.4 Tasks

#### Task 8.1 — Docker Deployment（本機整合與備援範例）

- 建立 Backend Dockerfile。
- 建立 Docker Compose。
- 建立 PostgreSQL Service。
- 建立 Internal Network。
- 設定 Persistent Volume。
- 設定 Health Check（`/actuator/health`）。

#### Task 8.2 — Frontend Deployment

- 階段一：以 GitHub Actions 佈署至 GitHub Pages。
- 階段二：整合 GitHub 與 Vercel。
- 設定 Vercel Project。
- 設定 Environment Variables。
- 設定 Domain。
- 測試 Preview Deployment。

#### Task 8.3 — Backend Deployment（TODO Pending）

正式上線的後端與資料庫託管尚未決定（見 12.3）。以下為備援（Cloud VPS）範例，採用前須取得專案負責人同意：

- 準備 Cloud VPS。
- 設定 Docker Environment。
- 設定 HTTPS。
- 設定 Reverse Proxy。
- 設定 Database Backup。
- 建立 Health Monitoring。

#### Task 8.4 — Automation

- 評估 n8n 部署。
- 建立 Authenticated Webhook。
- 建立 Notification Workflow。
- 建立 Scheduled Workflow。
- 建立 Execution Monitoring。

### 12.5 Acceptance Criteria

- Frontend 可以部署至 GitHub Pages（階段一）。
- Frontend 可以部署至 Vercel（正式上線）。
- Backend 與資料庫部署方式確認後可以部署（TODO Pending）。
- HTTPS 正常。
- Database 不直接暴露至 Public Internet。
- Backup / Restore 流程經過測試。
- Docker Services 可以正常重啟（本機整合）。
- 部署流程有文件紀錄。

正式 DNS 修改、正式環境部署及可能造成服務中斷的操作，必須經創辦人明確同意。

## 13. Git Workflow

### 13.1 Branch Strategy

初期採用簡單 Git Workflow。

```text
main
├── feature/frontend-foundation
├── feature/backend-foundation
├── feature/database-integration
├── feature/ai-integration
└── feature/rag-foundation
```

main 作為穩定分支。

功能開發在 Feature Branch 執行，驗收後再合併。

### 13.2 Commit Convention

採用 Conventional Commits。

格式：

```text
<type>(<scope>): <description>
```

例如：

```text
feat(frontend): initialize nextjs project

feat(backend): initialize spring boot project

feat(database): add initial database migration

feat(ai): integrate spring ai with openai

feat(rag): implement document retrieval

fix(api): handle invalid request parameters

docs(week-03): add implementation roadmap

chore(infrastructure): add docker compose configuration
```

### 13.3 Commit Rules

- 每個功能完成後建立 Commit。
- 不要將無關變更混在同一 Commit。
- 不提交 Secret。
- 不直接覆蓋未驗收的穩定版本。
- Commit Message 必須描述實際變更。
- 不可宣稱未執行的測試已通過。

## 14. Codex Execution Strategy

### 14.1 General Rules

Codex 每次任務必須：

- 先讀取相關 Architecture 文件。
- 檢查 Repository 現況。
- 確認工作範圍。
- 僅修改本次任務必要檔案。
- 執行適當測試。
- 回報修改內容。
- 回報測試結果。
- 列出待處理問題。

不得一次要求 Codex 完成所有 Phase。

### 14.2 Standard Codex Task Template

每次交付 Codex 的工作指令應包含：

#### Objective

本次工作目標。

#### References

需要閱讀的 Markdown 文件。

#### Scope

允許修改的目錄及檔案。

#### Requirements

具體技術要求。

#### Restrictions

禁止修改的項目。

#### Acceptance Criteria

完成標準。

#### Testing

需要執行的測試指令。

#### Deliverables

需要回報的檔案清單、測試結果及問題。

### 14.3 Codex Completion Report

每個 Task 完成後，要求 Codex 回報：

```text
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
```

## 15. Priority and Workload Management

XK 為一人公司，依實際可投入工時安排，必須控制同時進行的工作數量。

建議：

- 同一時間只進行一個主要開發 Phase。
- 每次 Codex 任務以一個明確交付成果為主。
- 優先完成可以實際運作的功能。
- 暫緩非必要功能。
- 避免過早建立複雜的 Microservices。
- 避免過早導入完整訂閱與付款系統。
- 優先建立可重複使用的共用元件。

建議開發優先順序：

1. 官方網站。
2. Backend 基礎。
3. Database。
4. Frontend / Backend Integration。
5. AI Chat。
6. RAG。
7. SaaS Management（多租戶為後續階段）。
8. Subscription / Payment。
9. Workflow Automation 擴充。

實際優先順序應依官方網站上線、客戶專案及產品驗證需求調整。

## 16. Risk Management

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Architecture Drift | 系統方向不一致 | 依架構文件開發 |
| Scope Creep | 開發時間失控 | 限制每次任務範圍 |
| AI Cost | API 成本增加 | Usage Tracking |
| Data Leakage | 文件或企業資料外洩 | Backend 權限檢查；多租戶採用時加入 Organization Isolation（後續階段） |
| Secret Exposure | API Key 洩漏 | Environment Variables |
| Database Failure | 資料遺失 | Backup / Restore |
| Deployment Failure | 服務中斷 | Staging / Rollback |
| Dependency Conflict | Build 失敗 | Version Compatibility Check |
| Hosting Uncertainty | 正式上線後端與資料庫方案不可行 | 提早驗證 Vercel 方案，保留 VPS 備援（TODO Pending） |
| Solo Founder Overload | 維護負擔增加 | Incremental Development |

## 17. Definition of Done

每個 Phase 必須符合以下原則：

- 功能符合規格。
- 程式碼已完成 Review。
- Build 成功。
- Lint 成功（適用時）。
- Type Check 成功（適用時）。
- Automated Tests 通過（適用時）。
- Environment Variables 已文件化。
- Secret 未提交。
- README 或相關文件已更新。
- Git Changes 已整理。
- 已取得創辦人驗收。

文件中的驗收清單完成，只代表相應開發工作通過驗收，不可將規劃文件的完成誤認為程式實作完成。

## 18. Final Milestones

| Milestone | Deliverable |
| --- | --- |
| M0 | Repository Ready |
| M1 | Development Environment Ready |
| M2 | XK Website Foundation |
| M3 | Spring Boot Foundation |
| M4 | PostgreSQL Integration |
| M5 | Frontend / Backend Integration |
| M6 | AI Chat MVP |
| M7 | RAG MVP |
| M8 | Deployment Foundation |

完成 M2 後，即可先讓 XK 官方網站持續推進，不必等待 AI SaaS 全部完成。

完成 M6、M7 後，再安排企業 Pilot Customer 驗證（對應 Week 06 Business Validation）。

## 19. Conclusion

Xplore Kaleidoscope 的技術實作採取漸進式開發策略。

核心原則：

- 先建立穩定的基礎架構。
- 再建立 Frontend / Backend 整合。
- 接著導入 AI。
- 最後擴充 RAG、SaaS 及自動化能力。

每個階段都必須有明確的交付成果及驗收標準。

Codex 是開發協作工具，不應取代架構審核及創辦人的最終決策。

初期以可運作、可維護、可交付為優先，預設採單應用（單租戶）。

長期逐步發展 XK AI Business Assistant，建立可持續營運的 AI SaaS 產品。

**Xplore Kaleidoscope**

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
