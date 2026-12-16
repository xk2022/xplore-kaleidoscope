# Technical Decisions

> **狀態：已封存**｜僅供溯源，不作現行規範。

# Xplore Kaleidoscope 技術決策紀錄

> 本文件的狀態以 [2026-11-20 決議](../../decisions/2026-11-20.md) 為準。若本文件與決議衝突，以決議為準，並應回頭修正本文件。

| 項目 | 內容 |
| --- | --- |
| Project | Xplore Kaleidoscope |
| Abbreviation | XK |
| Repository | xplore-kaleidoscope |
| Document | Technical Decisions |
| Version | 1.1 |
| Status | Decision Register（依 2026-11-20 決議更新） |
| Language | Traditional Chinese |
| Last Updated | 2026-11-20 |

## 1. 文件目的

本文件用於記錄 Xplore Kaleidoscope 專案的技術決策、技術限制、實作規範及待確認事項。

主要目的：

- 建立統一的技術決策依據。
- 避免不同開發階段使用不一致的技術。
- 明確區分已確認與尚未確認的技術項目。
- 提供 Codex 可遵循的開發規範。
- 降低技術選型及架構變更造成的返工。
- 確保系統符合一人公司長期維護需求。
- 為未來 XK AI Business Assistant SaaS 預留擴充能力。

本文件是技術決策紀錄，不取代各模組的詳細 Architecture 文件。

## 2. Decision Classification

所有技術決策使用以下狀態。定義與 [2026-11-20 決議](../../decisions/2026-11-20.md) 開頭的狀態標記規則一致。

### 2.1 Confirmed

代表已核准，且已在文件或實際儲存庫中有依據的技術方向。

Codex 不得自行替換。

例如：

- Next.js
- React
- TypeScript
- Tailwind CSS
- shadcn/ui
- Java
- Spring Boot
- Spring AI
- PostgreSQL
- OpenAI API
- Docker
- Vercel（正式上線方向）
- GitHub

### 2.2 TODO Pending

代表尚未確認或尚未驗證的項目。原「Proposed」與「Pending」一律歸入此狀態。

- Codex 不得直接視為正式決策。
- 若開發工作涉及該項目，必須先提出建議及影響分析，並取得專案負責人同意。

### 2.3 Deprecated

代表已經不再採用的技術或設計。

保留紀錄，避免未來重新採用已經淘汰的方案。目前沒有項目列為 Deprecated。

## 3. Technology Decisions

以下為技術方向與其狀態。狀態為 TODO Pending 的項目於備註欄說明。

### 3.1 Frontend

| ID | Category | Technology | Status | 備註 |
| --- | --- | --- | --- | --- |
| TD-001 | Framework | Next.js | Confirmed | 版本見 PD-002 |
| TD-002 | UI Library | React | Confirmed | |
| TD-003 | Language | TypeScript | Confirmed | |
| TD-004 | Styling | Tailwind CSS | Confirmed | |
| TD-005 | UI Components | shadcn/ui | Confirmed | |
| TD-006 | Icons | Lucide Icons | Confirmed | |
| TD-007 | Hosting | 官網階段一 GitHub Pages；正式上線 Vercel | Confirmed（GitHub Pages、Vercel 方向）；Vercel 實際部署 TODO Pending | GitHub Pages 為靜態匯出，切換 Vercel 時須重新驗收（決議第 1 節） |

Implementation Rules：

- 使用 Next.js App Router。
- 使用 TypeScript。
- 使用 Tailwind CSS。
- 使用 shadcn/ui 建立共用 UI Components。
- 使用 Lucide Icons。
- 保持 Responsive Design。
- 優先使用可重複利用的 Components。
- 避免過度複雜的 Frontend State Management。
- 官方網站優先考慮 SEO 及載入效能。

不得自行改成其他 Frontend Framework。

### 3.2 Backend

| ID | Category | Technology | Status | 備註 |
| --- | --- | --- | --- | --- |
| TD-008 | Language | Java | Confirmed | 版本見 PD-003 |
| TD-009 | Framework | Spring Boot | Confirmed | 版本見 PD-004 |
| TD-010 | AI Framework | Spring AI | Confirmed | 版本見 PD-005 |
| TD-011 | API | REST API | Confirmed | |
| TD-012 | Build Tool | Maven | Confirmed | |

Implementation Rules：

- 使用 Java。
- 使用 Spring Boot。
- 使用 Spring AI。
- 前後端透過 REST API 整合。
- Backend 負責 Business Logic。
- Backend 負責 AI Provider Integration。
- Backend 負責資料存取及權限驗證。
- 使用模組化架構。
- 初期避免不必要的 Microservices。

