---
id: XK-DOC-0018
kind: document
title: 知識庫變更紀錄
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "2.2"
source: "XK-DEC-0009 候選; XK-DEC-0007 候選; XK-DOC-0018 既有歷史紀錄"
---

# 知識庫變更紀錄

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

本文件記錄探索萬象科技（XK SYSTEM）知識庫之重大架構演進與版本里程碑。

> **AI 階段判讀提示**：本知識庫自 **XK-KS-M6** 起已正式轉型為**「純 Markdown 企業規範庫（SSOT）」**，專供 AI Agent（如 Codex）跨儲存庫閱讀與遵守。早期 `M3`～`M5` 建立的 Python 檢索腳本、`12_data/` 結構與自動化 CI 已停用並保留為歷史紀錄，**AI 維護本庫時無須執行 Python 建庫、重算雜湊或觸發自動化檢查**。

---

## GitHub 與分支治理修訂候選（2026-12-11）

董事長 2026-12-11 逐題拍板（[DEC0009](10_decisions/2026-12-11-git-governance-fixes.md)；R8 跳過未改）：[XK-DOC-0046 v1.12](06_engineering/development-workflow.md) 新增三級寫入矩陣、單帳號覆核格式、專案類型分支對照表與骨架 workflows 選配；[XK-DOC-0048 v1.3](06_engineering/website-project-readme-template.md) 新增專案類型目錄適用表；[XK-DOC-0049 v1.1](06_engineering/website-repository-naming.md) 補共用／範本／文件庫類別；XK-DOC-0056 v1.7、XK-DOC-0042 v1.3 同步。僅公司文件候選，待董事長核准合併 `main` 並讀回後生效。

## INFRA-002 V9 候選（2026-12-08）

方案 C 方向與候選修訂已核准：[DEC0007](10_decisions/2026-12-08-infra-002-v9.md) 將 L3 改為工具無關正式發布證據驗收，停止獨立 AQG／Publisher 依賴；保留完整品質／安全／實際 Required Checks、V8 保存與 DEV 授權及歷史結果。僅公司文件候選、另待 main 合併核准及讀回；未生效前維持 V8，不代表產品發布或阻擋解除。以下各輪為歷史紀錄，不全域改寫。

## XK-KS-M6（2026-12｜純 Markdown 規範庫轉型與 AI 跨庫對齊）

- **定位轉型**：確立本庫為純 Markdown 唯一正式來源（SSOT），停用並移除 `.github/workflows/knowledge-quality.yml` 以消除無效 CI 消耗與維護阻力。
- **AI 紅線前置化**：全面校準 `00_governance/` 至 `11_templates/` 核心規範，於各文件開頭植入「AI 執行與引用最高紅線」，並更新根目錄 [README.md](README.md)（`XK-DOC-0001`）與 [AGENTS.md](AGENTS.md)（`XK-DOC-0017`）。
- **跨庫狀態與節流規範定案**：同步 `xk-website`、`xk-website-showcase` 與自有產品最新實況；修訂[任務、分支與合併](06_engineering/development-workflow.md)（`XK-DOC-0046` v1.1），新增「本地全綠才准 Push」、禁用 `schedule` 排程及低耗能 `.github/workflows/ci.yml` 範本。

## 文件檔名與連結整理

55 份中文檔名改為英文。歷史中英文並存的 Week 01 文件，以 `-zh-tw.md` 區分繁中原稿。遷移清單保留原始路徑、雜湊，另列目前路徑。庫內連結檢查現涵蓋封存文件。M5 以原設定重建索引後為 47 個切片；更名前的驗收報告保留當時的 48 個切片紀錄。

## XK-KS-M5（歷史封存架構）

加入[混合檢索與唯讀 Agent](https://github.com/xk2022/xplore-kaleidoscope/blob/d8accb21f8e1be1f6ce88c7c1c5cc6c8a3e06d11/13_automation/rag/README.md)、增量向量索引及[37 題驗收](https://github.com/xk2022/xplore-kaleidoscope/blob/d8accb21f8e1be1f6ce88c7c1c5cc6c8a3e06d11/13_automation/rag/acceptance.md)。

## XK-KS-M4（歷史封存架構）

建立[本地知識搜尋](https://github.com/xk2022/xplore-kaleidoscope/blob/d8accb21f8e1be1f6ce88c7c1c5cc6c8a3e06d11/13_automation/knowledge/README.md)、可重建的 SQLite FTS5 索引及原文引用驗證。[驗收報告](https://github.com/xk2022/xplore-kaleidoscope/blob/d8accb21f8e1be1f6ce88c7c1c5cc6c8a3e06d11/13_automation/knowledge/acceptance.md)記錄搜尋題目與結果。

## XK-KS-M3（歷史封存架構）

新增文件、引用、錨點與索引品質檢查，並在 push 和 PR 執行。參閱[操作說明](https://github.com/xk2022/xplore-kaleidoscope/blob/d8accb21f8e1be1f6ce88c7c1c5cc6c8a3e06d11/13_automation/README.md)與[品質報告](https://github.com/xk2022/xplore-kaleidoscope/blob/d8accb21f8e1be1f6ce88c7c1c5cc6c8a3e06d11/13_automation/quality-report.md)。

## XK-KS-M2

建立 43 份可追溯的新版文件，校正 31 處舊連結。參閱[工作索引](09_knowledge/work-index.md)、[逐筆對照表](https://github.com/xk2022/xplore-kaleidoscope/blob/b0590a1ed1be31fd2e4d998ec4968426538e3aaf/migration-map.csv)與[驗證及待確認事項](99_archive/migration-report.md)。

## XK-KS-M1

新增分類入口、治理說明、四種 Schema、範例與驗證腳本，建立既有文件的遷移前盤點。
