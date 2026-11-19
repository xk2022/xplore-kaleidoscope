Technical Decisions
Xplore Kaleidoscope 技術決策紀錄
Project: Xplore Kaleidoscope
Abbreviation: XK
Repository: xplore-kaleidoscope
Document: Technical Decisions
Version: 1.0
Status: Initial Decision Register
Language: Traditional Chinese
Last Updated: 2026-11-19

1. 文件目的

本文件用於記錄 Xplore Kaleidoscope 專案的技術決策、技術限制、實作規範及待確認事項。

主要目的：

建立統一的技術決策依據。
避免不同開發階段使用不一致的技術。
明確區分已確認與尚未確認的技術項目。
提供 Codex 可遵循的開發規範。
降低技術選型及架構變更造成的返工。
確保系統符合一人公司長期維護需求。
為未來 XK AI Business Assistant SaaS 預留擴充能力。

本文件是技術決策紀錄，不取代各模組的詳細 Architecture 文件。

2. Decision Classification

所有技術決策分為以下四種狀態。

2.1 Confirmed

代表已經確認的技術方向。

Codex 不得自行替換。

例如：

Next.js
React
TypeScript
Tailwind CSS
shadcn/ui
Java
Spring Boot
Spring AI
PostgreSQL
OpenAI API
Docker
Vercel
Cloud VPS
GitHub
2.2 Proposed

代表已提出具體建議，但尚未正式確認。

Codex 不得直接視為正式決策。

2.3 Pending

代表尚待確認的項目。

若開發工作涉及該項目，必須先提出建議及影響分析。

2.4 Deprecated

代表已經不再採用的技術或設計。

保留紀錄，避免未來重新採用已經淘汰的方案。

3. Confirmed Technology Decisions

以下技術方向已經確認。

3.1 Frontend
ID Category Technology Status
TD-001 Framework Next.js Confirmed
TD-002 UI Library React Confirmed
TD-003 Language TypeScript Confirmed
TD-004 Styling Tailwind CSS Confirmed
TD-005 UI Components shadcn/ui Confirmed
TD-006 Icons Lucide Icons Confirmed
TD-007 Hosting Vercel Confirmed
Implementation Rules
使用 Next.js App Router。
使用 TypeScript。
使用 Tailwind CSS。
使用 shadcn/ui 建立共用 UI Components。
使用 Lucide Icons。
保持 Responsive Design。
優先使用可重複利用的 Components。
避免過度複雜的 Frontend State Management。
官方網站優先考慮 SEO 及載入效能。

不得自行改成其他 Frontend Framework。

3.2 Backend
ID Category Technology Status
TD-008 Language Java Confirmed
TD-009 Framework Spring Boot Confirmed
TD-010 AI Framework Spring AI Confirmed
TD-011 API REST API Confirmed
TD-012 Build Tool Maven Proposed
Implementation Rules
使用 Java。
使用 Spring Boot。
使用 Spring AI。
前後端透過 REST API 整合。
Backend 負責 Business Logic。
Backend 負責 AI Provider Integration。
Backend 負責資料存取及權限驗證。
使用模組化架構。
初期避免不必要的 Microservices。
3.3 Database
ID Category Technology Status
TD-013 Primary Database PostgreSQL Confirmed
TD-014 Alternative Database MySQL Confirmed
TD-015 Vector Search pgvector Proposed
TD-016 Database Migration Flyway Proposed
Implementation Rules
XK AI Business Assistant 以 PostgreSQL 為主要資料庫。
MySQL 依客戶專案需求使用。
資料庫 Schema 必須版本化管理。
不得直接修改正式環境資料庫而不留下紀錄。
Database Migration 必須可追蹤。
SaaS 資料必須具備 Organization 關聯。
必須考慮 Multi-tenant Data Isolation。

pgvector 為建議的 PostgreSQL 向量搜尋方案，正式導入時仍需確認版本及部署相容性。

