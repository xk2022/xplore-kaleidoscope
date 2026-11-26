---
id: XK-DOC-0001
kind: document
title: 探索萬象科技公司知識庫
status: reference
---

# 探索萬象科技｜XK SYSTEM

Xplore Kaleidoscope 提供網站建置、Java 企業系統、架構整合與 AI 服務。本庫維護公司的經營方向、服務條件、品牌規範、工程約定與展示案例。

新版知識庫採 Git 管理。維護者先讀[文件治理](00_governance/README.md)，提交前執行[文件驗證](13_automation/README.md)。既有內容的位置與盤點結果見[遷移計畫](migration-plan.md)。

**[依工作查找公司文件](doc/README.md)**

| 現在要做的事       | 入口                                                                                                                                                         |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 準備報價           | [定價策略](doc/02_services/定價策略.md) · [提案與報價範本](doc/06_templates/proposal-and-quotation.md)                                                       |
| 開新網站或應用系統 | [架構選型](doc/04_engineering/architecture.md) · [Repo 命名](doc/04_engineering/website-repository-naming.md) · [開案與驗收範本](doc/06_templates/README.md) |
| 交辦 Codex         | [Codex 任務單](doc/06_templates/codex-task.md)                                                                                                               |
| 使用品牌素材       | [品牌規範](doc/03_brand/README.md) · [Logo 原檔](assets/brand/logo/)                                                                                         |
| 查產品進度與驗收   | [專案總覽](doc/05_projects/README.md)                                                                                                                        |
| 找對外展示案例     | [案例索引](doc/05_projects/case-studies/README.md)                                                                                                           |
| 確認公司經營目標   | [經營里程碑](doc/01_company/經營里程碑.md)                                                                                                                   |
| 確認採用方案       | [決議紀錄](doc/98_decisions/README.md)                                                                                                                       |

官網程式與實際部署由 [xk-website](https://github.com/xk2022/xk-website) 維護。歷次企劃與整理前的文件可由[原始資料索引](doc/99_archive/README.md)回查。

XK-KS-M1：公司知識庫重建基礎架構
專案目標

建立 XK（探索萬象科技）新版公司知識庫 Repository 架構，採用 Git-first 設計，使用 Markdown、YAML、JSON Schema，並預留 Codex、RAG 與 AI Agent 擴充能力。

執行原則
先檢查現有 Repository，不得直接刪除或覆寫既有文件。
保留原始決議、歷史快照及中英文原稿。
不得自行將待確認事項標記為正式決議。
不得自行改變 R01～R06 的正式服務定義。
不得將客戶個案的實作紀錄搬入公司知識庫。
不得提交 API Key、Token、密碼或客戶機密資料。
新增文件使用繁體中文。
所有新增的重要文件遵循統一 Metadata Schema。
工作項目
A. 現況盤點
檢查目前 Repository 目錄。
列出 Markdown、YAML、JSON 文件。
找出重複文件與失效連結。
找出現有決議及歷史快照。
建立 migration-inventory.csv。
不修改原始文件。
B. 建立新版目錄骨架

依照 XK-KS 設計方案建立：

00_governance
01_company
02_business
03_services
04_products
05_brand
06_engineering
07_operations
08_projects
09_knowledge
10_decisions
11_templates
12_data
13_automation
99_archive
C. 建立治理文件

建立：

README.md
AGENTS.md
CHANGELOG.md
00_governance/README.md
00_governance/documentation-policy.md
00_governance/naming-conventions.md
00_governance/metadata-schema.md
00_governance/ai-usage-policy.md
00_governance/security-policy.md
D. 建立 Schema

建立：

12_data/schemas/document.schema.json
12_data/schemas/decision.schema.json
12_data/schemas/service.schema.json
12_data/schemas/project.schema.json

採用 JSON Schema Draft 2020-12。

E. 建立自動化驗證骨架

建立：

13_automation/scripts/validate_frontmatter.py
13_automation/scripts/validate_ids.py
13_automation/scripts/validate_links.py
13_automation/scripts/validate_schema.py
13_automation/README.md

提供基本執行方式及錯誤訊息。

F. 建立遷移計畫

建立：

migration-plan.md
migration-inventory.csv

只建立遷移規劃，不執行全面搬遷。

驗收條件
新目錄結構完整。
所有 Schema 符合 JSON Schema Draft 2020-12。
範例 YAML 可以通過 Schema 驗證。
文件 ID 規則一致。
自動化腳本可以執行。
不存在未經授權的原始文件刪除。
歷史決議及原始快照完整保留。
README 能清楚說明知識庫用途與使用方式。
Codex 能依 AGENTS.md 理解文件維護規則。
最終回報

請提供：

新增及修改的檔案清單。
最終目錄樹。
Schema 驗證結果。
Python 測試結果。
現有文件盤點摘要。
尚未解決的問題。
M2 文件遷移建議。

未經人工確認，不得開始全面遷移。

XK-KS-M2：現有公司知識文件遷移
目標

將 XK 現有公司知識文件遷移至 M1 建立的新架構。

執行原則
先讀取 M1 的 AGENTS.md、文件管理規範及全部 Schema。
先讀取 migration-inventory.csv。
遷移前建立原始文件與新文件的對照表。
不得刪除或覆寫原始文件。
保留 Git 歷史及原始決議內容。
不得自行將待確認事項改成正式決議。
不得把歷史英文服務代碼 S01～S06 直接改成 R01～R06。
每份遷移文件必須通過對應 Schema。
每個檔案完成後更新相關 README。
不確定的資料標記為 migration_pending_review，不得自行補造內容。
執行步驟
Step 1：盤點

確認原始文件清單、狀態、來源及關聯。

Step 2：遷移

依序處理公司經營、服務目錄、品牌、工程、決議、專案及範本。

Step 3：標準化

補上 Metadata、ID、文件版本及相關連結。

Step 4：驗證

執行 Schema、ID 唯一性及內部連結檢查。

Step 5：報告

建立 migration-report.md，包含：

已遷移文件數量
未遷移文件數量
歷史文件保留情況
Schema 驗證結果
重複文件
待確認事項
新舊文件對照
尚未解決的問題
驗收原則

只有在原始資料完整、遷移關係可追溯、Schema 通過且待確認事項有明確紀錄時，才能將 M2 標記為完成。

本階段不實作 RAG、不建立向量資料庫，也不自動核准商業或技術決議。
