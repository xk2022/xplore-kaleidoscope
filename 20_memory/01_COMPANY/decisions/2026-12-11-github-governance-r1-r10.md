# 2026-12-11 GitHub 與分支治理修訂討論過程與拍板紀錄（R1–R7、R9–R10、延伸確認 1–2）

- **決議編號**：`DEC-2026-1211-06`（日常討論過程；定案後之正式決議為 `XK-DEC-0009`，經 `doc/XS-62-git-governance-fixes` PR 寫入 `10_decisions/`——依 R10 兩邊並記）
- **日期**：2026-12-11（Asia/Taipei，20:30 前後）
- **裁示者**：董事長 陳祿元（逐題拍板；R10 為董事長自訂裁示）
- **執行與維護**：XK SYSTEM 總經理（策衡 Marcus｜XK SYSTEM 總經理）幕僚（治理文書，工單 `XS-62`）
- **狀態**：`EFFECTIVE`（董事長 2026-12-11 23:03 對話核准合併；`xplore-kaleidoscope` PR #52 於 23:05 以 `--merge` 合併為 `80a68f6`，`company-brain-docs` PR #17 於 23:05 以 `--merge` 合併為 `986cdeb`；`XK-DEC-0009` 已生效）
- **關聯文件**：Canvas「XK SYSTEM GitHub 與分支規範實務盤點與調整提案（2026-12-11）」、`DEC-2026-1211-01`～`05`
- **明確不處理**：**R8**（補償控制 `XK-DEC-0005` 2027-01-05 到期複核）董事長本輪跳過／暫緩，本案不改動 `XK-DEC-0005` 或任何補償控制條文。

---

## 一、 討論過程摘要

1. GM 幕僚盤點雙庫（`xplore-kaleidoscope`、`company-brain-docs`）實務與條文，提出 10 項矛盾／放寬建議（R1–R10）與 2 題延伸確認，經 Canvas 提案。
2. 董事長先確認 Stage 3 順序「1 → 2 → 3 比現況更好」，並建議第 2 步「分流搬移、不直接全刪」（技術規格移入專案倉 `docs/`；報價、毛利、合約留總部庫防商業機密外流進開發倉）。
3. 第一批（R1–R5）全數「照建議」；第二批（R6、R7、R9、延伸確認 1–2）「照建議／沿用既有」；R8 跳過；R10 由董事長自訂為「重大裁示兩邊並記」。

## 二、 拍板結果

