---
id: XK-DOC-0012
kind: document
title: 決議紀錄
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.10"
source: "XK-DEC-0009; XK-DEC-0007 候選; doc/99_archive/98_decisions/README.md; XK-DEC-0015 長期 B 候選（未生效）"
related:
  - XK-DEC-0001
  - XK-DEC-0002
  - XK-DEC-0003
  - XK-DEC-0004
  - XK-DEC-0005
  - XK-DEC-0006
  - XK-DEC-0007
  - XK-DEC-0008
  - XK-DEC-0009
  - XK-DEC-0015
---

# 決議紀錄

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

## 2026-12-15治理修訂索引（XK-DEC-0016 已於 2026-12-15 17:36 生效）

[XK-DEC-0016｜AI運作模式、分級歸檔與直接授權](2026-12-15-ai-governance-modes-and-authorization.md)（XKS-2026-0011／Issue110）：董事長已核准兩模式及長期調整方向；已依 PR #111 董事長精確核准、標準雙親合併及遠端讀回，於 2026-12-15 17:36（台北）正式生效（見[生效證據](../20_memory/02_TASKS/evidence/XKS-2026-0011/publication-2026-12-15.json)）。此為候選增量，不回改下列歷史決議效力；未以候選條文驗收自身。完整衝突／替代矩陣與逐庫待辦見該決議，正文唯一DOC0046。

> **長期 B 索引候選｜publication_status: pending。** 既有 [main v1.6](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/10_decisions/README.md) 的正式效力與歷史紀錄保留。PR #105 長期 B 索引部分僅新增 XK-DEC-0015 索引及來源，不回改其他決議之生效事實；新決議待獨立 B 級程序完成，不以 PR #104 的 C 例外驗收。

