# Portfolio Content Strategy

Case 02 的展示內容以 Rotaract 舊版至新版的演進為主，每項已交付功能附實作或驗收紀錄。參見 [Case 02](03_case-02-java-enterprise-system.md)。 [2026-11-19 決議](../../../doc/decisions/2026-11-19.md)。

Xplore Kaleidoscope (XK)

**Brand Slogan:** Explore Possibilities. Create Digital Value.

**Tagline:** Building Digital Solutions with Web, Java & AI.

## 1. 文件目的（Document Purpose）

本文件定義 Xplore Kaleidoscope（以下簡稱 XK）官方網站 Portfolio 頁面的內容架構、作品展示規範及案例介紹方式。

透過一致且專業的作品展示，讓潛在客戶了解 XK 在以下領域的技術能力：

- Website Development
- Java Enterprise Solutions
- System Architecture & Integration
- AI Business Solutions
- Backend Development
- Database Design
- API Integration

Portfolio 不只是展示技術，也應協助潛在客戶理解 XK 如何透過技術解決企業實際問題。

## 2. Portfolio 定位

### 2.1 展示目的

- 展示 XK 的技術實作能力。
- 建立專業且可信賴的品牌形象。
- 展示不同類型的企業數位解決方案。
- 協助客戶理解 XK 的服務範圍。
- 增加潛在客戶聯繫及專案詢價機會。
- 作為未來商業合作及客戶提案的參考。

### 2.2 展示原則

- Business-oriented：以商業問題及解決方案為核心。
- Technology-driven：清楚呈現實際使用的技術。
- Professional：保持專業及一致的品牌形象。
- Honest：清楚區分 Demonstration Project 與真實客戶專案。
- Scalable：內容架構支援未來新增案例。
- Maintainable：使用可重複使用的元件及資料結構。

### 2.3 專案類型標示

所有自行規劃及開發的展示案例，必須標示：

Self-Initiated Demonstration Project

不得將自行開發的展示案例描述成真實客戶委託專案。

不得虛構客戶名稱、客戶評價、營收成效或商業成果。

## 3. Week 03 Portfolio Projects

Week 03 規劃建立三個核心展示案例。

| No. | Project Name | Category |
| --- | --- | --- |
| 01 | XK Corporate Website Showcase | Website Development |
| 02 | XK Enterprise Management System | Java Enterprise Solutions |
| 03 | XK Enterprise Integration Hub | System Integration |

### 3.1 Case 01 — XK Corporate Website Showcase

**Category:** Website Development

**Project Type:** Corporate Website / Business Website

**Description:**

建立現代化、響應式企業網站，展示 XK 在網站規劃、Frontend Development、UI Components、SEO 及網站部署方面的能力。

**Technology Stack:**

- Next.js
- React
- TypeScript
- Tailwind CSS
- shadcn/ui
- Lucide Icons
- Vercel

**Key Features:**

- Corporate Homepage
- Responsive Navigation
- Services Presentation
- Portfolio Showcase
- Contact Form
- SEO Metadata
- Responsive Layout

**Business Value:**

展示企業網站建置能力，協助企業建立專業的數位品牌形象及潛在客戶聯繫管道。

**Related Service:**

R01 — Website Development

**Project Status:**

Demonstration Project — Planned / In Development

### 3.2 Case 02 — XK Enterprise Management System

**Category:** Java Enterprise Solutions

**Project Type:** Enterprise Web Application

**Description:**

規劃及開發企業管理系統展示案例，透過 Java、Spring Boot 及 PostgreSQL 建立具備模組化架構的企業後端服務。

**Technology Stack:**

- Java
- Spring Boot
- Spring Data JPA
- Spring Security
- PostgreSQL
- React / Next.js
- TypeScript
- Docker

**Key Features:**

- User Management
- Role-based Access Control
- Organization Management
- Customer Management
- Business Data Management
- RESTful API
- Database Integration
- Audit Log

**Business Value:**

展示 XK 在企業系統規劃、Java Backend Development、資料庫設計及權限管理方面的技術能力。

**Related Services:**

- R02 — Java Enterprise Solutions
- R03 — System Architecture & Integration

**Project Status:**

Demonstration Project — Planned / In Development

### 3.3 Case 03 — XK Enterprise Integration Hub

**Category:** System Architecture & Integration

