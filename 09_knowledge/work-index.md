---
id: XK-DOC-0060
kind: document
title: 公司文件工作索引
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.3"
source: "XK-DEC-0007 候選; doc/README.md"
visibility: internal
indexable: true
---

# 公司文件工作索引

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **主題正文查詢**：各主題的正式文件與狀態見 [公司文件總索引](../00_governance/DOCUMENT_INDEX.md)。

## AI治理模式與分級授權修訂（2026-12-15，已生效）

[XKS-2026-0011／Issue110](https://github.com/xk2022/xplore-kaleidoscope/issues/110)起草兩模式與五類行為授權；[DEC0016](../10_decisions/2026-12-15-ai-governance-modes-and-authorization.md)保存衝突矩陣、過渡呈核及逐庫基線，操作正文仍[DOC0046 §1.3](../06_engineering/development-workflow.md#13-單帳號-pr-覆核格式xk-dec-0009-r3)。PCS／CB索引按各自安全條件保存，UNKNOWN不推送。新治理正式生效後才重評PR108固定候選；不先改Master或自動解除既有阻擋。

[原始文件](../doc/99_archive/legacy-doc-index.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/README.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

> **AI 任務導航與維護準則**：
>
> - 日常以繁體中文分類文件維護為**單一正式來源（SSOT）**；中英文原稿均保留於 `doc/99_archive/` 快照（僅供溯源，勿直接引用）。
> - 更新價格、服務範圍或技術選型時，必須連回採用依據（`decision` / `source`）；個案的程式碼、測試與部署紀錄一律留在各自的實作 Repo。

## 依工作任務查找唯一正式入口

| 工作任務                   | 正式文件入口（SSOT）                                                                                                                | 操作與 AI 執行方式                                                       |
| :------------------------- | :---------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------- |
| **確認公司目標與優先順序** | [公司經營](../01_company/README.md) · [商業模式與營收目標](../02_business/business-model.md) · [里程碑](../01_company/roadmap.md) | 核對內部收入試算（嚴禁對外揭露）、階段目標與完成條件（DoD）。            |
| **客戶訪談與報價估算**     | [服務目錄](../03_services/README.md) · [定價策略](../03_services/pricing.md) · [客戶開發](../03_services/customer-development.md) | 先依 `R01～R06` 確定交付範圍，再估工時、加購與維護（嚴禁外洩底價公式）。 |
| **品牌與視覺設計交付**     | [品牌識別與素材](../05_brand/README.md)                                                                                           | 取得 V2.0 正式 Logo 路徑、色票 HEX 與字體規範（嚴禁引用 `v1/`）。        |
| **開案初始化與技術選型**   | [工程規範](../06_engineering/README.md) · [網站 Repo 命名](../06_engineering/website-repository-naming.md)                        | 區分 `Confirmed` 規則與 `TODO Pending` 選型，並嚴格套用五種 Repo 前綴。  |
| **查產品進度與驗收狀態**   | [專案總覽](../08_projects/README.md) · [產品進度](../04_products/README.md)                                                     | 查規劃定位、實作所在儲存庫與實際驗收證據（不以授權或預覽推認上線）。     |
| **找對外展示案例**         | [案例索引](../08_projects/case-studies/overview.md) · [作品展示對照表](../08_projects/case-studies/landing-pages.md)                | 挑選適合客戶需求的 Showcase 展示案例，並誠實說明模擬表單邊界。           |
| **交辦 Codex 開發任務**    | [Codex 任務單](../11_templates/codex-task.md) · [全部範本](../11_templates/README.md)                                             | 複製後明確填入允許修改範圍、素材、互動邊界、交付層級與驗收指令。         |
| **系統上線與維運（R05）**  | [APP 維運規範](../07_operations/app-operations-standard.md) · [APP 部署規範](../06_engineering/app-deployment-standard.md)          | 核對健康檢查、日誌無憑證規範、每日加密備份與上線前還原演練。             |
| **查正式決議及歷史版本**   | [決議總覽](../10_decisions/README.md) · [歷史快照](../doc/99_archive/README.md)                                                   | 從現行採用方案回查原始決議依據與歷史版本紀錄。                           |

## 品質驗收與共用模組路由

[DOC0046 §4.1](../06_engineering/development-workflow.md#41-l3-正式發布證據驗收)與[V9決議](../10_decisions/2026-12-08-infra-002-v9.md)已依PR #43正式合併讀回；實際Required Checks、安全、環境及發布授權逐項核對，不改歷史AQG／CI／403結果。共用模組V2.0見[DOC0071](../06_engineering/shared-module-development-standard.md)及[DEC0013候選](../10_decisions/XK-DEC-0013-shared-modules-v2.md)；本次B級候選未生效前不得工程重構。發布查核及缺證見[DOC0072](../06_engineering/shared-module-inventory.md)。

Shared Capability Catalog資料路由：[DOC0080](../06_engineering/shared-capability-catalog.md)，治理見DOC0066／0071、只讀實證見DOC0072；同一Master，不新建平行目錄或任務。

## 技術資產與產業產品化候選工作索引

| 工作問題 | 唯一正文／狀態 |
| --- | --- |
| 公司長期方向、投資、商業模式與KPI | [DOC0078 主戰略](../04_products/product-development-strategy.md)，已生效 |
| 五產業客群、功能與客製界線 | [DOC0079 產業路線](../04_products/industry-product-roadmap.md)，已生效 |
| 六Foundation、Repo／Artifact／Java／npm映射與遷移 | [DOC0074 候選追加](../06_engineering/shared-modules-product-plan.md#三階段戰略技術設計候選2026-12-14) |
| 逐項能力責任、重用證據與成熟度 | [DOC0080 Catalog](../06_engineering/shared-capability-catalog.md)，已生效 |
| 原V2 Master／Enterprise／Golden Path與工程停止點 | [DOC0069 整合路線](../06_engineering/shared-module-roadmap.md) |
| 真實merge／生效缺證、規範與腦庫差異 | [DOC0072 衝突矩陣](../06_engineering/shared-module-inventory.md#三階段戰略查核與規範衝突矩陣2026-12-14) |
| 管理確認／戰略候選／工程另授權 | [ADR0014 候選](../10_decisions/XK-DEC-0014-three-stage-product-strategy.md)；不取代原Master ADR0013 |

本案索引只路由，不轉正 pending，也不以候選 PR、技術評閱或規劃數字取代正式生效、營運成果或工程授權。

> **本輪發布前驗收狀態（2026-12-14）**：戰略Q1～Q4 A/A/A/A已核准，非最終Head合併令；PR104為主庫整合入口，吸收103有效規範／實證，能力資料唯一[DOC0080 Catalog](../06_engineering/shared-capability-catalog.md)，原103／brain32分支不改不關不合。正式QA／Security待適用隔離角色，publication仍candidate；brain純引用更新外部基線UNKNOWN為獨立待辦，不繞過正式角色或實際必要依賴。

## 合約及法律合規候選路由

[合約與法律合規體系 V1.0 Master](../11_templates/stage2-ops-mandatory-contract-template.md)（XK-TPL-OPS-STAGE2-CONTRACT／v1.1／pending；保留legacy特殊ID）是通用完整候選唯一條款入口：LEG-001 MSA、002 SOW、003 NDA、004 DPA、005事件、006保存刪除、007 AI第三方、008IP、009SLA、010CR、011UAT交付、012保固、013移轉、014授權、015買斷、016未來SaaS、017隱私、018空白Owner確認書；另含法源、衝突與已核商務政策／法律待確認矩陣。未律師審閱不可對外使用，不追溯舊案；現行正式公司規範與角色限制仍適用。[追蹤 #107](https://github.com/xk2022/xplore-kaleidoscope/issues/107)。

本輪D01～D16董事長商務政策已核准／法律審閱待完成；唯一正文v1.1及[律師交接章](../11_templates/stage2-ops-mandatory-contract-template.md#lawyer-handoff)已準備，獨立匯出為固定版本審閱快照，不建平行Master。正式QA／Security待合規獨立Reviewer，個案實值待證、不可對外使用；沿用PR108及Issue107。
