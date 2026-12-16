---
id: XK-DOC-0081
kind: document
title: 分支保護替代紀錄規範
status: 已生效
version: "0.1"
source: "董事長 2026-12-16 15:35 裁示（經 XK SYSTEM 總經理 Marcus 派工）；PR #112 分支保護替代紀錄範本（issuecomment-7762151148）；XK-DOC-0046 §1.1；董事長 2026-12-16 15:51《XK SYSTEM 分支合併權限規範》（取代 12/12 合併權限；正文見 PR #116 development-workflow.md）"
related:
  - XK-DOC-0046
  - XK-DOC-0047
  - XK-DOC-0068
  - XK-DOC-0023
visibility: internal
indexable: true
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 16:03 替代紀錄責任裁示；[PR #115 CHAIRMAN-APPROVED 3aadf0b](https://github.com/xk2022/xplore-kaleidoscope/pull/115#issuecomment-7763628349)"
---

# 分支保護替代紀錄規範 v0.1

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 16:03 替代紀錄責任裁示；[PR #115 CHAIRMAN-APPROVED 3aadf0b](https://github.com/xk2022/xplore-kaleidoscope/pull/115#issuecomment-7763628349)
> **定位：** 本檔是 [XK-DOC-0046 §1.1 免費私有庫平台保護補償](development-workflow.md#11-免費私有庫平台保護補償本次新方案-b) 的**執行紀錄格式**補充，不取代、不修改 §1.1 的 13 項控制，也不降低任何既有門檻。兩者衝突時，以 XK-DOC-0046 §1.1 為準。

## 1. 目的與背景

- xk2022 帳號下的私有倉庫，在 GitHub 免費方案無法啟用分支保護與 rulesets。2026-12-16 唯讀查詢 `repos/xk2022/xplore-kaleidoscope/branches/{main,uat,release/uat,release/prod,dev}/protection` 與 `rulesets`，均回 HTTP 403，訊息為「Upgrade to GitHub Pro or make this repository public to enable this feature.」。
- 2026-12-16 合併 [PR #112](https://github.com/xk2022/xplore-kaleidoscope/pull/112) 進 `main` 時，XK SYSTEM 總經理在 PR 留下[「分支保護替代紀錄」](https://github.com/xk2022/xplore-kaleidoscope/pull/112#issuecomment-7762151148)，作為平台保護缺位時的逐筆合併留痕。本檔將此做法正式納入分支治理。
- **平台現況：依董事長 2026-12-16 15:43 裁示（經 XK SYSTEM 總經理轉達）維持 GitHub 免費方案，不升級 Pro、不轉組織；人工替代紀錄為現行正式做法。**
- 替代紀錄是**人工流程紀錄**，不是平台強制保護。依 XK-DOC-0046 §1.1 第 12 項，不得宣稱等同平台強制保護。

## 2. 何時必留

同時符合下列條件時，**合併前**必須在該 PR 留下「分支保護替代紀錄」：

1. 目標分支屬於下列分支：
   - `dev`、`sit`、`uat`
   - `main`
   - `release/*`（含 `release/dev`、`release/sit`、`release/uat`、`release/prod`）
2. 原生分支保護尚未啟用（該倉庫因平台方案限制無法啟用，或尚未完成啟用）。依董事長 2026-12-16 15:51 新規範，原生保護未啟用前依 PR 替代紀錄執行。

補充說明：

- 適用範圍依董事長 2026-12-16 15:51《XK SYSTEM 分支合併權限規範》：`dev`、`sit`、`uat`、`release/*`、`main` 合併前皆留替代紀錄（原生保護未啟用期間）。
- XK-DOC-0046 §1 規定「main 與 release/* 在平台支援強制分支保護時必須啟用」；`dev`／`sit`／`uat` 依核准方案不強制平台保護。本檔將 `dev`／`sit`／`uat` 列入必留範圍屬紀錄留痕要求，不改變 XK-DOC-0046 對平台保護的規定。
- 平台已可啟用原生保護時，必須依 XK-DOC-0046 §1.1 第 1 項啟用保護，不得為了沿用替代紀錄而關閉、略過或延後可用的平台保護。

## 3. 誰留｜分支保護替代紀錄責任

> 狀態：已生效（2026-12-16）｜依據：董事長 2026-12-16 16:03 對話裁示

```text
分支保護替代紀錄責任
在 GitHub 私有倉庫無法使用原生分支保護規則時，採用 PR 替代紀錄作為合併前的人工管制措施。
1. 替代紀錄由該次合併目標分支的授權合併者負責建立。
2. dev、sit、uat 由 XK 工程開發部負責建立。
3. release/dev、release/sit、release/uat 及更高層級分支，由 XK SYSTEM 總經理負責建立。
4. XK 品保與資安部依 QUALITY_GATES.md 執行必要檢查，並留下檢查結果。
5. 替代紀錄必須載明適用 PR、目標分支、有效範圍、有效期限、合併前檢查項目及責任人。
6. 替代紀錄僅適用指定 PR，不得視為永久分支保護設定，也不得延伸至其他 PR。
7. 缺少替代紀錄、檢查未通過或 SHA 與實際合併內容不一致時，不得合併。
8. 總經理負責制度維護、抽查及例外升級，不取代各授權合併者的紀錄責任。
```

> 註：第 4 點所稱 QUALITY_GATES.md 指總部庫品保關卡正文（QUALITY_GATES.md），依董事長 2026-12-16 核定整理方案第 2 題方案 B；company-brain-docs 僅留連結。路徑：[06_engineering/QUALITY_GATES.md](QUALITY_GATES.md)（XK-DOC-0083 暫定）。

### 3.1 執行補充

- 第 3 點「及更高層級分支」：依 §9 所引 2026-12-16 15:51 合併權限規範，`release/prod` 及 `main` 的合併權唯一歸總經理，故本檔將其列為總經理建立替代紀錄的範圍（架構部解讀，見 §11）。
- 所有角色共用 `xk2022` 帳號，留言作者無法區分部門，故紀錄首行須寫明責任人（授權合併者部門）（見 F1）。
- 品保與資安部無合併權；其依第 4 點留下的檢查結果，不等於替代紀錄本身，也不取代授權合併者建立紀錄的責任。
- 委託他人執行合併時，替代紀錄仍須由該目標分支的授權合併者留存或確認。
- 替代紀錄的留言者、時間與內容須可追溯；轉錄他人意見時須標示來源。

## 4. 必填欄位

| # | 欄位 | 內容要求 | 對應 16:03 第 5 點必載 | 對應 §1.1 控制 |
| --- | --- | --- | --- | --- |
| F1 | 責任人（紀錄標題與授權合併者部門） | 首行 `分支保護替代紀錄｜責任人：<授權合併者部門>`：`dev`／`sit`／`uat` 填「XK 工程開發部」；`release/*`／`main` 填「XK SYSTEM 總經理」（§3） | 責任人 | 第 3 項 |
| F2 | 原因與平台限制證據 | 倉庫名稱與可見性（private）、無法啟用保護的 API 回應（如 HTTP 403 與訊息）及查詢時間；一般 403、未登入或權限不足不能單獨當作方案限制 | — | 第 2、3 項 |
| F3 | Repository | `owner/repo` | — | 第 3 項 |
| F4 | 適用 PR（PR 編號） | 單一 PR 編號 | 適用 PR | 第 5 項 |
| F5 | 目標分支（來源分支 → 目標分支） | 工作分支與受保護目標分支名稱 | 目標分支 | 第 3、4 項 |
| F6 | Base SHA | 合併前目標分支完整 SHA | — | 第 6 項 |
| F7 | Head SHA | PR 完整 Head SHA（40 碼） | —（SHA 一致性，第 7 點） | 第 6 項 |
| F8 | 候選 Merge Tree | 候選合併結果 Tree SHA | —（SHA 一致性，第 7 點） | 第 6 項 |
| F9 | 變更檔案清單 | 本次 PR 變更的檔案路徑與數量 | — | 第 6 項 |
| F10 | 有效範圍與有效期限 | 明寫有效範圍「僅適用本 PR」及有效期限「僅限本次合併有效，且 Head SHA 不變；Head SHA 變動即失效」 | 有效範圍；有效期限 | 第 3 項 |
| F11 | 合併前檢查項目與結果 | 逐項列出：Head SHA 與檔案清單一致、無衝突可合併、獨立覆核結果、敏感資料檢查、總部庫品保關卡正文（QUALITY_GATES.md）所定檢查結果（§8） | 合併前檢查項目 | 第 7、13 項 |
| F12 | 獨立覆核 | 覆核者、首行 `Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離` 與留言連結；未執行者記 NOT_RUN，不得補成 PASS | 合併前檢查項目（佐證） | 第 7 項 |
| F13 | 核准依據 | 合併權限來源：權責部門依新規範合併（§9），或董事長當次核准（董事長核准訊息來源、時間，及 `CHAIRMAN-APPROVED <完整 Head SHA>` 留言連結）；轉錄須標示轉錄身分 | — | 第 7 項 |
| F14 | 合併方式 | 標準雙父節點 `--merge`；禁用 Squash／Rebase／Force Push；保留工作分支；不部署（除非另有核准） | — | 第 9 項 |
| F15 | 合併後讀回（合併後補記） | 合併後遠端目標分支 Commit／Tree、雙親順序、工作分支保留確認；可另留「合併後讀回」留言 | — | 第 8 項 |

缺少任一必填欄位，或 F11～F13 任一項未通過、未取得時，不得合併。

## 5. 失效條件

1. **Head SHA 變動即失效**：留下紀錄後 PR Head 有任何新提交，該紀錄失效，須重新覆核並重留。
2. **只限該次合併**：一次合併一份紀錄；同一 PR 若需再次合併（例如重新開啟），須重新留存。
3. **不可沿用**：不得沿用到其他 PR、其他目標分支或其他倉庫。
4. **Base SHA 或候選 Merge Tree 變動**：須依 XK-DOC-0046 §1.1 重新驗收並核對授權。
5. **平台恢復支援**：平台可啟用原生保護時，停止沿用替代紀錄，啟用保護並重新驗收。
6. **例外期限**：沿用 XK-DOC-0046 §1.1 的補償期限與複核條件（一般例外核准後 30 日內且到期前複核，不得自動續期）。

## 6. 與 `CHAIRMAN-APPROVED <SHA>` 的關係

- `CHAIRMAN-APPROVED <完整 Head SHA>` 是董事長對精確版本的正式核准紀錄（XK-DOC-0046 §1.3）；替代紀錄是合併權責部門對合併前條件的驗收留痕。**兩者用途不同，替代紀錄不取代董事長核准。**
- 需要董事長核准的合併（`uat`、`release/uat`、`main`、`release/prod`），替代紀錄 F13 所引用的 `CHAIRMAN-APPROVED` SHA 必須與 F7 Head SHA、合併當下 PR Head 三者完全一致。
- 任一 SHA 不一致，或 Head 在核准後變動：核准與替代紀錄同時失效，須重新取得董事長對新 Head 的核准並重留紀錄。
- 執行者轉錄董事長核准時，須標示來源、時間與轉錄身分，不得冒稱董事長親自留言（XK-DOC-0046 §1.3）。
- 替代紀錄本身不構成 `COMPENSATING_CONTROL_PASS`、CI_PASS、L3／L4、客戶 UAT 或發布通過。

## 7. 對齊 XK-DOC-0046 §1.1 補償控制

本紀錄是 §1.1「每筆 PR 的 Base／Head／候選 Merge Tree、獨立覆核、授權」可稽核紀錄的標準格式，逐項對應如下（條文以 [XK-DOC-0046 §1.1](development-workflow.md#11-免費私有庫平台保護補償本次新方案-b) 原文為準，本檔不重寫）：

| §1.1 控制 | 替代紀錄對應欄位 |
| --- | --- |
| 第 2、3 項：方案限制、保存證據、範圍、責任人、期限、複核條件 | F2、F3、F5、F10 |
| 第 4、5 項：禁止直接 Push main／release/*，一律 PR 合併 | F4、F5 |
| 第 6 項：固定 Base SHA、Head SHA、候選 Merge Tree | F6、F7、F8、F9 |
| 第 7 項：合併前獨立覆核及管理授權確認 | F11、F12、F13 |
| 第 8 項：合併後遠端 SHA/Tree 讀回 | F15 |
| 第 9 項：禁止 Force Push、刪除歷史、移動 Tag | F14 |
| 第 10 項：依 XK-DOC-0068 保存必要證據 | 紀錄留在 PR 留言，隨 PR 保存 |
| 第 11 項：非預期變更立即停止合併及發布 | §5 失效條件 |
| 第 12 項：不得宣稱平台強制保護 | §1 定位 |
| 第 13 項：不降低產品安全、L0～L4、CI、發布驗收要求 | F11、§8 |

前後驗收都通過才成立 `COMPENSATING_CONTROL_PASS`；未執行、證據不足或任一不符不得先填 PASS。

## 8. 合併前檢查（總部庫品保關卡正文）

- 依 §3 第 4 點，XK 品保與資安部依總部庫品保關卡正文（QUALITY_GATES.md）執行必要檢查，並留下檢查結果；合併前驗收（F11）引用該檢查結果。
- 路徑：[06_engineering/QUALITY_GATES.md](QUALITY_GATES.md)（XK-DOC-0083 暫定，隨 `doc/doc-restructure-hq-20261216` PR 送審，待董事長核准）。company-brain-docs `05_DELIVERY_AND_QUALITY/QUALITY_GATES.md`（XK-DEL-003）之後只保留指向本庫正文的連結（另案處理）。
- 兩者關係：[06_engineering/QUALITY_GATES.md](QUALITY_GATES.md) 是品保關卡的正文；[11_templates/pre-merge-checklist.md](../11_templates/pre-merge-checklist.md)（[PR #114](https://github.com/xk2022/xplore-kaleidoscope/pull/114) 已合併）是每次合併前逐項填寫的執行表單，檢查項目依關卡正文。

## 9. 現行合併權限（董事長 2026-12-16 15:51《XK SYSTEM 分支合併權限規範》）

合併權限以 XK-DOC-0046 [任務、分支與合併](development-workflow.md) 所載新規範正文為準，正文見 [PR #116](https://github.com/xk2022/xplore-kaleidoscope/pull/116)（分支 `doc/company-docs-fix-20261216`）；[PR #116](https://github.com/xk2022/xplore-kaleidoscope/pull/116) 合併後以 `main` 版本為準。本檔不重抄全文。

摘要：新規範取代 12/12 合併權限；`dev`、`sit`、`uat` 合併權歸工程開發部，`release/*` 與 `main` 唯一歸總經理；品保與資安部無合併權；`uat`、`release/uat`、`main`、`release/prod` 既有董事長核准條件不變；原生保護未啟用前依 PR 替代紀錄執行，並定期核對帳號權限與制度一致。

> **引用狀態（2026-12-16 查核）：** [PR #116](https://github.com/xk2022/xplore-kaleidoscope/pull/116) head `436d49b` 已於 `development-workflow.md` [§2.1 XK SYSTEM 分支合併權限規範（董事長 2026-12-16 15:51 裁示）](https://github.com/xk2022/xplore-kaleidoscope/blob/436d49baf179ec6c01c6292fff956b1c549d0563/06_engineering/development-workflow.md#21-xk-system-分支合併權限規範董事長-2026-12-16-1551-裁示) 載入新規範正文，內容與上列摘要一致；#116 尚未合併，合併後以 `main` 版本為準。

**定期核對：** 依新規範，原生保護未啟用期間，須定期核對帳號權限與制度一致（帳號協作者／權限設定是否與合併權限規範相符），核對結果留存紀錄。

## 10. 可複製留言範本

```markdown
分支保護替代紀錄｜責任人：<授權合併者部門：XK 工程開發部（dev／sit／uat）／XK SYSTEM 總經理（release/*／main）>

1. 原因與平台限制證據：<owner/repo> 為私有倉庫，GitHub <方案> 無法啟用 <目標分支> 分支保護（<API 路徑> 回 HTTP 403：<訊息>；查詢時間 <YYYY-MM-DD HH:MM> Asia/Taipei），以本紀錄替代。
2. 適用 PR：#<編號>（<owner/repo>）；目標分支：<目標分支>（來源分支：<來源分支>）
   - Base SHA：<完整 Base SHA>
   - Head SHA：<完整 Head SHA>
   - 候選 Merge Tree：<完整 Tree SHA>
   - 變更檔案（<N> 檔）：<路徑清單>
3. 有效範圍：僅適用本 PR #<編號>，不得視為永久分支保護設定，也不得延伸至其他 PR、分支或倉庫。
   有效期限：僅限本次合併有效，且 Head SHA 不變；Head SHA 若再變動，本紀錄失效，須重新覆核並重留。
4. 合併前檢查項目：
   - [ ] Head SHA、Base SHA、候選 Merge Tree 與上列一致，檔案清單只有上列 <N> 檔
   - [ ] 無衝突、可合併
   - [ ] 獨立覆核：<Reviewer 首行與留言連結／NOT_RUN＋理由>
   - [ ] 無密碼、權杖、金鑰、連線字串等敏資
   - [ ] 品保與資安部依總部庫品保關卡正文（[QUALITY_GATES.md](QUALITY_GATES.md)）之檢查結果：<連結與結果>
5. 核准依據：<權責部門依 2026-12-16 15:51 合併權限規範合併（責任人須為目標分支的授權合併者）／董事長當次核准（uat、release/uat、main、release/prod）：CHAIRMAN-APPROVED <完整 Head SHA> 留言連結，來源與時間；轉錄須註明轉錄身分>。核准 SHA 須與第 2 點 Head SHA 一致。
6. 合併方式：標準雙父節點 --merge，禁用 Squash／Rebase／Force Push，保留工作分支；<部署說明>。
7. 合併後讀回：合併後另留遠端 Commit／Tree、雙親順序與分支保留確認。
```

## 11. 待董事長確認事項

1. ~~`dev`、`sit`、`release/dev`、`release/sit` 在無法啟用平台保護時，是否同樣必留替代紀錄~~：**已依 12/16 15:51 新規範定案**（`dev`、`sit`、`uat`、`release/*`、`main` 合併前皆留）。
2. `uat` 列入必留範圍，是否與 XK-DOC-0046 §1「dev/sit/uat 不強制平台保護」的表述需要同步註記。
3. 本檔文件編號 `XK-DOC-0081` 為依現有最大編號順延的暫定值，待確認。
4. ~~是否維持免費方案＋替代紀錄，或升級 GitHub 方案取得原生保護~~：**已裁示：暫不採用升級**（董事長 2026-12-16 15:43 裁示維持免費方案，不升級 Pro、不轉組織，繼續採人工替代紀錄）。見同 PR 評估報告 [GitHub 方案與分支保護評估](github-plan-branch-protection-assessment-2026-12-16.md)。
5. §3 第 3 點「release/dev、release/sit、release/uat 及更高層級分支」是否即指 release/prod 與 main（本檔 §3.1 暫如此解讀）。
6. ~~總部庫品保關卡正文（QUALITY_GATES.md）的路徑，以及與 PR #114 `11_templates/pre-merge-checklist.md` 的關係。~~ **已處理（2026-12-16）**：路徑為 [06_engineering/QUALITY_GATES.md](QUALITY_GATES.md)；檢查清單為其執行表單（見 §8）。

## 版本修訂紀錄

- v0.1（2026-12-16）：XK 系統架構部依董事長 2026-12-16 15:35 裁示起草；草稿候選，未生效。
- v0.1 修訂（2026-12-16）：補記董事長 2026-12-16 15:43 裁示（維持免費方案，人工替代紀錄為現行正式做法）；其餘待決項未動。
- v0.1 修訂（2026-12-16）：依董事長 2026-12-16 15:51《XK SYSTEM 分支合併權限規範》調整適用範圍（dev、sit、uat、release/*、main）、填寫人依分支區分、範本與 F1／F13；§9 改引用 PR #116 正文；§11 第 1 項標為已定案。
- v0.1 修訂（2026-12-16）：依董事長 2026-12-16 16:03「分支保護替代紀錄責任」逐字取代 §3，新增 §3.1 執行補充；§4 增列「對應 16:03 第 5 點必載」欄並調整 F1、F4、F5、F10、F11 名稱；§8 與範本改稱總部庫品保關卡正文（QUALITY_GATES.md）；§10 範本同步。
- v0.1 修訂（2026-12-16）：依董事長核定之整理方案第 2 題方案 B，§3 註、§8、§10 範本與 §11 第 6 項改指總部庫品保關卡正文 [06_engineering/QUALITY_GATES.md](QUALITY_GATES.md)；§3 逐字條文未改。