**Project Type:** Enterprise API Integration Platform

**Description:**

規劃及開發企業系統整合展示案例，透過統一 API Integration Architecture，展示不同系統之間的資料交換及服務整合能力。

**Technology Stack:**

- Java
- Spring Boot
- Spring Web
- PostgreSQL
- REST API
- Docker
- n8n

**Key Features:**

- API Integration
- Centralized API Management
- External Service Integration
- Data Transformation
- Integration Workflow
- Error Handling
- Logging and Monitoring
- Integration Status Management

**Business Value:**

展示 XK 協助企業整合既有系統、降低資料孤島及建立可維護整合架構的能力。

**Related Services:**

- R02 — Java Enterprise Solutions
- R03 — System Architecture & Integration
- R05 — Maintenance Services

**Project Status:**

Demonstration Project — Planned / In Development

## 4. Portfolio Information Architecture

### 4.1 Sitemap

```text
/portfolio
│
├── /corporate-website
│
├── /enterprise-management
│
└── /enterprise-integration-hub
```

### 4.2 Portfolio Page Structure

Portfolio 首頁包含以下區塊：

- Portfolio Hero
- Introduction
- Featured Projects
- Project Categories
- Technology Overview
- Contact CTA

### 4.3 Portfolio Hero

**Headline:**

Our Work & Digital Solutions

**Subheadline:**

Explore how we combine Web, Java & AI technologies to build practical digital solutions.

繁體中文內容：

透過網站建置、Java 企業系統及系統整合，展示我們如何運用技術打造符合企業需求的數位解決方案。

### 4.4 Introduction

**Section Title:**

Turning Ideas into Digital Solutions

**Content:**

Xplore Kaleidoscope 專注於企業網站開發、Java 系統建置、系統架構及 AI 應用整合。

我們透過實際技術實作與持續探索，建立具備擴充性、可維護性及商業價值的數位解決方案。

本頁展示 XK 自行規劃及開發的技術案例，呈現不同應用場景下的系統設計與開發能力。

## 5. Portfolio Card Specification

### 5.1 Card Information

每個 Portfolio Card 必須包含：

| Field | Description |
| --- | --- |
| Project Name | 專案名稱 |
| Category | 專案分類 |
| Short Description | 簡短介紹 |
| Technology Stack | 使用技術 |
| Project Type | 專案類型 |
| Project Status | 開發狀態 |
| Cover Image | 專案展示圖片 |
| View Details | 案例詳細頁連結 |

### 5.2 Card Example

#### Case 01

XK Corporate Website Showcase

**Category:** Website Development

Modern corporate website built with Next.js and TypeScript.

**Technology:** Next.js, React, TypeScript, Tailwind CSS

**Project Type:** Demonstration Project

**CTA:** View Project

#### Case 02

XK Enterprise Management System

**Category:** Java Enterprise Solutions

A modular enterprise management application powered by Java and Spring Boot.

**Technology:** Java, Spring Boot, PostgreSQL, React

**Project Type:** Demonstration Project

**CTA:** View Project

#### Case 03

XK Enterprise Integration Hub

**Category:** System Integration

An enterprise integration solution designed to connect business systems through centralized APIs.

**Technology:** Java, Spring Boot, PostgreSQL, REST API, n8n

**Project Type:** Demonstration Project

**CTA:** View Project

## 6. Project Detail Page Specification

每個案例應使用一致的內容架構。

### 6.1 Project Overview

包含：

- Project Name
- Project Category
- Project Type
- Project Description
- Project Status

### 6.2 Business Scenario

說明：

- 目標應用情境
- 可能的企業需求
- 企業面臨的問題
- 系統需要解決的核心問題

### 6.3 Proposed Solution

說明：

- 整體解決方案
- 系統架構
- 核心功能
- 技術選擇
- 系統整合方式

### 6.4 Technology Stack

依照實際開發內容展示：

- Frontend
- Backend
- Database
- AI & Automation
- Infrastructure

不應列出尚未實際使用或整合的技術，並將其描述成已完成的功能。

### 6.5 System Architecture

視案例內容展示：

- Architecture Diagram
- Component Diagram
- Data Flow
- API Integration Flow
- Database Design

### 6.6 Screenshots & Demonstration

展示：

- Homepage Screenshot
- Dashboard Screenshot
- Application Interface
- System Architecture Diagram
- API Integration Diagram