### 3.3 Database

| ID | Category | Technology | Status | 備註 |
| --- | --- | --- | --- | --- |
| TD-013 | Primary Database | PostgreSQL | Confirmed | 版本見 PD-006 |
| TD-014 | Alternative Database | MySQL | Confirmed | 依客戶專案需求使用 |
| TD-015 | Vector Search | pgvector | 選型 Confirmed；版本 0.8.5 TODO Pending | 版本為文件基準（見 PD-007） |
| TD-016 | Database Migration | Flyway | Confirmed | |

Implementation Rules：

- XK AI Business Assistant 以 PostgreSQL 為主要資料庫。
- MySQL 依客戶專案需求使用。
- 資料庫 Schema 必須版本化管理。
- 不得直接修改正式環境資料庫而不留下紀錄。
- Database Migration 必須可追蹤。
- 預設採單應用（單租戶），不預建 Organization 相關資料表。多租戶資料隔離屬後續階段（見 AD-004）。
- 企業資料必須明確定義存取範圍。

pgvector 為 PostgreSQL 向量搜尋方案。選型已確認，版本及部署相容性仍需於產品庫建立後驗證。

### 3.4 AI

| ID | Category | Technology | Status | 備註 |
| --- | --- | --- | --- | --- |
| TD-017 | Primary AI Provider | OpenAI API | Confirmed | |
| TD-018 | Alternative AI Provider | Claude | Optional | |
| TD-019 | AI Framework | Spring AI | Confirmed | |
| TD-020 | Knowledge Retrieval | RAG | Confirmed | |
| TD-021 | AI Agents | AI Agents | Confirmed | |
| TD-022 | Workflow Automation | n8n | Confirmed | |

Implementation Rules：

- AI API Key 僅能存放於 Backend。
- AI Provider Integration 必須集中管理。
- AI Request 必須具備 Timeout。
- AI Usage 必須可以追蹤。
- AI Cost 必須可以統計。
- RAG 必須支援 Source References。
- AI 回答必須區分檢索內容與模型生成內容。
- 涉及企業資料的 AI 操作必須執行權限檢查。

### 3.5 Infrastructure

| ID | Category | Technology | Status | 備註 |
| --- | --- | --- | --- | --- |
| TD-023 | Frontend Hosting | 官網階段一 GitHub Pages；正式上線 Vercel | Confirmed（GitHub Pages、Vercel 方向）；Vercel 實際部署 TODO Pending | 同 TD-007 |
| TD-024 | Backend Hosting | Cloud VPS | TODO Pending | 專案負責人要求正式上線後端與資料庫也以 Vercel 佈署，方式待確認，見決議第 1 節。Cloud VPS 改列為備援方案 |
| TD-025 | Container | Docker | Confirmed | |
| TD-026 | Source Control | GitHub | Confirmed | |
| TD-027 | Automation | GitHub Actions | Confirmed | xk-website 已使用 |

Implementation Rules：

- 官網階段一使用 GitHub Pages（GitHub Actions 建置）；正式上線前端使用 Vercel。
- Spring Boot 與資料庫的正式託管為 TODO Pending。Vercel Functions 未列出 Java 執行環境，須於正式上線前驗證。
- Docker 用於服務容器化。
- GitHub 作為主要 Source Repository。
- CI/CD 採取可追蹤及可回復的流程。
- Production Deployment 必須經過人工授權。

## 4. Architecture Decisions

### 4.1 Frontend / Backend Separation

Decision ID: AD-001

Status: Confirmed

採用 Frontend / Backend Separation。

Frontend：

- Next.js。
- React。
- TypeScript。

Backend：

- Java。
- Spring Boot。
- Spring AI。

兩者透過 HTTPS REST API 溝通。

理由：

- Frontend 與 Backend 可獨立開發。
- 可支援不同客戶專案。
- 可獨立部署。
- 方便未來增加 SaaS Web Application。
- 降低 UI 與 Business Logic 耦合。

### 4.2 Modular Monolith

Decision ID: AD-002

Status: Confirmed（Initial Architecture Direction）

初期 Backend 採用 Modular Monolith。

理由：

- 適合一人公司開發。
- 降低部署複雜度。
- 減少維護負擔。
- 保持模組責任清晰。
- 未來可以依實際需求拆分服務。

初期不採用完整 Microservices Architecture。

### 4.3 API Versioning

Decision ID: AD-003

