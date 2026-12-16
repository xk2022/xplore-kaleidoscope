---
id: XK-DEC-0009
kind: decision
title: GitHub 與分支治理修訂（R1–R7、R9–R10、延伸確認 1–2）
status: confirmed
version: "1.0"
source: "董事長 2026-12-11 逐題拍板（R1–R5、R6、R7、R9、R10、延伸確認 1–2）；2026-12-11 22:05 追認 company-brain-docs ad6dfa6／0c486cf／ace7d98 共 3 筆；20_memory DEC-2026-1211-06 討論過程"
publication_status: effective
recorded_at: "2026-12-11T21:00:00+08:00"
effective_when: "doc/XS-62-git-governance-fixes PR 取得董事長 CHAIRMAN-APPROVED <SHA> 並以 --merge 實際合併 main、完成遠端讀回；以真實 merged_at（Asia/Taipei）記錄"
related: [XK-DEC-0005, XK-DEC-0006, XK-DEC-0007, XK-DEC-0008, XK-DOC-0046, XK-DOC-0048, XK-DOC-0049, XK-DOC-0056, XK-DOC-0042, XK-DOC-0071, XK-DOC-0017, XK-DOC-0023]
---

# XK-DEC-0009｜GitHub 與分支治理修訂

> **生效狀態：已生效**｜董事長 2026-12-11 拍板 R1–R7、R9–R10；[PR #52](https://github.com/xk2022/xplore-kaleidoscope/pull/52) 已於 2026-12-11 23:05（台北）以標準雙親合併 commit `80a68f6` 合入 main。原 `publication_status: candidate` 為起草時狀態。


董事長陳祿元於 2026-12-11 20:30（Asia/Taipei）前後，針對「雙庫 GitHub 與分支規範實務盤點與調整提案」逐題拍板。**R8（補償控制 [XK-DEC-0005](2026-12-06.md) 2027-01-05 到期複核）董事長本輪跳過，本決議及同 PR 不改動 XK-DEC-0005 與 [XK-DOC-0046](../06_engineering/development-workflow.md) §1.1 補償控制條文。** 日常討論過程記於 `20_memory`（[DEC-2026-1211-06](../20_memory/01_COMPANY/decisions/2026-12-11-github-governance-r1-r10.md)），依 R10「兩邊並記」，定案後以本檔經 PR 寫入。**本決議於上列 PR 取得董事長核准並實際合併讀回前，維持現行 v1.11 版文件，不視為已生效。**

## 一、決議與落點

| 題號 | 決議 | 落點 |
| :-- | :-- | :-- |
| R1 | 三級寫入矩陣：A 級 `20_memory/**` 授權直推 `main`；B 級 `confirmed` 規範與 `company-brain-docs` 一律 `doc/*` PR；C 級程式倉 PR 進 `dev`；追認 2026-12-11 當日 9 筆 B 級直推（`xplore-kaleidoscope` 2 筆＋`company-brain-docs` 7 筆，見第二節） | [XK-DOC-0046 v1.12 §1.2](../06_engineering/development-workflow.md) |
| R2 | Stage 3 順序：① 先開專案倉 → ② 技術規格（PRD／架構／API／DB）移入專案倉 `docs/`（總部庫留索引、不雙頭維護；商務報價、毛利核算、合約與審批單留總部庫）→ ③ 工程師對著真實 repo 拆卡 | XK-DOC-0046 §1.6；XK-DOC-0056 v1.7 |
| R3 | 單帳號 `xk2022` 覆核＝固定首行 PR COMMENT `Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離`，不以 GitHub Approved 為依據；董事長核准留 `CHAIRMAN-APPROVED <SHA>` | XK-DOC-0046 §1.3 |
| R4 | 骨架階段 `.github/workflows/` 選配（網頁或建倉範本建立），不為 CLI Token 補開 `workflow` scope；真正 CI 僅經授權後由 `ci/*` 加入 | XK-DOC-0046 §1.5；[XK-DOC-0048 v1.3](../06_engineering/website-project-readme-template.md)；[XK-DOC-0042 v1.3](../06_engineering/app-development-standard.md) |
| R5 | XK-DOC-0048 新增專案類型目錄適用表：APP／SHOP 八項必備；LP／CORP／BRAND 可於 README 標 N/A；共用庫依 [XK-DOC-0071](../06_engineering/shared-module-development-standard.md)；純文件倉不適用 | XK-DOC-0048 §2.1 |
| R6 | `DEC-2026-1211-05` 補明：單一功能小修補可單 PR；hotfix 與 doc 走原路徑；PR #1／#9 不自動建 CI 或部署；`05_APPROVALS` 僅於階段驗收／核准點寫入 | 本決議第三節 DEC-05 列；20_memory 原檔補註 |
| R7 | 三座核心倉免費關閉 `allow_squash_merge`、`allow_rebase_merge`（保留 `allow_merge_commit=true`、`delete_branch_on_merge=false`） | 平台設定，已於 2026-12-11 執行並以 API 回讀：`xplore-kaleidoscope`、`company-brain-docs`、`xk-corp-yongsheng-cnc` 皆符合 |
| R8 | **跳過，不修改** | — |
| R9 | 分支統一 `<type>/<XS或XKS編號>-<slug>`；Commit 統一 Conventional Commits；XK-DOC-0046 補專案類型分支對照表與新倉初始化 1 次直推例外；[XK-DOC-0049 v1.1](../06_engineering/website-repository-naming.md) 補共用／範本／文件倉類別 | XK-DOC-0046 §1、§1.2、§1.4；XK-DOC-0049 §12 |
| R10 | 重大裁示兩邊並記：`20_memory` 留日常討論過程，定案後經 PR 寫入 `10_decisions/` 編號 `XK-DEC-NNNN` | XK-DOC-0046 §1.7；本決議 |
| 延伸 1 | Little Me 新案（`XKS-2026-0002`）專案倉沿用既有 `xk-shop-little-me` | 20_memory Little Me Stage 3A 專案倉註記；XK-DOC-0049 §12 |
| 延伸 2 | CORP／LP／BRAND 採精簡版（`main` + `dev` + `feat/*`）；APP／SHOP／SAAS 採完整八分支 | XK-DOC-0046 §1.4 |

## 二、R1 追認：2026-12-11 當日 9 筆 B 級直推

| 倉庫 | Commit | 內容 |
| :-- | :-- | :-- |
| xplore-kaleidoscope | `a27bc1d` | 強制 DEVELOPER_AGENT 交底（DEC-2026-1211-01；`11_templates/codex-task.md`） |
| xplore-kaleidoscope | `208c61d` | DEC-2026-1211-04 DEVELOPER 專屬 Codex（`11_templates/codex-task.md` v1.6） |
| company-brain-docs | `1bc6046` | 核心 ER 藍圖連結加註 |
| company-brain-docs | `6f5628a` | `04_APPROVALS` → `05_APPROVALS` 路徑引用更新 |
| company-brain-docs | `3a4bc76` | DEC-2026-1211-04 Codex 專屬授權與 GM 轉覆核 |
| company-brain-docs | `175d2c2` | 引用 DEC-2026-1211-05 多 PR SOP |
| company-brain-docs | `ad6dfa6` | 全庫重構為 v2.0.0 C-Type CEO＆模組化技能 OS（15:56） |
| company-brain-docs | `0c486cf` | 補齊 7 部門手冊與 15 項模組化微技能（16:47） |
| company-brain-docs | `ace7d98` | `PROJECT_BRIEF_AND_PRD.md` 範本加 Mermaid 網站地圖與轉換流程藍圖（17:03） |

追認僅就已發生之直推補核准，不追溯改寫歷史；自 XK-DOC-0046 v1.12 生效後 B 級不再有直推例外。另經幕僚以 `git log --first-parent` 對當日全部單親 commit 逐筆盤點，`company-brain-docs` 尚有 `ad6dfa6`、`0c486cf`、`ace7d98` 三筆單親直推；**董事長已於 2026-12-11 22:05（Asia/Taipei）裁示一併追認**，故當日追認範圍共 9 筆（`xplore-kaleidoscope` 2 筆＋`company-brain-docs` 7 筆）；追認僅補核准、不改寫歷史，並須經獨立 QA／SECURITY 覆核（XK-DOC-0046 §1.3）後送董事長核准合併。

## 三、DEC-2026-1211-01～05 索引與轉正（兩邊並記）

下列 20_memory 裁示經董事長於 2026-12-11 核准，自本決議生效起，其**現行要旨**同步轉正於 `10_decisions`；20_memory 原檔保留討論／執行紀錄，條文衝突時以 `confirmed` 文件（含本檔）為準。

| 20_memory 編號 | 要旨（現行） | 原檔 | 與本輪修訂關係 |
| :-- | :-- | :-- | :-- |
| `DEC-2026-1211-01` | Stage 3 以上程式開發派工必經 `DEVELOPER_AGENT` 交底；禁止 GM 略過；交底包須明載目錄結構、`--merge`、Plan B、獨立 QA | [dev-dispatch-governance](../20_memory/01_COMPANY/decisions/2026-12-11-dev-dispatch-governance.md) | 「八項首層目錄」改依 XK-DOC-0048 §2.1 適用表（R4／R5），原檔已補註 |
| `DEC-2026-1211-02` | Little Me 三骨架倉通用化回填成本由公司吸收、認列研發資產，不轉嫁客戶、不調降報價 | [shared-skeleton-rd-capitalization](../20_memory/01_COMPANY/decisions/2026-12-11-shared-skeleton-rd-capitalization.md) | 不變（專案商務決議，細節留 20_memory） |
| `DEC-2026-1211-03` | Little Me 董事長監督費採工作日計價，取代月費檔與週費草案 | [chairman-supervision-daily-rate](../20_memory/01_COMPANY/decisions/2026-12-11-chairman-supervision-daily-rate.md) | 不變（金額與核算口徑僅留 20_memory，嚴禁對外） |
| `DEC-2026-1211-04` | Codex（`gpt-relay`）使用權限專屬授權 `DEVELOPER`／`DEVELOPER_AGENT`；GM 改為覆核；其餘法典員工與獵頭專員禁用 | [developer-codex-direct-authority](../20_memory/01_COMPANY/decisions/2026-12-11-developer-codex-direct-authority.md) | 不變；追認其直推（第二節） |
| `DEC-2026-1211-05` | 多 PR 階段性開發拆卡原則（9 張功能邊界標準卡＋`20_memory` 五點連動）為全公司標準 SOP | [multi-pr-staged-sop](../20_memory/01_COMPANY/decisions/2026-12-11-multi-pr-staged-sop.md) | 補 R6 邊界與 R2 順序：單一功能小修補可單 PR；hotfix／doc 走原路徑；PR #1／#9 不自動建 CI 或部署；`05_APPROVALS` 僅階段驗收／核准點寫入；Stage 3 依 1→2→3 |

## 四、生效與核准流程

1. 本決議與關聯 B 級文件（XK-DOC-0046 v1.12、0048 v1.3、0049 v1.1、0056 v1.7、0042 v1.3、0008 v1.11、0017 v1.7、[XK-DOC-0012](README.md) v1.6、[XK-DOC-0018](../CHANGELOG.md)）以 `doc/XS-62-git-governance-fixes` PR 進 `main`。
2. 獨立覆核依 XK-DOC-0046 §1.3 以固定首行 PR COMMENT 記錄；董事長核准留 `CHAIRMAN-APPROVED <SHA>`；以 `--merge` 合併；AI 不得自行合併。
3. `company-brain-docs` 同名分支 PR 同步條文，兩庫零矛盾；兩 PR 皆合併並讀回後，本決議才生效。

## 五、邊界與紅線

- 零憑證、零個資、零華威／遠雄資料（XK-DOC-0023 方案 B）；`20_memory/02_TASKS/legacy/` 未修改。
- 不改動 `XK-DEC-0005`、補償控制（XK-DOC-0046 §1.1）及 R8 相關條文。
- 不追溯改名既有分支或倉庫、不改寫 Git 歷史。
