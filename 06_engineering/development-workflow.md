---
id: XK-DOC-0046
kind: document
title: 任務、分支與合併
status: confirmed
version: "1.8"
source: "XK-DEC-0006 INFRA-002 V8; XK-DEC-0005 未被取代條文; XK-DOC-0068 v1.1"
decision: [XK-DEC-0005, XK-DEC-0006]
related:
  - XK-DOC-0008
  - XK-DOC-0017
  - XK-DOC-0023
  - XK-DOC-0041
  - XK-DOC-0047
  - XK-DOC-0068
---

# 任務、分支與合併｜INFRA-002 V8

依 [XK-DEC-0006](../10_decisions/2026-12-08-infra-002-v8.md)，負責人正式核准 V8 強制 GitHub 持久化及一般 DEV 持續整合預先授權。本版於本次公司文件 PR 實際合併 main 時正式生效，以 GitHub merged_at 換算 Asia/Taipei 記錄；管理核准已成立，未合併不得冒稱正式發布。V7、方案 C 及歷史授權由 [XK-DEC-0005](../10_decisions/2026-12-06.md) 與 Git 歷史保留，未被下表取代的分支、安全、驗收及 Release-only 文件同步規則繼續有效。

| 被取代的現行解讀 | V8 執行規則 |
| --- | --- |
| 每次工程 Push 都要人工核准 | 一般工程安全 Commit／工作分支 Push 為持續授權且強制執行；具體安全或明確個案禁令仍須處理。 |
| 一般 DEV PR／Merge 逐案請示，任務單 Merge 空白即禁止 | 符合 §2.1 的普通 DEV 整合依本決議預先授權，自動 PR／Squash Merge 至 dev。 |
| DEV／SIT 只要環境啟用且 CI 通過就可由日常開發自動晉升 | 所有 release 晉升及 CI/CD 須先取得對應環境管理授權；日常 DEV 授權不含 release/dev。 |
| 每輪重新查全部外部整合 | 依 §3.1 建一次性管理基線；已確認、未變更且有效的證據沿用。 |
| 本機路徑或即將到期 Artifact 可作唯一交付 | GitHub 保存並讀回 SHA／Tree及 URL，必要紀錄持久保存；依 DOC0068 保留必要範圍。 |

## 1. 分支與權限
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

完整 APP、SHOP、SAAS 採八個永久分支；LP、CORP、BRAND、Showcase、BASE、ENGINE、文件庫依核准需求裁減，文件庫無 CI/CD。套件發布亦須指定 release 分支與核准。取消 develop 系列，不建立 prod 異動分支。main 僅 README、AGENTS、LICENSE、CHANGELOG、SECURITY、CONTRIBUTING 與 docs 等文件，不含業務原始碼、測試程式、建置設定、可執行部署檔、Workflow 或產物。公司知識庫採純文件治理，不要求恢復或遷移舊治理工具。分支不是讀取權限隔離；有客戶隔離需求使用獨立私有庫。