3.4 AI
ID Category Technology Status
TD-017 Primary AI Provider OpenAI API Confirmed
TD-018 Alternative AI Provider Claude Optional
TD-019 AI Framework Spring AI Confirmed
TD-020 Knowledge Retrieval RAG Confirmed
TD-021 AI Agents AI Agents Confirmed
TD-022 Workflow Automation n8n Confirmed
Implementation Rules
AI API Key 僅能存放於 Backend。
AI Provider Integration 必須集中管理。
AI Request 必須具備 Timeout。
AI Usage 必須可以追蹤。
AI Cost 必須可以統計。
RAG 必須支援 Source References。
AI 回答必須區分檢索內容與模型生成內容。
涉及企業資料的 AI 操作必須執行權限檢查。
3.5 Infrastructure
ID Category Technology Status
TD-023 Frontend Hosting Vercel Confirmed
TD-024 Backend Hosting Cloud VPS Confirmed
TD-025 Container Docker Confirmed
TD-026 Source Control GitHub Confirmed
TD-027 Automation GitHub Actions Proposed
Implementation Rules
Next.js 使用 Vercel 部署。
Spring Boot 使用 Cloud VPS 部署。
Docker 用於服務容器化。
GitHub 作為主要 Source Repository。
CI/CD 採取可追蹤及可回復的流程。
Production Deployment 必須經過人工授權。4. Architecture Decisions
4.1 Frontend / Backend Separation

Decision ID: AD-001

Status: Confirmed

採用 Frontend / Backend Separation。

Frontend：

Next.js。
React。
TypeScript。

Backend：

Java。
Spring Boot。
Spring AI。

兩者透過 HTTPS REST API 溝通。

理由：

Frontend 與 Backend 可獨立開發。
可支援不同客戶專案。
可獨立部署。
方便未來增加 SaaS Web Application。
降低 UI 與 Business Logic 耦合。
4.2 Modular Monolith

Decision ID: AD-002

Status: Confirmed as Initial Architecture Direction

初期 Backend 採用 Modular Monolith。

理由：

適合一人公司開發。
降低部署複雜度。
減少維護負擔。
保持模組責任清晰。
未來可以依實際需求拆分服務。

初期不採用完整 Microservices Architecture。

4.3 API Versioning

Decision ID: AD-003

Status: Proposed

建議 API 使用：

/api/v1

理由：

保持 API 相容性。
支援未來 API 演進。
降低 Frontend / Backend 同步更新的風險。

正式實作時確認 API Naming Convention。

4.4 Multi-tenant Architecture

Decision ID: AD-004

Status: Confirmed as SaaS Requirement

XK AI Business Assistant 正式 SaaS 版本必須支援 Multi-tenancy。

基本原則：

Organization 為主要資料隔離單位。
User 必須具備 Organization Membership。
每個 Organization 只能存取授權範圍內的資料。
Knowledge Base 必須具備 Organization Scope。
RAG Retrieval 必須執行權限過濾。
Usage Records 必須能依 Organization 統計。

實作細節仍需透過 Database Design 文件確認。

4.5 AI Provider Abstraction

Decision ID: AD-005

Status: Proposed

建議 Backend 建立統一 AI Provider Integration Layer。

目的：

降低對單一 Provider 的耦合。
統一處理 Timeout。
統一處理錯誤。
統一記錄 Usage。
支援未來整合 Claude。

不得為了 Provider Abstraction 建立不必要的複雜框架。

5. Development Standards
   5.1 Frontend Standards
   使用 TypeScript Strict Mode。
   使用 ESLint。
   遵循一致的 Component Naming。
   優先使用 Server Components。
   需要互動時才使用 Client Components。
   使用共用 Design Tokens。
   避免重複 CSS。
   不將 API Key 放入 Client Bundle。
   不直接從 Browser 存取 Database。
   表單必須具備 Validation。
   非同步操作必須具備 Loading、Success、Error 狀態。
   5.2 Backend Standards
   使用清楚的 Package Structure。
   Controller 負責 HTTP Layer。
   Service 負責 Business Logic。
   Repository 負責資料存取。
   使用 DTO 隔離 API Contract。
   使用 Bean Validation。
   統一 Exception Handling。
   統一 Logging。
   避免將 Entity 直接暴露為 API Response。
   敏感資料不得寫入 Log。
   5.3 Database Standards
   使用清楚的 Table Naming。
   建立 Primary Key。
   建立必要的 Foreign Key。
   建立必要的 Index。
   避免不必要的重複資料。
   使用 Migration 管理 Schema。
   所有企業資料必須明確定義存取範圍。
   不得將正式資料庫憑證提交至 Repository。
   5.4 API Standards
   使用 RESTful Naming。
   使用 JSON。
   使用正確 HTTP Status Code。
   Request 必須進行 Validation。
   Error Response 必須一致。
   必須考慮 Timeout。
   必須設定適當的 Rate Limit。
   API 必須有文件。
   不得回傳內部 Stack Trace。