Status: Confirmed

API 使用：

```text
/api/v1
```

理由：

- 保持 API 相容性。
- 支援未來 API 演進。
- 降低 Frontend / Backend 同步更新的風險。

正式實作時確認 API Naming Convention。

### 4.4 Multi-tenant Architecture

Decision ID: AD-004

Status: TODO Pending（後續階段；預設單應用）

預設採用單應用（單租戶），不預建 `organization`、`membership` 等多租戶資料表。多租戶列為後續階段。

AI 協作備註：開發過程中，若符合 [決議第 4 節](../../decisions/2026-11-20.md) 所列條件（兩家以上企業客戶共用同一部署、需要企業帳號與成員角色管理、合約要求資料隔離、開始規劃訂閱或用量計費），AI 應主動向專案負責人提出多租戶建議並說明影響。多租戶屬 High Impact，須經專案負責人同意才能實作。

以下為後續階段採用多租戶時的基本原則：

- Organization 為主要資料隔離單位。
- User 必須具備 Organization Membership。
- 每個 Organization 只能存取授權範圍內的資料。
- Knowledge Base 必須具備 Organization Scope。
- RAG Retrieval 必須執行權限過濾。
- Usage Records 必須能依 Organization 統計。

實作細節仍需透過 Database Design 文件確認。

### 4.5 AI Provider Abstraction

Decision ID: AD-005

Status: TODO Pending

建議 Backend 建立統一 AI Provider Integration Layer。

目的：

- 降低對單一 Provider 的耦合。
- 統一處理 Timeout。
- 統一處理錯誤。
- 統一記錄 Usage。
- 支援未來整合 Claude。

不得為了 Provider Abstraction 建立不必要的複雜框架。

## 5. Development Standards

### 5.1 Frontend Standards

- 使用 TypeScript Strict Mode。
- 使用 ESLint。
- 遵循一致的 Component Naming。
- 優先使用 Server Components。
- 需要互動時才使用 Client Components。
- 使用共用 Design Tokens。
- 避免重複 CSS。
- 不將 API Key 放入 Client Bundle。
- 不直接從 Browser 存取 Database。
- 表單必須具備 Validation。
- 非同步操作必須具備 Loading、Success、Error 狀態。

### 5.2 Backend Standards

- 使用清楚的 Package Structure。
- Controller 負責 HTTP Layer。
- Service 負責 Business Logic。
- Repository 負責資料存取。
- 使用 DTO 隔離 API Contract。
- 使用 Bean Validation。
- 統一 Exception Handling。
- 統一 Logging。
- 避免將 Entity 直接暴露為 API Response。
- 敏感資料不得寫入 Log。

### 5.3 Database Standards

- 使用清楚的 Table Naming。
- 建立 Primary Key。
- 建立必要的 Foreign Key。
- 建立必要的 Index。
- 避免不必要的重複資料。
- 使用 Migration 管理 Schema。
- 所有企業資料必須明確定義存取範圍。
- 不得將正式資料庫憑證提交至 Repository。

### 5.4 API Standards

- 使用 RESTful Naming。
- 使用 JSON。
- 使用正確 HTTP Status Code。
- Request 必須進行 Validation。
- Error Response 必須一致。
- 必須考慮 Timeout。
- 必須設定適當的 Rate Limit。
- API 必須有文件。
- 不得回傳內部 Stack Trace。

## 6. Security Decisions

### 6.1 Secret Management

Decision ID: SD-001

Status: Confirmed

所有敏感資訊不得提交至 GitHub。

包括：

- OpenAI API Key。
- Database Password。
- JWT Secret。
- SSH Private Key。
- OAuth Secret。
- Payment Gateway Secret。
- VPS Credentials。

應使用：

- Environment Variables。
- GitHub Actions Secrets。
- Vercel Environment Variables。
- VPS Secret Configuration。

### 6.2 Authentication

Decision ID: SD-002

Status: TODO Pending

尚未正式確認 Authentication Strategy。

候選方案：

- Secure Cookie Session。
- OAuth 2.0 / OpenID Connect。
- JWT。

備註：單應用階段建議優先評估 Secure Cookie Session。

評估原則：

- Security。
- Implementation Complexity。
- Session Management。
- Authorization（多租戶採用後須納入 Multi-tenant Authorization）。
- Frontend / Backend Integration。
- Long-term Maintenance。

Codex 不得在正式產品開發時自行選擇並定案。

### 6.3 Authorization

Decision ID: SD-003

Status: Confirmed

Backend 必須執行 Authorization。