工作分支採 feat/任務編號-主題、fix/任務編號-主題、doc/任務編號-主題、ci/任務編號-主題、hotfix/任務編號-主題；舊 docs/* 保留歷史、不觸發 CI/CD。所有工作分支永久保留，結案後不重用、不改寫歷史，關閉自動刪除。main 與 release/* 在平台支援強制分支保護時必須啟用；免費私有庫確因方案限制不能啟用時，僅得依下列 1.1 節經管理者核准並驗收補償控制。dev/sit/uat 依核准方案不強制平台保護，但公司流程仍要求 PR、禁止直接推送、Force Push、刪除。工作分支可受控 Push；共享分支禁止 Rebase/Force Push，個人未共享分支可 Rebase。Commit 使用 Conventional Commits（feat:, fix:, docs:, ci:）。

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

每次例外須保存可稽核紀錄：平台與方案限制的原生回應及時間、權限核對、Repository／可見性、適用分支、責任人與管理者、核准來源、起訖時間、複核條件，以及每筆 PR 的 Base／Head／候選 Merge Tree、獨立覆核、授權、必要原始證據索引、合併後遠端 Commit／Tree。一般 403、未登入或權限不足不能單獨當作方案限制；必須核對實際管理權限及平台功能／方案限制。敏感資料、客戶程式與原始工程證據留在各自授權的私有庫或隔離保存位置，公司庫僅登記必要治理範圍與索引。

合併前先驗收限制證據、範圍、有效期限、固定來源、獨立覆核、管理授權及所有適用品質／安全門檻；全部通過後，僅得在已核准範圍執行該次 PR 合併。合併後必須從遠端重新讀取精確 SHA／Tree 並比對預期結果；前後驗收都通過才成立 `COMPENSATING_CONTROL_PASS`。未執行、證據不足、到期或任一不符不得先填 PASS；讀回不符立即停止後續合併及發布，保留失敗證據並交管理者處理。

一般例外必填有限期限，核准後 30 日內且到期前複核，較短期限從其較短；不得自動續期。方案、可見性、權限、平台限制改變或發生非預期變更時，停止合併及發布並提前複核；Base／Head／候選 Merge Tree 或適用範圍改變，須重新驗收及核對授權。平台恢復支援時必須啟用保護並重新驗收，不能沿用補償狀態。此次公司與 Little Me 的範圍、責任人及更嚴期限登記於 [XK-DEC-0005](../10_decisions/2026-12-06.md)。

`COMPENSATING_CONTROL_PASS` 只表示該次有限範圍的補償控制已驗收；流程控制不等同平台強制保護，不是 CI_PASS、AQG_PASS、客戶 UAT、Cloud V 或發布通過，也不解除 BLOCKED_SECURITY、BLOCKED_CI、RELEASE_HOLD 等既有阻擋。既有 L0～L4、AQG、required checks、安全及發布規則繼續分別適用。

## 2. 版本晉升與修復

分支路徑是版本模型，不是 Release 授權。一般 DEV 持續整合只涵蓋工作分支到 dev；從 dev 晉升 release/dev 必須先取得負責人當次決議，才能執行正式遠端 CI/CD 及核准 DEV 部署。release/sit、release/uat、release/prod 也須對應環境管理授權，不能由日常開發或 DEV 整合推定。所有套件發布、正式部署、採購與付費升級均另核准；建立可能觸發 CI 的 release PR 前就須確認授權。

正常路徑：feat/fix → dev → release/dev → sit → release/sit → uat → release/uat → release/prod。每次晉升須固定上一環境已驗收 SHA/Tree/產物，核對合併結果無額外變更；不直接晉升未驗收 HEAD。工作分支到異動分支或 doc 到 main 採 Squash；環境晉升採 Merge Commit。DEV/SIT/UAT 問題從對應候選基線建立 fix 分支，合併回 dev/sit/uat；不得帶入下一版本未驗收功能。SIT 修正回同步 dev，UAT 修正回同步 sit/dev，PROD Hotfix 回同步 uat/sit/dev，透過獨立 PR 或選擇性 Cherry-pick，不整支反向合併。修正後重新完成受影響前級等效驗證，UAT 重新核准。UAT 驗收期間鎖定候選 SHA，禁止任意覆蓋。每次部署序列化，禁止並行覆蓋。

### 2.1 一般 DEV 持續整合預先授權

本決議持續授權一般 DEV 工程，不再逐案請示工作分支 Push、dev PR 或 Squash Merge；本授權不涵蓋公司 main、sit／uat、release 或產品發布。執行條件與順序：

1. 明確任務、Repository、修改範圍及工作分支；完成全部適用本機 L0～L2及必要安全檢查，保存實際命令、環境、結果與原失敗／有效重測。
2. 完成獨立覆核，固定最新 dev Base SHA、工作分支 Head SHA 及實際候選 Merge Tree；核對相依、變更範圍、適用保護／有效補償及外部安全基線，沒有合併衝突或明確整合禁令。
3. 自動 Commit、受控 Push 獨立工作分支並讀回；建立 PR 至 dev，以本決議作持續合併授權來源，核對必要 checks 後自動 Squash Merge。禁止直接 Push dev、Force Push、改寫歷史或刪除工作分支。
4. 合併後讀回遠端 dev Commit／Tree，確認 Tree 與核定候選一致，記錄原 Head、PR／Squash Merge、獨立覆核、驗收及回滾方式。Base、Head 或候選 Tree 變動時，先重核合併結果與受影響驗收，不套用過時核准結果。

未通過適用驗收的成果仍依 §3 安全保存於工作分支，標 WIP／FAIL／BLOCKED，不稱 DEV 整合通過。產品安全、法律、合約及發布阻擋與 DEV 整合分別判定：發布 hold 不自動等於 DEV 整合禁令，也不因 DEV 合併自動解除；若 finding 實際影響本次整合安全或存在明確整合禁令，禁止自動合併，保留原因與最小補救。不得以標籤重新分類掩蓋安全問題。

PROD 緊急修正從實際營運 Tag/SHA 切 hotfix，不從未發布 HEAD 切出；經必要安全、回歸、整合及發布核准後可緊急晉升。若 release/prod 含未發布變更，停止並請負責人核准隔離方案，不混入未驗收內容。Rollback 重新部署上一個已驗收 Tag/Digest，核對 Migration 相容、備份還原及 Smoke，不 Reset 或 Force Push。

SemVer：DEV v1.2.0-dev.1、SIT v1.2.0-beta.1、UAT v1.2.0-rc.1、PROD v1.2.0、Hotfix v1.2.1。正式 Tag 指向實際發布驗收成功 Commit；禁止移動、覆蓋、刪除重建。Build Once Deploy Many 優先，保存來源 SHA、Tree、依賴、產物 SHA-256/Digest；環境專屬 Build 須記錄原因並重驗。PROD 成功後以 doc/* PR 更新 main 發布索引（版本、來源 SHA、Digest、時間、驗收、回復方式），禁止將程式分支 Merge 到 main。

## 3. GitHub 優先持久化（方案 C）
所有工程任務以 GitHub 已保存來源為開發依據，在 Codex 工作區完成開發及適用本機驗證。一般工程保存已取得持續授權，不逐次要求管理者核准。任務結束、暫停、交接及重要里程碑前，強制完成安全 Commit／Push 到授權範圍的遠端獨立工作分支，讀回 SHA／Tree 並提供 branch／commit／PR URL；不把 Codex 虛擬硬碟或本機路徑當唯一成果位置。未完成、測試失敗或發布受阻的成果，在安全條件成立後仍保存，明列 WIP／FAIL／BLOCKED，不冒稱驗收通過。

開始時核對正確 Repository、GitHub 分支／Base SHA及 §3.1 的有效遠端安全基線，保存前檢查 staged／unstaged／untracked 與待推送歷史的敏感內容。禁止提交憑證、敏感資料或未授權客戶資料。具體安全保存阻擋或明確禁令仍適用；一般 Push 授權與 §2.1 DEV 整合授權不解除 BLOCKED_SECURITY、BLOCKED_CI、RELEASE_HOLD 等產品限制，也不授權 Release、部署、採購或整合設定變更。

依 [XK-DOC-0068 v1.1](engineering-persistence.md)，GitHub 為主要工程持久化平台。安全保存不以完整測試全綠為前置，也不另強制 Mirror、Bundle、ZIP 或 Google Drive 日常雙備份；必要紀錄須保存在 GitHub 或已授權持久位置，不能只留對話、工作區或即將到期 Artifact。Tag 用於核准版本里程碑，不要求每次保存建 Tag。

必要成果尚未遠端保存時，記 ENGINEERING_PERSISTENCE_BLOCKED（相容舊 REMOTE_PERSISTENCE_BLOCKED），列具體對象、影響及補救；不得稱該成果已交付，但不連帶停止其他安全獨立工程。僅在不可重建內容或工作區失效風險等必要情況，採最小範圍且已授權的替代保存，不預設全庫打包或 Drive。額外保全只適用不可重建交付物、合約要求、重大遷移及必要營運備份，依其敏感性選授權媒介、完整性與必要還原檢查。

可選歷史封存待辦不單獨阻擋一般開發、修復、治理、SIT 或雲端 UAT 工程。SOURCE_RECOVERY_BLOCKED／NOT ATTESTED 仍如實記錄；只有目前工作或必要驗收確實依賴缺失來源時才阻擋相應工作，新成果不得冒充舊原件。保存與產品發布分別判定；必要回滾映像、DB 備份、合約或安全問題可同時構成保存與發布阻擋，不得改列可選封存後解除。不得將憑證或真實客戶資料提交 Git；不因保存簡化放行敏感原件複製，也不因 Actions 額度不足禁止安全且不觸發 CI/CD 的保存。

### 3.1 逐 Repository 一次性遠端安全管理基線

在該庫既有 README／任務／PR 或授權治理紀錄登記一次性基線，列 Repository ID／可見性、管理者、確認來源／時間、適用 ref／事件、實際設定與結論、有效範圍及變更／失效條件。涵蓋 Actions／Workflow、Webhooks、GitHub Apps、外部部署平台、自動 PR Review／Agent／Autofix、自動 DB 分支／Migration／Preview、計費及超額控制；不得把 Secrets 值寫入基線。

已確認、未變更且有效的證據直接沿用，不每輪重新查整合。只在設定變更、權限變更、證據失效或出現異常觸發時，重新驗證受影響項目；有效期限依既有核准或來源要求，不自訂一律重新查核週期。403 不等於無整合，App 能力／訂閱亦不等於本庫已啟用或停用。未核實項目保留 UNKNOWN／INTEGRATION_NOT_VERIFIED，不能用 V8 授權補認安全 PASS。

若仍有具體安全保存阻擋，明列未保存成果、缺少的管理證據、受影響事件及最小補救；必要時採已授權的最小替代保存，避免工作區回收造成成果遺失。不擴大停住其他安全獨立工程，不以未知副作用為由擅改設定或增加費用。

## 4. 品質與 CI/CD
L0 語法/Lint/型別、L1 單元/API 契約、L2 完整適用測試/Build/整合、L3 正式發布 PR 遠端品質門檻、L4 環境發布驗收。一般工作及異動分支可自行執行 L0–L2，但完整通過不再是 Push 前置條件；提交前安全檢查仍強制。release PR 必須完成適用 L0–L3，發布完成 L4。付款、退款、庫存、權限、派工、證照、Migration、共用模組、安全設定不得省略完整適用測試。公司純文件僅依 XK-DEC-0005 驗收規範衝突及遠端保存；格式、連結、索引使用時修正，不跑遠端 CI。

四個明確 release ref 是 CI/CD 技術白名單，不是持續發布授權。僅在對應環境管理授權成立後，正式非 Draft release PR 才可依 opened/synchronize/reopened/ready_for_review 觸發必要 CI；合併後僅必要驗證及已核准部署。main、dev、sit、uat、一般工作分支的 Push／PR／Merge 均不得觸發 CI/CD；Draft、Tag Push、schedule 不執行。workflow_dispatch 僅核准 release ref，須在 job 執行前檢查白名單、授權與成本；若平台要求預設分支存在 Workflow 才能 dispatch，不能為此擅自將 Workflow 放回 main，須採已核准 release PR／Push 或另核准控制方案。PR 驗證綁定最新 Head 與實際候選 Merge Tree，變更後重驗受影響範圍；不得偽造成功、繞過 required checks 或讓必要檢查因純文件排除永久等待。CI cancel-in-progress:true，CD false，最小權限並隔離 Secrets；不可信 PR 不得取得部署憑證，外部平台不得監聽非 release 分支自動部署。DEV／SIT 部署亦須該次對應 Release／部署核准、環境已啟用、成本可控且品質通過，不能只因日常 DEV 預先授權就啟動；UAT／PROD 各自人工核准。未對齊庫保留既有阻擋。

AQG：CI 額度或環境阻擋時記錄 BLOCKED_CI，申請等效隔離驗證，保存命令、原始結果、SHA/Tree/Digest、環境與 checksum，獨立覆核、負責人核准；AQG_PASS 不等於 CI_PASS，須有正式相容 required checks 機制，禁止繞過保護、掩蓋失敗或安全阻擋。未滿足必要門檻不得發布。

## 5. 成本、證據與交付
新增現金支出 NT$0，禁止自動升級、採購、修改計費；依核准額度設定熔斷，具體百分比另核准，無法確認零支出則停止非必要遠端運算。延續 INFRA-001 三項各降至少 80% 目標（非已達標）。一般 CI 報告/Build Artifact 1 天，PR/失敗 trace 3 天的既有設定沿用，不要求永久保存全部歷史 Artifact。必要結果、失敗與有效重測對應、來源版本及驗收摘要留在 GitHub Commit／PR／版本紀錄；必要摘要不得只依賴即將到期 URL。依 XK-DOC-0068，額外保全限不可重建交付物、合約要求、重大遷移與必要營運備份；實際發布需可取回的已驗收產物、備份與回滾，不以 Git Tag 代替。既有原件、失敗或不可重建產物不因本次修訂自動刪除；受合約、法律保留及營運規範要求者依原要求辦理。

每次任務必須保存 Task ID、需求與修改範圍、主要修改及原因、Base／Head／Tree、工作分支及 Commit URL、實際測試命令／環境／結果、原始失敗／修正／有效重測、獨立覆核、PR／Merge 紀錄、Artifact Hash（適用時）、阻擋／未執行／後續工作及回滾方式。必要紀錄不得只存在對話、工作區或即將到期 Artifact；依 DOC0068 必要範圍，不無差別永久保存重複日誌。

保存、DEV 整合、其他合併、Release／CI／部署仍為不同授權；一般保存與符合 §2.1 的 DEV 整合依 V8 持續授權直接執行，其餘取得適用明確授權後才執行。公司文件 PR 不跑 CI/CD，僅驗收規範衝突與遠端保存／讀回；公司 main 仍需公司文件合併授權，本次 V8 文件發布已取得該授權。既有庫遷移不刪歷史、不改寫 Git、不自動解除產品阻擋。

相關：[工程入口](README.md)、[部署](app-deployment-standard.md)、[測試發布](testing-and-release.md)、[雲端候選](cloud-hosting-standard.md)、[AGENTS](../AGENTS.md)。

## 6. INFRA-002-DOC-SYNC｜Release-only 文件同步

產品 main 為純文件管理中心，僅於 release/dev、release/sit、release/uat、release/prod 的發布里程碑完成後更新對應環境文件。dev、sit、uat 及其他工作分支的日常需求、設計、任務、測試與進度文件留在原程式分支，不因 Commit、任務完成、暫停或交接而同步 main；工程成果仍須依方案 C 安全保存 GitHub。

各 release 完成後，從 main 建立 doc/任務編號-主題，僅帶入該次發布必要文件（需求、架構、API、測試、驗收、版本、來源 SHA/Tree、Digest 如適用、部署與回滾），經授權 PR Squash Merge。doc/* 為文件同步載體，不是獨立的產品發布同步觸發條件。禁止整支程式分支合併 main，禁止帶入程式、Workflow、憑證、客戶個資或建置產物。各環境紀錄獨立，禁止覆蓋已驗收 PROD 紀錄；未發布候選及失敗紀錄留在原分支，不冒充發布成功。main 不執行 CI/CD；既有安全、發布阻擋與授權不變。

完整 APP 文件目錄沿用 v1.4 建議，簡單專案按需裁減。公司正式規範庫及純文件庫不具產品 release 流程，仍依文件 PR 與負責人授權更新 main；不為此建立 release 分支。公司文件僅驗收規範衝突及遠端保存。
