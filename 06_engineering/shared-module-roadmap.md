---
id: XK-DOC-0069
kind: document
title: 共用模組 SM 任務卡
status: confirmed
version: "1.2"
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核；2026-12-11 索引與狀態整併"
decision:
  - XK-DEC-0008
related:
  - XK-DOC-0066
  - XK-DOC-0071
  - XK-DOC-0072
publication_status: candidate
effective_when: "XKS-2026-0009 B級候選取得獨立QA及Security覆核、董事長精確Head核准，以標準雙親Merge Commit合併main並遠端讀回；不得提前執行工程"
---

# SM 任務卡

> **V2.0 修訂候選**（`XKS-2026-0009`）：依 [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md) 記錄本次 B／A／A／B；本 PR 合併、遠端讀回及生效條件確認前，新條文不作工程執行依據。

本文件只記錄**任務、依賴與狀態**；規則見 [共用模組開發規範](shared-module-development-standard.md)（`XK-DOC-0071`），現況證據見 [Repository 盤點](shared-module-inventory.md)（`XK-DOC-0072`），總覽見 [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`）。

每項須依既有 PR 流程提交證據、測試及驗收；未核准不得購買資源或重構既有業務產品。

| ID | 範圍及交付物 | 依賴 | 驗收 | 狀態 |
| --- | --- | --- | --- | --- |
| SM-001 | 規範、決議及索引 | 無 | 公司 CI 通過及合併 | 已合併（PR #33）；編號整併見 `XK-DEC-0008` |
| SM-002 | 九庫盤點、來源及依賴矩陣 | 無 | 逐項證據與缺口確認 | 部分完成 |
| SM-003 | BASE 責任與 Maven 基礎 | 001,002 | 純 Java 與依賴測試 | 待啟動 |
| SM-004 | UPMS 模組化 | 003 | 契約、核心與隔離測試 | 待啟動 |
| SM-005 | BOM、套件發布 | 004 | 固定版本、免費額度及權限驗證 | 待啟動 |
| SM-006 | Starter、安全驗收 | 005 | 授權、遷移、整合測試 | 待啟動 |
| SM-007 | LeadFlow 整合 LF-003C | 006 | 回歸與獨立資料隔離 | 待啟動 |
| SM-008 | 前端共用套件 | 007 | API 相容及主題驗收 | 待啟動 |
| SM-009 | ADM 評估 | 002,003 | 責任與抽離方案 | 待啟動 |
| SM-010 | 既有產品漸進遷移 | 007 | 個案核准及回歸 | 待啟動 |
| SM-011 | TOM、FMS 評估 | 002 | 領域與重用證據 | 待啟動 |
| SM-012 | 集中身份及 SSO 評估 | 007 | 需求、安全與成本決議 | 待啟動 |

優先序：Little Me 與隆通貨運交付優先。

> 沿革：原編號 `XK-DOC-0069` 未撞號，沿用；2026-12-11 僅將狀態併入表格並補充文件分工連結。

## V2.0 執行關係與本輪狀態

本次 `XKS-2026-0009` 關聯既有 L1 主追蹤 Issue #99，不重建專案。Phase 0 規範查核與 Phase 0A B級修訂為本輪範圍；正式合併及遠端讀回生效前，Phase 1～6 均 NOT_RUN。舊表 SM 狀態是歷史任務紀錄，不代表最新工程實測，待 Phase 1 查核再更新。

| 本次 Phase | 對應 SM／依賴 | 出口與當前狀態 |
| --- | --- | --- |
| 0／0A | SM-001；DEC-0013 | 衝突矩陣、ADR、原文修訂、QA／Security、B級PR待董事長核准；不自動生效 |
| 1 | SM-002 | 三庫有效程式與未合併成果盤點、固定 SHA／Tree、能力保留矩陣、測試與回復基線；待治理生效 |
| 2 | SM-003／006 | BASE 工程與本機封裝，不依賴 Registry 啟用；NOT_RUN |
| 3 | SM-004／006 | UPMS 單租戶與選配隔離，既有能力遷移；NOT_RUN |
| 4 | SM-008／009 | ADM 九套件及隔離 playground，本次可先於產品導入工程化；NOT_RUN |
| 5 | SM-003／004／006／008 合成驗收 | 獨立 Consumer fixture；不取代 SM-007 LeadFlow、RMP 實戰及真實 UAT；NOT_RUN |
| 6 | SM-005 的本機準備部分 | 本機 Maven/npm、固定 SHA 快照及必要證據；不含 Registry、正式Tag、release晉升或遠端發布；NOT_RUN |

原 SM-005→006→007→008 順序不再阻擋本次三庫本機工程及合成驗收；SM-005遠端發布、SM-007真實首驗、SM-010舊案回填與SM-012 SSO門檻保留另案。LeadFlow與RMP實戰先後未決，兩者均不得補認PASS。Library artifact數不增加頂層七模組數。RMP或任何產品碼、xk-ops-template或新庫均不在本次工程修改範圍。

## Master延續：Enterprise Capability Extension（同工單／同PR）

本輪明確允許Phase0B完整Catalog及Phase1／1A／1B必要唯讀基線／三案實證／依賴技評先行；原表Phase1～6 NOT_RUN是前輪快照。工程改碼、Build、採用新依賴及Phase2～6實作仍須治理正式合併讀回生效，不因read-only完成提前開工。

原8／3／9目標及品質／安全／持久化條件保留。新增Phase4A只允既有三庫內、已生效規範及明確工程授權範圍的條件式抽離，不能由16優先項推定授權。Phase7以Catalog生命週期列長期路線，不新增平行工單或以模組數作績效。正式資料見DOC0074，實際盤點及狀態見DOC0072；SM005、RMP／LeadFlow、舊案回填及Registry等原門檻不變。

### 目前階段總表（以本輪候選PR最新證據為準）

| Phase | 本輪實際狀態 | 未完成／阻擋 |
| --- | --- | --- |
| 0 | 最新main／索引／原PR／V9與DEC0012證據再查，矩陣已擴充 | 歷史缺證不補認；原工具角色政策與首驗順序未決 |
| 0A | 同ADR0013／同工單0009／同PR103及32更新候選 | 正式QA／Security與精確Head董事長核准、合併讀回尚未完成 |
| 0B | 完整Catalog資料與去重映射整合DOC0074，待本輪固定Head覆核 | 規劃不等於工程、artifact或Repo授權 |
| 1 | BASE／UPMS／ADM所有可讀ref／Tag／PR與能力保留唯讀盤點完成，固定SHA／Tree見DOC0072 | 沒有工程改碼、Build／測試重跑；舊有效／未合併來源不能遺失 |
| 1A | 16項×3獨立產品共48份實證條目，正反／規格差異已列 | 第三案draft／同責任證據缺口不補認；新增工程未授權 |
| 1B | 實際POM／lock、官方版本／部分公告／license與替代矩陣完成只讀評估 | 乾淨Build、全傳遞SCA／完整分發查核NOT_RUN，不宣稱可發布 |
| 2／3／4／4A／5／6 | NOT_RUN | 治理未正式發布；新增能力還需明確工程授權，安全／法律／契約hold保留 |
| 7 | Catalog生命週期與成本／風險路線為候選 | 非新增工作授權，不以模組數量計績效 |
