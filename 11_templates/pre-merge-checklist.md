---
kind: template
title: 合併前檢查清單（分支保護替代）
status: 已生效
version: "0.1"
drafted_by: XK 品保與資安部
drafted_at: "2026-12-16"
governing_docs:
  - XK-DOC-0046（任務、分支與合併：標準雙親 --merge）
  - XK-DOC-0047（測試、交付與發布：頁尾與署名規範）
  - XK-DOC-0048（固定首層目錄結構）
  - XK-DEC-0009 R3（Reviewer 固定首行與 CHAIRMAN-APPROVED <SHA>）
  - XK-DEC-0011（PostgreSQL 17.x 與 DB TLS 標準）
  - DEC-2026-1211-04（外部 AI 開發工具使用權限）
  - 董事長 2026-12-16 15:51《XK SYSTEM 分支合併權限規範》（頁尾定案；testing-and-release.md 舊寫法由 PR #116 修正）
approved_on: "2026-12-16"
approval_evidence: "[PR #114 CHAIRMAN-APPROVED 763bd66](https://github.com/xk2022/xplore-kaleidoscope/pull/114#issuecomment-7763634190)"
---

# 合併前檢查清單（分支保護替代） v0.1

> **狀態：已生效**｜核准日：2026-12-16｜證據：[PR #114 CHAIRMAN-APPROVED 763bd66](https://github.com/xk2022/xplore-kaleidoscope/pull/114#issuecomment-7763634190)
> **指標**：品保 GATE 以 [QUALITY_GATES.md](../06_engineering/QUALITY_GATES.md) 為準；頁尾以 [testing-and-release.md](../06_engineering/testing-and-release.md) 為準，本檔不另定規則。

> **起草說明（歷史）**：本草稿由 XK 品保與資安部依董事長 2026-12-16 15:35 裁示、總經理派工草擬，**尚未生效**；本文件 PR 不由品保資安部合併。文件編號尚未指派（待確認文件編號）。生效前不得當作正式規範引用。

## 1. 目的

提供合併執行人（依目標分支為工程開發部或 XK SYSTEM 總經理）在合併受保護分支前逐項核對的固定清單，並作為 PR「分支保護替代紀錄」的勾選依據，使每次合併都有可追溯的硬證據（指令、exit code、SHA、連結）。

## 2. 背景與適用範圍

- **背景**：xk2022 私有倉庫在 GitHub 免費方案無法啟用分支保護（API 回 HTTP 403）。改以「本清單＋總經理於 PR 留下的『分支保護替代紀錄』」替代。參考範本：[PR #112 分支保護替代紀錄](https://github.com/xk2022/xplore-kaleidoscope/pull/112#issuecomment-7762151148)。
- **適用**：xk2022 各私有倉庫中，合併目標為受保護或需治理的分支之 PR，包含：
  - **文件 PR**：`doc/*` → `main`（B 級文件）。
  - **程式 PR**：`feat/*`、`fix/*` → `dev`，以及 `dev` → `release/dev` → `sit` → `release/sit` → `uat` → `release/uat` → `release/prod` 等晉升。
- **與替代紀錄的對接**：替代紀錄沿用 PR #112 的六段格式（原因、適用範圍、期限、合併前驗收、核准依據、合併方式）；其中第 4 段「合併前驗收」直接引用本清單編號（C-01～C-21），並附 Head SHA。Head 若在紀錄後變動，紀錄與清單結果同時失效，須重做。
- **不適用**：部署、對外發布本身（另依 XK-DOC-0047）；本清單通過不等於核准部署。

## 3. 角色與權限

依董事長 2026-12-16 15:51 發布《XK SYSTEM 分支合併權限規範》：

| 角色 | 職責 | 合併權 |
| :-- | :-- | :-- |
| 董事長 | 核准 `uat`、`release/uat`、`main`、`release/prod` 的合併（`CHAIRMAN-APPROVED <SHA>`，條件不變）；核准中高風險例外；拍板本清單待決事項 | 有 |
| XK SYSTEM 總經理 | `release/dev`、`release/sit`、`release/uat`、`release/prod`、`main` 的唯一合併權；於 PR 留「分支保護替代紀錄」 | 僅左列分支 |
| 工程開發部 | `dev`、`sit`、`uat` 的合併權；GATE 1 自測與證據；修正缺陷 | 僅 `dev`、`sit`、`uat` |
| XK 品保與資安部 | 獨立 GATE 2（標的固定 `release/dev`）、敏資掃描、SCA；只回報，不留 PR 留言 | **無** |

### 3.1 合併執行人對照表（依目標分支）

| 目標分支（PR base） | 合併執行人 | 是否需董事長核准（`CHAIRMAN-APPROVED <SHA>`） |
| :-- | :-- | :-- |
| `dev` | 工程開發部 | 否 |
| `sit` | 工程開發部 | 否 |
| `uat` | 工程開發部 | 是 |
| `release/dev` | XK SYSTEM 總經理 | 否 |
| `release/sit` | XK SYSTEM 總經理 | 否 |
| `release/uat` | XK SYSTEM 總經理 | 是 |
| `release/prod` | XK SYSTEM 總經理 | 是 |
| `main`（含 `doc/*` 文件 PR） | XK SYSTEM 總經理 | 是（文件 PR 形式見第 7 節第 2 項） |

- 合併一律採標準 Merge Commit；禁止 Squash、Rebase、force-push。
- 合併執行人須與上表一致；由非該分支合併權人執行者，C-19 判 FAIL。

- 需董事長核准的事項標「【待董事長核准後執行】」；他人轉述、轉錄或代留言不等於董事長核准，除非另有董事長明定的轉錄程序與可追溯來源。

## 4. 使用方式

1. 複製本清單到本次合併的檢查紀錄（或由替代紀錄引用），填入 PR、base、head 分支。
2. 依 PR 類型只看對應欄（文件 PR／程式 PR）；不適用填 `N/A` 並寫原因。
3. 每項填「證據」：實際執行的指令與 exit code、日誌或報告路徑、PR 留言連結、SHA。**未實際執行不得填 PASS**（XK-DOC-0047 測試狀態誠實原則）。
4. 任一「必查」項為 FAIL 或 UNKNOWN → 不得合併，退回 REWORK。
5. 合併前再以 `git ls-remote` 讀回 Head；與審查時 SHA 不同即全部重做。

## 5. 檢查清單

- PR：`#<編號>`　base：`<分支>`　head：`<分支>`　類型：文件 PR／程式 PR
- 合併執行人（依第 3.1 節對照表）：工程開發部／XK SYSTEM 總經理
- 審查時 Head SHA：`<40 碼>`　合併前 Head SHA：`<40 碼>`

| 編號 | 檢查項 | 文件 PR 適用 | 程式 PR 適用 | 證據（指令／exit code／連結） | 結果（PASS/FAIL/N/A） |
| :-- | :-- | :-- | :-- | :-- | :-- |
| C-01 | 遠端 Head SHA 讀回 | 必查 | 必查 | `timeout 60 git ls-remote origin refs/heads/<head分支> refs/heads/<base分支>`；exit code | |
| C-02 | Head SHA 與 PR 檔案清單一致；審查時 SHA＝合併時 SHA | 必查 | 必查 | `timeout 60 gh pr view <n> --json headRefOid,baseRefName,files,state`；比對 C-01 的 SHA；列出檔案清單 | |
| C-03 | PR 範圍正確：無夾帶程式、Workflow、建置產物、客戶資料（文件 PR）；無超出派工範圍的檔案 | 必查 | 必查 | 同 C-02 的 `files`；`git diff --stat <base>...<head>` | |
| C-04 | 無衝突、可合併 | 必查 | 必查 | `timeout 60 gh pr view <n> --json mergeable,mergeStateStatus`（須 `MERGEABLE`，UNKNOWN 不算 PASS）；`git fetch origin` 後 `git merge-tree --write-tree origin/<base> origin/<head>`，exit code 0 且無 conflict 輸出 | |
| C-05 | GATE 1：工程自測（全量測試） | N/A 或簡化（文件覆核） | 必查 | `mvn clean verify` exit code 與測試數；前端 `lint／typecheck／test／build` exit code；日誌路徑 | |
| C-06 | GATE 2：品保資安部獨立審查，標的固定 `release/dev` | 待拍板（見第 7 節第 1 項） | 必查（GATE 2 標的為 `release/dev`；其他晉升分支依前一級已驗收 SHA） | GATE 2 報告路徑；R3 兩則首行：`Reviewer: QA｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`、`Reviewer: SECURITY｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`（XK-DEC-0009 R3、XK-DOC-0046 §1.3）；首行 SHA 須等於 C-01 | |
| C-07 | 敏資掃描：增量（含 merge commit）、HEAD 目錄，必要時全史 | 必查 | 必查 | `gitleaks git --log-opts="<base>..<head>" --redact`、`gitleaks git --log-opts="--merges <base>..<head>" --redact`、`gitleaks dir <HEAD 目錄> --redact`、`gitleaks git --redact`（全史）；各 exit code 與命中數；涵蓋憑證、帳密、JWT Secret、銀行帳號、統編、客戶個資、客戶專案資料 | |
| C-08 | SCA：相依套件漏洞 | N/A（無 lockfile／相依時） | 必查 | OSV 掃 SBOM 與 lockfile（`osv-scanner`）、`npm audit`；未核准 HIGH／CRITICAL＝0；已核准例外列出例外編號 | |
| C-09 | Spring Boot 4.2.x | N/A | 必查 | `rg -n 'spring-boot' pom.xml` 或 BOM 版本；輸出行號 | |
| C-10 | PostgreSQL 17.x（XK-DEC-0011） | N/A | 必查 | compose／Testcontainers 映像版本（如 `postgres:17.x`）；輸出行號 | |
| C-11 | DB TLS：`sslmode=verify-full` 且 `channelBinding=require`（XK-DEC-0011） | N/A | 必查 | 連線設定行號；TLS 測試（含錯誤主機名、無效憑證、通道綁定失敗拒絕案例）結果 | |
| C-12 | 頁尾「Website design by XK SYSTEM」並連到 `https://www.xplorekaleidoscope.com/`；所有系統適用（含後台）。董事長 2026-12-16 15:51 定案；testing-and-release.md（XK-DOC-0047）舊寫法由 PR #116 修正 | N/A | 必查（所有系統，含後台） | 頁尾原始碼行號；建置產物或畫面中的文字與 `href` | |
| C-13 | Flyway 既有 migration 零修改 | N/A | 必查 | `git diff --name-status <base>...<head> -- '**/db/migration/'`；既有版本檔不得為 M／D／R | |
| C-14 | XK-DOC-0048 固定首層目錄結構（依專案類型適用表） | N/A | 必查 | `git ls-tree --name-only <head>` 輸出 | |
| C-15 | 無未經授權的外部 AI 開發工具痕跡（DEC-2026-1211-04） | 必查 | 必查 | 關鍵字搜尋命中數與行號 | |
| C-16 | 無「禄」字（董事長姓名「祿」不得誤寫） | 必查 | 必查 | `git grep -n '禄' <head>` 命中數 0 | |
| C-17 | `CHAIRMAN-APPROVED <SHA>`：目標為 `uat`、`release/uat`、`main`、`release/prod` 時必查 | 待拍板（見第 7 節第 2 項） | 必查（上列目標分支） | 董事長核准紀錄連結；綁定 SHA＝C-01 合併 SHA；他人轉述不算核准 | |
| C-18 | 未關閉例外與風險接受 | 必查 | 必查 | 未關閉例外編號清單；中高風險例外須附董事長核准紀錄，品保資安部不得自行核准 | |
| C-19 | 合併執行人與合併方式：合併執行人須符合第 3.1 節對照表；合併方式為標準雙親 Merge Commit（`--merge`／`git merge --no-ff`），保留分支，禁止 Squash、Rebase（XK-DOC-0046） | 必查 | 必查 | 合併指令或 `gh pr merge --merge`；倉庫設定讀回 `timeout 30 gh api repos/<owner>/<repo> --jq '{allow_squash_merge,allow_rebase_merge,allow_merge_commit,delete_branch_on_merge}'`；合併執行人及合併帳號／角色紀錄 | |
| C-20 | 禁止 force-push／改寫歷史：審查到合併期間，目標分支（base）與 PR 分支（head）都不得被 force-push 或改寫歷史 | 必查 | 必查 | 審查時記錄兩分支 SHA；合併前 `timeout 60 git ls-remote origin refs/heads/<base分支> refs/heads/<head分支>`；分別執行 `git merge-base --is-ancestor <審查時 base SHA> <合併前 base SHA>` 與 `git merge-base --is-ancestor <審查時 head SHA> <合併前 head SHA>`，exit code 皆須為 0（快轉祖先）；有權限時另查 `timeout 30 gh api "repos/<owner>/<repo>/activity"` 或倉庫 events，確認期間無 force_push；任一 exit code 非 0 或發現 force-push → FAIL，全部重審 | |
| C-21 | 合併後驗證：雙父節點、來源 Head 可達、`release/dev` 與 `dev` tree 一致（適用時）、分支仍存在 | 必查 | 必查 | `git rev-list --parents -n1 <merge SHA>`（須 3 個 SHA）；`git merge-base --is-ancestor <head> <merge SHA>`；`git rev-parse <merge SHA>^{tree}` 比對；`git ls-remote origin refs/heads/<head分支>` | |

## 6. 可複製：PR「分支保護替代紀錄」簡版勾選區塊

```markdown
GM-REVIEW｜分支保護替代紀錄（XK SYSTEM 總經理）

1. 原因：<repo> 為私有倉庫，GitHub 免費方案無法啟用分支保護，以本紀錄替代；依據：合併前檢查清單 11_templates/pre-merge-checklist.md（版本／狀態：<填寫>）。
2. 適用範圍：僅限本 PR #<n>（<head> → <base>），合併執行人：<工程開發部／XK SYSTEM 總經理>（依清單第 3.1 節），head `<40 碼 SHA>`，檔案清單：<列出>。
3. 期限：僅本次合併有效；head 若再變動，本紀錄失效，須重新覆核。
4. 合併前驗收（依清單編號）：
   - [ ] C-01／C-02 head SHA 與檔案清單一致，審查時 SHA＝合併時 SHA
   - [ ] C-04 無衝突、可合併（mergeable＝MERGEABLE，merge-tree 零衝突）
   - [ ] C-05 GATE 1：<PASS/N/A>
   - [ ] C-06 GATE 2：Reviewer: QA｜<Head SHA>｜<PASS/FAIL>｜GATE2 隔離；Reviewer: SECURITY｜<Head SHA>｜<PASS/FAIL>｜GATE2 隔離（文件 PR：<適用/N/A>）
   - [ ] C-07 gitleaks 敏資掃描 0 命中
   - [ ] C-08 SCA 未核准 HIGH／CRITICAL＝0（例外編號：<無/列出>）
   - [ ] C-09～C-16 規範對齊（Spring Boot 4.2.x、PostgreSQL 17.x、DB TLS verify-full＋channelBinding=require、頁尾、Flyway 零修改、XK-DOC-0048 目錄、無未授權工具痕跡、無「禄」字）（文件 PR：僅 C-15／C-16）
   - [ ] C-17 CHAIRMAN-APPROVED <SHA>（需董事長核准的分支必填；SHA＝合併 SHA）
   - [ ] C-18 未關閉例外：<無/列出>
   - [ ] C-20 審查到合併期間 base 與 head 無 force-push／改寫歷史（merge-base --is-ancestor exit code 0）
5. 核准依據：<董事長核准紀錄連結或總經理決議依據>。
6. 合併方式：C-19 合併執行人：<工程開發部／XK SYSTEM 總經理>；標準雙父節點 --merge，禁用 Squash、Rebase、force-push，保留分支；合併後執行 C-21 驗證雙父。
```

## 7. 待董事長拍板

以下項目本草稿不自行裁決，僅列出供董事長決定：

1. **文件 PR 是否可免 GATE 2**：文件 PR 是否改以「獨立文件覆核」替代 GATE 2，或仍須品保資安部 GATE 2。
2. **`main` 文件 PR 是否也要 `CHAIRMAN-APPROVED <SHA>`**：`main` 屬需董事長核准分支；現行 B 級文件合併的核准形式（對話指示、轉錄或 SHA 綁定紀錄）是否統一。
3. **gitleaks 是否每次掃全史**：或僅在首次、疑慮或定期時掃全史。
4. **合併後是否需品保資安部覆核雙父**（C-21），或由總經理自行驗證並留紀錄。
5. **本清單的文件編號與生效方式**：是否指派 XK-DOC 編號、是否需董事長核准後生效。
6. **系統架構部分支治理規範的引用關係**：以其定稿為準，本清單是否作為其附件。