所有圖片應為 XK 自行製作、合法取得或具有使用授權的素材。

### 6.7 Development Highlights

說明實際開發的技術重點，例如：

- Component Architecture
- REST API Design
- Database Modeling
- Authentication
- Authorization
- Error Handling
- Responsive Design
- Deployment

### 6.8 Project Status

明確標示：

- Planned
- In Development
- Completed
- Live Demo Available

只有實際部署完成的專案才可以標示 Live Demo Available。

### 6.9 Contact CTA

**Title:**

Have a Similar Project in Mind?

**Description:**

Let's discuss how we can help transform your business ideas into practical digital solutions.

**CTA:**

Contact XK

連結：

`/contact`

## 7. Portfolio Categories

初期分類：

| Category | Description |
| --- | --- |
| Website Development | 企業網站及 Web Application |
| Java Enterprise Solutions | Java 企業系統 |
| System Integration | API 及企業系統整合 |
| AI Business Solutions | AI 應用及自動化 |

未來案例增加後，可依實際作品擴充分類。

## 8. Technology Display Strategy

Portfolio 應依照案例實際使用的技術展示。

### Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS
- shadcn/ui

### Backend

- Java
- Spring Boot
- Spring AI

### Database

- PostgreSQL
- MySQL

### AI & Automation

- OpenAI API
- RAG
- AI Agents
- n8n

### Infrastructure

- Docker
- Vercel
- Cloud VPS
- GitHub

注意：

技術能力展示與個別案例實際使用技術應分開呈現，不應讓訪客誤認為每個案例都使用全部技術。

## 9. Portfolio Content Guidelines

### 9.1 Writing Style

採用：

- Professional
- Clear
- Business-oriented
- Technology-focused
- International-friendly

避免過度使用技術術語。

每個技術特色都應說明其商業用途。

### 9.2 Content Structure

建議案例介紹順序：

- What We Built
- Why It Matters
- How It Works
- Technology Used
- Key Features
- Business Value

### 9.3 Honesty & Transparency

必須遵循：

- 不虛構客戶名稱。
- 不虛構客戶評價。
- 不虛構專案營收。
- 不虛構使用者數量。
- 不虛構系統效能數據。
- 不將 Demo 描述為正式商業產品。
- 不將規劃中的功能描述為已完成。
- 清楚標示自行開發的 Demonstration Project。

## 10. SEO Content Strategy

### 10.1 Portfolio Page

**Suggested Title:**

Portfolio | Digital Solutions & Software Projects | XK

**Suggested Description:**

Explore Xplore Kaleidoscope projects in corporate website development, Java enterprise systems, API integration and digital solutions.

### 10.2 Case 01 SEO

**Title:**

Corporate Website Development Showcase | XK

**Keywords:**

- Corporate Website Development
- Next.js Website
- Responsive Web Design
- Business Website

### 10.3 Case 02 SEO

**Title:**

Java Enterprise Management System | XK

**Keywords:**

- Java Enterprise Development
- Spring Boot
- Enterprise Management System
- Backend API Development

### 10.4 Case 03 SEO

**Title:**

Enterprise API Integration Hub | XK

**Keywords:**

- Enterprise System Integration
- API Integration
- Java Spring Boot
- REST API Architecture

SEO 關鍵字應自然融入內容，不應進行不合理的重複堆疊。

## 11. Frontend Data Structure

Portfolio 案例建議採用集中式資料管理。

建議檔案：

官網庫內的候選路徑 `src/data/projects.ts`

TypeScript 型別範例：

```typescript
export type ProjectStatus = "PLANNED" | "IN_DEVELOPMENT" | "COMPLETED" | "LIVE";

export interface PortfolioProject {
  slug: string;
  title: string;
  category: string;
  description: string;
  technologies: string[];
  projectType: "DEMONSTRATION";
  status: ProjectStatus;
  coverImage: string;
  href: string;
}
```

資料範例：