6. Security Decisions
   6.1 Secret Management

Decision ID: SD-001

Status: Confirmed

所有敏感資訊不得提交至 GitHub。

包括：

OpenAI API Key。
Database Password。
JWT Secret。
SSH Private Key。
OAuth Secret。
Payment Gateway Secret。
VPS Credentials。

應使用：

Environment Variables。
GitHub Actions Secrets。
Vercel Environment Variables。
VPS Secret Configuration。
6.2 Authentication

Decision ID: SD-002

Status: Pending

尚未正式確認 SaaS Authentication Strategy。

候選方案：

Secure Cookie Session。
OAuth 2.0 / OpenID Connect。
JWT。

評估原則：

Security。
Implementation Complexity。
Session Management。
Multi-tenant Authorization。
Frontend / Backend Integration。
Long-term Maintenance。

Codex 不得在正式產品開發時自行選擇並定案。

6.3 Authorization

Decision ID: SD-003

Status: Confirmed

Backend 必須執行 Authorization。

不可只依靠 Frontend 隱藏功能或按鈕。

必須驗證：

User Identity。
Organization Membership。
User Role。
Resource Ownership。
Resource Permission。
6.4 File Upload Security

Decision ID: SD-004

Status: Confirmed as Requirement

文件上傳功能必須考慮：

File Type Validation。
File Size Limit。
File Name Sanitization。
File Access Control。
Malware Scanning Strategy。
Storage Permission。
Document Processing Failure Handling。7. Deployment Decisions
7.1 Environment Separation

Decision ID: DD-001

Status: Proposed

建議區分：

Environment Purpose
Local 開發
Test 自動化測試
Staging 預正式環境
Production 正式服務

不同環境必須使用獨立的 Credentials。

7.2 Docker Compose

Decision ID: DD-002

Status: Proposed

初期建議使用 Docker Compose 管理：

Spring Boot。
PostgreSQL。
n8n。

適合初期 Cloud VPS 部署。

不需要在第一階段導入 Kubernetes。

7.3 Database Backup

Decision ID: DD-003

Status: Confirmed as Requirement

Production Database 必須具備：

Automated Backup。
Backup Retention Policy。
Backup Integrity Verification。
Recovery Procedure。
Periodic Restore Test。

備份檔案不得只儲存在同一個 VPS。

具體頻率及保留期間待確認。

7.4 Production Deployment Approval

Decision ID: DD-004

Status: Confirmed

Codex 不得未經同意：

部署 Production。
修改 DNS。
修改正式環境設定。
刪除正式資料。
執行不可逆 Database Migration。

Production Deployment 必須經人工授權。

8. Pending Technical Decisions

以下項目尚未正式確認。

ID Decision Recommended Direction Status
PD-001 Node.js Version 使用受支援的 LTS 版本 Pending
PD-002 Next.js Version 使用穩定正式版本 Pending
PD-003 Java Version 使用受支援的 LTS 版本 Pending
PD-004 Spring Boot Version 選擇與 Java 相容的穩定版本 Pending
PD-005 Spring AI Version 與 Spring Boot 相容 Pending
PD-006 PostgreSQL Version 使用受支援的正式版本 Pending
PD-007 pgvector Version 與 PostgreSQL 相容 Pending
PD-008 Authentication Secure Session / OAuth / JWT Pending
PD-009 Database Migration Flyway Pending
PD-010 Reverse Proxy Nginx / Caddy Pending
PD-011 Object Storage VPS Storage / S3-compatible Pending
PD-012 Monitoring 初期 Logs + VPS Monitoring Pending
PD-013 Payment Gateway 依台灣及海外市場需求選擇 Pending
PD-014 Email Service Transactional Email Provider Pending
PD-015 CI/CD GitHub Actions Pending
PD-016 API Documentation OpenAPI Pending
PD-017 Frontend Testing Vitest / Playwright 評估 Pending
PD-018 Backend Testing JUnit / Spring Boot Test Proposed

