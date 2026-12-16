---
id: XK-DOC-0068
kind: document
title: INFRA-002 工程持久化與證據保存
status: confirmed
publication_status: effective
version: "1.4"
source: "XK-DEC-0007 INFRA-002 V9；XK-DEC-0005 工程持久化簡化補充核准；XK-DEC-0006 INFRA-002 V8 強制 GitHub 持久化與 DEV 持續整合核准"
decision: [XK-DEC-0006, XK-DEC-0007, XK-DEC-0016]
effective_when: "本次v1.4補充依XK-DEC-0016精確Head、獨立覆核、正式核准、過渡授權、Merge Commit及遠端讀回後生效；原v1.3/V9效力保留"
related:
  - XK-DEC-0005
  - XK-DEC-0006
  - XK-DEC-0007
  - XK-DOC-0017
  - XK-DOC-0023
  - XK-DOC-0041
  - XK-DOC-0044
  - XK-DOC-0046
  - XK-DOC-0047
---

# INFRA-002｜工程持久化與證據保存

> **生效狀態：已生效**｜生效時間 2026-12-15 17:36（台北）。依據：董事長核准 [PR #111](https://github.com/xk2022/xplore-kaleidoscope/pull/111)（[`CHAIRMAN-APPROVED 26bbf42`](https://github.com/xk2022/xplore-kaleidoscope/pull/111#issuecomment-7730185772)），合併 commit `2ccc677`，[正式生效證據](https://github.com/xk2022/xplore-kaleidoscope/blob/4358857f2dc478a91133df38011662f675c39c15/20_memory/02_TASKS/evidence/XKS-2026-0011/publication-2026-12-15.json)，[Issue #110](https://github.com/xk2022/xplore-kaleidoscope/issues/110) 記錄總部治理 EFFECTIVE。原「候選／pending」字樣為起草時狀態，屬歷史文字。董事長 2026-12-16 裁示：已核定文件一律標示已生效並註明核定日。

V9 已依 [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43) 於 2026-12-08 14:42:39（Asia/Taipei）正式合併生效。既有 GitHub 強制保存、一般 DEV 整合（dev 由工程開發部合併）、安全、品質、合約與發布限制保留；本案不是產品發布許可或歷史證據補認。

## 一、修正目的及範圍

修正前基線 [XK-DOC-0046 v1.6](https://github.com/xk2022/xplore-kaleidoscope/blob/2ce2aa497bc9b5eb75b113dd0f98afb67ecdada4/06_engineering/development-workflow.md) 已以 GitHub 為工程持久化來源，並有一般 CI 報告／Build Artifact 1 日、PR／失敗 trace 3 日的短期保存設定。本案不是取消一項既有通用 Drive 強制規定，而是限縮「完整原始工程」「重大交付」「原始證據持久封存」及遠端保存失敗替代方案的適用範圍，避免其被擴張成日常全部歷史檔案雙重備份。

V8 依 [XK-DOC-0046](development-workflow.md) 將安全 GitHub 保存明定為強制義務，並曾預先授權符合條件的一般 DEV PR／Merge Commit（該合併授權其後歷經董事長裁示調整，現行依 XK-DOC-0046 §2.1 合併權限規範：dev 由工程開發部合併）；取代先前將其一律解讀為逐案核准的條文。八分支治理、main 純文件、release-only CI/CD、分支保護／已核准補償控制、必要證據與額外保全範圍及產品驗收門檻保留；所有 release 晉升、CI/CD、套件發布與部署仍須取得對應環境的獨立管理授權。

## 二、正式統一條文

### 1. GitHub 為日常工程主要持久化平台

1. 工程任務以 GitHub 已保存來源作為開發依據，在 Codex 工作區開發及本機驗證。原始碼、必要設定、文件及驗收摘要必須保存於適當可見性的 GitHub Repository；每次任務結束、暫停、交接與重要里程碑前，完成安全 Commit／受控 Push、遠端 SHA／Tree 讀回並提供工作分支及 Commit URL，不再逐案要求一般工程保存的管理核准。Codex 虛擬硬碟不得為唯一保存位置；Tag 用於版本里程碑，不要求每次修改或測試建立 Tag。
2. 日常工程已完成安全檢查、受控 Push 與遠端 SHA／必要 Tree 讀回，即滿足相應 Git 成果的持久化要求；不再以另有 Git Mirror、Bundle、Patch ZIP 或 Google Drive 副本作為通用完成條件。備份工具仍可按需要使用，但不是一般開發前置依賴。
3. 公司規範、產品程式與客戶交付內容繼續分庫、依授權保存；分支不構成讀取權限隔離。憑證不得提交至任何 Git 庫，客戶資料不得因以 GitHub 保存而被轉入公司庫或公開庫。
4. 未完成、測試失敗或發布受阻的成果，安全條件成立後仍須以 WIP／FAIL／BLOCKED 等真實狀態保存於遠端獨立工作分支，並分別記錄 NOT RUN 項目；不得冒稱測試或發布通過。保存不代表 DEV 整合或發布驗收通過：一般 DEV 整合依 V8 預先授權及適用驗收執行；其他 Merge、CI/CD、套件發布與部署仍依各自授權，不因保存自動取得。
5. 遠端保存失敗時，先記錄未保存的具體成果與風險；僅在存在不可重建內容或工作區即將失效等必要情況，採最小範圍、已授權的替代保存。不預設全庫 Mirror／Bundle／ZIP／Drive，也不得為完成保存而複製 Secrets、擴大分享或採購。

保存前依逐 Repository 的一次性遠端安全管理基線，確認 Workflow、Webhooks、GitHub Apps、外部部署平台、自動 Review／Agent／Autofix、資料庫分支／Migration／Preview，以及計費與超額控制。已確認、有效且未變更的證據可沿用；僅於設定或權限變更、證據失效或異常觸發時重新驗證。403 或無法讀取不得視為不存在整合；具體保存阻擋須記錄缺少證據及最小補救方式，不以重複全查或暫存工作區作為替代。

### 2. 日常測試與 CI 證據採必要留存

每個工作包或驗收批次至少留下可支持結論的紀錄，可放在對應 Commit、PR 或版本化驗收摘要：

- 任務編號、需求與修改範圍、Repository、Base／Head／Tree SHA、工作分支及 Commit URL、主要修改與原因。
- 實際測試命令或可重現方式、必要測試範圍、環境與工具版本。
- 實際 PASS／FAIL／ERROR／SKIPPED／NOT RUN 結果，以及阻擋、未執行項目與後續工作。
- 失敗案例、必要診斷及原因、修正版本、有效重測結果；原失敗不得改寫為成功，各批次不得重複加總為不同案例。
- 獨立覆核、PR／Merge 紀錄、必要 CI Run URL、建置與驗收結論、適用 Artifact Hash 及回滾方式；涉及整合時記錄固定 Base／Head／候選 Merge Tree 與合併後遠端 SHA／Tree，涉及發布時另記實際部署版本、產物識別、Migration 與 Smoke。

必要紀錄須保存於可持續取得的 GitHub 紀錄或適用授權保存位置，不得只存在對話、Codex 工作區或即將到期的 Artifact。

原始日誌、JUnit XML、trace、截圖或影片，僅保留足以支持驗收、診斷、合約或下節額外保全需求的必要部分；不要求永久保存每次重複完整輸出或所有歷史 CI Artifact。重複輸出可依已核准保留期限到期，不得因而補造歷史紀錄、掩蓋仍未解決的失敗，或宣稱未執行項目通過。

保存範圍簡化不等於測試執行範圍簡化。[APP 測試](app-testing-standard.md) 與 [測試發布](testing-and-release.md) 的完整適用測試、正反向／權限／交易／Migration／E2E、L0～L4、平台實際強制 Required Checks 及獨立核准要求仍有效。L3 依 [XK-DOC-0046 v1.11 §4.1](development-workflow.md#41-l3-正式發布證據驗收) 驗收正式發布證據，不限定執行工具；該節完整清單逐項適用。正式 L3 結果須保存於對應 PR 或授權 GitHub 驗收紀錄並連結固定證據，不能只存在對話、工作區或將到期 Artifact。

不要求通用 AQG Publisher、AQG_PASS 或外部 Checks／Statuses 寫入；不為此建立 App、PAT 或其他憑證。PR 文字、留言與文件不等於平台原生 Checks，不能代替實際強制檢查。歷史 AQG 決議、測試、失敗、403、核准及驗收紀錄完整保留，不改寫歷史結果，也不批次轉為 L3_PASS。L3_PASS、L4_PASS、RELEASE_READY、RELEASED 與既有 PASS_LOCAL／DEV_INTEGRATION_PASS／CI_PASS／COMPENSATING_CONTROL_PASS 等依 [0046 §4.2](development-workflow.md#42-狀態契約與發布判定) 分別判定，不因保存成功或工具移除互相替代。既有 1 日／3 日短期設定沿用，本案不新增未核准的保存天數；必要留存摘要不能只依賴即將到期的短期 Artifact URL。

### 3. 額外保全限於四類必要情況

| 情況 | 額外保全內容與邊界 |
| --- | --- |
| 不可重建的交付產物 | 無法由固定來源、依賴與工具鏈可靠重建的原件，保留必要產物、版本與完整性驗證。 |
| 合約或法定要求 | 依適用合約、法令、法律保留及已核准交付要求保存；不得自行縮短或解除。 |
| 重大遷移 | 保存可回復的程式基線、必要未推送／不可重建成果、資料與回復證據；已在 GitHub 安全保存並可讀回的 refs／Tag 可滿足相應程式基線要求，不自動衍生全庫雙備份。 |
| 必要營運備份 | 依既定維運要求保存正式資料庫、可部署的已驗收版本、必要設定與回滾資料，驗證實際可還原或可取回。 |

額外保全紀錄應說明適用類別、對象、理由、責任人、授權位置、保留／複核條件及必要完整性／還原檢查。保存媒介依資料敏感性、既有合約與營運規範選擇，不指定 Google Drive 為所有產品的必要依賴。Git Commit／Tag 不能代替資料庫備份，也不能單獨證明實際受測映像仍可部署。

### 4. 明確區分保存與發布阻擋

| 分類 | 影響與處理 |
| --- | --- |
| 當前必要工程成果未持久保存 | 標記 `ENGINEERING_PERSISTENCE_BLOCKED`，可保留既有 `REMOTE_PERSISTENCE_BLOCKED` 作相容名稱；指出未保存對象、受影響交接及補救方式。不得宣稱該成果已遠端保存或完成交付；不一律停止其他獨立、安全的工程。 |
| 可選歷史封存未完成 | 記錄為可選待辦，不得單獨阻擋一般開發、修復、分支治理、SIT 或雲端 UAT 工程；GitHub 已保存的當前成果不因缺少一般雙重備份而失效。 |
| 實際產品發布條件未滿足 | 保持 `RELEASE_BLOCKED` 或原具體阻擋。必要品質／安全檢查、權限與環境隔離、精確來源／產物、平台條款與費用、必要備份還原、Migration、回滾及發布授權仍須實際滿足。 |

同一問題可能同時涉及保存、整合及發布，必須分別列明原因。例如，必要回滾映像或正式 DB 備份缺失，同時構成相應保存與發布阻擋；真實憑證、未釐清安全 finding 或客戶資料問題仍按 [資料保護](../00_governance/security-policy.md) 處理，不能改列「可選歷史封存」後解除。產品安全、法律、合約與發布限制須獨立判定，不因一般 DEV 整合解除，也不一律等同所有 DEV 整合禁令；明確禁止整合或影響適用整合驗收的成果不得合併。

一般 DEV 成果完成適用本機 L0～L2、獨立覆核，固定 Base／Head／候選 Merge Tree 且無適用整合阻擋後，由工程開發部開 PR 至 dev，經 GATE 1 後由工程開發部以標準 Merge Commit 合併至 dev（XK-DOC-0046 §2.1 合併權限規範），讀回遠端 dev SHA／Tree；不得直接 Push dev、改寫共享歷史或刪除工作分支。Base 或 Head 變更須重新確認候選合併結果及適用驗收。未通過者保存於工作分支；DEV 整合不授權晉升 release/dev 或其他 release 環境。

歷史來源無法回收仍誠實記為 `SOURCE_RECOVERY_BLOCKED`／NOT ATTESTED；新實作不得冒充舊原件。只有當目前工作或必要驗收確實依賴該缺失來源時，才阻擋相應工作；不擴大為所有產品或所有工程的通用停止條件。

### 5. 正式營運與安全門檻不變

- [APP 維運規範](../07_operations/app-operations-standard.md) 的正式 DB 至少每日自動、加密、異地備份，首次上線實際還原演練及必要回滾準備不變。
- [APP 部署規範](app-deployment-standard.md) 的環境／Secrets／資料庫隔離、HTTPS、來源 SHA／映像 Digest、Migration 相容、Smoke 與實際回滾要求不變。縮減日常 Artifact 不得造成必要已驗收產物不可取回。
- 不降低掃描、分支保護、平台實際強制檢查、產品安全、客戶 UAT 或正式發布門檻。CI_PASS 僅表示實際 CI 通過，未執行不能補記；FAIL、SKIPPED、NOT RUN 不得改列 PASS。BLOCKED_CI 保留事實，是否阻擋發布依缺失測試、適用 L3、實際 Required Checks 與個別產品條件判定；不得因移除 AQG 而解除安全、測試、環境或發布授權阻擋。
- API 回應、日誌及證據採最小必要欄位，不收集或散發下載權杖、簽名連結、密碼及客戶資料。已發現的敏感原件依事件處理與既有授權隔離；本案不授權搬移、複製、刪除、公開或追認其保存。
- 新增現金支出維持 NT$0；不自動升級、採購或建立付費資源。無法符合費用或安全條件時，停止相關操作，不以增加封存或更換平台規避。

## 三、一次性生效及全產品適用

1. V9 已依 [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43) 於 2026-12-08 14:42:39（Asia/Taipei）正式合併生效。 V8 強制保存保留；一般 DEV 的 dev 合併依 XK-DOC-0046 §2.1 合併權限規範（董事長 2026-12-16 15:51）由工程開發部執行；管理核准、文件同步、DEV 整合及產品發布為不同狀態。
2. 生效後統一適用各產品的日常工程，不再逐產品申請「不做一般 Drive／Mirror／全量歷史 Artifact 封存」的相同例外；額外保全四類仍按其必要性及既有權責執行。
3. 對現有保存待辦做一次分類：可選歷史封存退回待辦；當前必要成果、合約／遷移／營運備份及實際安全／發布阻擋繼續追蹤，不批次清除或偽造完成。
4. 不回溯刪除既有原件、分支、Tag、失敗紀錄或改寫既有狀態；本案不自動授權資料清理。
5. 工程優先順序回到已授權的分支治理、SIT、雲端 UAT 與客戶驗收；只要未依賴缺失的必要成果，可繼續進行，不等待可選歷史封存。

## 四、本次正式規範同步範圍

| 文件 | 本次一次性同步內容 |
| --- | --- |
| [AGENTS](../AGENTS.md)／XK-DOC-0017 | 明定 GitHub 主要持久化、非必要雙重備份不阻擋日常工程，以及保存／發布阻擋分離。 |
| [開發流程](development-workflow.md)／XK-DOC-0046 | 修訂為 v1.10／INFRA-002 V9；保留V8強制GitHub保存、一般DEV及逐環境release授權，以工具無關L3正式發布證據驗收取代獨立AQG依賴。 |
| [APP 測試](app-testing-standard.md)／XK-DOC-0044 | 區分完整適用測試的執行義務與必要結果／失敗／版本證據的保存義務。 |
| [測試發布](testing-and-release.md)／XK-DOC-0047 | 保留發布可追溯性及必要產物，引用分級保存規則，移除全量原始輸出永久封存的歧義。 |
| [現行決議](../10_decisions/2026-12-06.md)／XK-DEC-0005 | 保留歷史，追加本案核准及精確取代範圍；不取代其他分支／安全／部署決議。 |
| [V8 決議](../10_decisions/2026-12-08-infra-002-v8.md)／XK-DEC-0006 | 保留強制保存、一般DEV整合（dev 由工程開發部合併）、逐環境release授權與有效外部基線；歷史正文不改。 |
| [V9決議](../10_decisions/2026-12-08-infra-002-v9.md)／XK-DEC-0007 | 精確取代獨立AQG及Publisher／外部寫入強制依賴，保留其歷史結果，登記L3證據與狀態契約及正式生效邊界。 |

工程入口與必要版本引用一併最小同步，不全面整理無關文件，不恢復舊全庫自動化，不建立新的 Archive／Drive 作業前置條件。

## 五、生效與治理記錄

原持久化簡化核准記於 [XK-DEC-0005](../10_decisions/2026-12-06.md#補充核准工程持久化與證據保存簡化)；V8 核准、精確取代範圍與合併生效條件記於 [XK-DEC-0006](../10_decisions/2026-12-08-infra-002-v8.md)。[V9核准與精確取代範圍](../10_decisions/2026-12-08-infra-002-v9.md) 另行登記。v0.1／v1.0／v1.1 與原授權紀錄由 Git 歷史保留；原 v1.0「不授權產品程式合併」對一般 DEV 的限制由 V8 符合條件的持續整合授權取代，其餘限制保留。各產品下次工程任務啟動時強制讀取及適用 V8，不額外發起全 Repository 批次修改，也不觸發非必要 CI/CD。本次不授權任何環境的 release 晉升、CI/CD、套件發布、部署、敏感原件複製或既有證據清理。

## 六、AI模式及行為授權補充（2026-12-15候選）

GROK_BOT與DIRECT_AI的適用範圍及五類行為授權，統一依[DOC0046 §1.3](development-workflow.md#13-單帳號-pr-覆核格式xk-dec-0009-r3)；本規範不另建模式或合併制度。安全工作分支保存、main候選歸檔、正式公司制度生效、工程發布與法律外用分別判定，不因直接使用AI、成功Push或進入main而互相授權。

逐Repository有效外部整合安全基線、資料隔離、實際Required Checks、平台保護或有效補償、必要獨立覆核及證據讀回仍適用。HQ基線不移植PCS／CB；未核實者保持UNKNOWN並記錄最小缺證。候選歸檔仍保留pending／candidate與未跑項目NOT_RUN，工程L0～L4、法定／契約保存及法律審閱不變。v1.4僅補路由與授權界線，不改前述保存期限、額外保全、既有失敗或事件。
