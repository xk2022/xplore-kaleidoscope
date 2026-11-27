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
| 準備報價           | [定價策略](doc/02_services/pricing.md) · [提案與報價範本](doc/06_templates/proposal-and-quotation.md)                                                       |
| 開新網站或應用系統 | [架構選型](doc/04_engineering/architecture.md) · [Repo 命名](doc/04_engineering/website-repository-naming.md) · [開案與驗收範本](doc/06_templates/README.md) |
| 交辦 Codex         | [Codex 任務單](doc/06_templates/codex-task.md)                                                                                                               |
| 使用品牌素材       | [品牌規範](05_brand/README.md) · [Logo V2.0](assets/brand/logo/v2/)                                                                                         |
| 查產品進度與驗收   | [專案總覽](doc/05_projects/README.md)                                                                                                                        |
| 找對外展示案例     | [案例索引](doc/05_projects/case-studies/README.md)                                                                                                           |
| 確認公司經營目標   | [經營里程碑](doc/01_company/roadmap.md)                                                                                                                   |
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

XK-KS-M3：知識庫自動化驗證與品質管理
專案目標

為 XK Knowledge System 建立自動化文件品質驗證機制，確保 Markdown、YAML、JSON、文件 ID、引用關係及內部連結符合治理規範。

前置條件
M1 已完成。
M2 已完成。
新版目錄及 Schema 已建立。
原始文件已完成遷移。
工作項目

1. Metadata Validation
   檢查重要 Markdown 文件的 YAML Frontmatter。
   驗證必填欄位。
   驗證 status、type、version 等欄位。
   區分一般文件與特殊文件。
2. ID Validation
   掃描全 Repository 的正式文件 ID。
   檢查 ID 重複。
   檢查 ID 格式。
   不自動重新分配既有 ID。
3. Schema Validation
   驗證所有正式 YAML 登錄資料。
   使用 JSON Schema Draft 2020-12。
   輸出明確的錯誤位置及原因。
4. Link Validation
   檢查 Markdown 相對路徑。
   檢查錨點。
   排除外部連結及程式碼範例。
   排除允許存在的歷史來源連結。
5. Reference Validation
   檢查 related、decision、supersedes 等引用。
   檢查引用目標是否存在。
   檢查被取代決議的狀態。
   不自行修改決議內容。
6. Registry Generation
   讀取正式文件 Metadata。
   產生文件索引。
   產生服務索引。
   產生專案索引。
   產生決議索引。

產生資料應標示為 generated，不得覆寫人工維護的正式資料。

7. GitHub Actions

建立 CI 工作流程：

Push 時執行驗證。
Pull Request 時執行驗證。
Python 測試失敗時阻止通過。
不得在 CI 中輸出客戶機密或敏感資料。8. 測試

建立正向及負向測試：

正常文件應通過。
缺少必要 Metadata 應失敗。
重複 ID 應失敗。
不存在的引用應失敗。
錯誤 Schema 應失敗。
失效內部連結應失敗。
驗收條件
所有驗證腳本可以獨立執行。
測試案例通過。
現有正式文件通過檢查，或有明確的例外紀錄。
GitHub Actions 可以執行。
錯誤訊息包含檔案路徑及錯誤原因。
不自動改寫正式文件。
不改動歷史快照。
產生 migration/quality report 或等效品質報告。
最終回報

提供：

新增及修改檔案。
驗證工具使用方式。
測試結果。
CI 執行結果。
尚未通過的文件清單。
例外規則。
M4 AI 整合建議。

未經人工確認，不得自動修正正式商業規範或技術決議。

XK-KS-M4：AI Knowledge Platform
專案目標

建立 XK 公司知識檢索平台，讓 Codex 與未來 AI Agent 能夠安全、準確地搜尋公司知識，並引用正式文件及決議。

前置條件
M1 Repository 架構完成。
M2 文件遷移完成。
M3 自動化驗證完成。
現有 CI 流程正常運作。
Phase 1：Knowledge Index

建立文件索引：

掃描正式 Markdown 文件。
讀取 YAML Frontmatter。
取得文件 ID、標題、狀態、版本及標籤。
排除機密及不允許索引的文件。
產生 JSON 文件索引。

索引必須是可重新產生的衍生資料，不得取代原始文件。

Phase 2：Full-text Search

使用 SQLite FTS5 建立全文搜尋：

支援繁體中文搜尋。
支援英文搜尋。
支援文件 ID 搜尋。
支援標籤及文件狀態篩選。
支援標題與內文搜尋。
搜尋結果顯示文件路徑。

注意：SQLite FTS5 預設 tokenizer 不等於完整中文斷詞。請實際測試繁體中文搜尋效果，必要時採用 n-gram 或其他中文斷詞方案。

Phase 3：Knowledge Retrieval

建立文件檢索介面：

