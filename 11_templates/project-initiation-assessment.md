---
status: 已生效
approved_on: "2026-12-12"
approval_evidence: "董事長 2026-12-12 核准 GM 接案強制 SOP 方案 A；[PR #66](https://github.com/xk2022/xplore-kaleidoscope/pull/66)"
---
# 新案件立項評估檔（GM 初始評估模板）

> **狀態：已生效**｜核准日：2026-12-12｜證據：董事長 2026-12-12 核准 GM 接案強制 SOP 方案 A；[PR #66](https://github.com/xk2022/xplore-kaleidoscope/pull/66)

> 狀態：已核准（董事長 2026-12-12 正式核准 GM 接案強制 SOP 方案 A，見 `10_decisions/XK-DEC-0010-gm-intake-mandatory-sop.md`；本 PR 合併後生效）｜內部評估製作項目，未對外聯繫、未報價、未部署、未產生費用
> 適用時點：GM 收到新案件（含 `SALES` 6+3 需求彙整表單 `XK-DOC-0073`）後、Stage 1 啟動前（強制製作項目，不得省略或延後）

## 1. 專案編號與基本識別
- **任務編號（`task_id`）**：`XKS-YYYY-NNNN`（`TASK_INTAKE_GATE` 編碼）
- **專案編號（`project_id`）**：`PROJ-YYYY-NNN`（單次任務填 `N/A`）
- **進件來源**：`direct`（董事長直達）／`secretary`（管家轉發）／`gm_proactive`
- **評估日期**：`YYYY-MM-DD`（Asia/Taipei）｜**評估人**：XK SYSTEM 總經理
- **6+3 表單來源**：`[對應檔案／對話紀錄引用]`

## 2. 客戶背景
- **客戶名稱／統編**：`[公司或商號全銜]`／`[8 碼統編，無則填待補]`
- **代表人／窗口**：`[姓名]`（電話、Email、地址等個資嚴禁入 Git，僅留 Google Drive）
- **既有資產／關聯**：`[既有 Showcase、舊倉、歷史合作紀錄或「全新客戶」]`
- **商機判讀**：`[一句話評估客戶成熟度、急迫性與策略價值]`

## 3. 6+3 需求摘要
| 類別 | 項目 | 摘要內容 | 狀態 |
| :--- | :--- | :--- | :--- |
| **必備 6 項** | 1. 客戶基本資料 | | 已齊／待補 |
| | 2. 專案類型與痛點 | | 已齊／待補 |
| | 3. 核心功能與不做項 | | 已齊／待補 |
| | 4. 預算區間 | | 已齊／待補 |
| | 5. 預期時程 | | 已齊／待補 |
| | 6. 現況與參考連結 | | 已齊／待補 |
| **後補 3 項** | 7. 素材與文案 | | 開工前補齊 |
| | 8. 既有環境與規格 | | 開工前補齊 |
| | 9. 商務與合規 | | 開工前補齊 |

## 4. 範圍初判（非最終凍結，Stage 1 PRD 始凍結）
- **初判 `In-Scope`**：`[核心交付項目 2–4 點]`
- **初判 `Out-of-Scope`**：`[明確排除項，避免範圍蔓延]`
- **專案類型判定**：`LP`／`CORP`／`BRAND`／`APP`／`SHOP`（決定後續分支與目錄規則）

## 4.1 逐案勾選啟用分支確認表（依 `XK-DOC-0046` §1.4 專案類型對照表）

- **本案專案類型**：`APP`／`SHOP`／`SAAS`／`LP`／`CORP`／`BRAND`／`Showcase`／`BASE`／`ENGINE`／`共用庫`／`純文件庫` ＝ `[填入]`
- **勾選規則**：逐案依下表「預設啟用規則」將「啟用勾選」欄的 `☐` 改為 `☑` 表示本案啟用該分支，維持 `☐` 表示本案不啟用；偏離預設值者須於「備註」欄記錄管理授權來源（PR／決議編號）。勾選本表不構成 CI/CD 或發布授權。

| 啟用勾選 | 分支名稱 | 職責與 CI/CD 權限（`XK-DOC-0046` §1） | 預設啟用規則（依專案類型） |
| :---: | :--- | :--- | :--- |
| ☐ | `main` | 純文件管理、版本索引；遠端 CI 禁止、CD 禁止 | `APP`／`SHOP`／`SAAS`：預設 ☑；`LP`／`CORP`／`BRAND`：預設 ☑；`Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減；`純文件庫`：預設 ☑ |
| ☐ | `dev` | Development 功能與修復；遠端 CI 禁止、CD 禁止 | `APP`／`SHOP`／`SAAS`：預設 ☑；`LP`／`CORP`／`BRAND`：預設 ☑；`Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減；`純文件庫`：預設 ☐ |
| ☐ | `sit` | System Integration Testing 異動；遠端 CI 禁止、CD 禁止 | `APP`／`SHOP`／`SAAS`：預設 ☑；`LP`／`CORP`／`BRAND`：預設 ☐（無預設）；`Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減；`純文件庫`：預設 ☐ |
| ☐ | `uat` | User Acceptance Testing 異動；遠端 CI 禁止、CD 禁止 | `APP`／`SHOP`／`SAAS`：預設 ☑；`LP`／`CORP`／`BRAND`：預設 ☐（無預設）；`Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減；`純文件庫`：預設 ☐ |
| ☐ | `release/dev` | DEV 發布；唯一 CI/CD 入口之一，對應 DEV 環境管理授權後才可執行遠端 CI，CD 須管理核准、環境啟用且品質通過 | `APP`／`SHOP`／`SAAS`：預設 ☑；`LP`／`CORP`／`BRAND`：預設 ☐，若需 CI/CD 發布須另經管理授權補建並於本表補勾；`Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減（套件發布須指定 release 分支與核准）；`純文件庫`：預設 ☐（無 CI/CD） |
| ☐ | `release/sit` | SIT 發布；唯一 CI/CD 入口之一，對應 SIT 環境管理授權後才可執行遠端 CI，CD 須管理核准、環境啟用且品質通過 | `APP`／`SHOP`／`SAAS`：預設 ☑；`LP`／`CORP`／`BRAND`：預設 ☐，若需 CI/CD 發布須另經管理授權補建並於本表補勾；`Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減（套件發布須指定 release 分支與核准）；`純文件庫`：預設 ☐（無 CI/CD） |
| ☐ | `release/uat` | UAT 發布；唯一 CI/CD 入口之一，對應 UAT 環境管理授權後才可執行遠端 CI，CD 須 UAT 當次人工發布核准及品質通過 | `APP`／`SHOP`／`SAAS`：預設 ☑；`LP`／`CORP`／`BRAND`：預設 ☐，若需 CI/CD 發布須另經管理授權補建並於本表補勾；`Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減（套件發布須指定 release 分支與核准）；`純文件庫`：預設 ☐（無 CI/CD） |
| ☐ | `release/prod` | Production 發布；唯一 CI/CD 入口之一，對應 PROD 環境管理授權後才可執行遠端 CI，CD 須 PROD 當次人工發布核准及品質通過 | `APP`／`SHOP`／`SAAS`：預設 ☑；`LP`／`CORP`／`BRAND`：預設 ☐，若需 CI/CD 發布須另經管理授權補建並於本表補勾；`Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減（套件發布須指定 release 分支與核准）；`純文件庫`：預設 ☐（無 CI/CD） |

- **預設值彙總（`XK-DOC-0046` §1.4）**：
  - `APP`／`SHOP`／`SAAS`：預設勾選完整八分支（另含工作分支 `<type>/<XS或XKS編號>-<slug>`）。
  - `LP`／`CORP`／`BRAND`：預設僅勾選精簡版 `main`、`dev`（另含 `feat/*` 工作分支）；若需 CI/CD 發布，須另經管理授權補建對應 `release` 分支並於本表補勾，不得由精簡版推定發布授權。
  - `Showcase`／`BASE`／`ENGINE`／`共用庫`：依核准需求裁減勾選。
  - `純文件庫`：僅勾選 `main`（另含 `doc/*` 文件分支）。
- **備註**：`[偏離預設之說明與授權來源，無則填「無」]`
- **紅線**：全公司所有分支（含 `doc/*`）一律採用標準雙親 `--merge`（禁用 Squash Merge 與 Rebase）；嚴禁將程式分支直接 Merge 到 `main`（PROD 成功後以 `doc/*` PR 更新 `main` 發布索引）。

## 5. 成本與時程初估（非正式報價；正式報價於 Stage 2 產出）
- **參考報價區間（依 `XK-DOC-0031`）**：`[例如 W01 未稅 NT$15,000–30,000 或客製區間]`
- **預估工期與里程碑**：`[預估週數與目標 UAT／上線窗]`
- **負載控管檢核**：`[是否落入 2027/02/16 前負載控管期或 02/01–02/19 零決策窗]`

## 6. 分級派工建議
- **任務分級**：`T0`／`T1`／`T2`／`T3`／`T4`｜**優先度**：`low`／`normal`／`high`／`urgent`
- **Stage 1 主責**：`SALES_AGENT`（產出官網健檢＋凍結版 PRD）
- **獨立覆核人**：`ARCHITECT_AGENT`（技術可行性）＋ `GM`（嚴禁自審）
- **載入微技能切片（上限 2 份）**：`sales_marketing/discovery_and_prd.md`、`[第二份選填]`
- **FinOps 控管**：本階段 Token 預算上限 `US$[金額]`；返工達 2 次強制熔斷 `BLOCKED`

## 7. 資安與治理紅線
- [ ] **零機敏資料（`XK-DOC-0023` 方案 B）**：無帳密、無 Token、無客戶個資入 Git、無華威／遠雄資料。
- [ ] **Git 規範（`XK-DOC-0046`／`XK-DEC-0009`）**：僅標準兩親 `--merge`，禁 Squash／Rebase。
- [ ] **授權紅線**：未經董事長核准，嚴禁對外聯繫、報價、簽約、採購或部署。

## 8. 待董事長裁示事項 【待董事長核准後執行】
1. **是否核准立項並啟動 Stage 1？**
   - **A（推薦）**：核准立項，依上開分級派工 `SALES` 進入 Stage 1 需求訪談與 PRD 凍結。
   - **B**：暫緩立項，先由董事長補充缺漏資訊後再評估。
   - **C**：不予立項，歸檔結案。
2. **其他待確認項**：`[條列 6+3 缺漏或風險裁示]`
