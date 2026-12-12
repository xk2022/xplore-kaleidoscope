---
id: XK-TPL-STAGE4-DEV-PR-BLUEPRINT
kind: blueprint
title: Stage 4 開發寫碼與 PR 審查流程藍圖（Mermaid Flowchart）
stage: Stage 4（開發寫碼與 PR 審查）
status: draft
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

> **管理定位**：本藍圖置於 `xk2022/xplore-kaleidoscope` 總部庫 `11_templates/`（由 `doc/process-optimization` 分支管理），與 Stage 2、Stage 3 必做模板及流程圖同層級維護。

```mermaid
flowchart TD
    S4_Start(["Stage 3 規格凍結與 GM 覆核通過<br/>（角色：GM ＋ DEVELOPER）"]) --> S4_Dev["1. 逐卡寫碼與 GATE 1 自測<br/>依九卡 SOP 切工作分支（C 級程式倉）<br/>採 Conventional Commits、透過 gpt-relay 直送 Codex<br/>完成 lint／build／test 硬證據並提 PR 進 dev<br/>【角色：DEVELOPER】"]

    S4_Dev --> S4_Gate2["2. GATE 2 獨立雙審查<br/>功能／RWD 驗收 ＋ OWASP／敏感資料掃描<br/>固定首行 PR COMMENT：<br/>Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離<br/>【角色：QA ＋ SECURITY】"]

    S4_Gate2 -- "任一 FAIL（rework < 2）" --> S4_Dev
    S4_Gate2 -- "rework >= 2 熔斷" --> S4_Block(["BLOCKED 升級裁決<br/>【角色：GM ➔ 董事長】"])

    S4_Gate2 -- "QA ＋ SECURITY 雙 PASS" --> S4_Chair["3. 呈董事長核准<br/>於 PR 留固定核准字樣：<br/>CHAIRMAN-APPROVED &lt;SHA&gt;<br/>【角色：董事長】"]

    S4_Chair --> S4_Merge["4. 標準雙親合併（--merge）<br/>依核准執行 two-parent merge commit 合入目標分支<br/>嚴禁 Squash／Rebase、保留原分支<br/>【角色：GM 或 DEVELOPER】"]

    S4_Merge --> S4_Mem["5. 20_memory 五點連動更新<br/>① 任務卡 YAML ② 專案進度檔 ③ QA／資安審查報告（自動填入董事長核准時間 ISO 8601）<br/>④ 每日日誌 ⑤ 05_APPROVALS（僅階段驗收／核准點）<br/>【角色：DEVELOPER ＋ GM】"]
```

### 五點連動：董事長核准時間戳回填規範（2026-12-12 新增）

- 董事長於 PR 留下 `CHAIRMAN-APPROVED <SHA>` 並執行標準雙親 `--merge` 後，五點連動第 ③ 項（QA／資安審查報告，對應 `company-brain-docs` `07_TEMPLATES/QA_AND_SECURITY_REPORT.md`）**必須自動填入表頭「董事長核准時間」欄位**。
- 時間格式統一採**帶時區 ISO 8601**（`YYYY-MM-DDTHH:MM:SS+08:00`，例：`2026-12-12T10:30:00+08:00`），以 GitHub `CHAIRMAN-APPROVED` 評論時間換算為 `Asia/Taipei`（UTC+8）為準。
