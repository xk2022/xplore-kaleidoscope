---
status: 已封存
---
# 流程優化規範條文草稿：GM 新案件接案強制 SOP（立項雙製作項目）

> **狀態：已封存**｜僅供溯源，不作現行規範。 正式條文以 [XK-DEC-0010](XK-DEC-0010-gm-intake-mandatory-sop.md) 為準。
> - 分支：`doc/process-optimization`（B 級 `doc/*` 分支，尚未開 PR、尚未合併 `main`）
> - 建立日期：2026-12-12（Asia/Taipei）
> - 適用對象：XK SYSTEM 總經理（策衡 Marcus｜XK SYSTEM 總經理）及後續全案接案流程

---

## 一、強制 SOP 條文（Mandatory Production Deliverables）

總經理（GM）於收到任何新案件（含董事長直達、首席管家轉發、或 `SALES` 提交 6+3 需求彙整表單後），**必須製作**以下兩項正式**製作項目（production deliverable）**，**不得省略或延後**；兩者均屬正式專案資產，納入專案編號管理與後續驗收追蹤（非僅內部流程備忘）：

1. **第一步（必須製作）：成立新的專案資料夾**
   - 於專案倉（依 `XK-DEC-0009` R2）或總部庫 `xplore-kaleidoscope/20_memory/03_PROJECTS/PROJ-YYYY-NNN-<slug>/` 建立專屬專案目錄。
   - 依 `TASK_INTAKE_GATE` 編列唯一任務編號（`XKS-YYYY-NNNN`）與專案編號（`PROJ-YYYY-NNN`）。

2. **第二步（必須製作）：於該專案資料夾建立「新案件立項評估檔」**
   - 嚴格套用標準模板 `11_templates/project-initiation-assessment.md`。
   - 必備八大欄位：專案編號與基本識別、客戶背景、6+3 需求摘要、範圍初判、成本與時程初估、分級派工建議、資安與治理紅線、待董事長裁示事項。

---

## 二、驗收與紅線

- **驗收定位**：上述兩項皆列為新案啟動之強制交付物（production deliverable），未完成不得進入 Stage 1 深化或後續報價／開發階段。
- **既有紅線維持不變**：
  - `XK-DOC-0023` 方案 B：零憑證、零客戶個資入 Git、零華威／遠雄資料。
  - `XK-DOC-0046`／`XK-DEC-0009`：僅標準兩親 `--merge`，禁 Squash／Rebase。
  - 未經董事長核准，不得對外聯繫、報價、簽約、採購或部署。

---

## 三、待董事長裁示與入庫步驟【待董事長核准後執行】

1. 請董事長核准本強制 SOP 條文與 `11_templates/project-initiation-assessment.md` 模板。
2. 核准後由 GM 依 R1 規範從 `doc/process-optimization` 開立 B 級 PR，經 `CHAIRMAN-APPROVED <SHA>` 後以兩親 `--merge` 合併進 `main`，並同步更新 `company-brain-docs/01_EXECUTIVE/GM_ROUTING_MANUAL.md`。