依文件類型篩選。
依狀態篩選。
依標籤篩選。
依相關決議篩選。
顯示文件版本。
顯示文件來源。
提供可追溯引用。

不得將 deprecated 或 archived 文件當成現行規範。

Phase 4：Citation Verification

建立引用驗證：

確認文件 ID 存在。
確認文件路徑存在。
確認引用版本。
確認文件狀態。
確認相關決議存在。
Phase 5：AI Access Interface

建立可供 Codex 使用的本地知識搜尋介面。

優先提供 CLI：

search
retrieve
lookup-document
lookup-decision
list-services

所有查詢預設唯讀。

為未來 MCP Server 預留介面，但不必在本階段直接部署遠端 MCP Server。

Phase 6：Testing

測試以下問題：

XK 正式服務分類是什麼？
R01 的交付範圍有哪些？
XK 的正式品牌色票在哪裡？
哪些技術已正式採用？
哪些技術仍在評估？
S01～S06 與 R01～R06 有何歷史關係？
某項正式決議的原始依據在哪裡？

驗收要求：

搜尋結果正確。
文件狀態判斷正確。
引用可以追溯。
不得將歷史文件誤認為現行規則。
無搜尋結果時能正確回報。
不得讀取未授權的機密文件。
安全限制
本階段只提供唯讀能力。
不得讓 AI 自動修改正式文件。
不得讓 AI 自動核准決議。
不得將客戶機密傳送至未核准的外部 AI 服務。
搜尋索引不得洩露受限制的文件內容。
最終交付
搜尋索引工具。
SQLite FTS5 資料庫。
文件檢索工具。
引用驗證工具。
CLI 使用說明。
測試報告。
M5 RAG 架構建議。

所有驗收結果必須以實際執行證據為準。

XK-KS-M5：RAG & AI Agent Platform
專案目標

在 M1～M4 已完成的基礎上，建立具備語意檢索、混合搜尋、來源引用及 AI Agent 擴充能力的公司知識平台。

執行原則
Git Repository 仍為唯一正式知識來源。
SQLite FTS5 保留作為關鍵字搜尋。
不直接修改原始公司文件。
所有 Chunk 必須保留文件 ID、版本、狀態及來源路徑。
僅索引有權限使用的文件。
不得把客戶機密傳送到未核准的外部服務。
AI 回答必須提供可追溯引用。
無可靠來源時必須明確表示資料不足。
不得讓 Agent 自動核准決議、報價或合約。
所有索引及向量資料都必須能從正式文件重新產生。
M5.1：Document Chunking

建立文件切片工具。

要求：

依 Markdown 標題切分。
保留標題階層。
保留 Metadata。
避免切斷完整表格及清單。
設定可調整的 Chunk 大小與重疊。
排除不適合索引的機密資料。
支援繁體中文與英文。
M5.2：Embedding

建立 Embedding 介面。

要求：

模型設定外部化。
支援更換 Embedding 模型。
記錄模型名稱及版本。
支援批次處理。
支援增量更新。
避免重複產生相同文件的向量。
M5.3：Vector Search

評估並實作向量搜尋。

優先評估：

PostgreSQL
pgvector

要求：

保留原始文件關聯。
支援 Metadata Filter。
支援重新索引。
支援刪除過期 Chunk。
不得把向量資料當成正式文件。
M5.4：Hybrid RAG

整合：

SQLite FTS5。
Vector Search。
Metadata Filtering。
Result Ranking。
Citation Verification。

要求：

關鍵字與語意搜尋結果可以合併。
優先使用正式有效文件。
正式決議優先於未核准草稿。
不允許舊文件覆蓋新決議。
回答必須附文件來源。
M5.5：Knowledge Agent

建立唯讀 Knowledge Agent。

支援：

公司服務查詢。
商業模式查詢。
技術規範查詢。
公司決議查詢。
專案索引查詢。
歷史資料追溯。

要求：

能回答資料來源。
能指出資料狀態。
能辨識資訊衝突。
無資料時不虛構答案。
不具備修改正式文件的權限。
M5.6：Agent Integration

評估 MCP 工具介面。

初期提供：

search_knowledge
retrieve_document
lookup_decision
lookup_service
lookup_project

所有工具預設唯讀，並遵守文件權限。

驗收測試

建立至少 30 題公司知識測試集，涵蓋：

公司經營。
R01～R06 服務。
品牌規範。
工程規範。
正式決議。
專案資料。
歷史文件。
衝突文件。
不存在的資訊。

評估：

Retrieval Recall@5。
Citation Accuracy。
Answer Groundedness。
Unauthorized Retrieval。
Stale Document Retrieval。
最終交付
Chunking 工具。
Embedding 介面。
Vector Search。
Hybrid RAG。
Knowledge Agent。
MCP 工具規格。
測試資料集。
評估報告。
部署與維護文件。

本任務採階段交付，每個子階段完成測試與驗收後才能進入下一階段。
