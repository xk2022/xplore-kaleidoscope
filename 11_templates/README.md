---
id: XK-DOC-0013
kind: document
title: 工作範本
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.5"
source: "doc/99_archive/06_templates/README.md"
related:
  - XK-DOC-0055
  - XK-DOC-0056
  - XK-DOC-0057
  - XK-DOC-0058
  - XK-DOC-0064
  - XK-DOC-0073
---

# 工作範本

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：合約範本正文為 [stage2-ops-mandatory-contract-template.md](stage2-ops-mandatory-contract-template.md)；報價範本正文為 [proposal-and-quotation.md](proposal-and-quotation.md)；定價原則以 [pricing.md](../03_services/pricing.md) 為準。本目錄其他檔案為執行用範本，不另定合約、報價或定價規則。

[原始文件](../doc/99_archive/06_templates/README.md) · [遷移時版本](https://github.com) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

本目錄維護探索萬象科技（XK SYSTEM）從需求訪談、AI 工時評估、商業報價、AI 任務派工到最終驗收交接之標準文件母版。挑選符合本次工作的範本，**複製到獨立個案庫（Client Repo `docs/`）後填寫**（內部估算 Prompt 則直接複製執行），並以「專案名稱」與「版本號」串起需求、報價、任務和驗收紀錄（內部展示案可從需求單直接建立 Codex 任務）。

> **AI 使用範本最高紅線**：
>
> - 本目錄所有檔案均為**唯讀標準母版（Read-Only Templates）**。
> - **嚴禁直接修改本目錄下的任何範本檔案填入個案資料**；使用時必須先複製一份至對應的私有個案庫再填寫，嚴禁將客戶真實資料寫入本知識庫（遵循 `XK-DOC-0017` 與 `XK-DOC-0023`）。

## 接案與交付五步驟範本串接總表

| 執行階段                    | 範本與 ID                                                                         | 誰填寫／使用           | 交給誰、用來做什麼與 AI 邊界                                                                                 |
| :-------------------------- | :-------------------------------------------------------------------------------- | :--------------------- | :----------------------------------------------------------------------------------------------------------- |
| **0. 新客戶啟動規劃**       | [新客戶啟動規劃 6+3 需求彙整表單](new-client-intake-template.md)（`XK-DOC-0073`，已生效） | 董事長或接案窗口     | 以必備 6 項（客戶基本資料、專案類型與痛點、核心功能與不做項目、預算區間、預期時程、現況與參考連結）快速啟動規劃；可後補 3 項（素材與文案、既有環境與規格、商務與合規）於開工前補齊。帳密金鑰不進對話或 repo，存 `system.xk2022` 受控 Drive 後給連結。 |
| **1. 第一次討論需求**       | [網站需求單](website-brief.md)（`XK-DOC-0058`）                                   | 客戶與訪談人           | 提案人據以掌握需求範圍，確認核心動作、收件邊界、正式頁尾款式與素材授權。                                     |
| **2. 內部工時與複雜度評估** | [AI 接案功能複雜度與 WBS 工時評估範本](wbs-estimation-prompt.md)（`XK-DOC-0064`） | 提案人（搭配 AI）      | 將需求單轉化為功能複雜度矩陣、WBS 工時拆解與風險緩衝建議（**限內部評估使用，嚴禁對外揭露工時與底價公式**）。 |
| **3. 範圍可估價與簽約**     | [提案與報價單](proposal-and-quotation.md)（`XK-DOC-0057`）                        | 提案人                 | 客戶確認對外費用、雙方分工、修改輪數、付款節點與驗收條件（對接 `XK-DOC-0031`）。                             |
| **4. 準備開發實作**         | [Codex 任務單](codex-task.md)（`XK-DOC-0056`）                                    | 專案負責人             | Codex 或工程師依約定的修改範圍、驗收情境與 Git 操作授權執行（**未填授權項一律視為略過**）。                  |
| **5. 交付與結案**           | [驗收與交接單](acceptance-and-handoff.md)（`XK-DOC-0055`）                        | 工程師記錄，驗收人確認 | 接手人取得受測 `commit SHA`、正式頁尾去展示化核對、CI 檢查與維運交接紀錄。                                   |

## 技術與制度母版

以下為待核准的空白母版。依工作需要複製至私有個案庫，內部成本與稽核紀錄限授權人員查閱。

| 部門 | 母版 | 用途 |
| --- | --- | --- |
| PDC | [架構設計與工時估價](pdc-architecture-estimation-template.md) | 拆解工作、估算成本並核對報價條件 |
| PDC | [資料庫與 API 技術規格](pdc-db-api-spec-template.md) | 定義資料結構、介面契約與遷移驗證方式 |
| PDC | [QA 與 UAT 客戶驗收檢核](pdc-qa-uat-checklist-template.md) | 分別記錄內部測試、缺失複驗與客戶決定 |
| PDC | [DevOps 部署與環境隔離](pdc-devops-deployment-template.md) | 核對環境隔離、部署授權、監控與復原 |
| AIC | [AI 工作流與 Token 成本控管](aic-ai-workflow-token-cost-template.md) | 估算各步驟用量、比對帳單並設定超支處置 |
| AIC | [開源授權與合規審查](aic-license-compliance-template.md) | 追溯元件來源、判讀授權義務並記錄處置 |
| CGC | [資安與 API 權限稽核](cgc-security-api-permissions-template.md) | 比對必要權限與實際授權，追蹤撤權及改善證據 |

## 專案交付矩陣母版

| 範本 | 用途 | 狀態 |
| --- | --- | --- |
| [專案交付矩陣與 README 同步](project-delivery-matrix.md) | 各案 README 交付矩陣的正式母版；各案 README 標明採用版本與固定 commit | v0.1 已生效（董事長 2026-12-16 核准，PR #112／#113）；首輪適用 Little Me、御品園、隆通、扶青 RMP |

## 合約與法律合規體系候選（XKS-2026-0010）

[合約與法律合規體系 V1.0 Master](stage2-ops-mandatory-contract-template.md)（沿用 XK-TPL-OPS-STAGE2-CONTRACT 特殊歷史ID，v1.1／pending）整編既有公版，含完整MSA及18項責任章節、法源與法律／個案待確認。LEG為責任候選，不是正式配號。待符合現行規範的正式獨立覆核、台灣律師審閱及董事長核准；不可對外使用。實際客戶文件／敏感Owner確認書改存既有授權受控空間，不在Git填實值。報價、工程交接與契約UAT各有責任，依Master組裝指引引用。

本輪D01～D16董事長商務政策已核准／法律審閱待完成；唯一正文v1.1及[律師交接章](stage2-ops-mandatory-contract-template.md#lawyer-handoff)已準備，獨立匯出為固定版本審閱快照，不建平行Master。正式QA／Security待合規獨立Reviewer，個案實值待證、不可對外使用；沿用PR108及Issue107。