不可只依靠 Frontend 隱藏功能或按鈕。

必須驗證：

- User Identity。
- Organization Membership（多租戶採用後）。
- User Role。
- Resource Ownership。
- Resource Permission。

### 6.4 File Upload Security

Decision ID: SD-004

Status: Confirmed（Requirement）

文件上傳功能必須考慮：

- File Type Validation。
- File Size Limit。
- File Name Sanitization。
- File Access Control。
- Malware Scanning Strategy。
- Storage Permission。
- Document Processing Failure Handling。

## 7. Deployment Decisions

### 7.1 Environment Separation

Decision ID: DD-001

Status: TODO Pending

建議區分：

| Environment | Purpose |
| --- | --- |
| Local | 開發 |
| Test | 自動化測試 |
| Staging | 預正式環境 |
| Production | 正式服務 |

不同環境必須使用獨立的 Credentials。

### 7.2 Docker Compose

Decision ID: DD-002

Status: TODO Pending

初期建議使用 Docker Compose 管理：

- Spring Boot。
- PostgreSQL。
- n8n。

適合本機整合、staging 或 Cloud VPS 備援部署。

不需要在第一階段導入 Kubernetes。

### 7.3 Database Backup

Decision ID: DD-003

Status: Confirmed（Requirement）

Production Database 必須具備：

- Automated Backup。
- Backup Retention Policy。
- Backup Integrity Verification。
- Recovery Procedure。
- Periodic Restore Test。

備份檔案不得只儲存在同一個 VPS。

具體頻率及保留期間待確認。

### 7.4 Production Deployment Approval

Decision ID: DD-004

Status: Confirmed

Codex 不得未經同意：

- 部署 Production。
- 修改 DNS。
- 修改正式環境設定。
- 刪除正式資料。
- 執行不可逆 Database Migration。

Production Deployment 必須經人工授權。

## 8. TODO Pending Technical Decisions

以下項目為 TODO Pending。

| ID | Decision | Recommended Direction | 備註 | Status |
| --- | --- | --- | --- | --- |
| PD-002 | Next.js Version | 使用穩定正式版本 | 待產品前端建立後確認 | TODO Pending |
| PD-003 | Java Version | Java 21 | 文件基準值；產品庫建立後以實際依賴樹驗證 | TODO Pending |
| PD-004 | Spring Boot Version | Spring Boot 3.5.14 | 文件基準值；產品庫建立後以實際依賴樹驗證 | TODO Pending |
| PD-005 | Spring AI Version | Spring AI 1.1.7 | 文件基準值；產品庫建立後以實際依賴樹驗證 | TODO Pending |
| PD-006 | PostgreSQL Version | PostgreSQL 17 | 文件基準值；產品庫建立後以實際依賴樹驗證 | TODO Pending |
| PD-007 | pgvector Version | pgvector 0.8.5 | 文件基準值（選型已 Confirmed）；產品庫建立後以實際依賴樹驗證 | TODO Pending |
| PD-008 | Authentication | Secure Cookie Session / OAuth 2.0 OIDC / JWT | 單應用階段建議優先評估 Secure Cookie Session（對應 SD-002） | TODO Pending |
| PD-010 | Reverse Proxy | Nginx / Caddy | | TODO Pending |
| PD-011 | Object Storage | VPS Storage / S3-compatible | | TODO Pending |
| PD-012 | Monitoring | 初期 Logs + VPS Monitoring | | TODO Pending |
| PD-013 | Payment Gateway | 依台灣及海外市場需求選擇 | | TODO Pending |
| PD-014 | Email Service | Transactional Email Provider | | TODO Pending |
| PD-016 | API Documentation | OpenAPI | | TODO Pending |
| PD-017 | Frontend Testing | Vitest / Playwright 評估 | | TODO Pending |
| PD-018 | Backend Testing | JUnit / Spring Boot Test | | TODO Pending |
| PD-019 | 後端與資料庫正式託管 | 專案負責人要求以 Vercel 佈署，方式待確認 | 對應 TD-024；見決議第 1 節 | TODO Pending |

已轉為 Confirmed 的項目（不再列於上表）：

| ID | Decision | 結論 | Status |
| --- | --- | --- | --- |
| PD-001 | Node.js Version | Node.js 24.x（xk-website 已使用；產品前端沿用） | Confirmed |
| PD-009 | Database Migration | Flyway（對應 TD-016） | Confirmed |
| PD-015 | CI/CD | GitHub Actions（對應 TD-027；xk-website 已使用） | Confirmed |

