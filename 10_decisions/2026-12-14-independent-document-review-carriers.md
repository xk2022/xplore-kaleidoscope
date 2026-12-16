---
id: XK-DEC-0015
kind: decision
title: 純文件獨立覆核載體與實質隔離
status: 已封存
version: "0.1"
source:
  - "https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7706240387（本輪 B／C 管理指令之執行者轉錄，非董事長精確 Head SHA 核准）"
  - XK-DEC-0009
  - XK-DEC-0007
related:
  - XK-DOC-0046
  - XK-DOC-0017
  - XK-DOC-0012
  - XK-DOC-0020
  - XK-DOC-0021
  - XK-DOC-0068
---

# 純文件獨立覆核載體與實質隔離｜長期 B 候選

> **狀態：已封存**｜封存日：2026-12-16｜改以 10_decisions/2026-12-15-ai-governance-modes-and-authorization.md（XK-DEC-0016） 為準

> **2026-12-15後續修訂候選**：[DEC0016](2026-12-15-ai-governance-modes-and-authorization.md)擬整合兩種AI模式、行為授權及工具中立覆核。本DEC0015仍為原pending沿革；其載體、實質獨立及證據要求由新候選逐項處理，PCS／CB專屬角色工具限制不因本文件外溢為DIRECT_AI通用限制。新候選須完成自身過渡程序，不據此補認本文件已生效。

**publication_status: pending。** 本決議為長期 B 級文件候選，未取得正式覆核、最終 Head SHA 核准或合併生效。DOC0046 v1.12、AGENTS v1.7 及既有生效決議之正式效力保留。本候選不能作為自身驗收依據，亦不能套用只限 PR #104 的七日 C 例外。

## 管理來源與授權邊界

