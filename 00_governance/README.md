---
id: XK-DOC-0002
kind: document
title: 文件治理
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.1"
source: "XK-DEC-0005"
---

# 文件治理

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

本目錄定義探索萬象科技（XK SYSTEM）知識庫的維護標準、Metadata 結構與 AI 操作邊界。**所有 AI Agent 與維護者在新增或修改文件前，必須遵循以下子文件規範。**

## 治理規範清單（必讀）

| 規範文件                            | 適用時機與核心內容                                                                                                |
| :---------------------------------- | :---------------------------------------------------------------------------------------------------------------- |
| [文件維護](documentation-policy.md) | 定義文件生命週期（`pending` / `reference` / `confirmed` / `deprecated`）、歷史保留原則與審核門檻（含 R01～R06 分級）。 |
| [命名與編號](naming-conventions.md) | 規範資料夾層級、檔案命名（kebab-case）與 `XK-DOC-XXXX` 流水號配發規則。                                           |
| [文件欄位](metadata-schema.md)      | 定義 YAML Frontmatter 的必填與選填欄位格式（`id`、`kind`、`title`、`status` 等）。                                |
| [AI 使用](ai-usage-policy.md) | 引用、檢索與權限邊界。工具與交接以[外部 AI 協作與最高工具管制紅線](ai-usage-policy.md#external-ai)（XK-DOC-0022 v1.2）為準。 |
| [資料保護](security-policy.md)      | 規範機密資訊過濾、客戶資料隔離（嚴禁混入個案庫資料）與對外公開邊界。                                              |
| [專案歷程記錄規範（方案 A）](project-lifecycle-record-standard.md) | `XK-DOC-0077`（已生效，董事長 2026-12-13 核定，PR #102）：董事長 2026-12-13 核定；規範 Stage 1–2 暫放總部庫、Stage 3 開倉搬移至專案 repo、總部庫薄指標 SSOT、商務與工程分界、總部庫 4 里程碑原則與過渡原則。 |
| [公司文件存放分工](repository-authority-split.md) | `XK-DOC-0070`：AI 部門團隊派工與日常文件以 `xk2022/company-brain-docs` 為準；開發準則與公司規範以本庫為準（董事長陳祿元 2026-12-11 核准，同日生效）。兩庫衝突時以本庫 `confirmed` 文件為準。 |

## 導覽與遷移對照

- **日常工作查找**：請從[公司文件工作索引](../09_knowledge/work-index.md)進入（若為遷移前舊路徑，請參照根目錄索引對應）。
- **來源與遷移狀態**：歷史資料來源、版本盤點與待確認事項，統一見 [M2 遷移報告](../99_archive/migration-report.md)。

## 純文件治理

依 [XK-DEC-0005](../10_decisions/2026-12-06.md)，以 Markdown、README、AGENTS、決議及工作索引管理；不要求 Python、Registry、RAG 或 GitHub Actions。歷史工具與報告不作現行執行依據。
