---
id: XK-DOC-0046
kind: document
title: 任務、分支與合併
status: 已生效
version: "1.15"
source: "CMD-2026-ENG-FASTTRACK-V3; XK-DEC-0016 本次治理修訂候選（待生效）; XK-DEC-0009; XK-DEC-0007; XK-DEC-0006 INFRA-002 V8; XK-DEC-0005 未取代部分; XK-DOC-0068 v1.3; XK-DEC-0015 長期 B 候選（未生效）; 2026-12-15 董事長 AI治理適用範圍與分級合併制度改善裁示"
decision: [XK-DEC-0005, XK-DEC-0006, XK-DEC-0007, XK-DEC-0009, XK-DEC-0015, XK-DEC-0016]
related:
  - XK-DOC-0008
  - XK-DOC-0017
  - XK-DOC-0023
  - XK-DOC-0041
  - XK-DOC-0047
  - XK-DOC-0048
  - XK-DOC-0049
  - XK-DOC-0068
  - XK-DOC-0071
approved_on: "2026-12-15"
approval_evidence: "[PR #111 CHAIRMAN-APPROVED 26bbf42](https://github.com/xk2022/xplore-kaleidoscope/pull/111#issuecomment-7730185772)；§2.1 合併權限規範依董事長 2026-12-16 15:51／15:55 裁示，[PR #116](https://github.com/xk2022/xplore-kaleidoscope/pull/116)"
topic_authority: true
authority_for: ["分支與合併治理"]
---

# 任務、分支與合併｜INFRA-002 V9

