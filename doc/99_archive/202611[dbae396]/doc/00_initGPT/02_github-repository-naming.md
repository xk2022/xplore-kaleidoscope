> 歷史對話紀錄。以下保留當時的提問與回答，現行經營模式、營收試算、產品驗收與官網位置請見[2026-11-19 決議](../../doc/decisions/2026-11-19.md)。

# GitHub Repository 命名與專案架構

> **狀態：已封存**｜僅供溯源，不作現行規範。

**ASK: 如果我要把你上一篇說明記錄下來，並在github上完成所需內容。你認為應該要怎麼命名repo**

**ANS:**

我建議不要只用 `AI-Company` 或 `My-Startup` 這種名稱。

因為你要做的不只是記錄創業計畫，而是要把 GitHub 當成這家「整合型 AI 網路公司」的數位總部（Digital Headquarters），將 90 天計畫、品牌、網站、Java 專案、AI Agent、自動化流程及商業文件都納入版本管理。

## 一、我最推薦的 Repository 名稱

### 首選推薦

`ai-digital-company`

GitHub Repository Name

完整名稱：

AI Digital Company — Business Blueprint & Development Hub

中文定位：

整合型 AI 網路公司｜創業藍圖與技術開發總部

複製 Repository 名稱

我選這個名稱有三個原因：

1. 不受技術限制：未來不只是 Java，也可以加入 Python、AI Agent、SaaS。
2. 不受產品限制：網站、企業系統、AI 服務都能放進來。
3. 具有長期品牌價值：未來可以從個人專案發展成正式公司組織。

## 二、建議 GitHub 專案架構

我建議先建立一個 Monorepo，將公司營運文件與技術開發放在同一個 Repository。

```text
ai-digital-company/
│
├── README.md
│
├── docs/
│   ├── business-plan/
│   │   ├── company-vision.md
│   │   ├── business-model.md
│   │   └── revenue-plan.md
│   │
│   ├── startup-90-days/
│   │   ├── 90-day-roadmap.md
│   │   ├── weekly-tasks.md
│   │   └── milestones.md
│   │
│   ├── brand/
│   │   ├── brand-guidelines.md
│   │   └── company-profile.md
│   │
│   ├── services/
│   │   ├── website-development.md
│   │   ├── java-solutions.md
│   │   └── ai-integration.md
│   │
│   └── sales/
│       ├── pricing.md
│       ├── proposal-template.md
│       └── contract-checklist.md
│
├── projects/
│   ├── corporate-website/
│   ├── java-solutions/
│   └── ai-business-assistant/
│
├── ai-agents/
│   ├── ceo-assistant/
│   ├── developer-agent/
│   ├── marketing-agent/
│   └── customer-service-agent/
│
├── automation/
│   ├── n8n/
│   └── workflows/
│
├── architecture/
│   ├── system-design/
│   ├── database/
│   └── api/
│
└── assets/
    ├── logo/
    ├── images/
    └── diagrams/
```

這個架構有一個重要觀念：

- `docs/`：公司經營知識與商業文件。
- `projects/`：實際對客戶或自有產品開發的程式。
- `ai-agents/`：AI 虛擬員工及其角色設定。
- `automation/`：自動化工作流程。
- `architecture/`：系統分析與技術架構。

## 三、GitHub 建議再建立哪些 Repository？

當專案逐漸成長，可以拆成以下獨立專案：

| Repository                  | 用途                 |
| --------------------------- | -------------------- |
| `ai-digital-company`        | 公司總部、企劃、管理 |
| `ai-digital-website`        | 公司官方網站         |
| `java-enterprise-solutions` | Java 企業系統        |
| `ai-business-assistant`     | 企業 AI 助理產品     |
| `ai-workflow-automation`    | n8n、自動化流程      |

初期先建立第一個即可，不要過早拆分，避免維護成本增加。

## 四、README.md 應該寫什麼？

我建議把它當成公司的入口首頁。

可以採用以下內容：

寫作

```markdown
# AI Digital Company

**整合型 AI 網路公司｜創業藍圖與技術開發總部**

> Building Digital Solutions with Web, Java & AI.

## Company Vision

以網站建置、Java 企業系統及 AI 技術整合為核心，協助企業進行數位轉型，逐步發展成整合型 AI 網路公司。

## Core Business

1. Website Development
2. Java Enterprise Solutions
3. System Architecture & Integration
4. AI Business Solutions
5. AI Agent & Workflow Automation
6. AI SaaS Products

## Business Roadmap

- Phase 1：專業技術服務變現
- Phase 2：AI 服務標準化
- Phase 3：自有 AI 產品開發
- Phase 4：整合型 AI 網路企業

## First 90 Days

**Primary Goal: Monthly Revenue NT$100,000**

- Establish company brand and website
- Develop service packages
- Acquire initial customers
- Build AI-assisted development workflows
- Launch AI Business Assistant MVP
- Establish recurring revenue model

## Technology Stack

- Java / Spring Boot
- React / Next.js
- PostgreSQL / MySQL
- OpenAI API
- Claude
- n8n
- Docker / GitHub

## Repository Structure

- `docs/` — Business planning and documentation
- `projects/` — Product and client projects
- `ai-agents/` — AI agent definitions
- `automation/` — Workflow automation
- `architecture/` — System architecture
- `assets/` — Branding and visual resources

## Business Target

**First Milestone: NT$100,000 Monthly Revenue**

This repository serves as the central knowledge base and development hub for building an AI-driven digital business.
```

## 五、GitHub 建立時的建議設定

| 設定               | 建議                                                              |
| ------------------ | ----------------------------------------------------------------- |
| Repository name    | `ai-digital-company`                                              |
| Description        | AI Digital Company – Business Blueprint, Web, Java & AI Solutions |
| Visibility         | Private（初期）                                                   |
| Default branch     | `main`                                                            |
| License            | 初期不公開授權                                                    |
| README             | 啟用                                                              |
| `.gitignore`       | Java + Node                                                       |
| Project management | GitHub Projects                                                   |
| Issues             | 啟用                                                              |
| Discussions        | 視需要啟用                                                        |

特別注意：客戶資料、API Keys、資料庫密碼、商業合約及未公開程式碼不要放入公開 Repository。

## 六、我的最終建議

我會把整個 GitHub 定位成：

GitHub Digital Headquarters

### ai-digital-company

你的 AI 網路公司的數位營運總部

- Business：公司經營與商業計畫
- Development：網站及 Java 開發
- AI：AI Agent 與 AI 產品
- Automation：自動化營運
- Growth：客戶、營收與市場拓展

我認為最重要的是：不要讓 GitHub 只成為程式碼倉庫，而要讓它成為這家一人 AI 公司的知識庫、研發中心與營運管理中心。

下一步最值得做的是：直接建立 `ai-digital-company` 的完整初始目錄、README、90 天任務文件，以及 GitHub Projects 的工作管理架構。