| 題號 | 拍板內容 |
| :-- | :-- |
| R1 | 三級寫入矩陣：A 級 `20_memory/**` 授權直推；B 級 `confirmed` 規範與 `company-brain-docs` 一律 `doc/*` PR；C 級程式倉 PR 進 `dev`；補追認今日 B 級直推（原核定 6 筆；22:05 董事長一併追認另 3 筆，合計 9 筆） |
| R2 | Stage 3 順序改為 1) 先開專案倉 → 2) 技術規格（PRD／架構／API／DB）移入專案倉 `docs/`（總部庫留索引），商務報價、毛利核算、合約與審批單留總部庫 → 3) 工程師對著真實 repo 拆卡 |
| R3 | 單帳號（`xk2022`）覆核＝固定首行 PR COMMENT：`Reviewer: ROLE｜Head SHA｜PASS/FAIL｜GATE2 隔離`，不以 GitHub Approved 為依據；董事長核准留 `CHAIRMAN-APPROVED <SHA>` |
| R4 | 骨架階段 `.github/workflows/` 選配（網頁或建倉範本建立），不補開 CLI `workflow` scope；真正 CI 經授權後由 `ci/*` 加入 |
| R5 | `XK-DOC-0048` 新增專案類型目錄適用表：APP／SHOP 八項必備；LP／CORP／BRAND README 可標 N/A；共用庫依 `XK-DOC-0071`；純文件倉不適用 |
| R6 | `DEC-2026-1211-05` 補明邊界：單一功能小修補可單 PR；hotfix 與 doc 走原路徑；PR #1／#9 不自動建 CI 或部署；`05_APPROVALS` 僅階段驗收／核准點寫入 |
| R7 | 三座核心倉免費關閉 `allow_squash_merge`／`allow_rebase_merge`（保留 `allow_merge_commit=true`、`delete_branch_on_merge=false`）——**已執行並回讀** |
| R8 | 董事長跳過，**不改動** |
| R9 | 分支 `<type>/<XS或XKS編號>-<slug>`；Commit 採 Conventional Commits；`XK-DOC-0046` 補專案類型分支對照表＋新倉初始化 1 次直推例外；`XK-DOC-0049` 補共用／範本／文件倉類別 |
| R10 | 重大裁示兩邊並記：`20_memory` 留日常討論過程，定案後經 PR 寫入 `10_decisions/XK-DEC-NNNN` |
| 延伸 1 | ~~Little Me 新案（`XKS-2026-0002`）沿用既有 `xk-shop-little-me`~~ **【2026-12-11 22:27 已被取代】**董事長改裁示（D3／D4）：為 Little Me 新建單倉 [`xk2022/xk-app-littleme`](https://github.com/xk2022/xk-app-littleme)（建倉即套 R7；`main`／`dev` 初始化於 `7998fa0`），舊兩倉 `xk-shop-little-me`、`xk-app-little-me` 保留不動僅作參考值、零資料移轉 |
| 延伸 2 | CORP／LP／BRAND 採精簡版（`main` + `dev` + `feat/*`）；APP／SHOP／SAAS 採完整八分支 |

## 三、 R1 追認清單（2026-12-11 當日 B 級直推，共 9 筆）

| 倉庫 | Commit | 內容 |
| :-- | :-- | :-- |
| xplore-kaleidoscope | `a27bc1d` | 強制 DEVELOPER_AGENT 交底（DEC-2026-1211-01，改 `11_templates/codex-task.md`） |
| xplore-kaleidoscope | `208c61d` | DEC-2026-1211-04 DEVELOPER 專屬 Codex（`11_templates/codex-task.md` v1.6） |
| company-brain-docs | `1bc6046` | ORG_AND_RACI／system_and_db_arch 加註核心 ER 藍圖連結 |
| company-brain-docs | `6f5628a` | `04_APPROVALS` → `05_APPROVALS` 路徑引用更新 |
| company-brain-docs | `3a4bc76` | DEC-2026-1211-04 DEVELOPER 專屬 Codex、GM 轉覆核 |
| company-brain-docs | `175d2c2` | 引用 DEC-2026-1211-05 多 PR SOP |
| company-brain-docs | `ad6dfa6` | 全庫重構為 v2.0.0 C-Type CEO＆模組化技能 OS（15:56；22:05 追加追認） |
| company-brain-docs | `0c486cf` | 補齊 7 部門手冊與 15 項模組化微技能（16:47；22:05 追加追認） |
| company-brain-docs | `ace7d98` | `PROJECT_BRIEF_AND_PRD.md` 範本加 Mermaid 網站地圖與轉換流程藍圖（17:03；22:05 追加追認） |

> **幕僚盤點註記**（以 `git log --first-parent` 對 2026-12-11 全日單親 commit 逐筆核對）：另有 company-brain-docs `ace7d98`（PRD 範本加 Mermaid）、`0c486cf`（7 部門手冊與 15 微技能）、`ad6dfa6`（v2.0 重構）三筆當日單親直推 `main`，不在上列 6 筆內；董事長已於 2026-12-11 22:05（Asia/Taipei）裁示**一併追認**，故當日追認範圍共 **9 筆**（`xplore-kaleidoscope` 2 筆＋`company-brain-docs` 7 筆），已寫入 `XK-DEC-0009` 第二節與 `company-brain-docs` `00_CHARTER/DOCUMENT_GOVERNANCE.md`。

## 四、 兩邊並記對照

| 20_memory（日常討論／執行紀錄） | 10_decisions（正式決議，經 PR） |
| :-- | :-- |
| `DEC-2026-1211-01`～`05`、本檔 `DEC-2026-1211-06` | `XK-DEC-0009`（索引並轉正 01～06 之現行條文要旨） |

> 本檔不含憑證、個資或華威／遠雄資料；`02_TASKS/legacy/` 未修改。

## 五、 合併生效紀錄（2026-12-11 23:03 董事長核准）

- 董事長於 2026-12-11 23:03（Asia/Taipei）對話回覆「合併」，核准雙庫治理 PR。
- `xplore-kaleidoscope` [PR #52](https://github.com/xk2022/xplore-kaleidoscope/pull/52)：Head `e8c30bdd0c8042a0970998ffbd616f010698a9a2`；R3 核准留言 `CHAIRMAN-APPROVED e8c30bdd0c8042a0970998ffbd616f010698a9a2`；23:05 以標準 `--merge` 合併，merge commit `80a68f60ecdb5c2a1a0ea249357c5e695458e8fb`（雙親 `ef6739b`、`e8c30bd`）；`10_decisions/2026-12-11-git-governance-fixes.md`（`XK-DEC-0009`）已於 `main` 生效。
- `company-brain-docs` [PR #17](https://github.com/xk2022/company-brain-docs/pull/17)：Head `28ee09d1dcde7a3d981aab069b90cb310a5bd0a7`；R3 核准留言 `CHAIRMAN-APPROVED 28ee09d1dcde7a3d981aab069b90cb310a5bd0a7`；23:05 以標準 `--merge` 合併，merge commit `986cdeba5a1da4cbfff7ddeff8061928ca30cb15`（雙親 `175d2c2`、`28ee09d`）；`00_CHARTER/DOCUMENT_GOVERNANCE.md`（含 9 筆追認）已於 `main` 生效。
- 兩庫工作分支 `doc/XS-62-git-governance-fixes` 均保留未刪除；未使用 Squash／Rebase。
