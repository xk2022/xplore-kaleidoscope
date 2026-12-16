---
id: XK-TPL-STAGE4-DEV-PR-BLUEPRINT
kind: blueprint
title: Stage 4 開發寫碼與 PR 審查流程藍圖（Mermaid Flowchart）
stage: Stage 4（開發寫碼與 PR 審查）
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
updated_at: 2026-12-12
governing_docs:
  - XK-DOC-0046 v1.12（分支與合併：僅標準兩親 --merge）
  - XK-DOC-0048 v1.3（固定首層目錄結構）
  - XK-DOC-0056 v1.7（Codex 任務單）
  - DEC-2026-1211-04（Codex 專屬授權 DEVELOPER）
  - DEC-2026-1211-05（多 PR 九卡標準 SOP ＋ 20_memory 五點連動）
  - XK-DEC-0009 R1–R10
---

# Stage 4 開發寫碼與 PR 審查流程藍圖

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：分支與合併治理以 [development-workflow.md](../06_engineering/development-workflow.md) 為準；合併前檢查以 [pre-merge-checklist.md](pre-merge-checklist.md) 為準，本檔不另定規則。

> **管理定位**：本藍圖置於 `xk2022/xplore-kaleidoscope` 總部庫 `11_templates/`（由 `doc/process-optimization` 分支管理），與 Stage 2、Stage 3 必做模板及流程圖同層級維護。

> **流程對齊（董事長 2026-12-16 15:51「XK SYSTEM 分支合併權限規範」及 15:55 來源分支裁示）**：合併權依 [XK-DOC-0046 §2.1](../06_engineering/development-workflow.md#21-xk-system-分支合併權限規範董事長-2026-12-16-1551-裁示)。feat/* 開 PR → GATE 1 → 工程開發部合併 dev；GATE 2 由品保與資安部在 release/dev 上進行，不在 dev PR 上做。sit 從 release/dev 合進來，uat 從 release/sit 合進來。

```mermaid
flowchart TD
    S4_Start(["Stage 3 規格凍結與 GM 覆核通過<br/>（角色：GM ＋ DEVELOPER）"]) --> S4_Dev["1. 逐卡寫碼與 GATE 1 自測<br/>依九卡 SOP 從 dev 切 feat/* 工作分支（C 級程式倉）<br/>採 Conventional Commits，送 Codex 開發<br/>完成 lint／build／test 硬證據並開 PR 進 dev<br/>【角色：DEVELOPER】"]

    S4_Dev --> S4_Gate1{"GATE 1 自檢<br/>SHA 核對、檔案清單<br/>【角色：DEVELOPER】"}

    S4_Gate1 -- "FAIL" --> S4_Dev
    S4_Gate1 -- "PASS" --> S4_MergeDev["2. 工程開發部合併 dev<br/>標準雙親 Merge Commit（--merge）<br/>嚴禁 Squash／Rebase／force-push、保留原分支<br/>【角色：DEVELOPER】"]

    S4_MergeDev --> S4_RelDev["3. 總經理合併 release/dev<br/>版本晉升、發布資格覆核<br/>【角色：GM】"]

    S4_RelDev --> S4_Gate2{"4. GATE 2 獨立雙審查（審查標的：release/dev）<br/>功能／RWD 驗收 ＋ OWASP／敏感資料掃描<br/>固定首行 PR COMMENT：<br/>Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離<br/>【角色：QA ＋ SECURITY】"}

    S4_Gate2 -- "任一 FAIL" --> S4_Dev
    S4_Gate2 -- "QA ＋ SECURITY 雙 PASS" --> S4_Next["5. 工程開發部將 release/dev 合併進 sit<br/>後續依 XK-DOC-0046 §2.1 流程<br/>【角色：DEVELOPER】"]

    S4_Next --> S4_Mem["6. 20_memory 五點連動更新<br/>① 任務卡 YAML ② 專案進度檔 ③ QA／資安審查報告<br/>④ 每日日誌 ⑤ 05_APPROVALS（僅階段驗收／核准點）<br/>【角色：DEVELOPER ＋ GM】"]
```

### 五點連動：董事長核准時間戳回填規範（2026-12-12 新增）

- 董事長於 PR 留下 `CHAIRMAN-APPROVED <SHA>` 並執行標準雙親 `--merge` 後，五點連動第 ③ 項（QA／資安審查報告，對應 `company-brain-docs` `07_TEMPLATES/QA_AND_SECURITY_REPORT.md`）**必須自動填入表頭「董事長核准時間」欄位**。
- 時間格式統一採**帶時區 ISO 8601**（`YYYY-MM-DDTHH:MM:SS+08:00`，例：`2026-12-12T10:30:00+08:00`），以 GitHub `CHAIRMAN-APPROVED` 評論時間換算為 `Asia/Taipei`（UTC+8）為準。
