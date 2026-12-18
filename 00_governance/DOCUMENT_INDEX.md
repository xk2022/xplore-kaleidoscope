---
id: XK-DOC-0082
kind: document
title: 公司文件總索引
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:20（Asia/Taipei）逐份核准裁示，登記於總部庫文件狀態核准 PR（doc/status-ratify-20261216）"
version: "1.0"
source: "董事長 2026-12-16 核定公司文件整理方案（第 1～5 題）與〈11｜Bot 協作協定與公司派工規則〉"
related:
  - XK-DOC-0001
  - XK-DOC-0019
  - XK-DOC-0021
visibility: internal
indexable: true
topic_authority: true
authority_for:
  - 公司文件總索引
---

# 公司文件總索引

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:20（Asia/Taipei）逐份核准裁示，登記於總部庫文件狀態核准 PR（doc/status-ratify-20261216）
> **用途**：每個主題一行，回答「這個主題的正式文件在哪裡、生效了沒」。本頁只列連結與狀態，不寫規則內容；規則以各主題正文為準。狀態寫法依 [XK-DOC-0021 §4](metadata-schema.md)。

## 倉庫分工（董事長 2026-12-16 核定）

- **總部庫 `xplore-kaleidoscope`**：公司規範、決議、範本與專案狀態的正文庫。
- **`company-brain-docs`**：組織運作手冊（指揮鏈、部門職責、派工、品保關卡的流程角色）；公司規範只放連結。
- **`personal-chief-of-staff`**：全體 Bot 通用協作協定與排程規則。

## 主題正文對照

