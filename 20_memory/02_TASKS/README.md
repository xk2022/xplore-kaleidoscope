# `20_memory/02_TASKS/` 工單索引

## 公司治理修訂任務（2026-12-15現況）

[XKS-2026-0011](active/XKS-2026-0011.yaml)／[Issue110](https://github.com/xk2022/xplore-kaleidoscope/issues/110)：總部治理核准範圍已正式生效，PR108候選歸檔完成；[生效/讀回證據](evidence/XKS-2026-0011/publication-2026-12-15.json)固定時間與Merge/Tree。CB/PCS基線UNKNOWN、目標索引未推送，分列後續；本輪不再待T01～T03核准，不冒認所有三庫工作已完成。

- **維護者**：XK SYSTEM 總經理（策衡 Marcus｜XK SYSTEM 總經理）、營運與專案管理部（PM／文書）
- **資安**：依 `XK-DOC-0023` 方案 B，零憑證、零底價、零姓名以外個資、零華威／遠雄資料。

## 目錄結構與命名慣例

| 目錄 | 用途 | 命名 |
| :--- | :--- | :--- |
| `active/` | 進行中工單（狀態機追蹤） | `XKS-YYYY-NNNN.yaml` |
| `blocked/` | 受阻工單 | `XKS-YYYY-NNNN.yaml` |
| `completed/` | 已結案工單 | `XKS-YYYY-NNNN.yaml` |
| `archived/` | 已封存工單（董事長裁示封存、以後不再更新；2026-12-12 XS-93 新增） | `XKS-YYYY-NNNN.yaml` |
| `legacy/` | 歷史舊工單整併歸檔（2026-12-11 XS-56 新增）：原散落於對話待審佇列、建立於 `XKS-` 編號制度之前，以舊編號 `XS-N` 保留，依專案分子資料夾 | `legacy/<專案>/XS-N-<slug>.md` |

## 進行中工單（`active/`）

| 工單 | 專案 | 檔案 |
| :--- | :--- | :--- |
| `XKS-2026-0002` | Little Me（`PROJ-2026-002-little-me`，全新客戶立案） | [active/XKS-2026-0002.yaml](./active/XKS-2026-0002.yaml) |
| `XKS-2026-0003` | 御品園便當（`PROJ-2026-003-yupinyuan-bento`，全新客戶立案） | [active/XKS-2026-0003.yaml](./active/XKS-2026-0003.yaml) |
| `XKS-2026-0004` | 青雲商店（`PROJ-2026-004-qingyun-packaging`，董事長 2026-12-12 裁示正式立案） | [active/XKS-2026-0004.yaml](./active/XKS-2026-0004.yaml) |

## 歷史舊工單整併清單（`legacy/`，2026-12-11 歸檔）

| 舊編號 | 專案資料夾 | 事項 | 對話待審狀態 | 待確認事項 | 檔案 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `XS-9` | `legacy/foodflow/`（御品園便當／FoodFlow） | MVP 進入 12/28 UAT | `FOR_REVIEW` | 待董事長確認最新進度與是否結案或重開 | [XS-9](./legacy/foodflow/XS-9-foodflow-mvp-uat.md) |
| `XS-14` | `legacy/little-me-legacy/`（Little Me 舊線） | 上線前文件補齊與各部門疑慮 | `FOR_REVIEW` | 待確認是否併入 `XKS-2026-0002` | [XS-14](./legacy/little-me-legacy/XS-14-prelaunch-docs-and-dept-concerns.md) |
| `XS-18` | `legacy/little-me-legacy/`（Little Me 舊線） | 委託開發合約初版 | `FOR_REVIEW` | 待確認是否沿用至 `XKS-2026-0002` | [XS-18](./legacy/little-me-legacy/XS-18-development-contract-draft.md) |
| `XS-40` | `legacy/little-me-legacy/`（Little Me 舊線） | UAT 店主使用手冊草稿 | `FOR_REVIEW` | 待確認是否併入 `XKS-2026-0002` | [XS-40](./legacy/little-me-legacy/XS-40-uat-owner-manual-draft.md) |

> Little Me 舊線工單與全新標準流程 `XKS-2026-0002` 區隔標註；董事長曾指示 `XKS-2026-0002` 當作全新客戶從頭規劃、不引用歷史對話或舊專案紀錄，故舊工單不自動併入，僅歸檔待確認。

## 已封存工單（`archived/`）

| 工單 | 專案 | 狀態 | 檔案 |
| :--- | :--- | :--- | :--- |
| `XKS-2026-0001` | 永盛精密（`PROJ-2026-001-yongsheng-cnc`，合成測試案） | **已封存（測試用，不再更新）** — 2026-12-12 董事長裁示封存 | [archived/XKS-2026-0001.yaml](./archived/XKS-2026-0001.yaml) |

## 共用模組V2治理子任務（2026-12-14）

[XKS-2026-0009](active/XKS-2026-0009.yaml)（XK-SM-V2-MASTER）：關聯既有L1 Issue #99，前輪首輪Phase0／0A治理及Phase1～6未執行是原歷史快照，後續1／1A／1B唯讀來源已留證，不能當本輪工程實績。本輪由PR104整合發布前驗收，戰略Q1～Q4 A/A/A/A已核准，正式QA／Security、最終Head核准與實際發布條件待辦；工程2～6仍NOT_RUN，未另編專案號。RMP既有XKS0008保留，不重用。

## 合約體系候選工單（2026-12-15補充）

| 工單 | 範圍 | 狀態／來源 |
| --- | --- | --- |
| [XKS-2026-0010](active/XKS-2026-0010.yaml) | 通用合約與法律合規體系V1.0完整候選；非客戶案 | 商務政策已核准／正式覆核及台灣律師審閱待完成；[Issue107](https://github.com/xk2022/xplore-kaleidoscope/issues/107) |

本補充沿用工單索引；檔案原無metadata／版本，記為legacy，不新配公司文件ID。0010已依實際main、候選工單及Issue／分支防撞登記，非推估客戶專案號。

本輪D01～D16董事長商務政策已核准／法律審閱待完成；唯一正文v1.1及[律師交接章](../../11_templates/stage2-ops-mandatory-contract-template.md#lawyer-handoff)已準備，獨立匯出為固定版本審閱快照，不建平行Master。正式QA／Security待合規獨立Reviewer，個案實值待證、不可對外使用；沿用PR108及Issue107。

## V0.1 營運任務候選（2026-12-18｜CANDIDATE，待董事長審閱合併）

| 工單 | 範圍 | 狀態／來源 |
| --- | --- | --- |
| [XKS-2026-0013](active/XKS-2026-0013.yaml)（歷史別名 `XKS-MVC-002`） | XK SYSTEM V0.1 自主營運與客戶交付管理；非客戶案、非 Gateway 立項 | **CANDIDATE／未生效**；董事長 D1-SUPPLEMENT-01 D1-Q04 核准建立候選與 doc PR。客戶子工作掛回 `XKS-2026-0002`（Little Me）、`XKS-2026-0003`（御品園）、`XKS-2026-0006`（隆通），不重複建立客戶主工單 |

本列為候選索引；0013 於 2026-12-18 依命名規範防撞號檢查（`main@8c7cd12`、Git 全歷史、本庫／CB／PCS 全部遠端分支、PR／Issue）未被使用。未合併前不得引用為已生效工單；合併後亦不追認任何未授權行為。