[原始文件](../doc/99_archive/98_decisions/README.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/README.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

本目錄保存探索萬象科技（XK SYSTEM）之正式經營、架構、工程與品牌決議（`kind: decision`）。

> **AI 決議判讀與狀態最高規則**：
>
> 1. **`Confirmed`**：已核准且在文件或實際儲存庫中有依據，作為現行開發與營運之硬性約束。
> 2. **`TODO Pending`**：尚未確認或尚未驗證，實作前必須先取得專案負責人同意。
> 3. **後決議優先原則（同一議題依後續決議為準）**：決議按時間軸演進，**若同一議題在較晚日期的決議或實作庫最新驗收中已有更新，一律以後續決議為準**（例如：`2026-11-20` 覆蓋 `2026-11-19` 之衝突項；`2026-11-25` 確立 APP 新案之 VPS Docker 部署標準；`2026-11-26` 確立 Logo V2.0 取代 V1.0）。
> 4. 引用決議依據時，YAML front matter 統一填寫正式決議 ID（`XK-DEC-XXXX`）。

## 正式決議清單

| 決議 ID           | 日期與文件                                     | 核心決議範圍                                                                     |
| :---------------- | :--------------------------------------------- | :------------------------------------------------------------------------------- |
| **`XK-DEC-0001`** | [2026-11-19 經營與產品決議](2026-11-19.md)     | 經營排程、月營收試算、文件問答首次試用、Rotaract 案例及品牌素材                  |
| **`XK-DEC-0002`** | [2026-11-20 文件對齊決議](2026-11-20.md)       | Roadmap、官網託管、單應用優先、API 格式、技術選型狀態與商業文件數字              |
| **`XK-DEC-0003`** | [2026-11-25 APP 工程規範決議](2026-11-25.md)   | APP 架構、技術棧、展示／正式部署（修正並定案 APP PRD 採 VPS Docker）、測試與維運 |
| **`XK-DEC-0004`** | [2026-11-26 Logo V2.0 母稿決議](2026-11-26.md) | XK Logo V2.0 母稿、色彩（黑／金／藍）、字標及數位尺寸（取代 V1.0）               |
| **`XK-DEC-0005`** | [2026-12-06 INFRA-002 V7](2026-12-06.md) | 八分支、方案C、純文件與補償控制；衝突授權部分由V8後決議取代 |
| **`XK-DEC-0006`** | [INFRA-002 V8（2026-12-08記錄）](2026-12-08-infra-002-v8.md) | 已依 PR #42 生效；強制GitHub保存、一般DEV持續整合預授權（合併授權部分其後歷經裁示調整；2026-12-12 裁示已由 2026-12-16 規範取代，現行依 XK-DOC-0046 §2.1：dev、sit、uat 由工程開發部合併，release/* 及 main 只由總經理合併）、Release各自核准、有效基線復用 |
| **`XK-DEC-0007`** | [INFRA-002 V9](2026-12-08-infra-002-v9.md) | PR #43 已於2026-12-08T06:42:39Z合併並有完整讀回；工具無關L3、停止獨立AQG；歷史候選過程保留 |
| **`XK-DEC-0008`** | [2026-11-30 共用模組架構決議](2026-11-30-shared-modules.md) | 共用模組沿用 BASE／UPMS／ADM、版本化 Library、產品獨立部署與資料隔離、LeadFlow 首案驗證、SSO 暫緩（SM-001／SM-002；原誤編 `XK-DEC-0005`，2026-12-11 重編） |
| **`XK-DEC-0009`** | [2026-12-11 GitHub 與分支治理修訂](2026-12-11-git-governance-fixes.md) | 三級寫入矩陣、Stage 3 順序、單帳號覆核格式、骨架 workflows 選配、目錄適用表、九卡 SOP 邊界、三庫關閉 Squash／Rebase、分支與 Commit 命名統一、兩邊並記；追認當日 9 筆 B 級直推；索引並轉正 DEC-2026-1211-01～05；R8 跳過未改；PR #52與brain #17已合併讀回，原覆核限制保留 |
| **`XK-DEC-0010`** | [GM 接案強制 SOP 條文（2026-12-12）](XK-DEC-0010-gm-intake-mandatory-sop.md) | GM 收到新案後必須製作①新專案資料夾②《新案件立項評估檔》（套用 `11_templates/project-initiation-assessment.md`），不得省略或延後；方案 A 已核准，候選待 PR 合併生效 |
| **`XK-DEC-0011`** | [PostgreSQL 17.x 鎖版與資料庫 TLS 標準（2026-12-12）](XK-DEC-0011-postgresql-17-and-db-tls-standard.md) | 技術公版正式鎖定 PostgreSQL 17.x（支援至 2029/11/08，小版本隨官方修補；2027 下半年新案評估 18.x；19.0 不採用）、對齊 Spring Boot 4.2.x（Java 21）、DB 連線強制 `sslmode=verify-full`＋`channelBinding=require`、DB TLS 憑證限 RSA／ECDSA 禁用 Ed25519；候選，待 PR 合併生效 |
| **`XK-DEC-0012`** | [共用模組 L1 底座抽離、發佈模式、語意錯誤碼、舊案回填與多租戶預設（2026-12-13）](XK-DEC-0012-shared-modules-l1-extraction-and-productization.md) | 董事長 2026-12-13 對 Stage 4 共用模組規劃之 5/5 拍板：L1 以扶青 RMP 為第 3 案同步抽離（L2 待同業第 3 案）、先快照鎖 SHA 後升 GitHub Packages＋BOM、全公司採語意字串錯誤碼、舊案漸進替換、`xk-upms` 預設單租戶並以選配 `xk-upms-tenant` 啟用 `FORCE ROW LEVEL SECURITY`；規劃書見 [XK-DOC-0074](../06_engineering/shared-modules-product-plan.md)；PR #90已核准合併，publication_status仍candidate／QA及Security歷史缺證，不補認生效 |
| **`XK-DEC-0013`** | [Shared Foundation V2 Master與Enterprise Capability治理（2026-12-14）](XK-DEC-0013-shared-modules-v2.md) | XKS-2026-0009；B／A／A／B，既有三庫完整八分支、庫內統一跨庫獨立版本、完整能力Catalog與16優先、1/1A/1B必要唯讀先行，工程仍待正式治理，三振例外不擴大；本主庫整合候選待適用QA／Security、最終精確Head董事長核准、標準Merge與遠端讀回；brain純引用另待有效基線，現行角色與實際必要依賴保留，未生效 |
| **`XK-DEC-0015`** | [純文件獨立覆核載體與實質隔離（2026-12-14）](2026-12-14-independent-document-review-carriers.md) | 已封存（2026-12-16，改以 XK-DEC-0016 為準）；原記：長期 B 候選，`status: pending`／`publication_status: pending`；僅增補 DOC0046 §1.3 與 AGENTS 最小索引，不一律要求 Docker／namespace／獨立 OS，保留實質獨立性、固定候選、唯讀與證據；不適用 PR #104 單次 C 例外，不自我驗收，不降低 §1.1 或 V9 L3／L4 |

## 2026-12-06 INFRA-002 V7 管理核准

負責人核准八分支、main 純文件、release-only CI/CD、遠端保存方案 C，並核准整合既有 PR #37。詳細規範見 [XK-DOC-0046 v1.7](../06_engineering/development-workflow.md)。本次只修訂公司文件，不執行產品遷移、部署或採購；既有產品安全及發布阻擋保留。規範於公司 PR 合併後生效。

## 工程持久化保存範圍補充

[DOC0068 v1.0｜工程持久化與證據保存](../06_engineering/engineering-persistence.md) 依負責人 2026-12-06 核准及 [DEC0005 補充決議](2026-12-06.md#補充核准工程持久化與證據保存簡化)，於本次公司文件 PR 實際合併 main 後統一生效。日常 GitHub 保存，不強制一般雙重備份；可選歷史封存不阻擋安全獨立工程，實際安全、品質、備份還原及發布控制維持。

## INFRA-002 V8 正式管理核准與發布狀態

[DEC0006](2026-12-08-infra-002-v8.md) 已依 [PR #42](https://github.com/xk2022/xplore-kaleidoscope/pull/42) 合併並完成遠端讀回，V8 於 2026-12-08T01:03:42+08:00 正式生效。其只部分取代 DEC0005 衝突授權，不整份廢止 V7／補償／安全規則；本輪 V9 的候選及尚未取得 main 合併授權狀態另列下節，不回改 V8 已完成事實。

## V9 候選與生效邊界

DEC0007 配號已核對正式索引、全庫及 Git 歷史，未與既有1～6衝突；本分支僅登記候選。V8 已於 [PR #42](https://github.com/xk2022/xplore-kaleidoscope/pull/42) 合併並讀回；V9 須另取得公司 main 合併授權，實際合併及讀回前維持 V8。DEC0005／0006 歷史正文不改，精確部分取代僅列於新決議，不整份標 superseded。

## 2026-12-11 GitHub 與分支治理修訂與 20_memory 裁示轉正

[DEC0009](2026-12-11-git-governance-fixes.md) 記錄董事長 2026-12-11 逐題拍板的 GitHub 與分支治理修訂（R1–R7、R9–R10、延伸確認 1–2；**R8 跳過、DEC0005 未改**），並依 R10「兩邊並記」索引及轉正 `20_memory/01_COMPANY/decisions/` 之 `DEC-2026-1211-01`～`05`。DEC0009 配號已核對正式索引與全庫，無衝突（既有為 0001～0008）；本分支僅登記候選，須取得董事長 `CHAIRMAN-APPROVED <SHA>` 並以 `--merge` 實際合併讀回後生效，生效前維持現行 XK-DOC-0046 v1.11。

## 2026-12-14 生效索引讀取說明

上述V9／DEC0009歷史候選段落是原過程紀錄，當前查證以本表與 [DOC0072 Phase0](../06_engineering/shared-module-inventory.md) 的實際合併／核准／SHA／Tree／讀回為準。V9已生效；DEC0012已合併但歷史覆核缺證，不自行補認。新DEC0013及其原文修訂仍待本次B級發布流程。

## 三階段戰略 ADR 候選（2026-12-14）

[XK-DEC-0014：技術資產與產業產品化三階段戰略及 Foundation 命名遷移規劃](XK-DEC-0014-three-stage-product-strategy.md) 為 pending／publication candidate，分列原管理確認、新戰略候選與工程另授權。原未合併 PR #103 的 XK-DEC-0013 已占號，本案不重用、不取代其 Master。DOC0078／0079／0080 配號範圍及歷史證據限制見 [DOC0072](../06_engineering/shared-module-inventory.md#本次配號與文件驗收範圍)。

V8／V9、DEC0009／0011／0012 等實際合併與本索引舊candidate敘述的差異，依 [本輪真實merge與生效查核](../06_engineering/shared-module-inventory.md#三階段戰略查核與規範衝突矩陣2026-12-14) 判讀；保留歷史文字，不將缺少覆核證據補認PASS。

> **本輪發布前驗收狀態（2026-12-14）**：戰略Q1～Q4 A/A/A/A已核准，非最終Head合併令；PR104為主庫整合入口，吸收103有效規範／實證，能力資料唯一[DOC0080 Catalog](../06_engineering/shared-capability-catalog.md)，原103／brain32分支不改不關不合。正式QA／Security待適用隔離角色，publication仍candidate；brain純引用更新外部基線UNKNOWN為獨立待辦，不繞過正式角色或實際必要依賴。

## 2026-12-15 合約體系八項管理政策（候選落文索引）

董事長本次明確核准 MSA＋附件、開發分期安排、90日保固、共用資產權利保留、AI分級去識別核准、確認通知條件後72小時初報、終止30日必要資料移轉、使用前台灣執業律師審閱。完整核准範圍與既約／法定優先邊界見[Master管理決策章](../11_templates/stage2-ops-mandatory-contract-template.md#decisions)（XK-TPL-OPS-STAGE2-CONTRACT／v1.1／pending）。新案商業條件以[五大商業治理底線](../03_services/pricing.md#commercial-ssot)（XK-DOC-0031 v1.1）為準。本次不自行配新DEC號，不把完整細節或候選PR視為已核准生效；D01～D16商務已核；法律與個案事項仍依本輪核准整合矩陣。工單[XKS-2026-0010／#107](https://github.com/xk2022/xplore-kaleidoscope/issues/107)。

本輪D01～D16董事長商務政策已核准／法律審閱待完成；唯一正文v1.1及[律師交接章](../11_templates/stage2-ops-mandatory-contract-template.md#lawyer-handoff)已準備，獨立匯出為固定版本審閱快照，不建平行Master。正式QA／Security待合規獨立Reviewer，個案實值待證、不可對外使用；沿用PR108及Issue107。