```typescript
export const projects: PortfolioProject[] = [
  {
    slug: "corporate-website",
    title: "XK Corporate Website Showcase",
    category: "Website Development",
    description: "A modern corporate website built with Next.js and TypeScript.",
    technologies: ["Next.js", "React", "TypeScript", "Tailwind CSS"],
    projectType: "DEMONSTRATION",
    status: "PLANNED",
    coverImage: "/images/portfolio/corporate-website.png",
    href: "/portfolio/corporate-website",
  },
  {
    slug: "enterprise-management",
    title: "XK Enterprise Management System",
    category: "Java Enterprise Solutions",
    description:
      "A modular enterprise management application powered by Java and Spring Boot.",
    technologies: ["Java", "Spring Boot", "PostgreSQL", "React"],
    projectType: "DEMONSTRATION",
    status: "PLANNED",
    coverImage: "/images/portfolio/enterprise-management.png",
    href: "/portfolio/enterprise-management",
  },
  {
    slug: "enterprise-integration-hub",
    title: "XK Enterprise Integration Hub",
    category: "System Integration",
    description:
      "An enterprise integration solution designed to connect business systems through centralized APIs.",
    technologies: ["Java", "Spring Boot", "PostgreSQL", "REST API", "n8n"],
    projectType: "DEMONSTRATION",
    status: "PLANNED",
    coverImage: "/images/portfolio/integration-hub.png",
    href: "/portfolio/enterprise-integration-hub",
  },
];
```

注意：

以上資料為初始範例。

隨著實際開發進度，應更新 Project Status、Technology Stack 及展示圖片，不應長期將已完成專案保留為 PLANNED。

## 12. Development Tasks

### Milestone 1 — Portfolio Content

- 確認三個展示案例名稱。
- 完成三個案例介紹。
- 整理各案例技術堆疊。
- 確認案例狀態。
- 準備展示圖片。

### Milestone 2 — Portfolio UI

- 建立 Portfolio Page。
- 建立 ProjectCard。
- 建立 Project Category。
- 建立 Technology Badges。
- 建立 Portfolio CTA。

### Milestone 3 — Project Detail Pages

- Case 01 Detail Page。
- Case 02 Detail Page。
- Case 03 Detail Page。
- 整理案例架構圖。
- 整理案例 Screenshots。

### Milestone 4 — SEO & Responsive

- Portfolio Metadata。
- Case Detail Metadata。
- Responsive Design。
- Internal Links。
- Open Graph。
- Mobile Testing。

### Milestone 5 — Final Review

- 確認案例內容正確。
- 確認技術資訊正確。
- 確認展示圖片授權。
- 確認 Demo 連結有效。
- 確認聯繫 CTA 正常。
- 確認沒有虛構商業成果。

## 13. Acceptance Criteria

Portfolio 初版完成條件：

| Item | Acceptance Criteria |
| --- | --- |
| Portfolio Page | 頁面正常顯示 |
| Case 01 | 企業網站案例內容完整 |
| Case 02 | Java 系統案例內容完整 |
| Case 03 | 系統整合案例內容完整 |
| Project Cards | 三個案例正常展示 |
| Technology Tags | 技術分類正確 |
| Detail Links | 連結正常 |
| Responsive | Mobile / Desktop 正常 |
| SEO | 基礎 Metadata 完成 |
| CTA | 可正常導向 Contact |
| Transparency | 清楚標示 Demonstration Project |

## 14. Future Expansion

未來可逐步增加：

### Website Projects

- Landing Page Showcase
- Multilingual Website
- E-commerce Website
- Next.js Web Application

### Java Enterprise Projects

- CRM System
- ERP Module
- Inventory Management
- Customer Management
- Workflow Management

### Integration Projects

- Payment API Integration
- CRM / ERP Integration
- Third-party API Integration
- Automated Business Workflow

### AI Projects

- AI Business Assistant
- Enterprise RAG Knowledge Base
- AI Chatbot
- AI Workflow Automation

所有新增案例均以實際完成程度為準。

## 15. Conclusion

XK Portfolio 是 Xplore Kaleidoscope 建立專業品牌形象及開發潛在客戶的重要工具。

Week 03 優先建立三個核心展示案例：

- XK Corporate Website Showcase
- XK Enterprise Management System
- XK Enterprise Integration Hub

三個案例分別展示網站開發、Java 企業系統及系統整合能力，形成完整的企業數位解決方案展示架構。

Portfolio 的核心目的不是單純展示技術，而是讓客戶理解 XK 能夠如何透過技術解決實際商業問題。

Xplore Kaleidoscope (XK)

Building Digital Solutions with Web, Java & AI.

Explore Possibilities. Create Digital Value.