2026-12-14 本輪 B／C 管理指令之持久化來源為 [PR #104 管理指令登記](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7706240387)。該留言明示「執行者轉錄，非最終SHA核准」，記錄「B：長期文件覆核治理優化。C：PR #104 限期文件覆核補償控制」，並要求維持真正獨立覆核、不得偽造 PASS、不得自行合併 main。此來源支援起草本長期候選，不是董事長 `CHAIRMAN-APPROVED <SHA>`，不是 Reviewer 結果，也不是本候選已生效的證明。

本案只處理文件覆核載體與實質獨立性；不修改三階段策略、能力 Catalog 或產品架構規劃。PR #104 的 C 例外另依其固定來源、範圍、責任人、七日起訖、停止及重審條件管理；不因本決議成立、展延或自動續期，亦不擴及本長期修訂、其他工單／產品、DB／外部整合、執行期資安、UAT／PROD、CI/CD 或發布。

## 背景

DOC0046 §1.3 已規定單帳號 PR COMMENT、角色隔離、固定 Head、董事長精確 SHA 核准及 B 級合併條件。本次僅補足純文件可採的執行載體、實質獨立性證明及依異動風險適用的界線；不把另開對話或換角色名稱當作獨立覆核的充分條件。

## 決議候選

1. **唯一正文與載體**：以 [DOC0046 §1.3](../06_engineering/development-workflow.md#13-單帳號-pr-覆核格式xk-dec-0009-r3) 為唯一規範正文，[AGENTS](../AGENTS.md) 僅加最小索引。純文件覆核可採經授權的獨立 AI 任務、獨立對話、runner 或人工，不一律要求 Docker、namespace 或獨立 OS。
2. **實質獨立性**：覆核者不得參與同一候選撰寫或修訂；原作者不得換名、另開任務或另開對話自審。覆核角色依凍結需求及固定候選，各自決定適用檢查、Finding、證據與 PASS／FAIL；獨立對話本身不自動成立。
3. **固定來源與紀錄**：固定完整 Base SHA、Head SHA、實際候選 Merge Tree；候選唯讀，不共用可變受測 workspace，可共用同一固定候選之唯讀資料。保留獨立執行紀錄、實際步驟與結果、Finding、證據索引及適用 Hash；發現問題退回原作者。Head 改變重審並重新留言，Base／Tree／範圍或規範改變重新核對候選及受影響驗收。
4. **風險適用矩陣**：DOC0046 §1.3 分列 A 級記憶、B 級戰略純文件、B 級技術規格純文件、一般程式、安全關鍵及 UAT／PROD。A 級原路徑、B／C 級原路徑及各領域原有必要覆核、測試、隔離與授權不變；混合異動逐項採較嚴要求，不以文件副檔名縮減風險範圍。純文件載體許可不代替產品程式、認證／權限、DB、外部整合之工程／安全驗收或 UAT／PROD 發布。
5. **控制與狀態保留**：DOC0046 §1.1 十三項控制與 §4 V9 L3／L4 契約逐字保留；最小權限、資料與憑證隔離、有效保護或有限補償、實際強制 Checks、安全 Finding 及既有阻擋維持。不新增平行 Gate、品質狀態、平台 Checks 或工具依賴。
6. **角色及工具授權不自動擴張**：brain 的 QA_AGENT／SECURITY_AGENT 現行 Codex 禁用及角色邊界仍依有效規範；可用載體不等於角色任用或工具授權。本長期 B 須由現行合規非 Codex 角色正式覆核，或另取得明確、適用本候選的管理授權，不能引用 PR #104 的 C 例外自我解鎖。起草者不得自己 PASS，也不得代獨立 Reviewer 發結果。
7. **生效程序**：本決議及 DOC0046／AGENTS／決議索引另作最小四文件 B 級 PR，依當時生效規範完成真正獨立覆核、董事長對精確 Head 的 `CHAIRMAN-APPROVED <SHA>`、標準雙親 Merge Commit 及遠端 SHA／Tree 讀回後才生效。未實際完成前維持 `status: pending`／`publication_status: pending`；此候選不追認既往覆核，不自行解除任何阻擋。AI 代理不得自行合併 B 級 PR。

## 配號查核與限制

本次以 `XK-DEC-0015` 配置候選，依 DOC0020／DOC0021 查核以下固定來源，未將檔名或索引最大號單獨當成依據：

| 來源 | 固定 Commit | Tree | Markdown／含 archive |
| --- | --- | --- | --- |
| 最新 main | `d29780231e9a497edd69f0d1bc73e33a69ed84bc` | `248bdf29d73420d91c006745cc94e3d6c817eee6` | 293／55 |
| PR #103 Head | `70b580090ef21a49b9b569c19afd51f67e3cc9a0` | `6d45975f25bd50ee263400480c0904a368eec416` | 294／55 |
| PR #104 Head | `ea5b968deff6b3b1b3404836c42a28c69fc077bc` | `821f6afe1023180cb8a9b33ab55f0ff7e8973727` | 299／55 |

三棵 recursive tree 均 `truncated=false`。共 336 個不同 Markdown blob：316 個沿用本輪既有固定 Blob metadata 查核紀錄，另 20 個以固定 Commit `fetch_file` 第 1–35 行補讀，20 成功、0 error。三棵 tree 的 Markdown metadata 均有對應查核紀錄；正式 `id` 均無 `XK-DEC-0015`。main 正式 DEC metadata 至 0012，PR #103 已有候選 0013，PR #104 已有候選 0013／0014；故本候選不占用 0013／0014。現有索引之漏列與歷史候選文字不在本次順帶改寫。

歷史基線沿用 [PR #103 DOC0072](https://github.com/xk2022/xplore-kaleidoscope/blob/70b580090ef21a49b9b569c19afd51f67e3cc9a0/06_engineering/shared-module-inventory.md#L44) 與 [ADR0013](https://github.com/xk2022/xplore-kaleidoscope/blob/70b580090ef21a49b9b569c19afd51f67e3cc9a0/10_decisions/XK-DEC-0013-shared-modules-v2.md#L88) 之全可達分支／388 個 Commit、完整差異與 archive／索引配號查核陳述，以及 [既有獨立技評引用](https://github.com/xk2022/xplore-kaleidoscope/pull/103#issuecomment-7702062720)；後續來源記載 390 個可達 Commit。歷史 0100／0101 為已記明的測試樣本，保留排除來源，不刪歷史。

**精確限制**：本次讀取既有 `/workspace/id-audit.md` 與其固定 Blob metadata 清冊後補查新 tree；該舊摘要原只評估 DOC0078～0080／DEC0014，本次另逐筆比對正式 `id` 確認 DEC0015。沒有重新抓取所有遠端分支、重跑完整 Git 歷史差異，也沒有聲稱 336 份全文每行或全歷史重新通過；首 35 行以後之非 metadata 引用及非 Markdown 測試資料未另掃。這是候選配號與起草自檢，不是正式 QA／Security PASS。若來源、其他候選或配號資訊改變，正式上傳前應再查碰撞；若無法沿用既有歷史證據，保留配號待補查，不得虛稱全歷史重驗。

## 後續對齊與驗證

brain 只保留必要 SSOT 引用之交接稿，未在本四文件候選直接寫入或宣稱已同步，也不刪除既有工具禁用。正式套用時核對 metadata、相對連結及差異範圍，確認 DOC0046 §1.1 與 §4 相對固定 main 逐字相同。

本候選之 PR、Base／Head／候選 Merge Tree、正式獨立覆核、董事長精確 Head 核准、合併 Commit／雙親及遠端 Tree 讀回，均待實際發生後另行登記；空白不表示 PASS、核准合併或生效。


## 與 PR104 的候選協調

PR104 是戰略／V2 Master 主交付入口，本長期 B 治理修訂不是它取得 C 文件雙覆核或內容發布的必要前置，不要求先合本 PR。兩候選都從 main `d29780231e9a497edd69f0d1bc73e33a69ed84bc` 出發，重疊 `06_engineering/development-workflow.md`、`10_decisions/README.md`；104已保留Library語意與既有決議實證，B不得用舊main版本覆蓋它們。建議先完成104必要門檻及董事長最終SHA核准，正式發布與遠端完整性確認後，將B依新main正常整合，保留雙方有效內容；不Rebase、Squash、Force Push或刪分支。B預留DOC0046 v1.14、決議索引v1.8為後續候選版本，避免與104候選v1.13／v1.7混淆，不宣稱版本已正式生效。若實際先後或Base改變，先重核衝突／版本／候選Merge Tree並完成受影響獨立覆核及精確Head核准，不能直接沿用舊PASS。

本段配號來源表的104 Head是當時唯讀掃描的ea5b968d；其後本工單C記錄將104推進至 `7bebfab79afb459d6a3f6ccae7ceb32d0f2da276`（Tree `6a081d1612ad00bd5452cdd2ce5dd862ad5ef888`）。僅既有六檔BC紀錄異動，未新增文件或DEC編號；最新29檔metadata補查未出現DEC0015，配號結論未變，不冒稱重跑完整歷史。
