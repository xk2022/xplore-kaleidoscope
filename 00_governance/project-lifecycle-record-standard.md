---
id: XK-DOC-0077
kind: document
title: 專案歷程記錄規範（方案 A）
status: 已生效
version: "1.0"
source: "董事長 2026-12-13 核定「專案歷程記錄規範」方案 A；XK SYSTEM 總經理派工；XK 維運商務部（OPS_AGENT）撰寫"
related:
  - XK-DOC-0017
  - XK-DOC-0019
  - XK-DOC-0023
  - XK-DOC-0070
  - XK-DOC-BOARD-001
visibility: internal
approved_on: "2026-12-13"
approval_evidence: "[PR #102 CHAIRMAN-APPROVED 30eeedc](https://github.com/xk2022/xplore-kaleidoscope/pull/102#issuecomment-7673937289)"
topic_authority: true
authority_for: ["專案狀態（存放規則）"]
---

# 專案歷程記錄規範（方案 A）

> **狀態：已生效**｜核准日：2026-12-13｜證據：[PR #102 CHAIRMAN-APPROVED 30eeedc](https://github.com/xk2022/xplore-kaleidoscope/pull/102#issuecomment-7673937289)
> **依據**：董事長 2026-12-13 核定之「專案歷程記錄規範」**方案 A**（共 6 項規則）。
> **目的**：釐清總部庫 `xk2022/xplore-kaleidoscope` 與各專案 repo 之專案文件存放位置，避免為進行中紀錄反覆修改總部庫，同時維持總部庫單一正式來源（SSOT）之薄指標。
> **資安紅線（`XK-DOC-0023` 方案 B）**：本規範與依本規範產出之文件，零憑證、零金鑰、零報價底價、零姓名以外個資、零華威／遠雄資料。

## 一、核定規則（方案 A，共 6 項）

### 規則 1：Stage 1–2 文件暫放總部庫
開立專屬 repo 前（Stage 1–2），專案文件暫放總部庫 `xplore-kaleidoscope`（個案資料夾 `20_memory/03_PROJECTS/<專案>/`）。

### 規則 2：Stage 3 開新 repo 與搬移
進 Stage 3 開立新 repo 時，將 Stage 1–2 之**工程規格、PRD、UIUX** 整批搬入專案 repo；後續所有進行中紀錄（含 UAT 部署變更單、排查過程、迭代修訂）一律於**專案 repo** 作業，不得為進行中紀錄反覆修改總部庫。

### 規則 3：總部庫留薄指標（SSOT）
搬遷後，總部庫 `20_memory/03_PROJECTS/<專案>/` 只保留 **1 張極簡索引頁**，內容為：專案代號、專案 repo 連結、搬遷日、里程碑狀態；並同步 [PROJECT_MASTER_STATUS.md](../20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md)。
- 例外：依規則 4 留存於總部庫之**報價單與合約草稿**，不計入「只保留 1 張極簡索引頁」之工程文件範圍，仍留於總部庫該專案資料夾。

### 規則 4：商務與工程分界
- **工程類**：工程規格、PRD、UIUX、UAT 部署變更單，全數搬入專案 repo。
- **商務類**：**報價單與合約草稿**留在公司私有總部庫（除非確定該專案 repo 永不交付／開放給客戶）。

### 規則 5：總部庫 4 里程碑原則
總部庫僅於下列四個節點，各以一次 PR 登記：
1. ① Stage 1 立項；
2. ② Stage 3 開倉搬遷；
3. ③ UAT 完整部署成功／驗收通過；
4. ④ 正式上線／結案。

### 規則 6：過渡原則
- **新案**與**剛進 Stage 3 之扶青 RMP（`XKS-2026-0008`）**：即刻適用本規範。
- **進行中舊案**（Little Me `XKS-2026-0002`、御品園便當 `XKS-2026-0003`、隆通貨運 `XKS-2026-0006`）：待各自 **UAT 完整部署成功**後，再一次收斂搬移。

## 二、與 PR #100 專案狀態同步規範之銜接（無衝突說明）

PR #100（已合入 `main@e6cf1ba`）於 [AGENTS.md](../AGENTS.md) §2 第 6 點與 [PROJECT_MASTER_STATUS.md](../20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md) §四 訂定：「各部門於任務結案、PR 送審或階段交付前，須同步更新專案主狀態表與對應 GitHub Issue 狀態標籤，禁止僅留散落日誌。」本規範與該條文之分工如下：

| 對象 | 進行中紀錄之存放與更新 | 說明 |
| :--- | :--- | :--- |
| 已適用方案 A 之專案（新案、扶青 RMP） | 進行中紀錄（含 UAT 部署變更單、排查過程、迭代修訂）寫於**專案 repo**；日常狀態變化更新總部庫該專案之**主追蹤 GitHub Issue** 內文與狀態標籤 | GitHub Issue 不是總部庫檔案異動，不受 4 里程碑原則限制 |
| 已適用方案 A 之專案 | 總部庫 `PROJECT_MASTER_STATUS.md` 與總部庫專案資料夾 | 僅於規則 5 之四個里程碑，各以一次總部庫 PR 登記 |
| 尚未適用方案 A 之舊案（Little Me、御品園、隆通） | 維持 PR #100 現行做法，於總部庫同步更新主狀態表與 Issue | 待各自 UAT 完整部署成功後，一次收斂搬移並轉為上述方式 |

- 「禁止僅留散落日誌」之要求不變：進行中狀態不得只寫在每日日誌或對話中，須反映於專案 repo 紀錄或主追蹤 Issue。
- 總部庫主狀態表於非里程碑期間，以該專案主追蹤 Issue 及專案 repo 為進行中狀態之查核依據。

## 三、極簡索引頁範本（搬遷後總部庫 `20_memory/03_PROJECTS/<專案>/INDEX.md`）

```markdown
# <專案名稱> 極簡索引頁

| 欄位 | 內容 |
| :--- | :--- |
| 專案代號 | XKS-YYYY-NNNN |
| 專案 repo 連結 | https://github.com/xk2022/<專案 repo> |
| 搬遷日 | YYYY-MM-DD（UTC+8） |
| 里程碑狀態 | ② Stage 3 開倉搬遷 ／ ③ UAT 完整部署成功／驗收通過 ／ ④ 正式上線／結案（擇一，附日期） |

> 依 XK-DOC-0077 專案歷程記錄規範（方案 A）：進行中紀錄一律於專案 repo 作業；本頁僅於總部庫 4 里程碑節點更新。
> 報價單與合約草稿依規則 4 留存於本資料夾，不列入本頁。
```

## 四、執行邊界

1. 搬移屬跨庫文件異動，實際搬移、刪除總部庫原檔或開倉，仍依既有授權與董事長核准辦理；本規範不自動授權任何搬移或刪除。
2. 總部庫修訂一律走 `doc/*` 工作分支與 PR，標準 `--merge`，AI 不得自行合併。
3. 本規範生效後，同步於 [AGENTS.md](../AGENTS.md) §2、[20_memory/README.md](../20_memory/README.md)、[PROJECT_MASTER_STATUS.md](../20_memory/03_PROJECTS/PROJECT_MASTER_STATUS.md) 與 [每日日誌撰寫原則](../20_memory/04_DAILY_LOG/README.md) 加註連結，以本檔為單一正式來源。

## 五、修訂紀錄

| 版本 | 時間（UTC+8） | 撰寫 | 內容 |
| :--- | :--- | :--- | :--- |
| v1.0 草稿 | 2026-12-13 22:15 | XK 維運商務部（OPS_AGENT） | 初版：寫入董事長 2026-12-13 核定方案 A 六項規則、與 PR #100 銜接說明及極簡索引頁範本 |
