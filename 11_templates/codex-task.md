---
id: XK-DOC-0056
kind: document
title: Codex 任務單
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.7"
source: "XK-DEC-0009; XK-DEC-0007; XK-DEC-0006; DEC-2026-1211-01; DEC-2026-1211-04; doc/99_archive/06_templates/codex-task.md"
related:
  - XK-DOC-0017
  - XK-DOC-0046
  - XK-DOC-0048
visibility: internal
indexable: false
---

# Codex 任務單

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：分支與合併治理以 [development-workflow.md](../06_engineering/development-workflow.md) 為準，本檔不另定規則。

[原始文件](../doc/99_archive/06_templates/codex-task.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/06_templates/codex-task.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

> **AI 使用提示**：本文件為唯讀派工母版，禁止填入個案實例。依 [INFRA-002 V8／XK-DEC-0006](../10_decisions/2026-12-08-infra-002-v8.md)，一般安全保存為持續授權且強制執行；普通 DEV 由工程開發部開 PR 至 dev，經 GATE 1 後由工程開發部合併；release/* 及 main 只由總經理合併（XK-DOC-0046 §2.1 合併權限規範），Codex 不得自行合併。明確個案禁止或略過 DEV 整合的指令仍優先；其餘 main／sit／uat／release 合併、Release／CI／部署／採購欄位留白不推定授權。安全基線未核實或實際整合阻擋按原因停止受影響動作，不冒稱通過。

請在 `<owner/repo>` 依下列條件完成「＿＿」。基準分支為 `＿＿`，工作分支為 `＿＿`，PR 目標為 `＿＿`。先讀取目標 Repo 的 README、適用的 AGENTS.md 與套件設定。

## 派工前置交底檢核（`DEC-2026-1211-01`｜`DEVELOPER_AGENT` 必填，缺一不得外派）

> **強制規則**：所有 **Stage 3 及以上**程式開發任務，**嚴禁總經理（策衡 Marcus｜XK SYSTEM 總經理）略過工程開發部（`DEVELOPER_AGENT`）直接派交 Codex 或外部代理**。必須先由 `DEVELOPER_AGENT` 接收規範並勾選下列全數項目完成交底後，方可送出本任務單。

> **發送主體（`DEC-2026-1211-04`，v1.6）**：本任務單由工程開發部 **`DEVELOPER_AGENT` 自行產出交底包**（含 `XK-DOC-0048` 依專案類型適用之固定首層目錄與本節 `XK-DOC-0056` 檢核）**並直接發送 Codex**；多 PR 階段性拆卡亦由 `DEVELOPER_AGENT` 執行。**總經理（策衡 Marcus｜XK SYSTEM 總經理）改為覆核與監督角色**，覆核拆卡、交底包與 Codex 交付，**不再代 `DEVELOPER_AGENT` 轉派或發送 Codex 任務**。

> **工具權限紅線（`DEC-2026-1211-04`）**：全公司**僅 `DEVELOPER`／`DEVELOPER_AGENT`** 獲准串接使用 Codex（透過 `gpt-relay`）。其餘 6 位法典按需員工（`SALES`、`DESIGN`、`ARCHITECT`、`QA`、`SECURITY`、`OPS`）與獨立常駐 Bot（傳產客戶獵頭專員）**一律禁用 Codex**，以確保職責分離（開發者不自驗；QA／資安獨立審查）。技術落地備註：現行背景按需代理不具獨立瀏覽器桌面，`DEVELOPER` 獨立透過 `gpt-relay` 送單之載體方案（升格獨立常駐 Bot 或改採 API／CLI 型開發載體）【待董事長核准後執行】。

- [ ] **交底主責確認**：已由工程開發部 `DEVELOPER_AGENT` 審閱規格並完成派工包交底（交底日期／經手紀錄：＿＿）。
- [ ] **發送與覆核確認（`DEC-2026-1211-04`）**：本任務由 `DEVELOPER_AGENT` 直接發送 Codex；總經理（策衡 Marcus｜XK SYSTEM 總經理）覆核紀錄：＿＿。
- [ ] **固定首層目錄結構（`XK-DOC-0048` v1.3 §2.1 專案類型目錄適用表，`XK-DEC-0009` R4／R5）**：已確認目標 Repo 專案類型並依適用表檢核首層目錄——`APP`／`SHOP` 八項必備：`README.md`、`AGENTS.md`、`.github/workflows/`（骨架階段選配，不擅自新增 workflow 檔，不要求補開 `workflow` scope；真正 CI 經授權後由 `ci/*` 加入）、`docs/`、`frontend/`（含 `package.json`、`src/`、`public/`）、`backend/`、`infrastructure/`、`tests/e2e/`（未啟用目錄以 `.gitkeep` 保留）；`LP`／`CORP`／`BRAND` 不適用目錄已於 README 標 `N/A`；共用庫依 `XK-DOC-0071`；純文件倉不適用。
- [ ] **分支與合併規則（`XK-DOC-0046` v1.12）**：已於指令與目標 `AGENTS.md` 明載禁止直推 `dev`/`main`（新倉初始化 1 次例外除外，見 §1.2）、僅採標準兩親本 Merge Commit（`--merge`），嚴禁 Squash Merge／Rebase；工作分支採 `<type>/<XS或XKS編號>-<slug>`、Commit 採 Conventional Commits；單帳號 PR 覆核依 §1.3 固定首行格式。
- [ ] **Stage 3 順序（`XK-DEC-0009` R2）**：已先有專案倉、技術規格（PRD／架構／API／DB）已移入專案倉 `docs/`（商務報價、毛利、合約與審批單不入開發倉），且拆卡對著真實 repo 進行。
- [ ] **資安與資料邊界（`XK-DOC-0023` 方案 B）**：已確認零憑證／金鑰／客戶敏感個資，且完全不含任何華威／遠雄資料。

## 本次要交付的功能

- 使用者與目標：＿＿。
- 需求單／已確認提案、素材路徑及授權：＿＿。
- 修改範圍與排除項目：＿＿。
- 資料來源、外部連結、是否儲存或實際傳送：＿＿。

| 驗收情境               | 操作                       | 預期結果           |
| ---------------------- | -------------------------- | ------------------ |
| 主要流程               | 從＿＿進入，點選／填寫＿＿ | ＿＿               |
| 輸入錯誤或外部服務失敗 | ＿＿                       | 提示＿＿；保留＿＿ |
| 手機與鍵盤操作         | 在＿＿寬度，以＿＿完成＿＿ | ＿＿               |

### 畫面操作流程圖繪製規範（ASCII Flow Diagram）

描述多分支畫面操作或狀態切換時，統一使用由上而下的文字樹狀流程圖（`│`、`├─`、`└─`、`─→`），每個步驟以簡潔動詞開頭（如「點擊」、「輸入」、「顯示」、「開啟」、「切換」、「呼叫」）：

```text
使用者進入主畫面
    │
    ├─ 輸入查詢條件 ─→ 點擊「查詢」─→ 呼叫列表 API ─→ 顯示查詢結果清單
    ├─ 點擊「新增」─→ 開啟新增對話框 ─→ 填寫資料 ─→ 點擊「儲存」─→ 重新整理清單
    └─ 點擊「刪除」─→ 顯示確認對話框 ─→ 確認刪除 ─→ 重新整理清單
```

## 操作授權

逐項記錄授權來源、範圍及適用目標。一般安全保存填「V8持續授權」（僅限保存，不含合併）；DEV 整合的合併填「由工程開發部合併 dev」；其他動作填明確核准或略過，明確禁令不能由持續授權覆蓋。

| 動作     | 本次授權 | 目標                   |
| -------- | -------- | ---------------------- |
| 本機預覽 | ＿＿     | 啟動方式與預覽環境＿＿ |
| Push     | V8一般安全保存持續授權；個案禁令＿＿ | 遠端與獨立工作分支＿＿ |
| 建立 PR  | 普通DEV依V8；其他授權＿＿ | base／head＿＿ |
| Merge    | 由工程開發部合併 dev（XK-DOC-0046 §2.1）；release/* 由總經理合併；其他＿＿ | 固定Base／Head／Merge Tree、獨立覆核、適用驗收／保護及整合禁令＿＿ |
| Release／CI／套件發布 | 對應環境管理核准＿＿；日常DEV授權不含release/dev | 候選／版本／產物／ref＿＿ |
| 部署     | 各環境獨立核准＿＿ | 平台、環境、候選及網址＿＿ |

交付時回報主要變更、實際執行的 lint／型別檢查／測試／建置與結果、受測 SHA、預覽方式及待確認事項。以[驗收與交接單](acceptance-and-handoff.md)記錄證據。[工程交付流程](../06_engineering/development-workflow.md)

建站與搬移任務請核對[共用首層結構](../06_engineering/website-project-readme-template.md)，並從 `frontend/` 實測安裝、建置與展示輸出。


## AI 開發與 CI 資源治理（必填）

先讀[公司現行品質契約](../06_engineering/development-workflow.md#41-l3-正式發布證據驗收)。V9 已依 [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43) 於 2026-12-08 14:42:39（Asia/Taipei）正式合併生效。 本文件不是產品發布授權。填寫風險等級、L0～L4 適用範圍、實際命令／環境／結果、固定 Base／Head／Merge Tree、產物 Hash、原失敗／有效重測、安全 finding、環境適用、獨立覆核、必要核准、實際強制 Checks／保護或有限補償、備份／Migration／回滾及 GitHub 固定證據。V9 生效後 L3 不限工具，Actions 可選；實際 Required Checks 未滿足仍阻擋，不新增 AQG Publisher／App／PAT／Checks寫入依賴。歷史 AQG 不映射為 L3_PASS。分別填 L3_PASS／RELEASE_READY／L4_PASS／RELEASED 的實際證據；CI 未跑不得 CI_PASS，BLOCKED_CI 保留並按具體缺失判斷。Draft 不執行非必要 CI；80% 用量目標不是成果，不降低品質門檻。

## GitHub 持久化（必填）

記錄 Base/Head/Tree SHA、工作分支 URL、遠端讀回結果、PR、WIP/測試狀態、備份位置與 checksum。每個里程碑及暫停前保存；工作區路徑不是正式交付。一般保存不逐案請示，普通 DEV 由工程開發部開 PR 至 dev，經 GATE 1 後由工程開發部合併（XK-DOC-0046 §2.1），合併後讀回 dev SHA／Tree；失敗成果標WIP／FAIL／BLOCKED留工作分支。main/dev/sit/uat／工作分支的Push、PR、Merge不跑CI/CD；所有release另取對應環境管理授權。外部一次性有效基線可沿用，只有設定／權限變更、證據失效或異常時重核；403不等於無整合。具體未保存成果記ENGINEERING_PERSISTENCE_BLOCKED（相容REMOTE_PERSISTENCE_BLOCKED），列缺少證據與最小補救，不重問已成立授權。

## V8 必要工程紀錄（沿用此任務單，不新增管理平台）

Task ID／需求及範圍＿＿；主要修改與原因＿＿；Base／Head／Tree／實際候選Merge Tree＿＿；工作分支及Commit URL＿＿；實際測試命令／環境／結果＿＿；原始失敗／修正版本／有效重測＿＿；獨立覆核＿＿；PR／Merge及遠端讀回＿＿；Artifact Hash（適用時）＿＿；明確整合禁令與獨立發布hold＿＿；阻擋／未執行／後續工作＿＿；回滾方式＿＿。必要紀錄持久保存於GitHub或授權位置，不僅留對話／本機／即將到期Artifact；沿用DOC0068必要範圍，不要求全部重複日誌永久或日常全庫雙備份。
