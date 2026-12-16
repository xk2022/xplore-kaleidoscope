# XKSYSTEM 動態記憶與營運中心 (`20_memory/`)

* **定位**：企業動態記憶區，由 策衡 Marcus｜XK SYSTEM 總經理 依 `XK-DOC-0070 v1.1` 與 `XK-DOC-0046 v1.11` 授權直接讀寫維護。
* **規範正文位置**：公司規範、決議與範本的正文以本庫正式文件為準，各主題位置見 [公司文件總索引](../00_governance/DOCUMENT_INDEX.md)。`xk2022/company-brain-docs` 為組織運作手冊（指揮鏈、部門職責、派工、品保關卡的流程角色），公司規範只放連結（董事長 2026-12-16 核定）。
* **資安紅線（`XK-DOC-0023` 方案 B）**：客戶真實姓名、專案名稱、金額可入庫；正式與 UAT 憑證、Token、金鑰、銀行帳號、報價底價及姓名以外之個人資料嚴禁寫入，UAT／正式憑證一律存於公司受控 Google Drive，本區僅留連結。

## 目錄導航

| 目錄／檔案 | 用途 |
| :--- | :--- |
| `00_INBOX/pending/`、`processed/` | 私人管家轉發之待仲裁需求 YAML 與已建單歸檔 |
| `01_COMPANY/operating-status.md` | GM 每次啟動必讀之即時營運快照與跨對話交接備忘；只放公司層級摘要，各專案狀態以 `03_PROJECTS/PROJECT_MASTER_STATUS.md` 為準並連到該表 |
| `01_COMPANY/ceo-dashboard.md` | 有效時薪（`XK-DOC-0031`）、預估毛利與 AI 成本追蹤總表 |
| `01_COMPANY/lessons-learned.md` | 跨專案經驗沉澱與缺陷根因復盤庫 |
| `01_COMPANY/decisions/` | 董事長重大拍板與制度變更決議紀錄 |
| `01_COMPANY/company-core-er-blueprint.md` | 公司級核心 ER 藍圖【正式版 `APPROVED`，2026-12-11；XS-54 SECURITY 覆核 PASS】（ARCHITECT_AGENT 產出，XS-53）：核心實體與關聯、PM 快速派工判定矩陣、組織／產品線／共用模組盤點快照 |
| `02_TASKS/active/`、`blocked/`、`completed/` | 工單狀態機追蹤區（`XKS-YYYY-NNNN.yaml`） |
| `02_TASKS/README.md`、`02_TASKS/legacy/` | 工單索引與歷史舊工單整併歸檔（`XS-N`，依專案分子資料夾；2026-12-11 XS-56） |
| `03_PROJECTS/PROJECT_MASTER_STATUS.md` | 《XK SYSTEM 專案主狀態表》：全專案單一固定格式狀態總表，連結各專案主追蹤 Issue；專案狀態的唯一狀態資料來源（董事長 2026-12-13 核准 PR #100） |
| `03_PROJECTS/<專案>/INDEX.md`（搬遷後） | 依 [專案歷程記錄規範（方案 A）](../00_governance/project-lifecycle-record-standard.md)（`XK-DOC-0077`，已生效，董事長 2026-12-13 核定）：Stage 3 開倉搬遷後，專案資料夾只保留 1 張極簡索引頁（專案代號、專案 repo 連結、搬遷日、里程碑狀態）；報價單與合約草稿仍留總部庫；總部庫僅於 4 里程碑節點登記 |
| `03_PROJECTS/_TEMPLATE_PROJ-YYYY-NNN-slug/` | 客戶專案記憶夾與環境／Drive 憑證連結範本 |
| `05_APPROVALS/pending/`、`history/` | 董事長待簽核事項與歷史簽核憑證 |
| `04_DAILY_LOG/` | 公司每日日誌（`YYYY-MM-DD.md`：日期、通話／對齊時段、拍板決策含 DEC 編號、派工與部門交接、進行中任務狀態、待辦事項；2026-12-11 XS-56 建立） |