若 Pending 項目影響目前開發，Codex 必須先提出具體建議，不得直接修改整體架構。

9. Decision Approval Rules

技術決策依照影響程度分為三類。

9.1 Low Impact

例如：

Component Naming。
Local Utility Functions。
非架構性程式碼整理。
一般 UI 細節。

Codex 可以在既有規範下自行處理。

9.2 Medium Impact

例如：

新增一般 Library。
調整 Module Structure。
修改 API Contract。
新增 Database Table。
調整 Build Configuration。

Codex 必須在工作摘要中說明原因及影響。

涉及跨模組契約或既有資料相容性時，應先取得同意。

9.3 High Impact

例如：

更換技術堆疊。
更換 Database。
修改 Authentication Strategy。
改變 Multi-tenant Design。
引入 Microservices。
修改 Production Infrastructure。
修改 DNS。
執行 Production Deployment。
刪除或遷移正式資料。

必須取得專案負責人明確同意。

10. Architecture Decision Record

未來重要技術決策應建立 ADR。

建議目錄：

doc/01_business-plan/week-03/adr/

命名格式：

ADR-001-decision-title.md

ADR 格式：

markdown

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

建議優先建立：

ADR-001: Modular Monolith Architecture
ADR-002: Frontend and Backend Separation
ADR-003: PostgreSQL as Primary Database
ADR-004: AI Provider Integration Strategy
ADR-005: Multi-tenant Data Isolation

注意：ADR 為建議的後續文件，尚未建立或正式核准。

11. Codex Development Rules

Codex 必須遵守：

開發前讀取本文件。
讀取對應 Architecture 文件。
先檢查實際 Repository。
不得更換 Confirmed 技術。
不得將 Proposed 視為 Confirmed。
不得自行決定 Pending 項目。
不得擅自修改商業文件。
不得提交 Secret。
不得執行未授權的 Production 操作。
每個階段完成後執行必要測試。
提供修改檔案清單。
提供 Build、Lint、Test 結果。
回報尚未完成的項目。
遇到文件衝突時停止相關修改並提出問題。

Codex 每次完成任務時，應提供：

Implementation Summary。
Modified Files。
Technical Decisions。
Test Results。
Known Issues。
Next Steps。12. Decision Review Process

技術決策應定期檢查。

建議檢查時機：

新模組開始開發前。
新增重大 Dependency 前。
API Contract 變更前。
Database Schema 變更前。
Authentication 開發前。
Production Deployment 前。
發現架構文件衝突時。

不需要為了形式而頻繁修改技術決策。

以實際需求及維護成本作為主要依據。

13. Definition of Done

本文件完成標準：

已確認技術清單。
已建立決策分類。
已整理 Architecture Decisions。
已整理 Security Decisions。
已整理 Deployment Decisions。
已標示 Pending Technical Decisions。
已定義決策核准規則。
已建立 ADR 規範。
已定義 Codex 開發限制。

注意：

本文件完成代表技術決策管理規範已有初版，不代表所有 Pending 項目均已完成選型。

14. Conclusion

Xplore Kaleidoscope 將以已確認的 Next.js、React、TypeScript、Tailwind CSS、shadcn/ui、Java、Spring Boot、Spring AI、PostgreSQL、OpenAI API、Docker、Vercel、Cloud VPS 及 GitHub 作為主要技術基礎。

技術決策管理的核心原則：

已確認的技術不任意替換。
尚未確認的事項明確標示。
重大架構變更必須經過核准。
優先維持系統簡單、穩定及可維護。
以一人公司的實際開發產能為設計前提。
預留企業 AI 應用及 SaaS 的擴充能力。

所有 Codex 開發工作應遵循本文件及相關 Architecture 文件。

Xplore Kaleidoscope

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
