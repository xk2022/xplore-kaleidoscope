---
status: 已封存
---
# 流程優化規範條文草稿：SALES 業務部 Stage 1 強制工作項目（四項必製交付物）

> **狀態：已封存**｜僅供溯源，不作現行規範。
> - 分支：`doc/process-optimization`（B 級 `doc/*` 分支，尚未開 PR、尚未合併 `main`）
> - 建立日期：2026-12-12（Asia/Taipei）
> - 適用角色：`SALES` 業務開發部（`SALES_AGENT`）｜覆核：`ARCHITECT_AGENT`＋`策衡 Marcus｜XK SYSTEM 總經理`

---

## 一、強制工作項目條文（Mandatory Deliverables）

業務部 `SALES` 承接 GM 立項後進入 **Stage 1（需求深化與規格凍結）**，以下**四份文件皆為「必須製作」之強制階段交付物（production deliverables），不得省略或跳過**；缺任一份均不得宣布 Stage 1 結案，亦不得進入 Stage 2 提案報價與合約階段：

| 序號 | 強制製作項目 | 對應標準模板 | 產出順序與定位 |
| :---: | :--- | :--- | :--- |
| 1 | **深化版 6+3 需求彙整表單** | `xplore-kaleidoscope/11_templates/new-client-intake-template.md`（`XK-DOC-0073`） | 承接 GM 立項評估檔與原始需求，透過訪談補齊缺漏之必備 6 項與後補 3 項，建立事實基準 |
| 2 | **官網健檢與診斷報告** | `xplore-kaleidoscope/11_templates/website-audit-report-template.md`（依 `website_audit.md`） | 依五大評估維度（總分 100 分）完成現況盤點、缺失清單與業務接單痛點對應 |
| 3 | **專案簡報與功能規格書（PRD）** | `company-brain-docs/07_TEMPLATES/PROJECT_BRIEF_AND_PRD.md` | 整合前兩份結果，明訂 `In-Scope`／`Out-of-Scope`、頁面地圖與詢價動線藍圖（Mermaid），經 `ARCHITECT` 確認技術可行性與 GM 凍結 |
| 4 | **工單狀態更新與工作記憶摘要** | `company-brain-docs/07_TEMPLATES/TASK_AND_WORK_ORDER.yaml` | 更新工單狀態、記錄工作記憶摘要與待澄清清單，完成 Stage 1 驗收與交棒 |

---

## 二、存放位置與合規紅線

1. **存放路徑（依 `XK-DEC-0009` R2）**：
   - Stage 1–2 期間，四份文件集中存於總部庫專案資料夾 `xplore-kaleidoscope/20_memory/03_PROJECTS/PROJ-YYYY-NNN-<slug>/`（工單存 `20_memory/02_TASKS/active/`）。
   - Stage 3 開立專案倉後，技術規格類（PRD）移入專案倉 `docs/`，商務與 6+3 相關紀錄留存總部庫。
2. **合規紅線**：
   - 名單本體、私人手機、個人 Email、地址、統編嚴禁寫入 Git 倉庫（`XK-DOC-0023` 方案 B）。
   - 嚴禁自行報價、承諾交期或擅自對外寄信；對外文件一律標註 `【待董事長核准後執行】`。
   - 嚴禁使用 Codex（`DEC-2026-1211-04`）。

---

## 三、待董事長裁示與同步修訂【待董事長核准後執行】

1. 經董事長核准後，由 GM 從 `doc/process-optimization` 開立 B 級 PR 並以兩親 `--merge` 合併至 `main`。
2. 合併後另於 `xk2022/company-brain-docs` 開立對應 B 級 `doc/*` PR，同步將本四項強制工作項目寫入 `02_ORGANIZATION/departments/SALES.md` 與 `02_ORGANIZATION/prompts/SALES_AGENT.md`。