若 TODO Pending 項目影響目前開發，Codex 必須先提出具體建議，不得直接修改整體架構。

## 9. Decision Approval Rules

技術決策依照影響程度分為三類。

### 9.1 Low Impact

例如：

- Component Naming。
- Local Utility Functions。
- 非架構性程式碼整理。
- 一般 UI 細節。

Codex 可以在既有規範下自行處理。

### 9.2 Medium Impact

例如：

- 新增一般 Library。
- 調整 Module Structure。
- 修改 API Contract。
- 新增 Database Table。
- 調整 Build Configuration。

Codex 必須在工作摘要中說明原因及影響。

涉及跨模組契約或既有資料相容性時，應先取得同意。

### 9.3 High Impact

例如：

- 更換技術堆疊。
- 更換 Database。
- 修改 Authentication Strategy。
- 改變 Multi-tenant Design。
- 引入 Microservices。
- 修改 Production Infrastructure。
- 修改 DNS。
- 執行 Production Deployment。
- 刪除或遷移正式資料。

必須取得專案負責人明確同意。

## 10. Architecture Decision Record

未來重要技術決策應建立 ADR。

建議目錄：

```text
doc/01_business-plan/week-03/adr/
```

命名格式：

```text
ADR-001-decision-title.md
```

ADR 格式：

```markdown
# ADR-001: Decision Title

## Status

Proposed / Accepted / Deprecated / Superseded

## Context

決策背景。

## Decision

正式採用的方案。

## Alternatives

其他評估方案。

## Consequences

優點、缺點及影響。

## Date

YYYY-MM-DD

## Approved By

Project Owner
```

建議優先建立：

- ADR-001: Modular Monolith Architecture
- ADR-002: Frontend and Backend Separation
- ADR-003: PostgreSQL as Primary Database
- ADR-004: AI Provider Integration Strategy
- ADR-005: Multi-tenant Data Isolation（後續階段）

注意：ADR 為建議的後續文件，尚未建立或正式核准。

## 11. Codex Development Rules

Codex 必須遵守：

- 開發前讀取本文件。
- 讀取對應 Architecture 文件。
- 先檢查實際 Repository。
- 不得更換 Confirmed 技術。
- 不得將 TODO Pending 視為 Confirmed。
- 不得自行決定 TODO Pending 項目。
- 不得擅自修改商業文件。
- 不得提交 Secret。
- 不得執行未授權的 Production 操作。
- 每個階段完成後執行必要測試。
- 提供修改檔案清單。
- 提供 Build、Lint、Test 結果。
- 回報尚未完成的項目。
- 遇到文件衝突時停止相關修改並提出問題。

Codex 每次完成任務時，應提供：

- Implementation Summary。
- Modified Files。
- Technical Decisions。
- Test Results。
- Known Issues。
- Next Steps。

## 12. Decision Review Process

技術決策應定期檢查。

建議檢查時機：

- 新模組開始開發前。
- 新增重大 Dependency 前。
- API Contract 變更前。
- Database Schema 變更前。
- Authentication 開發前。
- Production Deployment 前。
- 發現架構文件衝突時。

不需要為了形式而頻繁修改技術決策。

以實際需求及維護成本作為主要依據。

## 13. Definition of Done

本文件完成標準：

- 已確認技術清單。
- 已建立決策分類。
- 已整理 Architecture Decisions。
- 已整理 Security Decisions。
- 已整理 Deployment Decisions。
- 已標示 TODO Pending Technical Decisions。
- 已定義決策核准規則。
- 已建立 ADR 規範。
- 已定義 Codex 開發限制。

注意：

本文件完成代表技術決策管理規範已有初版，不代表所有 TODO Pending 項目均已完成選型。

## 14. Conclusion

Xplore Kaleidoscope 將以已確認的 Next.js、React、TypeScript、Tailwind CSS、shadcn/ui、Java、Spring Boot、Spring AI、PostgreSQL、OpenAI API、Docker、GitHub 及 Vercel（正式上線方向）作為主要技術基礎。後端與資料庫的正式託管方式為 TODO Pending。

技術決策管理的核心原則：

- 已確認的技術不任意替換。
- 尚未確認的事項明確標示為 TODO Pending。
- 重大架構變更必須經過核准。
- 優先維持系統簡單、穩定及可維護。
- 以一人公司的實際開發產能為設計前提。
- 預留企業 AI 應用及 SaaS 的擴充能力。

所有 Codex 開發工作應遵循本文件及相關 Architecture 文件。

---

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
