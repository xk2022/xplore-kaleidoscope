---
id: XK-DEC-0010
kind: decision
title: GM 接案強制 SOP 條文（新專案資料夾＋新案件立項評估檔）
status: confirmed
version: "1.0"
source: "董事長 2026-12-12 正式核准 GM 接案強制 SOP 條文（方案 A）；草稿 10_decisions/draft-gm-intake-mandatory-sop.md（doc/process-optimization）"
publication_status: effective
recorded_at: "2026-12-12T14:05:00+08:00"
effective_when: "doc/XS-75-gm-intake-mandatory-sop PR 取得董事長核准並以標準兩親 --merge 實際合併 main、完成遠端讀回；以真實 merged_at（Asia/Taipei）記錄"
related: [XK-DEC-0009, XK-DOC-0046, XK-DOC-0023, XK-DOC-0073]
---

# XK-DEC-0010｜GM 接案強制 SOP 條文（方案 A）

> **生效狀態：已生效**｜董事長 2026-12-12 正式核准方案 A；[PR #66](https://github.com/xk2022/xplore-kaleidoscope/pull/66) 已於 2026-12-12 14:08（台北）以標準雙親合併 commit `4f21cf6` 合入 main。原 `publication_status: candidate` 為起草時狀態。


董事長於 **2026-12-12（Asia/Taipei）正式核准「GM 接案強制 SOP 條文（方案 A）」**。本檔由草稿 [draft-gm-intake-mandatory-sop.md](draft-gm-intake-mandatory-sop.md) 定稿為正式決議；依 `XK-DEC-0009` R10「兩邊並記」，定案後經 B 級 `doc/*` PR 寫入 `10_decisions/`。**本決議於本 PR 取得董事長核准並以標準兩親 `--merge` 實際合併 `main`、完成遠端讀回前，不視為已生效。**

## 一、強制 SOP 條文（Mandatory Production Deliverables）

總經理（GM）收到新案件後（含董事長直達、首席管家轉發，或 `SALES` 提交 6+3 需求彙整表單後），**必須製作**以下兩項正式**製作項目（production deliverable）**，**不得省略或延後**；兩者均屬正式專案資產，納入專案編號管理與後續驗收追蹤：

1. **第一步（必須製作）：成立新的專案資料夾**
   - 於專案倉（依 `XK-DEC-0009` R2）或總部庫 `xplore-kaleidoscope/20_memory/03_PROJECTS/` 對應目錄（`PROJ-YYYY-NNN-<slug>/`）建立專屬專案資料夾。
   - 依 `TASK_INTAKE_GATE` 編列唯一任務編號（`XKS-YYYY-NNNN`）與專案編號（`PROJ-YYYY-NNN`）。

2. **第二步（必須製作）：於該資料夾建立《新案件立項評估檔》**
   - 套用標準模板 [`11_templates/project-initiation-assessment.md`](../11_templates/project-initiation-assessment.md)。
   - 內容須含：專案編號與基本識別、客戶背景、6+3 需求摘要、範圍初判、成本與時程初估、分級派工、資安與治理紅線、待董事長裁示事項。

## 二、驗收與紅線

- **驗收定位**：上述兩項皆列為新案啟動之強制交付物（production deliverable），未完成不得進入 Stage 1 深化或後續報價／開發階段。
- **既有紅線維持不變**：
  - `XK-DOC-0023` 方案 B：零憑證、零客戶個資入 Git、零華威／遠雄資料。
  - `XK-DOC-0046`／`XK-DEC-0009`：僅標準兩親 `--merge`，禁 Squash／Rebase。
  - 未經董事長核准，不得對外聯繫、報價、簽約、採購或部署。

## 三、落點

| 項目 | 落點 |
| :-- | :-- |
| 正式決議 | 本檔（`xplore-kaleidoscope/10_decisions/XK-DEC-0010-gm-intake-mandatory-sop.md`） |
| 立項評估模板 | [`11_templates/project-initiation-assessment.md`](../11_templates/project-initiation-assessment.md)（已於 `main`，本次僅將狀態由草稿更新為核准） |
| GM 路由手冊 | `company-brain-docs/01_EXECUTIVE/GM_ROUTING_MANUAL.md`（另以 B 級 `doc/XS-75-gm-routing-intake-sop` PR 同步寫入） |
| 草稿處理 | [draft-gm-intake-mandatory-sop.md](draft-gm-intake-mandatory-sop.md) 保留為歷史草稿，內容以本決議為準 |

## 四、生效邊界

- 配號已核對 `10_decisions/README.md` 正式索引與全庫 Git 歷史，既有正式決議為 `XK-DEC-0001`～`0009`，`XK-DEC-0010` 無衝突（`XK-DEC-0100`／`0101` 僅為測試程式樣本）。
- 本 PR 僅開立、不合併；後續合併一律採標準兩親 `--merge`，禁 Squash／Rebase，合併後保留分支。