> **狀態：已生效**｜核准日：2026-12-15｜證據：[PR #111 CHAIRMAN-APPROVED 26bbf42](https://github.com/xk2022/xplore-kaleidoscope/pull/111#issuecomment-7730185772)；§2.1 合併權限規範依董事長 2026-12-16 15:51／15:55 裁示，[PR #116](https://github.com/xk2022/xplore-kaleidoscope/pull/116)

> **生效狀態：已生效**｜生效時間 2026-12-15 17:36（台北）。依據：董事長核准 [PR #111](https://github.com/xk2022/xplore-kaleidoscope/pull/111)（[`CHAIRMAN-APPROVED 26bbf42`](https://github.com/xk2022/xplore-kaleidoscope/pull/111#issuecomment-7730185772)），合併 commit `2ccc677`，[正式生效證據](https://github.com/xk2022/xplore-kaleidoscope/blob/4358857f2dc478a91133df38011662f675c39c15/20_memory/02_TASKS/evidence/XKS-2026-0011/publication-2026-12-15.json)，[Issue #110](https://github.com/xk2022/xplore-kaleidoscope/issues/110) 記錄總部治理 EFFECTIVE。原「候選／pending」字樣為起草時狀態，屬歷史文字。原 v1.14 長期 B（XK-DEC-0015）與 V2 Library 候選仍各自保留 pending，不因本次標示生效。董事長 2026-12-16 裁示：已核定文件一律標示已生效並註明核定日。

> **本次v1.13為V2修訂候選**：僅三共用庫Library補充待DEC0013本次B級發布；不重新凍結已實證生效的V9／DEC0009。

V9 已依 [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43) 於 2026-12-08 14:42:39（Asia/Taipei）正式合併生效。 品質驗收去工具依賴化方案 C 維持；本次 Merge 策略補充以 PR #44 實際合併為生效條件。

V9 只停止 AQG 獨立制度及通用 AQG Publisher／外部 Checks／Statuses 寫入依賴，改以 §4.1 正式發布證據驗收承接品質門檻；不建立 Publisher、GitHub App、PAT 或其他憑證。V8 已依 [PR #42](https://github.com/xk2022/xplore-kaleidoscope/pull/42) 生效的保存、分支、Release 分權與 Release-only 文件同步保持不變。下表沿用 V8；歷史決議及結果均保留。

| 被取代的現行解讀 | V8 執行規則 |
| --- | --- |
| 每次工程 Push 都要人工核准 | 一般工程安全 Commit／工作分支 Push 為持續授權且強制執行；具體安全或明確個案禁令仍須處理。 |
| 一般 DEV PR／Merge 逐案請示，任務單 Merge 空白即禁止 | 普通 DEV 整合由工程開發部完成 GATE 1 後開 PR 至 dev，並依 §2.1 由**工程開發部合併**（董事長 2026-12-16 15:51 規範；V8 預先授權自動合併已取代）。 |
| DEV／SIT 只要環境啟用且 CI 通過就可由日常開發自動晉升 | 所有 release 晉升及 CI/CD 須先取得對應環境管理授權；日常 DEV 授權不含 release/dev。 |
| 每輪重新查全部外部整合 | 依 §3.1 建一次性管理基線；已確認、未變更且有效的證據沿用。 |
| 本機路徑或即將到期 Artifact 可作唯一交付 | GitHub 保存並讀回 SHA／Tree及 URL，必要紀錄持久保存；依 DOC0068 保留必要範圍。 |

## T1 快速通道

**正式生效規則｜`CMD-2026-ENG-FASTTRACK-V3`**

合約金額 NT$ 300,000 以下（含本數）的中小型專案採用 `dev` -> `release/uat` -> `release/prod` -> `main`。豁免 `sit`、`release/dev`、`release/sit` 及重型 GATE 1-3 紙本報告，無須另經 `uat` 分支。本節優先於下文的一般分支配置、晉升路徑、正式發布合併權與文件同步規定。其餘專案沿用原流程。

| 分支與用途 | 執行方式與放行條件 |
| --- | --- |
| `dev`（AI 開發區） | Codex Cloud 或 Claude Code 完成開發後，執行基礎自動化檢查，確認核心流程正常、RWD 無破版、無 API Key 外洩。三項全數通過後，由總經理透過 PR 將 `dev` 直接合併至 `release/uat`。 |
| `release/uat`（客戶驗收發布區） | 合併推送後自動部署至獨立預覽測試網址（UAT URL），專供客戶實際操作與驗收測試。嚴禁在正式環境進行客戶測試。 |
| `release/prod`（正式上線發布區） | 客戶須在 `release/uat` 完成驗收並簽署驗收單。確認客戶已付清 20% 尾款後，方可由總經理或董事長執行 `--merge`，將驗收通過的版本從 `release/uat` 合併至 `release/prod`，觸發正式網域（Production）上線。 |
| `main`（純淨基準與文件隔離） | 確認正式環境穩定後，僅同步 `release/prod` 已穩定上線的基準版本與核心文件。開發紀錄、未驗收變更及測試產物留在原分支。`main` 不觸發部署。 |

各環境的既有核准須在合併前完成。自動部署由核准後的 PR 合併觸發，禁止直接推送至受保護分支。紙本豁免不影響實際檢查、獨立覆核、電子證據及客戶驗收單。

## 開發與 PR 工具管制

**最高工具管制紅線（2026-12-18 生效）**：所有人類成員與各中心 AI 一律禁止使用 Cursor，包含 Cursor IDE、Cursor CloudAgent 及任何 Cursor 付費額度。所有開發與 PR 任務僅可使用 Codex Cloud 或 Claude Code 等已核准的零額外成本管道。此禁令適用所有專案及兩種 AI 運作模式。

## 1. 分支與權限

下表為一般流程。T1 專案依 [T1 快速通道](#t1-快速通道) 執行。

| 分支 | 職責 | 遠端 CI | CD |
| --- | --- | --- | --- |
| main | 純文件管理、版本索引 | 禁止 | 禁止 |
| dev | Development 功能與修復 | 禁止 | 禁止 |
| sit | System Integration Testing 異動 | 禁止 | 禁止 |
| uat | User Acceptance Testing 異動 | 禁止 | 禁止 |
| release/dev | DEV 發布 | 對應管理授權後才可執行 | 管理核准、環境啟用且品質通過後的核准部署 |
| release/sit | SIT 發布 | 對應管理授權後才可執行 | 管理核准、環境啟用且品質通過後的核准部署 |
| release/uat | UAT 發布 | 對應管理授權後才可執行 | UAT 當次人工發布核准及品質通過後 |
| release/prod | Production 發布 | 對應管理授權後才可執行 | PROD 當次人工發布核准及品質通過後 |

完整 APP、SHOP、SAAS 採八個永久分支；LP、CORP、BRAND 採精簡版（main + dev + feat/*）；BASE／UPMS／ADM三共用庫採完整八分支Library語意；Showcase、其他ENGINE與文件庫依核准需求裁減，文件庫無 CI/CD（專案類型對照見 §1.4）。套件發布亦須指定 release 分支與核准。取消 develop 系列，不建立 prod 異動分支。main 僅 README、AGENTS、LICENSE、CHANGELOG、SECURITY、CONTRIBUTING 與 docs 等文件，不含業務原始碼、測試程式、建置設定、可執行部署檔、Workflow 或產物。公司知識庫採純文件治理，不要求恢復或遷移舊治理工具。分支不是讀取權限隔離；有客戶隔離需求使用獨立私有庫。

工作分支統一採 `<type>/<XS或XKS編號>-<slug>`（type 限 feat、fix、doc、ci、hotfix；XS 為工單編號，如 doc/XS-62-git-governance-fixes；XKS 為客戶案編號，如 feat/XKS-2026-0002-auth-skeleton；slug 為小寫英數與連字號之簡短主題）；舊 docs/*、feature/* 及舊「任務編號-主題」命名保留歷史、不觸發 CI/CD，不追溯改名。所有工作分支永久保留，結案後不重用、不改寫歷史，關閉自動刪除。main 與 release/* 在平台支援強制分支保護時必須啟用；免費私有庫確因方案限制不能啟用時，僅得依下列 1.1 節經管理者核准並驗收補償控制。dev/sit/uat 依核准方案不強制平台保護，但公司流程仍要求 PR、禁止直接推送、Force Push、刪除。工作分支可受控 Push；所有分支禁止 Rebase 與 Force Push（依董事長 2026-12-11 裁示禁用 Rebase）。Commit 統一使用 Conventional Commits（`<type>(<scope>): <摘要>`，type 為 feat、fix、docs、ci、chore、refactor、test；scope 與工單編號可置於括號或句尾，如 `docs(governance): …（XS-62）`）；舊「[任務編號][狀態] 說明」格式停用，不追溯改寫歷史。

### 1.1 免費私有庫平台保護補償（本次新方案 B）

本次核准的是平台保護受限時的流程補償，不是平台保護豁免通行證，也不同於 XK-DEC-0005 原方案 B 的知識庫純文件治理。平台支援時仍必須啟用強制分支保護；不得為維持補償而關閉、略過或延後可用的平台保護。只有經核對為免費私有庫方案限制、取得管理者核准並完成適用的前後驗收，才能登記 `COMPENSATING_CONTROL_PASS`。

1. 平台支援強制分支保護時必須啟用。
2. 免費私有庫因方案限制無法啟用時，允許經管理者核准及驗收零成本補償控制。
3. 保存平台限制證據、適用 Repository、分支範圍、責任人、例外期限及複核條件。
4. 禁止直接 Push 至 main、release/*。
5. 一律透過 PR 合併。
6. 固定 Base SHA、Head SHA、候選 Merge Tree。
7. 合併前執行獨立覆核及管理授權確認。
8. 合併後遠端 SHA/Tree 讀回。
9. 禁止 Force Push、刪除歷史、移動 Tag。
10. 依 XK-DOC-0068 保存該次工程、驗收及回滾的必要證據；原始碼由 Git 版本與 PR 追溯，不衍生全部歷史檔案永久封存或日常雙重備份義務。
11. 非預期變更立即停止合併及發布。
12. 補償控制不得宣稱平台強制保護。
13. 不降低產品安全、L0～L4、AQG、CI、發布驗收要求。

以上十三項控制正文與 V8 逐字保留；第13項的歷史「AQG」制度名稱在 V9 生效後，品質義務由 §4.1 的 L3 證據門檻承接，不再另設 AQG／Publisher 義務；「CI」仍指適用且實際執行或平台強制的檢查，不推定每次 Release 必跑 Actions。不得以此解讀降低任何適用品質門檻或改變補償範圍／期限。

每次例外須保存可稽核紀錄：平台與方案限制的原生回應及時間、權限核對、Repository／可見性、適用分支、責任人與管理者、核准來源、起訖時間、複核條件，以及每筆 PR 的 Base／Head／候選 Merge Tree、獨立覆核、授權、必要原始證據索引、合併後遠端 Commit／Tree。一般 403、未登入或權限不足不能單獨當作方案限制；必須核對實際管理權限及平台功能／方案限制。敏感資料、客戶程式與原始工程證據留在各自授權的私有庫或隔離保存位置，公司庫僅登記必要治理範圍與索引。

合併前先驗收限制證據、範圍、有效期限、固定來源、獨立覆核、管理授權及所有適用品質／安全門檻；全部通過後，僅得在已核准範圍執行該次 PR 合併。合併後必須從遠端重新讀取精確 SHA／Tree 並比對預期結果；前後驗收都通過才成立 `COMPENSATING_CONTROL_PASS`。未執行、證據不足、到期或任一不符不得先填 PASS；讀回不符立即停止後續合併及發布，保留失敗證據並交管理者處理。

一般例外必填有限期限，核准後 30 日內且到期前複核，較短期限從其較短；不得自動續期。方案、可見性、權限、平台限制改變或發生非預期變更時，停止合併及發布並提前複核；Base／Head／候選 Merge Tree 或適用範圍改變，須重新驗收及核對授權。平台恢復支援時必須啟用保護並重新驗收，不能沿用補償狀態。此次公司與 Little Me 的範圍、責任人及更嚴期限登記於 [XK-DEC-0005](../10_decisions/2026-12-06.md)。

`COMPENSATING_CONTROL_PASS` 只表示該次有限範圍的補償控制已驗收；流程控制不等同平台強制保護，不是 CI_PASS、L3_PASS、L4_PASS、客戶 UAT、Cloud V 或發布通過，也不解除 BLOCKED_SECURITY、BLOCKED_CI、RELEASE_HOLD 等既有阻擋。L0～L4、平台實際強制 required checks、安全及發布規則繼續分別適用，補償不能替代 L3 證據驗收。

### 1.2 三級寫入矩陣與新倉初始化例外（XK-DEC-0009 R1／R9）

依董事長 2026-12-11 裁示，寫入路徑分三級；本節為 `xplore-kaleidoscope/20_memory/**` 直推 `main` 的正式依據，解除 v1.11 註記之「另案處理」。

| 級別 | 範圍 | 寫入方式 | 條件 |
| --- | --- | --- | --- |
| **A 級** | `xplore-kaleidoscope` 的 `20_memory/**` 動態記憶區 | 授權 GM 直推 `main` | 僅限 `20_memory/**`；Commit 採 Conventional Commits；不得夾帶任何 B 級檔案；既有凍結範圍（如 `02_TASKS/legacy/`）非董事長另行裁示不得修改；零憑證、零個資、零華威／遠雄資料 |
| **B 級** | 本庫 `20_memory/**` 以外全部文件（含正式規範、pending／candidate 與 `10_decisions/`）、`company-brain-docs` 全庫、其他純文件庫 | 一律 `doc/<XS或XKS編號>-<slug>` 分支 → PR → `main` | 依 §1.3 區分候選歸檔與正式制度生效，取得該行為核准、適用覆核及合併執行授權，以標準雙親 Merge Commit（`--merge`）合併；禁止直推、Force Push |
| **C 級** | 各案專案倉、共用庫等程式倉 | 工作分支 → PR → `dev`（由工程開發部依 §2.1 合併） | 符合 §2.1；禁止直推 `dev`／`main`；非 T1 專案的 `main` 維持純文件，release 另依 §2 與環境管理授權 |

**追認**：2026-12-11 當日 9 筆 B 級直推（`xplore-kaleidoscope`：`a27bc1d`、`208c61d`；`company-brain-docs`：`1bc6046`、`6f5628a`、`3a4bc76`、`175d2c2`、`ad6dfa6`、`0c486cf`、`ace7d98`）由董事長於本輪補追認（後 3 筆於 22:05 追加），明細見 [XK-DEC-0009](../10_decisions/2026-12-11-git-governance-fixes.md)；自本版生效後 B 級不再有直推例外。

**新倉初始化 1 次直推例外（R9）**：新建專案倉（空倉）於建倉當下，建倉者得對預設分支直推**僅 1 次**初始化提交，內容限 `README.md`、`AGENTS.md`、LICENSE、`.gitignore` 等文件類檔案；程式骨架一律經 PR #1 進 `dev`（精簡版同）。須記錄該初始 Commit SHA；不適用既有倉、不得夾帶程式功能、不得觸發 CI/CD、仍禁 Force Push，其後一律依 A／B／C 級路徑。

### 1.3 單帳號 PR 覆核格式（XK-DEC-0009 R3）

本節沿用 §1.2 的 A／B／C 寫入路徑，整合 AI 運作模式與行為授權；下列五種行為不是第二套寫入分級。適用時同時遵守 §1.1 平台保護／有限補償、§2 工程整合、§4 品質發布及 DOC0068 保存義務。

#### AI 運作模式與責任範圍

| 模式 | 適用規則 |
| --- | --- |
| **MODE A｜GROK_BOT** | 任務透過 Grok Bot 執行，適用 PCS／CB 完整角色協作、任務路由、派工、工具限制與專屬 GATE；公司正式規範並行適用。 |
| **MODE B｜DIRECT_AI** | 董事長直接使用 ChatGPT、Codex 或其他 AI 工具，依該任務授權與公司正式規範執行。不強制 PCS 角色分工、CB 派工與專屬工具禁令、Grok 限定 Reviewer、CB 專屬 GATE 或無關跨角色交接；不能僅因未經 Grok Bot 阻擋合法直接 AI 任務。 |

模式與任務授權來源、範圍、執行者須可追溯。PCS／CB 是 GROK_BOT 的操作與協作索引，不是直接 AI 模式的平行公司 SSOT。兩模式皆保留敏感資料／憑證保護、客戶保密與契約、法律義務、實際 Required Checks、有效平台保護或有限補償、工程測試及安全驗收、已知資安事件與產品發布阻擋。DIRECT_AI 不授權偽造驗收、冒充律師、隱藏風險、任意接受剩餘風險或省略必要安全檢查。

#### 行為與授權分開

| 行為 | 必要授權及適用程序 | 不由此取得的權利 |
| --- | --- | --- |
| **工作分支保存** | 沿用 V8／DOC0068 的安全保存持續授權；核對各 Repository 自己有效的外部整合安全基線、資料紅線、分支及讀回。 | 不等於 main 歸檔、制度生效、Release、部署或簽署。 |
| **Main 候選文件歸檔** | 依下列純文件候選條件與明確歸檔核准走 B 級 PR；適用覆核按實際風險及平台／契約等強制要求判定。 | 不等於公司制度已生效、法律效力已確認或可對外使用。 |
| **正式公司制度生效** | 依變更風險完成必要且工具中立的獨立覆核、正式管理核准、發布驗收及生效紀錄；明確列新舊條文、範圍與生效條件。 | 不等於工程版本發布、對外合約簽署或法律審閱完成。 |
| **工程版本正式發布** | 沿用既有 L0～L4、測試、安全、環境晉升、CI/CD、產物、備份及回滾要求，取得該次環境／版本／操作核准。 | 文件歸檔或制度核准不能替代實際工程驗收。 |
| **法律文件正式對外使用** | 保留台灣執業律師審閱及個案正式核准；簽署主體、權限及對外簽署授權須另行確認。 | 候選歸檔及商務政策核准不構成法律審閱、客戶同意或簽署授權。 |

既有工作分支保存持續授權不含合併；dev 合併依 §2.1 由工程開發部執行。任務須記錄實際取得的是保存、候選歸檔、正式生效、工程發布或對外簽署的哪一種授權；範圍不足的操作維持待核准，不能互相替代。明確的合併執行授權可交由有權人員或受託工具執行；未取得該行為執行授權者不得自行合併。

#### Main 純文件候選歸檔

只有不含程式、部署設定、Workflow、憑證、客戶敏感實值及本次即時正式生效變更的純文件候選，才適用此路徑。以 pending／candidate 保存的新制度或合約草稿，必須明示不能作為已生效規則或對外使用依據；不得藉歸檔把實質生效變更隱藏在索引、metadata、執行指示或狀態欄中。

歸檔前須逐項留存：

1. 董事長明確核准的 Repository、PR、候選範圍、歸檔行為及精確 Head；合併執行授權亦須明確，既有授權成立者不重問。
2. 完整 Base SHA、Head SHA、實際候選 Merge Tree；文件清單、metadata、適用範圍、來源及差異完整性驗收。
3. 敏感資料與憑證檢查；不將客戶受控文件、實際簽署本、個資、帳務或未授權機密搬入公司 Git。
4. 無合併衝突，並符合各庫實際適用的分支保護、Required Checks 或已核准且有效的有限補償控制。零 Checks 不等於無強制條件；UNKNOWN、失效或具體阻擋不得補成 PASS。§1.1 有限補償本身要求的獨立覆核仍須滿足。
5. 依實際風險判斷所需獨立覆核並記錄依據。純候選、無即時效力且差異清楚者，不固定以 CB 正式 ROLE PASS 為所有歸檔的前提；遇授權／生效混淆、具體規範衝突、既有重大風險或必要專業問題時，依該風險完成適格獨立覆核。不得以副檔名、改模式、換角色名稱或 candidate 標籤省略實際必要檢查。
6. 僅以標準雙親 Merge Commit 合併；完成遠端 Commit、Tree、雙親、來源 Head 可達性及各異動文件全文／Blob SHA 讀回。永久保留工作分支，禁止 Squash、Rebase、Force Push、改寫歷史或刪除分支。
7. 歸檔結果保留 pending／candidate 及適用限制，記錄未執行的正式覆核與法律審閱為實際 NOT_RUN／待完成，不因歸檔改成 PASS。歸檔失敗、讀回不符或其他門檻不足時停止並保存阻擋。

#### 正式生效與獨立覆核

正式公司制度生效，須按變更風險完成必要獨立覆核、正式管理核准與發布驗收；不能以候選歸檔取代。獨立覆核採工具中立原則，不限定 Grok。GROK_BOT 的角色任用及工具限制依其操作規範；DIRECT_AI 的覆核者可由任務明確授權的人員或獨立 AI 執行，不以 CB 專屬職稱或工具禁令作為通用資格限制，但仍須具備對應範圍的能力與實質獨立性。法律、工程、安全或其他強制專業資格不由此取消。

需要獨立覆核時，覆核者不得參與同一候選的起草或修訂；作者不能換名、另開任務／對話自審，也不得代 Reviewer 發結果。獨立 AI 任務、獨立對話、runner 或人工均只是載體，不能單獨證明獨立性；來源唯讀，不共用可變受測 workspace。各適用覆核範圍由實際執行者獨立決定檢查、Finding 及 PASS／FAIL，保留執行者、模式、授權來源、完整 Base／Head／候選 Merge Tree、起訖、命令／步驟、結果、證據位置及適用 Hash。純文件依 Conflict-Only 與實際風險驗收，不虛構 Build、CI、產品測試或原生 Checks。

單帳號 `xk2022` 的正式獨立覆核，以可追溯 PR COMMENT 為紀錄，不要求作者自按 GitHub Approved。需要正式覆核時沿用首行：`Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離`；DIRECT_AI 的 ROLE 應據實標示本任務的獨立覆核職責與執行者，不冒充 PCS／CB 已任用角色。「GATE2 隔離」在此指公司實質獨立性紀錄，不使 DIRECT_AI 被強制納入 CB 專屬 GATE 流程。後文列實際範圍及硬證據；未跑的正式 Gate 不填 PASS。

董事長對精確版本的正式核准紀錄沿用 `CHAIRMAN-APPROVED <完整 Head SHA>`，並明列核准行為、範圍、生效條件或仍為候選。任務中的明確授權須保留來源、日期與適用 SHA；執行者轉錄必須標示來源與轉錄身分，不冒稱董事長親自留言或將未核准的 Head／行為推為已核准。Head 改變時，精確 Head 覆核及核准須重做；Base、Merge Tree、範圍或適用規範改變時，重核授權與受影響驗收。

#### 本次治理修訂的替代與過渡程序

本次修訂擬取代：§1.2 B 級把所有文件行為一律綁為同一覆核／合併前提的部分；原 §1.3(1–4) 對所有 B 級固定 ROLE PASS 與不分授權之 AI 合併禁令，改為本節按行為、風險及明確執行授權適用；原 §1.3(5–8)／DEC0015 候選中把 PCS／CB 專屬角色、工具與協作流程擴作 DIRECT_AI 通用限制的部分。原固定版本、真實獨立性、可追溯核准、標準 Merge Commit、平台與安全控制保留。DEC0009／DEC0015 及 AGENTS 的逐條衝突與取代清單由 [XK-DEC-0016 候選](../10_decisions/2026-12-15-ai-governance-modes-and-authorization.md) 與修訂紀錄保存，不抹除原決策證據。

董事長 2026-12-15 的長期裁示是本輪模式範圍與起草來源；新制度不能僅因寫成候選或進入 main 自動生效。治理門檻本身的修訂須明確呈核上述被取代條文與過渡授權，不可默默引用尚未生效的簡化規則審核自身。過渡依下列順序辦理：

1. 固定本次治理修訂的需求、文件清單、Base／Head／候選 Merge Tree，以及舊規則、替代文字、保留控制、風險與生效條件；先完成安全保存及差異驗收。
2. 依當時正式公司規範完成適用獨立覆核；本輪董事長已明示 DIRECT_AI 不受 PCS／CB 專屬角色工具限制，應把該直接授權及適用範圍明記為來源，不能用本候選自行任用角色、偽造結果或取消公司獨立性要求。
3. 如仍需改變當時有效的公司獨立覆核／合併門檻，將具體條文、替代要求、適用版本／範圍、過渡執行者、期限或失效條件、必要控制及精確 Head，提交董事長明確核准；未取得此具體過渡核准前，維持原適用門檻與阻擋。此程序不要求先用新制度批准新制度。
4. 取得正式生效及執行核准，滿足適用平台保護／Checks／有效補償及其他必要門檻，以標準雙親 Merge Commit 合併，遠端讀回後記錄實際生效時間及被取代範圍。未完成則維持 pending，不追認歷史覆核或解除既有風險。
5. 新治理正式生效後，才依其明確適用範圍重新評估既有候選；PR #108 維持原 Master V1.1 與固定候選來源，不因本次治理起草自行解除阻擋、升版、改為正式外用或補成法律審閱 PASS。

### 1.4 專案類型分支對照表（XK-DEC-0009 R9／延伸確認 2）

| 專案類型 | 預設分支集 | 說明 |
| --- | --- | --- |
| 符合 T1 的中小型專案 | `dev`、`release/uat`、`release/prod`、`main` ＋工作分支 | 優先適用 [T1 快速通道](#t1-快速通道)，不再套用下列類型的預設分支集 |
| APP、SHOP、SAAS | 完整八分支（`main`、`dev`、`sit`、`uat`、`release/dev`、`release/sit`、`release/uat`、`release/prod`）＋工作分支 | 依 §1、§2 版本晉升 |
| LP、CORP、BRAND | 精簡版：`main` + `dev` + `feat/*`（工作分支，type 仍依 §1 之 `<type>/<編號>-<slug>`） | 無預設 sit／uat／release 分支；若需 CI/CD 發布，須另經管理授權補建對應 release 分支，不得由精簡版推定發布授權 |
| BASE、UPMS、ADM 三共用庫（V2.0） | 完整八分支：`main`、`dev`、`sit`、`uat`、`release/dev`、`release/sit`、`release/uat`、`release/prod` ＋工作分支；不得建立 `develop` 系列 | Library 成熟度與消費端驗收，非四套獨立營運服務；詳 DOC-0071 |
| Showcase、ENGINE、其他共用庫 | 依核准需求裁減；共用庫另依 [XK-DOC-0071](shared-module-development-standard.md) | 套件發布須指定 release 分支與核准 |
| 純文件庫（含本庫、`company-brain-docs`） | `main` + `doc/*` | 無 CI/CD；寫入依 §1.2 B 級 |

### 1.5 骨架階段 workflows 選配（XK-DEC-0009 R4）

骨架階段 `.github/workflows/` 為**選配**，可由網頁或建倉範本建立；不為 CLI Token 補開 `workflow` scope（維持最小權限），亦不得因骨架缺 workflow 檔阻擋 PR #1。真正 CI 僅在對應環境管理授權後，由 `ci/<XS或XKS編號>-<slug>` 分支加入，仍受 §4.3 技術白名單（僅 release ref）約束。

### 1.6 Stage 3 專案倉與規格落點順序（XK-DEC-0009 R2）

Stage 3 以後依序：**① 先開專案倉**（既有倉沿用；Little Me 新案 `XKS-2026-0002` 依董事長 2026-12-11 22:27 拍板新建單倉 `xk-app-littleme`，舊倉 `xk-shop-little-me`、`xk-app-little-me` 保留不動作參考）→ **② 技術規格（PRD／架構／API／DB）移入專案倉 `docs/`**，總部庫（`xplore-kaleidoscope`）只留索引、不雙頭維護；商務報價、毛利核算、合約與審批單留總部庫 → **③ 工程師對著真實 repo 拆卡**。

### 1.7 重大裁示兩邊並記（XK-DEC-0009 R10）

重大裁示於 `20_memory` 保留日常討論過程（A 級）；定案後再經 B 級 PR 以 `XK-DEC-NNNN` 正式寫入 `10_decisions/`。`20_memory` 的 `DEC-2026-MMDD-NN` 為討論／執行紀錄，不單獨作為 confirmed 規範依據。

## 2. 版本晉升與修復

分支路徑是版本模型，不是 Release 授權。一般 DEV 整合只涵蓋工作分支到 dev，合併權依 §2.1（工程開發部合併 dev）；從 dev 晉升 release/dev 必須先取得負責人當次決議，才能執行正式遠端 CI/CD 及核准 DEV 部署。release/sit、release/uat、release/prod 也須對應環境管理授權，不能由日常開發或 DEV 整合推定。所有套件發布、正式部署、採購與付費升級均另核准；建立可能觸發 CI 的 release PR 前就須確認授權。

非 T1 一般路徑：feat/fix → dev → release/dev → sit → release/sit → uat → release/uat → release/prod。各段合併者依 §2.1：feat/* → GATE 1 → 工程開發部合併 dev → 總經理合併 release/dev → 品保與資安部對 release/dev 進行 GATE 2 → 工程開發部將 release/dev（品保審過的版本）合併進 sit → 總經理合併 release/sit →（董事長核准）工程開發部將 release/sit 合併進 uat／總經理合併 release/uat → 維運商務部部署。每次晉升須固定上一環境已驗收 SHA/Tree/產物，核對合併結果無額外變更；不直接晉升未驗收 HEAD。所有程式工作分支至 dev、sit、uat 及環境晉升採標準 Merge Commit（`--merge`，保留來源祖先關係）；全公司所有分支（含 `doc/*`）一律採用標準 Merge Commit（`--merge`），保留完整分支合併軌跡，禁用 Squash Merge 與 Rebase（依董事長 2026-12-11 裁示）。DEV/SIT/UAT 問題從對應候選基線建立 fix 分支，合併回 dev/sit/uat；不得帶入下一版本未驗收功能。SIT 修正回同步 dev，UAT 修正回同步 sit/dev，PROD Hotfix 回同步 uat/sit/dev，透過獨立 PR 或選擇性 Cherry-pick，不整支反向合併。修正後重新完成受影響前級等效驗證，UAT 重新核准。UAT 驗收期間鎖定候選 SHA，禁止任意覆蓋。每次部署序列化，禁止並行覆蓋。

### 2.1 XK SYSTEM 分支合併權限規範（董事長 2026-12-16 15:51 裁示）

> **生效狀態：已生效**｜生效日期 2026-12-16｜依據：董事長 2026-12-16 15:51 對話裁示。本節為分支合併權限的正式依據；2026-12-12「dev、release/dev、sit、release/sit 只有總經理可以合併」的裁示**已由 2026-12-16 規範取代**（歷史不刪除）。

XK SYSTEM 分支合併權限規範

一、工程整合分支

dev、sit、uat 的合併權授予 XK 工程開發部。

工程開發部負責日常開發整合、PR 合併及整合分支維護，並須遵守 GATE、SHA 核對、檔案清單檢查及標準 Merge Commit 規範。

uat 的合併不代表使用者驗收通過，也不代表取得正式發布授權。

二、發布治理分支

[T1 快速通道](#t1-快速通道) 的 `release/prod` 僅限總經理或董事長在放行條件全數成立後合併。除此例外，release/dev、release/sit、release/uat、release/prod 及 main 的合併權唯一授予 XK SYSTEM 總經理。

總經理負責版本晉升、發布資格覆核、PR 稽核及合併紀錄管理。

三、權限隔離

1. 工程開發部不得合併任何 release/* 分支及 main。
2. 總經理不得以發布治理權限取代工程開發部的 GATE 1 或品保與資安部的 GATE 2。
3. 品保與資安部負責獨立品質及資安驗收，不因驗收權取得分支合併權。
4. 所有合併使用標準 Merge Commit，禁止 Squash、Rebase 與 force-push。

四、董事長核准

涉及 uat、release/uat、main、release/prod 的既有董事長核准條件維持不變。

任何超出既定授權範圍的合併，須先取得董事長核准。

五、平台執行

在 GitHub 原生分支保護尚未啟用前，依 PR 替代紀錄制度執行，並定期核對實際帳號權限與制度是否一致。

> **非 T1 整合與發布流程（依上述規範整理）**：feat/* 開 PR → GATE 1 → 工程開發部合併 dev → 總經理合併 release/dev → 品保與資安部對 release/dev 進行 GATE 2 → 工程開發部將 release/dev（品保審過的版本）合併進 sit → 總經理合併 release/sit →（董事長核准）工程開發部將 release/sit 合併進 uat／總經理合併 release/uat → 維運商務部部署。

> **補充說明（董事長 2026-12-16 15:55 裁示）**：
> 1. 來源分支：sit 從 release/dev 合進來；uat 從 release/sit 合進來，讓品保與資安部審過的版本往下走。
> 2. 總部庫 `doc/*` 合進 `main`：依上述規範，main 的合併權唯一授予總經理；規範類文件合進 main 仍須董事長核准，並在 PR 留下 `CHAIRMAN-APPROVED <SHA>`。

工作分支的安全 Commit／Push 仍為持續授權，不逐案請示；工作分支 Push、開 PR 不等於合併授權。合併權依本節 2026-12-16 規範。原 V8「一般 DEV PR／Merge 預先授權、自動合併」已由董事長 2026-12-12 裁示取代。執行條件與順序：

1. 明確任務、Repository、修改範圍及工作分支；完成全部適用本機 L0～L2及必要安全檢查，保存實際命令、環境、結果與原失敗／有效重測。
2. 完成獨立覆核（單帳號格式見 §1.3），固定最新 dev Base SHA、工作分支 Head SHA 及實際候選 Merge Tree；核對相依、變更範圍、適用保護／有效補償及外部安全基線，沒有合併衝突或明確整合禁令。
3. 工程開發部自動 Commit、受控 Push 獨立工作分支並讀回；完成 GATE 1 自檢後建立 PR 至 dev 並回報總經理。核對必要 checks 與 GATE 1 結果後，依本節規範由**工程開發部**以標準雙父節點 Merge Commit 合併至 dev；品保與資安部沒有合併權，工程開發部不得合併 release/* 及 main。禁止直接 Push dev、Force Push、改寫歷史或刪除工作分支。
4. 合併後讀回遠端 dev Commit／Tree，確認 Tree 與核定候選一致，記錄原 Head、PR／Merge Commit、獨立覆核、驗收及回滾方式。Base、Head 或候選 Tree 變動時，先重核合併結果與受影響驗收，不套用過時核准結果。

未通過適用驗收的成果仍依 §3 安全保存於工作分支，標 WIP／FAIL／BLOCKED，不稱 DEV 整合通過。產品安全、法律、合約及發布阻擋與 DEV 整合分別判定：發布 hold 不自動等於 DEV 整合禁令，也不因 DEV 合併自動解除；若 finding 實際影響本次整合安全或存在明確整合禁令，禁止合併，保留原因與最小補救。不得以標籤重新分類掩蓋安全問題。

PROD 緊急修正從實際營運 Tag/SHA 切 hotfix，不從未發布 HEAD 切出；經必要安全、回歸、整合及發布核准後可緊急晉升。若 release/prod 含未發布變更，停止並請負責人核准隔離方案，不混入未驗收內容。Rollback 重新部署上一個已驗收 Tag/Digest，核對 Migration 相容、備份還原及 Smoke，不 Reset 或 Force Push。

SemVer：DEV v1.2.0-dev.1、SIT v1.2.0-beta.1、UAT v1.2.0-rc.1、PROD v1.2.0、Hotfix v1.2.1。正式 Tag 指向實際發布驗收成功 Commit；禁止移動、覆蓋、刪除重建。Build Once Deploy Many 優先，保存來源 SHA、Tree、依賴、產物 SHA-256/Digest；環境專屬 Build 須記錄原因並重驗。PROD 成功後以 doc/* PR 更新 main 發布索引（版本、來源 SHA、Digest、時間、驗收、回復方式），禁止將程式分支 Merge 到 main。

## 3. GitHub 優先持久化（方案 C）
所有工程任務以 GitHub 已保存來源為開發依據，在 Codex 工作區完成開發及適用本機驗證。一般工程保存已取得持續授權，不逐次要求管理者核准。任務結束、暫停、交接及重要里程碑前，強制完成安全 Commit／Push 到授權範圍的遠端獨立工作分支，讀回 SHA／Tree 並提供 branch／commit／PR URL；不把 Codex 虛擬硬碟或本機路徑當唯一成果位置。未完成、測試失敗或發布受阻的成果，在安全條件成立後仍保存，明列 WIP／FAIL／BLOCKED，不冒稱驗收通過。

開始時核對正確 Repository、GitHub 分支／Base SHA及 §3.1 的有效遠端安全基線，保存前檢查 staged／unstaged／untracked 與待推送歷史的敏感內容。禁止提交憑證、敏感資料或未授權客戶資料。具體安全保存阻擋或明確禁令仍適用；一般 Push 授權與 §2.1 DEV 整合授權不解除 BLOCKED_SECURITY、BLOCKED_CI、RELEASE_HOLD 等產品限制，也不授權 Release、部署、採購或整合設定變更。

依 [XK-DOC-0068 v1.3](engineering-persistence.md)，GitHub 為主要工程持久化平台。安全保存不以完整測試全綠為前置，也不另強制 Mirror、Bundle、ZIP 或 Google Drive 日常雙備份；必要紀錄須保存在 GitHub 或已授權持久位置，不能只留對話、工作區或即將到期 Artifact。Tag 用於核准版本里程碑，不要求每次保存建 Tag。

必要成果尚未遠端保存時，記 ENGINEERING_PERSISTENCE_BLOCKED（相容舊 REMOTE_PERSISTENCE_BLOCKED），列具體對象、影響及補救；不得稱該成果已交付，但不連帶停止其他安全獨立工程。僅在不可重建內容或工作區失效風險等必要情況，採最小範圍且已授權的替代保存，不預設全庫打包或 Drive。額外保全只適用不可重建交付物、合約要求、重大遷移及必要營運備份，依其敏感性選授權媒介、完整性與必要還原檢查。

可選歷史封存待辦不單獨阻擋一般開發、修復、治理、SIT 或雲端 UAT 工程。SOURCE_RECOVERY_BLOCKED／NOT ATTESTED 仍如實記錄；只有目前工作或必要驗收確實依賴缺失來源時才阻擋相應工作，新成果不得冒充舊原件。保存與產品發布分別判定；必要回滾映像、DB 備份、合約或安全問題可同時構成保存與發布阻擋，不得改列可選封存後解除。不得將憑證或真實客戶資料提交 Git；不因保存簡化放行敏感原件複製，也不因 Actions 額度不足禁止安全且不觸發 CI/CD 的保存。

### 3.1 逐 Repository 一次性遠端安全管理基線

在該庫既有 README／任務／PR 或授權治理紀錄登記一次性基線，列 Repository ID／可見性、管理者、確認來源／時間、適用 ref／事件、實際設定與結論、有效範圍及變更／失效條件。涵蓋 Actions／Workflow、Webhooks、GitHub Apps、外部部署平台、自動 PR Review／Agent／Autofix、自動 DB 分支／Migration／Preview、計費及超額控制；不得把 Secrets 值寫入基線。

已確認、未變更且有效的證據直接沿用，不每輪重新查整合。只在設定變更、權限變更、證據失效或出現異常觸發時，重新驗證受影響項目；有效期限依既有核准或來源要求，不自訂一律重新查核週期。403 不等於無整合，App 能力／訂閱亦不等於本庫已啟用或停用。未核實項目保留 UNKNOWN／INTEGRATION_NOT_VERIFIED，不能用 V8 授權補認安全 PASS。

若仍有具體安全保存阻擋，明列未保存成果、缺少的管理證據、受影響事件及最小補救；必要時採已授權的最小替代保存，避免工作區回收造成成果遺失。不擴大停住其他安全獨立工程，不以未知副作用為由擅改設定或增加費用。

## 4. 品質與 CI/CD

L0 語法／Lint／型別、L1 單元／API 契約、L2 完整適用測試／Build／整合、**L3 正式發布證據驗收**、L4 實際目標環境發布驗收。L0～L2、L4 完整適用範圍不變。一般工作及異動分支可自行執行 L0～L2，但完整通過不是安全 Push 的前置條件；一般 DEV 整合仍須滿足 §2.1。release 驗收須完成適用 L0～L3；發布完成須有 L4。付款、退款、庫存、權限、派工、證照、Migration、共用模組、安全設定不得省略完整適用測試。公司純文件按授權驗收規範衝突、必要差異及遠端保存，不跑非必要遠端 CI；不將公司文件候選審查當產品 L3／L4 通過。

### 4.1 L3 正式發布證據驗收

L3 不限定測試執行工具。GitHub Actions、Codex Cloud、Codex Desktop、本機 Docker、NAS 或其他核准隔離環境均可產生證據；須證明實際執行、來源與產物一致、安全隔離，以及對發布目標的適用性。缺少目標差異驗證不能以「在另一環境成功」代替。對同一固定候選，逐項核對：

| 必核項目 | 必要證據與阻擋判定 |
| --- | --- |
| 適用 L0～L2 | 全部適用測試／Build／整合已通過；列適用範圍及不適用理由，測試缺失或失敗仍阻擋。 |
| 固定來源 | 最新 Base SHA、Head SHA、實際候選 Merge Tree；來源改變重核候選及受影響驗收，不沿用浮動 HEAD。 |
| 實際執行 | 測試命令、環境／工具版本、原始結果、時間、固定證據位置及適用 Hash；不能只寫結論。 |
| 安全與隔離 | 掃描範圍、實際結果、未解決 finding 與適用性；未解除 HIGH 或既有安全阻擋仍阻擋，不以換工具解除。 |
| 環境適用性 | 測試環境對發布目標的資源、架構、資料庫／權限／隔離及差異驗證；個別 CLOUD-V、容量及客戶 UAT 門檻依原要求。 |
| 產物與失敗連續性 | 產物 SHA-256／Digest 與來源綁定、原始失敗、修正版本及有效重測；不適用產物須寫明理由，不能只省略。 |
| 覆核與核准 | 獨立覆核及必要管理核准，對應精確候選與環境；日常 DEV 授權不等於 Release 授權。 |
| 平台強制檢查 | 查明實際強制 Required Checks，全部符合；無法讀取為 UNKNOWN，不能視為未設定。無法滿足則記具體阻擋、另提管理決策，不關閉、刪除、繞過或偽造檢查。 |
| 保護與補償 | 有效分支保護，或既有已核准且在有限範圍／期限內、完成前後驗收的十三項控制；流程補償不能冒稱平台強制保護或代替測試。 |
| 發布風險 | 回滾、必要備份／還原證據及 Migration 相容性；明確不適用須有依據，重大風險未核准仍阻擋。 |
| GitHub 持久化 | 正式 L3 結果保存在對應 PR 或授權 GitHub 驗收紀錄，連結固定 Commit／Tree／必要證據與產物 Hash；不可僅留對話、工作區或到期 Artifact。 |

使用須合併後讀回的有限補償時，L3 分為合併前證據審查及合併後最終確認：先完成全部適用測試、安全、實際強制 Checks、獨立覆核、合併前控制及明確條件式合併授權，才可依授權合併；再核對合併後 SHA／Tree 與原候選、完成其餘補償驗收。兩階段皆符合才記最終 L3_PASS／RELEASE_READY，不預填合併後 PASS，也不將任何必要測試或平台強制檢查延到合併後。讀回不符立即保留失敗、停止發布並處理，不以文字紀錄代替實際控制。

上述結果可記在 PR、留言或文件，但**不能宣稱這些文字就是平台原生 Checks／Statuses**。停止以 AQG 作為獨立正式發布驗收制度，不強制通用 AQG Publisher、AQG_PASS、`checks:write`／`statuses:write` 寫入機制，也不為此新增 App、PAT 或任何憑證。歷史 AQG 決議、核准、403、測試、失敗及結果原樣保留，不能批次映射或補認為 L3_PASS。

### 4.2 狀態契約與發布判定

以下狀態須綁定固定版本、證據範圍及實際發生的動作，不因文件撰寫完成或工具切換自動成立。

| 狀態 | 唯一可表達的事實與限制 |
| --- | --- |
| PASS_LOCAL | 指定範圍本機驗證通過，不代表 DEV 整合、L3、平台 CI 或發布。 |
| DEV_INTEGRATION_PASS | V8 §2.1 的適用驗收、PR／Merge Commit 及 dev 遠端 SHA／Tree 讀回已完成；不授權 Release。 |
| CI_PASS | 只有實際 CI 執行且通過才能使用，須連 Run／來源；未執行 CI 記 NOT_RUN，不得補成 CI_PASS。 |
| COMPENSATING_CONTROL_PASS | 僅該次有限平台流程補償前後驗收通過，不能代替 CI、L3、L4 或發布授權。 |
| L3_PASS | §4.1 全部適用證據、獨立覆核、必要核准、實際強制檢查與保護／有效補償均滿足；不是已部署或客戶驗收完成。 |
| RELEASE_READY | L3_PASS，且精確候選／產物／目標環境的 Release 及部署等必要授權、備份／Migration／回滾與其他發布前置條件均已具備；尚未執行發布。 |
| L4_PASS | 已在實際授權目標環境完成全部適用發布驗收，含健康／Smoke／主要流程及該環境必要門檻；測試環境或紙上推演不能代替。 |
| RELEASED | 已完成對應核准範圍的實際發布操作，且 L4_PASS，保存版本／來源／產物／環境／時間／驗收與回滾紀錄；L3_PASS 單獨不成立。 |
| BLOCKED_CI | 保留實際 CI 額度／環境／執行阻擋事實；是否阻擋發布逐項依缺失測試、適用 L3、平台強制檢查及個別產品條件判定，不能抹除或一律推定解除。 |
| BLOCKED_SECURITY／RELEASE_HOLD | 保留具體安全或發布阻擋；無有效解除依據不得標 RELEASE_READY／RELEASED，也不因移除 AQG 解除。 |

### 4.3 可選 CI 的技術白名單與授權

GitHub Actions 為可選驗證方式，不是所有 Release 的通用強制工具。若個別產品／合約或平台實際強制檢查要求 CI，仍須滿足；無法滿足保留阻擋並另提管理決策。CI 停用但適用證據完整、符合 §4.1 及全部實際強制條件時，可判 L3_PASS，同時 CI 仍為 NOT_RUN／原 BLOCKED_CI，不冒稱 CI_PASS。本輪不恢復 Actions、不改保護／Workflow／整合設定。

沿用 V8：四個明確 release ref 是 CI/CD 技術白名單，不是持續發布授權。選用遠端 CI 時，對應環境管理授權成立後，正式非 Draft release PR 才可依 opened/synchronize/reopened/ready_for_review 觸發必要檢查；合併後僅必要驗證及已核准部署。main、dev、sit、uat、一般工作分支的 Push／PR／Merge 均不得觸發 CI/CD；Draft、Tag Push、schedule 不執行。workflow_dispatch 僅核准 release ref，須在 job 執行前檢查白名單、授權與成本；平台要求預設分支放 Workflow 時不能擅自放回 main，依已核准方案處理。PR 驗證綁定最新 Head／實際候選 Merge Tree；改變即重驗受影響範圍。CI cancel-in-progress:true、CD false、最小權限與 Secrets 隔離保持；不可信 PR 不得取得部署憑證，外部平台不監聽非 release 分支自動部署。DEV／SIT 亦須該次 Release／部署核准、環境啟用、成本可控且品質通過，UAT／PROD 各自人工核准。未對齊庫保留實際阻擋，不偽造 Checks 或以純文件排除使必要檢查永久等待。

## 5. 成本、證據與交付
新增現金支出 NT$0，禁止自動升級、採購、修改計費；依核准額度設定熔斷，具體百分比另核准，無法確認零支出則停止非必要遠端運算。延續 INFRA-001 三項各降至少 80% 目標（非已達標）。一般 CI 報告/Build Artifact 1 天，PR/失敗 trace 3 天的既有設定沿用，不要求永久保存全部歷史 Artifact。必要結果、失敗與有效重測對應、來源版本及驗收摘要留在 GitHub Commit／PR／版本紀錄；必要摘要不得只依賴即將到期 URL。依 XK-DOC-0068，額外保全限不可重建交付物、合約要求、重大遷移與必要營運備份；實際發布需可取回的已驗收產物、備份與回滾，不以 Git Tag 代替。既有原件、失敗或不可重建產物不因本次修訂自動刪除；受合約、法律保留及營運規範要求者依原要求辦理。

每次任務必須保存 Task ID、需求與修改範圍、主要修改及原因、Base／Head／Tree、工作分支及 Commit URL、實際測試命令／環境／結果、原始失敗／修正／有效重測、獨立覆核、PR／Merge 紀錄、Artifact Hash（適用時）、阻擋／未執行／後續工作及回滾方式。必要紀錄不得只存在對話、工作區或即將到期 Artifact；依 DOC0068 必要範圍，不無差別永久保存重複日誌。

保存、DEV 整合、其他合併、Release／CI／部署仍為不同授權；一般保存依 V8 持續授權直接執行；DEV 整合依 §2.1 由工程開發部合併，其餘取得適用明確授權後才執行。公司文件 PR 不跑 CI/CD，僅驗收規範衝突與遠端保存／讀回；公司 main 仍需公司文件合併授權；V8 原發布授權不延伸為本次 V9 main 合併授權，V9 須另取得正式發布核准。既有庫遷移不刪歷史、不改寫 Git、不自動解除產品阻擋。

相關：[工程入口](README.md)、[部署](app-deployment-standard.md)、[測試發布](testing-and-release.md)、[雲端候選](cloud-hosting-standard.md)、[AGENTS](../AGENTS.md)。

## 6. INFRA-002-DOC-SYNC｜Release-only 文件同步

T1 專案依 [T1 快速通道](#t1-快速通道) 同步穩定基準與核心文件。以下產品文件同步限制適用於非 T1 專案。

產品 main 為純文件管理中心，僅於 release/dev、release/sit、release/uat、release/prod 的發布里程碑完成後更新對應環境文件。dev、sit、uat 及其他工作分支的日常需求、設計、任務、測試與進度文件留在原程式分支，不因 Commit、任務完成、暫停或交接而同步 main；工程成果仍須依方案 C 安全保存 GitHub。

各 release 完成後，從 main 建立 doc/任務編號-主題，僅帶入該次發布必要文件（需求、架構、API、測試、驗收、版本、來源 SHA/Tree、Digest 如適用、部署與回滾），經授權 PR 以標準 Merge Commit（`--merge`）合併。doc/* 為文件同步載體，不是獨立的產品發布同步觸發條件。禁止整支程式分支合併 main，禁止帶入程式、Workflow、憑證、客戶個資或建置產物。各環境紀錄獨立，禁止覆蓋已驗收 PROD 紀錄；未發布候選及失敗紀錄留在原分支，不冒充發布成功。main 不執行 CI/CD；既有安全、發布阻擋與授權不變。

完整 APP 文件目錄沿用 v1.4 建議，簡單專案按需裁減。公司正式規範庫及純文件庫不具產品 release 流程，仍依文件 PR 與負責人授權更新 main；不為此建立 release 分支。公司文件僅驗收規範衝突及遠端保存。

## Merge 策略補充（2026-12-08；2026-12-11 修訂）

依負責人核准，程式工作分支至 dev、sit、uat 使用 PR Merge Commit（雙親，非 fast-forward），環境晉升維持 Merge Commit。2026-12-08 原補充中 `doc/*` 至 main 的合併方式，已由董事長 2026-12-11 裁示取代：全公司所有分支（含 `doc/*`）一律採用標準 Merge Commit（`--merge`），保留完整分支合併軌跡，禁用 Squash Merge 與 Rebase（依董事長 2026-12-11 裁示）。此規則取代歷史決議中程式整合採 Squash 的要求，不追溯重做已合併 PR、不改寫歷史、不刪分支。合併後核對固定候選 Tree、兩個父提交及來源 Head 可達性；既有授權、安全、品質、回同步及 Release-only 規則不變。回同步仍採選擇性 Cherry-pick 或獨立 PR，不整支反向合併。

## 版本修訂紀錄｜v1.11（2026-12-11）

- 依董事長 2026-12-11 裁示（「請不要使用 Squash Merge 我看不懂合併路線，簡化太多了」），修訂 §2 版本晉升、§6 Release-only 文件同步及「Merge 策略補充」：全公司所有分支（含 `doc/*`）一律採用標準 Merge Commit（`--merge`），保留完整分支合併軌跡，禁用 Squash Merge 與 Rebase（依董事長 2026-12-11 裁示）。
- §1 分支規則同步改為所有分支禁止 Rebase。
- 本次僅修訂合併策略，不改動既有授權、安全、品質、回同步及 Release-only 規則；不追溯重做已合併 PR、不改寫歷史。
- 本版未包含 `xplore-kaleidoscope/20_memory/**` 寫入權限之註記，該事項另案處理。

## 版本修訂紀錄｜v1.12（2026-12-11）

- 依董事長 2026-12-11 拍板（[XK-DEC-0009](../10_decisions/2026-12-11-git-governance-fixes.md)；R1–R7、R9–R10、延伸確認 1–2；**R8 跳過，補償控制 §1.1 與 XK-DEC-0005 正文未改動**）：
  - R1：新增 §1.2 三級寫入矩陣並追認當日 9 筆 B 級直推，補 v1.11 所註「20_memory 寫入權限另案處理」。
  - R2：新增 §1.6 Stage 3 專案倉與規格落點順序。
  - R3：新增 §1.3 單帳號 PR 覆核固定首行格式與 `CHAIRMAN-APPROVED <SHA>`；§2.1 第 2 項加註引用。
  - R4：新增 §1.5 骨架階段 `.github/workflows/` 選配、不補開 `workflow` scope。
  - R9：§1 分支命名統一為 `<type>/<XS或XKS編號>-<slug>`、Commit 統一 Conventional Commits；新增 §1.2 新倉初始化 1 次直推例外與 §1.4 專案類型分支對照表（延伸確認 2：CORP／LP／BRAND 精簡版、APP／SHOP／SAAS 八分支）。
  - R10：新增 §1.7 兩邊並記。
- 本版為 B 級文件，須經 `doc/XS-62-git-governance-fixes` PR 並由董事長留 `CHAIRMAN-APPROVED <SHA>` 後以 `--merge` 合併生效；不追溯改名既有分支或改寫歷史。

## 版本修訂紀錄｜v1.13 候選（2026-12-14）

- 依 [XK-DEC-0015 長期 B 候選](../10_decisions/2026-12-14-independent-document-review-carriers.md)，於 §1.3 增補純文件覆核載體、實質獨立性、固定唯讀候選與證據紀錄、六類異動適用矩陣；publication_status: pending。
- §1.1 十三項控制及 §4 V9 品質／發布契約逐字保留；未新增 Gate 或狀態，未變更 A／B／C 寫入路徑或合併權限。
- 本長期候選不適用 PR #104 單次 C 例外，須取得現行合規非 Codex 正式覆核或另行明確管理授權；起草者不得自行 PASS。

## V2.0 Library 適用補充（候選）

三共用庫 main 僅文件及發布索引，不帶入程式、Workflow 或產物。八分支名稱不改，工作分支仍為 `<type>/<XS或XKS編號>-<slug>`；所有合併為標準雙親 Merge Commit，禁 Squash、Rebase、Force Push、歷史刪除及工作分支自動刪除。DEV／SIT／UAT／PROD 的 Library 成熟度與實際發布判定依 DOC-0071；套件驗收不要求建立四套服務。release-only、逐環境發布分權、V9 L0～L4、三級寫入矩陣、固定 SHA／Merge Tree、獨立覆核及實際 Required Checks 全數保留，main 或一般分支保存不等於 release 授權。


## 版本修訂紀錄｜v1.15 候選（2026-12-15）

- 依董事長長期治理裁示，於 §1.2／§1.3 整合 GROK_BOT／DIRECT_AI、既有 A／B／C 路徑與五種行為授權，不建立第二套寫入制度。
- 候選歸檔與制度生效分開；獨立覆核按實際風險、平台／契約等強制要求適用，工具中立且須真正獨立。PCS／CB 專屬限制保留在 GROK_BOT，不以其固定 ROLE PASS 阻擋所有直接 AI 候選歸檔。
- 明列舊條文替代範圍及治理修訂的過渡呈核程序，本候選不得自驗。§1.1 十三項控制、§4 L0～L4 品質發布與其餘工程、法律、事件及資料義務保留；原長期 B／Library 未完成生效條件另行保留。