| # | 主題 | 正文（唯一權威） | 狀態 | 其他位置（只放連結） |
| :-- | :-- | :-- | :-- | :-- |
| 1 | 組織／指揮鏈與權責 | CB [02_ORGANIZATION/ORG_AND_RACI.md](https://github.com/xk2022/company-brain-docs/blob/main/02_ORGANIZATION/ORG_AND_RACI.md)；核准邊界 CB [00_CHARTER/AUTHORITY_AND_APPROVAL.md](https://github.com/xk2022/company-brain-docs/blob/main/00_CHARTER/AUTHORITY_AND_APPROVAL.md) | 已生效（2026-12-16，CB PR #35，合併 commit `60a49c6`；CB `ORG_AND_RACI.md`、`AUTHORITY_AND_APPROVAL.md` 均標已生效） | [AGENTS.md](../AGENTS.md)、CB 角色卡、PCS `permission-matrix.md` |
| 2 | 分支與合併治理 | [06_engineering/development-workflow.md §2.1](../06_engineering/development-workflow.md)（XK-DOC-0046） | 已生效（2026-12-16，PR #116） | 附屬規範：[分支保護替代紀錄規範](../06_engineering/branch-protection-substitute-record.md)（已生效，PR #115）；執行表單見第 5 列 |
| 3 | 開發規範／技術公版 | [06_engineering/architecture.md §3 技術公版](../06_engineering/architecture.md)（XK-DOC-0045）；依據 [XK-DEC-0011](../10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md) | 已生效（2026-12-16，PR #116） | 其他工程文件、CB `ENGINEERING_STANDARDS.md` |
| 4 | 前端政策 | [06_engineering/architecture.md「XK SYSTEM 前端技術治理政策 V1.0」](../06_engineering/architecture.md) | 已生效（2026-12-16，PR #116） | CB 前端技能切片 |
| 5 | 品保 GATE 與檢查清單 | [06_engineering/QUALITY_GATES.md](../06_engineering/QUALITY_GATES.md)（XK-DOC-0083 暫定） | 已生效（董事長 2026-12-16 17:20 核准） | 執行表單：[11_templates/pre-merge-checklist.md](../11_templates/pre-merge-checklist.md)（已生效，PR #114）；CB `05_DELIVERY_AND_QUALITY/QUALITY_GATES.md` 已改為指標頁並標已封存（CB PR #35） |
| 6 | 資安 | [00_governance/security-policy.md](security-policy.md)（XK-DOC-0023） | 已生效（董事長 2026-12-16 17:08 核准） | CB `SECURITY_AND_PRIVACY.md`、PCS `permission-matrix.md` |
| 7 | 交付與驗收 | [06_engineering/testing-and-release.md](../06_engineering/testing-and-release.md)（XK-DOC-0047）；交付表單 [11_templates/project-delivery-matrix.md](../11_templates/project-delivery-matrix.md)（已生效）、[11_templates/acceptance-and-handoff.md](../11_templates/acceptance-and-handoff.md) | 已生效（XK-DOC-0047 董事長 2026-12-16 17:11 核准） | CB `delivery_handover.md`、合約範本驗收條款 |
| 8 | 合約報價範本 | 合約 [11_templates/stage2-ops-mandatory-contract-template.md](../11_templates/stage2-ops-mandatory-contract-template.md)；報價 [11_templates/proposal-and-quotation.md](../11_templates/proposal-and-quotation.md)；定價原則 [03_services/pricing.md](../03_services/pricing.md) | 合約、報價：待核准；定價：已生效 | [11_templates/README.md](../11_templates/README.md)、[價目表 V1.1](../03_services/price-list-v1.1.md) |
| 9 | 專案狀態 | 狀態資料 [20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md](../20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md)（PR #100）；存放規則 [00_governance/project-lifecycle-record-standard.md](project-lifecycle-record-standard.md)（已生效，PR #102） | 主狀態表：已生效（PR #100）；存放規則：已生效 | [20_memory/01_COMPANY/operating-status.md](../20_memory/01_COMPANY/operating-status.md)（公司層級摘要，連到主狀態表） |
| 10 | 品牌／頁尾／產品命名 | 品牌視覺 [05_brand/brand-identity.md](../05_brand/brand-identity.md)；頁尾 [06_engineering/testing-and-release.md §2](../06_engineering/testing-and-release.md)；產品線命名 [04_products/README.md](../04_products/README.md) | 品牌視覺、頁尾：已生效（董事長 2026-12-16 17:19／17:11 核准）；產品線命名 04_products/README.md：已生效（董事長 2026-12-16 17:34 核准） | CB、PCS 頁尾提及；[QUALITY_GATES.md §4](../06_engineering/QUALITY_GATES.md) |
| 11 | Bot 協作協定 | 全體 Bot 通用協作協定：PCS [protocols/communication.md](https://github.com/xk2022/personal-chief-of-staff/blob/main/protocols/communication.md)；XK SYSTEM 公司專屬管理規則：CB [01_EXECUTIVE/GM_ROUTING_MANUAL.md](https://github.com/xk2022/company-brain-docs/blob/main/01_EXECUTIVE/GM_ROUTING_MANUAL.md) | CB `GM_ROUTING_MANUAL.md`：已生效（CB PR #35）；PCS `protocols/communication.md`：已生效（2026-12-16，PCS PR #36，合併 commit `255cd00`；依據 V3.0 commit `93440fc`，董事長 2026-12-16 確認） | 其他文件與角色卡只放連結。衝突時：通用協作格式依 PCS，公司管理要求依 CB（董事長 2026-12-16〈11〉） |
| 12 | 排程狀態 | 規則 PCS [protocols/routine-core.md](https://github.com/xk2022/personal-chief-of-staff/blob/main/protocols/routine-core.md)；資料 PCS `state/bots/<slug>.json` | 已生效（2026-12-16，PCS PR #36，合併 commit `255cd00`；依據 V3.0 commit `93440fc`，董事長 2026-12-16 確認） | PCS `bots/ROUTINES.md`（彙整快照，以 JSON 為準） |
| 13 | 商業治理 | [五大商業治理底線](../03_services/pricing.md#commercial-ssot)（XK-DOC-0031 v1.1） | 2026-12-18 生效 | [經營與商業模式](../02_business/README.md)、[服務目錄](../03_services/README.md) |
| 14 | 外部 AI 協作與工具管制 | [外部 AI 協作與最高工具管制紅線](ai-usage-policy.md#external-ai)（XK-DOC-0022 v1.2） | 2026-12-18 生效 | [治理入口](README.md) |

## 整理進度（2026-12-16）

- 總部庫 PR #117 已合併進 main（合併 commit `9ca678d`）。
- company-brain-docs PR #35 已合併進 main（合併 commit `60a49c6`）。
- personal-chief-of-staff PR #36（步驟 15）已合併進 main（合併 commit `255cd00`）。

## 狀態判定說明

- 「已生效」只依董事長核准證據（`CHAIRMAN-APPROVED` 留言、核准合併的 PR、董事長裁示）判定。
- 舊檔 `status: confirmed` 若查無核准證據，本次一律改標「待核准」，待董事長確認或補登證據後再改。
- 各文件的狀態以其 front-matter `status` 與檔首狀態列為準；本頁與文件不一致時，以文件為準並回報總經理修正本頁。
