---
id: XK-DOC-0076
kind: document
title: L1 公司底座首批開倉前置作業規格包
status: 已生效
version: "1.1"
source: "XK 系統架構部（兼首席軟體架構師）2026-12-13 撰寫；依據 XK-DOC-0075（main@8659e4c）、董事長 P1–P5 定案與 t701s2985 方案 A 核准，並落實品保與資安部 SEC-MED-1／QA-MED-1／LOW-1～7 修補"
decision:
  - XK-DEC-0012
  - XK-DEC-0011
related:
  - XK-DOC-0075
  - XK-DOC-0074
  - XK-DOC-0071
  - XK-DOC-0048
  - XK-DOC-0046
  - XK-DOC-0023
recorded_at: "2026-12-13T22:15:00+08:00"
visibility: internal
indexable: true
approved_on: "2026-12-13"
approval_evidence: "[PR #101 CHAIRMAN-APPROVED 73c5368](https://github.com/xk2022/xplore-kaleidoscope/pull/101)"
---

# L1 公司底座首批開倉前置作業規格包

> **狀態：已生效**｜核准日：2026-12-13｜證據：[PR #101 CHAIRMAN-APPROVED 73c5368](https://github.com/xk2022/xplore-kaleidoscope/pull/101)

> **文件性質**：首席軟體架構師（XK 系統架構部）依 XK-DOC-0075 與董事長 P1–P5 定案產出之「開倉／初始化前置作業規格包」，供總經理呈董事長核准、交工程開發部排定細卡。
> **撰寫單位**：XK 系統架構部（兼首席軟體架構師）｜**日期**：2026-12-13（Asia/Taipei）｜**版本**：v1.1（2026-12-13 修訂：落實品保與資安部覆核報告 `SEC-MED-1`、`QA-MED-1` 與 `LOW-1`～`LOW-7`，並附四倉開倉／標準化執行回執）｜**文件編號**：XK-DOC-0076｜**狀態**：董事長 `t701s2985` 方案 A 已核准 A1、B1～B3、C1～C6；本修訂版待品保與資安部複驗（ARCHITECT 不自審、不自留 PASS）
> **邊界**：規格與核准單；四倉開倉／標準化僅限董事長 `t701s2985` 核准之 A1、B1～B3 動作（建倉、初始化基線、歷史標籤、`release/dev` 分支），回執見第 6 章。架構部不代寫業務全碼、不代拆開發細卡、不合併 PR、不 Force Push、不刪分支、不增協作者／Deploy Key／PAT／workflow scope。

---

## 0. 結論摘要

1. **四倉現況（gh 實查，非推測）**：`xk-base`、`xk-upms`、`xk-adm` **已存在且為 Private**（需「標準化」，不是新開）；`xk-ops-template` **不存在（API 404）**，需**全新開 Private 倉**（P5-A）。
2. **`backend/l1-lock.yaml` 已實地讀取**（`xk-app-rmp` `release/dev@63f0698`）：四項 `approval: PENDING` 為 `xk-base／xk-upms／xk-upms-tenant／xk-adm`；我另以 `git archive --format=tar <commit> | sha256sum` 獨立重算三倉 main 的 SHA-256，**與鎖檔逐字一致**。
3. **本包發現 8 項（F-1～F-8）會影響開倉與解鎖的前置落差（第 1.3 節）**，其中最關鍵兩項：① 鎖檔現行 schema 只有 5 欄、且 `L1LockTest` 以**精確相等**比對，與 XK-DOC-0075 §6.1 要求之 7 欄不符，解鎖必須在 RMP 端走「審查過的基線變更 PR」；② RMP 自 DOC-0075 基準 `05cbf0b` 後已前進到 `63f0698`（S4-02、S4-03 合入），**RMP 倉內已出現本地 DB TLS／租戶交易實作**，Wave 4 須納入「退役本地副本」清單。
4. **建議順序**：Wave 1 `xk-base` → Wave 2 `xk-upms`（含選配 `xk-upms-tenant`）→ Wave 3 `xk-adm` 前端 9 套件＋`xk-ops-template` → Wave 4 RMP 依序解除 `xk-base → xk-upms → xk-upms-tenant → xk-adm` 四項 PENDING 並鎖定真實 SHA（第 3 章）。
5. **需董事長拍板**：1 項新開倉、3 項既有倉標準化、6 項治理決策，可一次回覆「全部採推薦」（第 4 章）。

---

## 1. 定案基準、授權邊界與實查結果

### 1.1 定案基準

| 項目 | 基準 |
| --- | --- |
| 藍圖 | **XK-DOC-0075**（`06_engineering/xk-l1-foundation-module-blueprint.md`，總部庫 `main@8659e4c`，PR #94 已合入；檔頭仍標 `status: draft／version 0.1／publication_status: candidate`，以其 §0 定義之 L1 範圍為準）|
| 規劃書與 ADR | **XK-DOC-0074**（共用模組規劃書定案版）、**XK-DEC-0012**（L1 抽離與產品化正式 ADR，5/5 拍板） |
| 治理規範 | **XK-DOC-0046 v1.12**（任務、分支與合併，`development-workflow.md`）、**XK-DOC-0048 v1.3**（專案 README 範本與目錄適用表）、**XK-DOC-0071 v1.2**（共用模組開發規範）、XK-DOC-0066（共用技術資產）、XK-DOC-0023 方案 B（零憑證、零個資、零商務敏感資料）|
| 董事長 P1–P5（全採推薦） | **P1-B** 新案 UUIDv7／舊案自增可切換（`IdStrategy: UUID_V7｜IDENTITY`）；**P2-A** 預設 ES256＋HttpOnly Cookie，可切 RS256／Bearer；**P3-A** 路徑 `/api/public/v1／/api/v1／/api/admin/v1`；**P4-A** 稽核僅記化名與變更欄位名；**P5-A** `xk-ops-template` 另開私有倉 |
| 既有五項定案（XK-DEC-0012） | L1 以扶青 RMP 為第 3 案同步抽出；快照鎖 SHA 後升 GitHub Packages＋BOM／npm；語意字串錯誤碼；舊案遇變更才漸進替換；`xk-upms` 預設單租戶、選配 `xk-upms-tenant` 啟用 `FORCE ROW LEVEL SECURITY` |

### 1.2 授權邊界聲明

- 本規格包**僅供總經理呈董事長核准開倉／初始化**，並交工程開發部依第 3 章排定細卡。
- 架構部**不代建倉、不代寫業務全碼、不代拆開發細卡**；第 3 章之「工作包建議」為粒度參考，非開發卡。
- 實際建倉與初始化由總經理依核准單執行（新倉空倉 1 次直推例外見 §2.4）；合入一律標準雙父節點 `--merge`（禁 Squash／Rebase、保留分支），AI 代理不自行合併。
- 撰寫者不自審；覆核留言首行格式 `Reviewer: <ROLE>｜<Head SHA>｜PASS/FAIL｜GATE2 隔離`（XK-DOC-0046 §1.3）。

### 1.3 唯讀實查結果與落差清單

**實查範圍**：總部庫 `main@8659e4c`（淺層 clone）、`xk-app-rmp` `release/dev@63f0698`（淺層 clone，位於 `/tmp/l1-bootstrap-spec/check-rmp`）、三既有 L1 倉 `main` 淺層 clone＋GitHub API、`gh repo list xk2022 --limit 50 --json name,isPrivate,defaultBranchRef`。**未建任何倉、未開分支、未改任何程式。**

| # | 發現 | 證據 | 對開倉的影響 |
| --- | --- | --- | --- |
| F-1 | 三既有倉主線僅 `README.md／AGENTS.md`（符合 XK-DOC-0046「main 純文件」）；`dev` 分支內含 SM 時期保存之舊原始碼與證據（`xk-base dev@a4942a2`：236 檔、單模組 `com.xk:xk-base:0.0.0-SNAPSHOT`＋Spring Boot 4.2.0；`xk-adm dev@f15abbc`：175 檔、Vite 前端、套件名 `@xk-system/admin-starter`；`xk-upms dev@87ecc19`：僅 3 檔路線圖文件）。三倉皆無 tag、無 release | gh api trees／branches／tags | 屬「標準化」而非新開；舊碼處置須拍板（核准單 C4）|
| F-2 | `xk-ops-template` 查無此倉（`GET /repos/xk2022/xk-ops-template → 404`）。`xk-template-app` 另存在但為 APP 範本，不是本倉 | gh api | 全新開倉（P5-A）|
| F-3 | **XK-DOC-0048 §2.1 明文：共用庫（`xk-base／xk-upms／xk-adm` 等）「依 XK-DOC-0071 工程結構（沿用公司首層 `frontend／backend／infrastructure／docs`），不適用本表」**。DOC-0075 §3.3 之「頂層八項」＝DOC-0071 之四首層＋`README.md／AGENTS.md／tests／.github` 的超集，**並非 DOC-0048 對共用庫之強制條文** | XK-DOC-0048 §2.1、XK-DOC-0071 §2 | 本包採八項超集（與兩規範皆不衝突），列入核准單 C2 |
| F-4 | 鎖檔現行每項**僅 5 欄**：`repository、commit、version、sha256、approval`；`L1LockTest` 以 `Map.equals` 精確比對（多欄、少欄、`approval: APPROVED` 皆 FAIL），並以 Maven Enforcer 禁止直接與間接引入 `xk-base*／xk-upms*／xk-adm*`。DOC-0075 §6.1 要求之 `tree、contract-version、scanned-by` 尚不存在 | RMP `backend/l1-lock.yaml`、`L1LockTest.java`、`pom.xml` | 解鎖須在 RMP 端以審查過的 PR 同步修改「基線＋測試＋Enforcer」（見 §3.4）|
| F-5 | 鎖檔四個 commit 現指向三倉 **main 的 README-only 提交**（SHA-256 為整倉 `git archive` 摘要，已獨立重算相符）。XK-DOC-0046 §1：main 不含業務原始碼；套件／快照發布須指定 release 分支與核准 | 見 F-4；`git archive` 重算結果見 §3.1 | 真正可核准的快照 SHA 必須來自含實作之 `release/dev` 線，**而三倉目前皆無 `release/dev`** → 標準化須新建該分支 |
| F-6 | RMP 基準已前進：DOC-0075 對齊 `05cbf0b`（S4-01），現 `release/dev@63f0698` 已含 S4-02（鎖檔＋Enforcer）與 S4-03（PG17 TLS、Flyway 角色、RLS 租戶上下文；Surefire 180 案例 0 失敗 0 跳過）。RMP 倉內現有本地實作 `com.xk.rmp.database.{DatabaseTls, Postgres, TenantTransactions, DatabaseConfiguration}`、`shared/RmpErrorCode`、`security/IpLiteral` 與 `db/migration/V202612131230__platform_tenant_context.sql` | RMP 原始碼與 `docs/evidence/S4-0{2,3}.md` | DOC-0075 §1.2「RMP 尚無 Flyway／RLS」之描述已過時；G1／G2 抽出對象與 G4 退役清單須更新（建議列為 DOC-0075 對位差異 A-7，後續 `doc/*` PR 修訂）|
| F-7 | 三既有倉查詢 `branches/main/protection` 皆回 `403：Upgrade to GitHub Pro or make this repository public`（免費私有庫無法啟用強制分支保護）| gh api | 須依 XK-DOC-0046 §1.1 登記「補償控制」，不得宣稱平台強制保護（核准單 C1）|
| F-8 | **GitHub Packages npm 要求套件 scope 與擁有者命名空間一致**（本帳號為 `xk2022`），而定案之 `@xk-system/*` scope 可能不符；此為 G5 風險，**不影響快照期**（以 tarball＋`file:` 引用）| 平台規則（待 SM-005 實測確認）| 列入 SM-005 驗證項（§2.7），不在本次開倉拍板 |

**既有 L1 倉現況（實查）**

| 倉 | 存在 | Private | 預設分支 | main HEAD | 現有分支 | PR 數 | 主線內容 |
| --- | :-: | :-: | --- | --- | --- | :-: | --- |
| `xk-base` | 是 | 是 | `main` | `0ad3599` | 共 12 條（main、dev＋10 條 SM／OPT／doc 歷史分支） | 5 | README、AGENTS |
| `xk-upms` | 是 | 是 | `main` | `012c17a` | 共 9 條（main、dev＋7 條歷史分支） | 0 | README、AGENTS |
| `xk-adm` | 是 | 是 | `main` | `5ff4466` | 共 8 條（main、dev＋6 條歷史分支） | 2 | README、AGENTS |
| `xk-ops-template` | **否（404）** | — | — | — | — | — | — |

---

## 2. 首批四倉建倉／初始化核准清單

### 2.0 四倉共通規則（逐倉不再重複）

| 項目 | 規格 |
| --- | --- |
| 可見性／權限 | Private；僅帳號 `xk2022` 管理；**零 Fork、零公開 Pages、零外部協作者**（待董事長另行授權）|
| 預設分支 | `main`（既有三倉維持；注意 RMP 預設為 `dev`，與 L1 倉不同，勿混用）|
| 分支保護 | 平台不支援（F-7）→ 依 XK-DOC-0046 §1.1 補償控制：禁直推 `main／release/*`、一律 PR、固定 Base／Head／候選 Merge Tree、獨立覆核、合併後遠端 SHA／Tree 讀回、禁 Force Push；**需管理者核准、限期 30 日內複核、不得自動續期**。**本控制屬程序性／偵測性，非預防性**（SEC-MED-1），須同時落實 §2.8 例外登記與 C1-a～C1-e 五項補強 |
| 分支集（XK-DOC-0046 §1.4「共用庫依核准需求裁減」＋XK-DOC-0071）| **永久分支**：`main`（純文件）、`dev`（整合）、`release/dev`（快照鎖定來源與唯一 CI 觸發點）。**不建** `sit／uat／release/sit／release/uat`（共用庫無環境部署）。`release/prod` **G5 通過後才建**（正式發版）。**工作分支** `<type>/<XS或XKS編號>-<slug>`（type 限 `feat／fix／doc／ci／hotfix`），永久保留、不重用 |
| 合併策略 | 工作分支 → `dev`：PR 標準 Merge Commit（雙親，**`--merge`**，禁 Squash／Rebase，保留分支）；`dev → release/dev` 為環境晉升，須總經理管理授權（XK-DOC-0046 §2）；`main` 僅經 `doc/*` PR 更新文件 |
| 既有歷史分支 | **一律保留、不改名、不刪除、不改寫歷史、嚴禁 Force Push**（XK-DOC-0046：不追溯改名）|
| 舊 `dev` 凍結與 `release/dev` 起點（QA-MED-1）| 既有三倉舊 `dev` **凍結為歷史基線**：於其現有 SHA 建 annotated tag `archive/legacy-dev-2026-12-13`（**標籤與基線記錄永久留存、不刪除、不移動**），`dev` 分支本身保留不刪、不覆寫；新的 `release/dev` **一律自乾淨 `main` 基線建立**（`main` 僅 `README.md／AGENTS.md`，建立前以 `git ls-tree` 驗證），**不得自舊 `dev` 建立、不得帶入舊 SM 原始碼或 `docs/evidence/*manifest*.json`**（避免 gitleaks 誤報與舊碼混入快照來源）。新骨架經工作分支 PR 逐模組新寫（C4-A）|
| CI | 骨架階段 `.github/workflows/` 選配（放 `.gitkeep`）；遠端 CI 僅 `release/dev／release/prod` PR 觸發且須管理授權；禁 `schedule`。既有 `xk-base／xk-adm` 之 `ci.yml` 位於舊 `dev`、僅限 PR 至 `release/dev｜release/prod`；**CI 對直推無阻擋或告警作用，不得列為預防控制**（SEC-MED-1）|
| 目錄（建議八項超集；XK-DOC-0048 §2.1 對共用庫不強制，見 F-3）| `README.md、AGENTS.md、docs/、frontend/、backend/、infrastructure/、tests/、.github/`；未啟用者放 `.gitkeep`，**不得以空模組湊數**（XK-DOC-0071 §2）|
| 零敏資 | 零憑證／金鑰／Token 實值（僅 `<placeholder>`）、零個資、零商務敏感資料、零特定客戶或雇主資料；gitleaks（差異＋`git archive` 全檔）0 命中 |
| 命名與座標 | Maven `groupId` 統一 `com.xk`（與既有 `com.xk:xk-base` 及 RMP `com.xk:rmp` 一致，DOC-0075 §1.2）；Java 21、Spring Boot 4.2.x（RMP 現為 4.2.0）、pgJDBC 42.7.x |

### 2.1 `xk2022/xk-base`（Wave 1）

| 項目 | 規格 |
| --- | --- |
| **現況查核** | **已存在・Private・待標準化**；main=`0ad3599`（README／AGENTS）；dev=`a4942a2`（舊單模組原始碼，Boot 4.2.0）；無 tag／release；5 個 PR 歷史 |
| **標準化動作（核准後由總經理／工程部執行）** | ① 舊 `dev@a4942a2` 凍結為歷史基線（tag `archive/legacy-dev-2026-12-13`）；② **自乾淨 `main@0ad3599` 建 `release/dev`**（不帶入舊 dev 236 檔）；③ 於 `dev` 以 PR 建立 §2.0 目錄、聚合 POM 與 8 模組骨架；④ README／AGENTS 補「禁業務碼、零客戶名、零憑證、契約測試必過」|
| **XK-DOC-0048／0071 目錄適用** | 見 DOC-0075 §3.3：`backend/`（Maven Multi-Module：`xk-bom、xk-base-contract、xk-base-web、xk-base-persistence、xk-base-datasource-tls、xk-base-security、xk-base-pii、xk-base-audit`）、`docs/`（`adr/、contracts/、CHANGELOG.md`）、`tests/`（`architecture/、contract/`）；`frontend/`、`infrastructure/`、`.github/workflows/` 為 `.gitkeep` |
| **Maven 座標** | `groupId=com.xk`；聚合 `com.xk:xk-base-parent`（pom；建議名，G0 ADR 定稿）；`com.xk:xk-bom`、`com.xk:xk-base-contract`、`com.xk:xk-base-web`、`com.xk:xk-base-persistence`、`com.xk:xk-base-datasource-tls`、`com.xk:xk-base-security`、`com.xk:xk-base-pii`、`com.xk:xk-base-audit`；套件根 `com.xk.base.*` |
| **版本** | `dev`：`0.1.0-SNAPSHOT`（僅開發線）；**快照鎖定提交**（位於 `release/dev`）：移除 `-SNAPSHOT` 之 `0.<MINOR>.0`（鎖檔之 `version` 恆為 `git-<完整SHA>`，RMP 測試拒絕 SNAPSHOT 與浮動版本）；全部 8 個 artifact 同版號（單一版本線）|

### 2.2 `xk2022/xk-upms`（Wave 2）

| 項目 | 規格 |
| --- | --- |
| **現況查核** | **已存在・Private・待標準化**；main=`012c17a`；dev=`87ecc19`（僅 3 檔路線圖文件）；無 tag／release；0 個 PR |
| **標準化動作** | 舊 `dev@87ecc19` 凍結為歷史基線（tag `archive/legacy-dev-2026-12-13`）；**自乾淨 `main@012c17a` 建 `release/dev`**；於工作分支以 PR 建立三模組骨架與測試目錄；路線圖文件保留於舊分支與歷史標籤，需引用時經 `doc/*` PR 重寫入 `docs/` |
| **目錄適用** | `backend/`（`xk-upms-core、xk-upms-starter、xk-upms-tenant`；Migration 範本置於 `src/main/resources/db/xk-upms／db/xk-upms-tenant/`，**範本不自動執行**）、`docs/`（`adr/、schema/、CHANGELOG.md`）、`infrastructure/testcontainers/`（PG17 TLS 測試 CA 產生說明，僅合成）、`tests/`（`rls/、idor/、architecture/`）；`frontend/`、`.github/workflows/` 為 `.gitkeep` |
| **Maven 座標** | `com.xk:xk-upms-parent`（pom；建議名）、`com.xk:xk-upms-core`、`com.xk:xk-upms-starter`、`com.xk:xk-upms-tenant`；套件根 `com.xk.upms.core／starter／tenant`；依賴 `xk-bom`（以鎖定 SHA 建出之版本）|
| **版本** | 同 xk-base；**`xk-upms-tenant` 一律標示 `0.x` 非穩定**，須 RMP 通過 17 項後才可升穩定版（XK-DEC-0012 §五）|

### 2.3 `xk2022/xk-adm`（Wave 3）

| 項目 | 規格 |
| --- | --- |
| **現況查核** | **已存在・Private・待標準化**；main=`5ff4466`；dev=`f15abbc`（舊 Vite 前端 175 檔，套件名 `@xk-system/admin-starter`，Node 24.x）；無 tag／release；2 個 PR 歷史 |
| **標準化動作** | 舊 `dev@f15abbc` 凍結為歷史基線（tag `archive/legacy-dev-2026-12-13`）；**自乾淨 `main@5ff4466` 建 `release/dev`**（不帶入舊 dev 175 檔）；於工作分支以 PR 建立 pnpm＋Turborepo 工作區與 9 套件骨架（C4-A 逐模組新寫）|
| **目錄適用** | `frontend/`（`package.json、turbo.json、pnpm-lock.yaml、packages/<9 套件>、examples/{vite-spa, next-app}`）、`docs/`（`adr/、frontend-compat.md、CHANGELOG.md`）、`tests/e2e/`（宿主範例冒煙）；`backend/`（**`xk-adm-backend` 條件式，非首批**，僅 `.gitkeep`）、`infrastructure/、.github/workflows/` 為 `.gitkeep` |
| **npm 座標（9 套件，全部同版本 `0.1.0`）** | `@xk-system/tsconfig`、`@xk-system/eslint-config`、`@xk-system/design-tokens`、`@xk-system/api-client`、`@xk-system/auth-session`、`@xk-system/rbac`、`@xk-system/ui`、`@xk-system/admin-shell`、`@xk-system/i18n`；皆 `"private": true`（G5 前不發佈）；工作區根 `package.json` 亦 `private`；`exports` 分 `"."`（server-safe）與 `"./client"`（首行 `"use client"`）|
| **快照期交付** | 各套件以 `pnpm pack` 產出 tarball＋SHA-512；RMP 以 `file:` 指向鎖定 tarball，`package-lock.json` 之 `integrity` 記錄（RMP 維持 npm）|
| **相容基準** | Vite 8、React 19.2、TypeScript ~5.9、`moduleResolution: Bundler`、Next.js App Router 宿主僅為相容性驗證（DOC-0075 §2.4.1）|

### 2.4 `xk2022/xk-ops-template`（Wave 3；**全新開倉**）

| 項目 | 規格 |
| --- | --- |
| **現況查核** | **不存在（404）→ 需全新開 Private 倉**（P5-A；不併入 `xk-template-app`）|
| **建倉規格** | 名稱 `xk-ops-template`、Private、預設分支 `main`、**明確列舉**：GitHub Pages＝關閉、Wiki＝關閉、Projects＝關閉、Issues＝保留（僅內部追蹤）、零 Fork、零外部協作者、零 Deploy Key、零 Webhook／GitHub App 整合（LOW-4）；描述欄僅寫用途，不含敏感字樣 |
| **初始化（XK-DOC-0046 §1.2 R9「新倉 1 次直推例外」）** | 建倉者對 `main` **僅 1 次**直推初始化提交，內容限 `README.md、AGENTS.md、LICENSE、.gitignore`（實際僅 `README.md、AGENTS.md、.gitignore`，頂層目錄於 README 說明）；須記錄該初始 Commit SHA（**已執行：`be16f66`，見 §6.1**）；不得夾帶程式或範本、不觸發 CI/CD、禁 Force Push。之後自 `main` 建 `dev`、`release/dev`，**其餘一律工作分支 → PR #1 進 `dev`** |
| **目錄適用** | **非 JAR、非套件**：`docs/`（`runbook-template.md、preflight-checklist.md`）、`infrastructure/{docker, gateway, postgres, preflight, security}/`（`Dockerfile.backend、Dockerfile.frontend、compose.local.yaml、compose.release.yaml、反向代理範本（XFF 附加最右側）、postgresql.conf.tls.template（必含 ssl = on、ssl_min_protocol_version = 'TLSv1.3'，對齊 DOC-0075 §4.2）、pg_hba.conf.template（首行 `hostnossl … reject`，其後僅 `hostssl … scram-sha-256`）、preflight 檢查項目定義（非部署腳本）、gitleaks／SBOM／OSV 設定`）、`tests/`（範本格式自檢）；`frontend/、backend/、.github/workflows/` 為 `.gitkeep` |
| **座標** | 無 Maven／npm 座標（**不發佈為套件**）；識別為「倉＋鎖定 SHA＋整份同步」|
| **引用方式** | 產品倉 `infrastructure/` 以鎖定 SHA 整份同步；SHA 與 Tree Hash 記入鎖檔（鎖檔目前**無** `xk-ops-template` 項，見 §3.4）|
| **內容鐵律** | 只放 `<placeholder>`，零實值；不含自動部署設定（依 XK-DOC-0046 另行授權）|

### 2.5 快照鎖定格式（對應 RMP `backend/l1-lock.yaml`）

**現行實查格式**（每項恰 5 欄，檔頭註記：SHA-256 為 `git archive --format=tar <commit>` 之摘要、「Tracking only, no released artifacts」；`xk-upms-tenant` 追蹤母倉 `xk-upms` 直到模組存在）：

```yaml
xk-base:
  repository: https://github.com/xk2022/xk-base
  commit: <40 碼 SHA>
  version: git-<40 碼 SHA>
  sha256: <64 碼 git archive 摘要>
  approval: PENDING
```

**建議升級格式（待 G0 ADR 定稿；須與 `L1LockTest` 基線、Enforcer 同一 PR 修改，見 §3.4）**

| 欄位 | 現行 | 建議 | 說明 |
| --- | :-: | :-: | --- |
| `repository／commit／version／sha256／approval` | 有 | 保留 | `version` 恆為 `git-<完整SHA>`；`sha256` 維持「整倉 `git archive` 摘要」（已可獨立重算）；`approval` 僅 `PENDING｜APPROVED｜REVOKED`，只能經審查 PR 變更 |
| `tree` | 無 | **新增** | 該 commit 的 Tree Hash（40 碼），對應 DOC-0075 §6.1 |
| `contract-version` | 無 | **新增** | 契約版號（快照期 `0.x`），對應 SemVer 規則 |
| `scanned-by` | 無 | **新增** | 品保與資安部覆核留言連結（秘密掃描＋相似度檢查證據）|
| `artifacts` | 無 | **新增** | 該 SHA 建出之各 artifact 名稱與 SHA-256（Maven JAR／POM、npm tarball 之 SHA-512）；DOC-0075 §6.1 之「checksum」落於此欄 |
| `xk-ops-template` 項 | **無** | **新增一項** | 補入整份同步之 SHA／Tree／摘要 |

**欄位命名統一（LOW-7）**：DOC-0075 §6.1 用 `repo、module、checksum`，本包用 `repository、sha256、artifacts`。為避免 RMP `L1LockTest` 基線二次變更，**建議以現行鎖檔已落地之名稱為準**，對照如下，並由 **G0 ADR 定稿後同步修訂 DOC-0075 §6.1**（未定稿前不得修改鎖檔 schema）：

| DOC-0075 §6.1 | 本包／現行鎖檔（建議定稿名） | 說明 |
| --- | --- | --- |
| `repo` | `repository` | 沿用現行 5 欄之一 |
| `module` | `artifacts[].module` | 同一倉多 artifact 時逐項列 |
| `checksum` | `sha256`（整倉 `git archive` 摘要）＋`artifacts[].checksum`（JAR／POM 之 SHA-256、npm tarball 之 SHA-512，前綴演算法名如 `sha256:`／`sha512:`）| 區分「整倉摘要」與「單一產物校驗值」 |
| `tree`、`contract-version`、`scanned-by` | 同名 | 新增欄位 |

**鎖檔鐵律**：禁止 `dev／main／latest／SNAPSHOT／git 分支 URL／本地副本／局部修改副本`；升版僅以 PR 更新 SHA，並重跑 `§4.5 17 項、§4.7 IDOR 矩陣、ArchUnit`。

### 2.6 初始 SHA 鎖定來源規則

1. 鎖檔 `commit` 必須為**對應倉 `release/dev` 上、已通過 QA／SECURITY 獨立 PASS 之提交**（F-5：main 不含實作）。
2. 現行三個 main SHA（`0ad3599…／012c17a…／5ff4466…`）為**佔位追蹤值**，解鎖時**整項替換**，不得沿用。
3. 同一 SHA 可同時為 `xk-upms` 與 `xk-upms-tenant` 之來源（同倉不同模組），但**兩項 `approval` 分別審查、分別翻轉**。

### 2.7 升級 GitHub Packages＋Maven BOM／npm 之門檻（G5；須**全部**成立）

| # | 門檻 | 量化／可驗證條件 | 來源 |
| --- | --- | --- | --- |
| U1 | **SM-005 通過**（目前路線圖狀態：待啟動）| ① 權限：私有套件之發佈與消費者讀取權限實測成功；② 額度：以實測當時平台公告之免費額度為準，**預估用量 ≤ 額度 50%（建議值）**；③ 成本：**不購買任何付費資源（購買數 = 0）**；④ npm scope 與擁有者命名空間相容性結論（F-8）；結果與證據落地於 SM-005 紀錄 | XK-DOC-0071 §3、DOC-0074 |
| U2 | RMP Phase 1 實戰驗證通過 | 卡 01～06 首個技術切片 QA／SECURITY 確認；PG17 TLS 實測（T-TLS-01／02）＋Ed25519 拒絕；RLS **17 項**（T-RLS-01～15、T-TLS-01～02）全通過；§4.7 IDOR 全矩陣逐案列證 | DOC-0075 G2／G4 |
| U3 | 穩定度 | **連續 ≥ 2 個快照週期**（一個週期＝一次經 PASS 的鎖定 SHA 更新；本值為建議）：契約回放失敗 = 0、HIGH 以上缺陷 = 0 | DOC-0075 §6.3 |
| U4 | 測試與掃描 | Surefire 案例 > 0、**跳過 = 0**、失敗 = 0；ArchUnit R1～R8 違規 = 0；`IpLiteral` 27 筆正反例**零 DNS**；DB TLS 離線 21 例（4 正 17 反）全過；gitleaks（差異＋`git archive` 全檔）命中 = 0；SBOM／OSV 無 HIGH／CRITICAL 未處置項 | DOC-0075 G1～G4 |
| U5 | 版本契約 | 首個正式版 `1.0.0`；`xk-bom` 與全部 L1 artifact、npm 9 套件**同版號單一版本線**；正式環境禁 SNAPSHOT／動態版本；CHANGELOG、整合指南、相容矩陣齊備；`xk-upms-tenant` 於 17 項通過前維持 `0.x` | DOC-0075 §6.2～6.4 |
| U6 | 授權 | 董事長核准啟用 Registry；總經理授權 `release/prod` 建立與發版 CI（XK-DOC-0046 §4.3）| DOC-0074 Step 5 |

**SemVer 相容契約**：MAJOR＝刪除／改名公開型別或 SPI、語意碼改 HTTP 或刪除、設定鍵移除、回應欄位集合變動、預設安全行為收緊而影響消費者；MINOR＝新增語意碼、具預設實作之新 SPI、選配設定鍵、新匯出；PATCH＝錯誤修正與安全修補。快照期一律 `0.x`（`0.MINOR` 視同不相容）；每個 MINOR 須與前一 MINOR 之消費端契約測試相容。

### 2.8 C1 免費私有庫補償控制例外登記與五項補強（SEC-MED-1）

> 性質：GitHub Free 私有庫無法啟用分支保護／Ruleset（三倉 `branches/main/protection` 與 `rulesets` 皆 HTTP 403），單一帳號 `xk2022` 為 admin，本節控制**均屬程序性／偵測性／事後性，非預防性**；殘餘風險集中於「鎖定前 `release/dev` 遭未審查內容污染」與「鎖檔遭未經審查修改」，以下五項補強為核准附帶條件。

| # | 補強 | 規格（可驗證） |
| --- | --- | --- |
| **C1-a** | **例外登記（30 日、不自動續期）** | 登記為 `COMPENSATING_CONTROL_PASS` 前置紀錄；欄位：① 403 原生回應全文與查詢時間（Asia/Taipei）；② admin 權限核對（協作者僅 `xk2022:admin`）；③ 適用倉＝`xk-base／xk-upms／xk-adm／xk-ops-template`、適用分支＝`main／dev／release/dev`；④ 責任人＝總經理（核准）＋品保與資安部（複核）；⑤ **起日 2026-12-13、到期日 2027-01-12（30 日）**；⑥ **不得自動續期**，到期前須重新複核並經董事長再核准，否則視同失效、停止 `release/dev` 晉升與鎖檔翻轉 |
| **C1-b** | **消費端 GATE 2 驗算** | RMP 及各產品 GATE 2 對鎖檔每一項：① 重算 `git archive --format=tar <commit> \| sha256sum` 須與 `sha256` 相符；② 重算 `git rev-parse <commit>^{tree}` 須與 `tree` 相符；③ `git merge-base --is-ancestor <commit> origin/release/dev` 為真；④ 鎖定 commit（或其所屬晉升合併點）為**雙父節點 `--merge` 產物**（`git rev-list --parents -n1` 恰 2 個父節點）；任一不符即 GATE 2 FAIL |
| **C1-c** | **每 Wave 出口遠端拓撲稽核** | 每次 Wave 出口、每次晉升 `release/dev` 前後：以 `git ls-remote --heads --tags origin` 與 `gh api` 讀回四倉 `main／dev／release/dev` 之 SHA／Tree 與 `archive/*` 標籤，與前次稽核紀錄比對；檢查 ① 非雙父合併、② 非預期直推（無對應 PR 之新提交）、③ 歷史改寫（前次 SHA 不再是祖先）、④ 歷史標籤被移動或刪除；**任一異常即停止合併與放行**。首次基線即第 6 章回執 |
| **C1-d** | **憑證最小化** | 維持不補開 `workflow` scope（XK-DOC-0046 §1.5）；**不新增外部協作者、Deploy Key、額外 PAT、Webhook 或 GitHub App**；新增任何寫入憑證須重新評估 C1。開倉執行後實查：四倉協作者僅 `xk2022:admin`、Deploy Key 0、待處理邀請 0（§6）|
| **C1-e** | **異常立即複核／升級觸發** | 出現非預期直推或 Force Push、新增協作者、倉轉公開，或平台方案恢復支援分支保護／Ruleset 時，**立即**通報品保與資安部提前複核並啟用平台保護；是否升級 GitHub Pro 屬付費決策，另呈董事長，不在本包授權範圍 |

### 2.9 舊碼相似度檢查工具與量化門檻（C4-A，LOW-6）

| 項目 | 規格（建議值，SECURITY 可於 G0 ADR 收緊，不得放寬） |
| --- | --- |
| 比對基準 | 各倉歷史標籤 `archive/legacy-dev-2026-12-13` 所指舊 `dev` 樹（`xk-base a4942a2／xk-upms 87ecc19／xk-adm f15abbc`）|
| 工具 ① | `jscpd`（token 級重複偵測）：`--min-tokens 50 --min-lines 5`，比對新骨架 `backend／frontend／tests` 與舊樹；**跨新舊重複率 ≤ 5%（以行計）** |
| 工具 ② | `git diff --no-index --find-renames=50% --stat`（逐檔相似度）：**相似度 ≥ 50% 之檔案數 = 0** |
| 例外 | 僅限樣板設定檔（`pom.xml` 之座標／外掛宣告、`package.json`、`tsconfig*.json`、`.gitignore`），須逐檔列入覆核留言並說明 |
| 掃描 | 同 PR 須附 gitleaks（差異＋`git archive` 全檔）0 命中；舊樹 `docs/evidence/*manifest*.json` 之 `generic-api-key` 誤報不得出現在新骨架 |
| 證據 | jscpd JSON 報告、逐檔相似度清單、gitleaks 報告存 `docs/evidence/`，於 SECURITY 覆核留言引用 |

---

## 3. 首批開工順序與 Phase 1 骨架工作包建議

### 3.1 RMP `backend/l1-lock.yaml` 四項 PENDING 與解鎖順序（實查）

| 解鎖序 | 鎖檔鍵 | 現值（`commit` 前 7／`sha256` 前 12）| 獨立重算 | 解鎖前提（Wave 出口）| 
| :-: | --- | --- | :-: | --- |
| ① | `xk-base` | `0ad3599`／`a4836f06daa8` | ✔ 相符 | Wave 1 出口（G1）：8 模組快照 SHA＋PASS |
| ② | `xk-upms` | `012c17a`／`5c1bd922894a` | ✔ 相符 | Wave 2 出口（G2）：`core／starter` 快照 SHA＋PASS（依賴 ①）|
| ③ | `xk-upms-tenant` | `012c17a`／`5c1bd922894a`（追蹤母倉）| ✔ 相符 | Wave 2 出口：`tenant` 模組存在、17 項通過、標示 `0.x`（依賴 ②）|
| ④ | `xk-adm` | `5ff4466`／`7b0ac79a249a` | ✔ 相符 | Wave 3 出口（G3）：9 套件 tarball＋SHA-512＋PASS（前端依賴 ① 之契約樣本）|

### 3.2 解鎖路徑與模組依賴圖

```mermaid
flowchart LR
  subgraph W1["Wave 1｜xk-base"]
    B["xk-base 8 模組<br/>快照 SHA"]
  end
  subgraph W2["Wave 2｜xk-upms"]
    U["xk-upms core／starter"]
    T["xk-upms-tenant（選配，0.x）"]
  end
  subgraph W3["Wave 3｜前端與維運範本"]
    A["xk-adm 9 套件"]
    O["xk-ops-template（非 JAR）"]
  end
  subgraph W4["Wave 4｜xk-app-rmp 解鎖"]
    L1["PENDING① xk-base"]
    L2["PENDING② xk-upms"]
    L3["PENDING③ xk-upms-tenant"]
    L4["PENDING④ xk-adm"]
    L5["新增 xk-ops-template 項"]
  end
  B --> U
  U --> T
  B -. "契約樣本" .-> A
  U -. "p_* 權限碼契約凍結" .-> A
  B --> L1
  U --> L2
  T --> L3
  A --> L4
  O --> L5
  L1 --> L2
  L2 --> L3
  L3 --> L4
  L4 --> L5
```

**倉層級零循環依賴圖（箭頭＝依賴於；L1 倉不得依賴任何產品倉）**

```mermaid
flowchart BT
  OPS["xk-ops-template<br/>（無程式依賴）"]
  BASE["xk-base"]
  UPMS["xk-upms"] --> BASE
  ADMB["xk-adm 前端 9 套件"]
  ADMBE["xk-adm-backend（條件式）"] -.-> UPMS
  ADMBE -.-> BASE
  RMP["xk-app-rmp（產品）"] --> BASE
  RMP --> UPMS
  RMP --> ADMB
  RMP -. "整份同步（非依賴）" .-> OPS
```

### 3.3 零循環依賴規則（沿用 DOC-0075 §3.1 R1～R8，新增倉層級 R9～R10）

| # | 規則 | 驗證 |
| --- | --- | --- |
| R1 | 模組間與套件間無循環 | ArchUnit，W1 起 |
| R2 | `com.xk.base..` 不得依賴 `upms／adm／產品` 套件 | ArchUnit |
| R3 | `com.xk.upms..` 不得依賴 `adm／產品`；`xk-upms-core` 不依賴 Servlet／Spring Web | ArchUnit |
| R4 | `xk-base-contract` 只可依賴 `java..` | ArchUnit |
| R5 | `IpLiteral` 只依賴 `java..` 與自身套件；`ClientIpResolver` 不依賴 UPMS／租戶 | ArchUnit |
| R6 | 除 `ClientIpResolver` 外不得呼叫 `getRemoteAddr()` 或讀 `X-Forwarded-For／Forwarded／X-Real-IP` | ArchUnit |
| R7 | 除 `xk-upms-tenant` 交易切面外不得呼叫 `set_config` 或執行 `SET app.*` | CI grep（W2 起）|
| R8 | 產品倉不得含 `com.xk.base..／com.xk.upms..` 原始碼 | ArchUnit（W4 起，RMP）|
| **R9** | **倉層級**：L1 倉彼此依賴方向恆為 `xk-upms → xk-base`；`xk-base` 不依賴其他 L1 倉；任何 L1 倉不依賴產品倉 | 鎖檔／POM 檢查＋覆核 |
| **R10** | 前端：server-safe 套件不依賴 Client 套件；`ui` 不依賴 `api-client／auth-session`；套件不 import Router，不讀 `process.env／import.meta.env` | `@xk-system/eslint-config` 規則 |

### 3.4 Wave 計畫（先建模組、架構驗收基準、出口產物）

> 下列「工作包」為粒度建議，供工程開發部排定細卡；**非開發卡、不含實作碼**。每個 Wave 出口均需 **QA／SECURITY 獨立 PASS** 與總經理放行，並**於出口及每次晉升 `release/dev` 前後執行 §2.8 C1-c 遠端拓撲稽核**（讀回 `main／dev／release/dev` SHA／Tree，檢查非雙父合併、非預期直推或歷史改寫；異常即停止合併與放行）。停損（XK-DEC-0012 §五）：RMP 連續兩次 GATE 因 L1 缺陷退回或 L1 出現 HIGH 以上資安缺陷 → 凍結後續 Wave。

#### Wave 0（前置，G0）

| 項目 | 內容 |
| --- | --- |
| 前置條件 | ① 本包經董事長核准；② XK-DOC-0075 經 QA／SECURITY 覆核（若未完成）；③ AD-1～AD-4 ADR 定稿合入總部庫；④ 鎖檔 schema 升級方案核准（核准單 C5）；⑤ 補償控制例外登記與 C1-a～C1-e 補強（§2.8）；⑥ **更新 DOC-0075 對位差異 A-7（F-6）與 §3.3 目錄說明（F-3）**；⑦ 四倉標準化／新開倉完成 |
| 出口 | 四倉具 `main／dev／release/dev`（**✅ 已完成，§6**）、空倉初始化 SHA 已記錄（**✅ `xk-ops-template` `be16f66`**）、三倉舊 `dev` 歷史標籤已推送（**✅**）、目錄骨架 PR 合入 `dev`（待工程部）；**出口須執行 C1-c 遠端拓撲稽核並留證** |

#### Wave 1｜`xk-base`（G1）

| 項目 | 內容 |
| --- | --- |
| **先建模組（依序）** | `xk-bom` → `xk-base-contract` → `xk-base-web`、`xk-base-persistence`、`xk-base-datasource-tls`、`xk-base-security`、`xk-base-pii` → `xk-base-audit`（依賴 persistence）|
| **工作包建議** | W1-A BOM＋契約型別（成功信封、分頁、Problem 十欄、語意碼註冊、`ErrorCodeProvider` SPI）；W1-B Web 層（全域例外、Jackson 3 序列化、`X-Trace-Id`）；W1-C DB TLS Fail-Closed（7 規則碼）；W1-D Security（`IpLiteral` 以行為不變方式納入、`ClientIpResolver`、限流、三區 `SecurityFilterChain` 組裝器）；W1-E PII 與 Logback 遮罩、Audit append-only 範本；W1-F ArchUnit 規則包與契約回放測試 |
| **架構驗收基準** | ① `mvn clean verify` 全綠、Surefire 案例 > 0、**跳過 = 0**；② **`ResponseContract` 契約測試**：C01 成功（恰 4 欄）、C02 分頁（恰 5 欄）、C03 RFC 9457 錯誤（恰 10 欄、`code` 綁唯一 HTTP）、C04 隱私拒絕與在地化，由 L1 **實際序列化**回放通過（RMP 現行基準：`ResponseContractTest` 43、`JacksonContractTest` 44）；③ **DB TLS 7 項規則碼 Fail-Closed**：`postgres／sslmode／channelBinding／transport／rsa／algorithm／curve`，離線 21 例（4 正 17 反）＋Testcontainers PG17 `verify-full＋channelBinding=require`、**伺服器端 `ssl_min_protocol_version = 'TLSv1.3'` 且以 TLS 1.2 用戶端連線須被拒（負向案例）**、RSA ≥ 3072、ECDSA 僅 P-256／P-384、**Ed25519 拒絕**；④ **`IpLiteral` 27 筆正反例零 DNS**（RMP 現為 28 案例含 DNS 陷阱）；⑤ **ArchUnit R1～R6、R9** 零違規、無空模組；⑥ PII／遮罩、Audit 測試通過；⑦ gitleaks 0 命中、SBOM／OSV 無 HIGH 以上；⑧ 相似度檢查（與核准單 C4-A 舊碼處置一致；工具與量化門檻見 §2.9）|
| **出口產物** | `xk-base` `release/dev` 快照：Commit SHA＋Tree Hash＋各 artifact SHA-256 → 供 PENDING① |

#### Wave 2｜`xk-upms`（含選配 `xk-upms-tenant`）（G2）

| 項目 | 內容 |
| --- | --- |
| **先建模組（依序）** | `xk-upms-core`（Argon2id、JWT 簽驗 ES256／RS256 可配置、Refresh 輪替與重放偵測、`sid／sv` 即時撤銷 SPI）→ `xk-upms-starter`（Schema 範本、認證端點契約、Cookie／Bearer 策略、CSRF／Origin）→ `xk-upms-tenant`（`TenantContext／TenantResolver／交易切面／FORCE RLS 範本／CI 目錄檢查 SQL／17 項套件／`ActorScope` SPI`）|
| **工作包建議** | W2-A core；W2-B starter；W2-C tenant（**僅當 RMP 需要即啟動；預設單租戶不掛載**）；W2-D 17 項 RLS／IDOR 測試套件與 PG17 TLS 測試 CA 說明；W2-E 單租戶回歸 |
| **架構驗收基準** | ① **PG 17 17 項 RLS／IDOR 負向測試**：T-RLS-01～15、T-TLS-01～02 全通過；CI 目錄檢查 3 項（含 `tenant_id` 未 ENABLE＋FORCE 之表、具 superuser／`BYPASSRLS` 之角色、執行期角色擁有之物件）**皆 0 筆**；② Refresh 重放被拒、停用帳號下一請求 401、ES256／RS256 皆可簽驗；③ **單租戶（不掛 tenant）回歸通過**；④ **ArchUnit R1～R3、R7、R9** 零違規；⑤ 掃描同 Wave 1；⑥ 維運於試點環境完成 **PG 17.x TLS 實測**證據（RMP B-04）|
| **出口產物** | `xk-upms` 快照 SHA → PENDING②；`xk-upms-tenant` 標 `0.x` → PENDING③ |

#### Wave 3｜`xk-adm` 前端 9 套件＋`xk-ops-template`（G3）

| 項目 | 內容 |
| --- | --- |
| **先建模組（依序）** | `tsconfig、eslint-config` → `design-tokens、api-client、i18n` → `auth-session` → `rbac` → `ui` → `admin-shell`；並行：`xk-ops-template` 全部範本 |
| **工作包建議** | W3-A 設定與 Token；W3-B `api-client`（Problem／分頁解析、單飛 Refresh）與 `i18n`；W3-C `auth-session／rbac`（Token 僅記憶體）；W3-D `ui／admin-shell` 與 Vite／Next 兩宿主範例；W3-E `xk-ops-template` 全範本（Docker、閘道、PG TLS、preflight、掃描設定）|
| **架構驗收基準** | ① `examples/vite-spa`（Vite 8、React 19.2、TS 5.9）與 `examples/next-app`（App Router）皆建置通過；② R10 server-safe lint 0 違規；③ `api-client` 以 Wave 1 **契約樣本回放**（成功、分頁、Problem、隱私）通過；④ Token 僅在記憶體；⑤ Design Token WCAG AA；⑥ i18n 白名單與缺漏鍵偵測；⑦ 9 個 tarball 之 SHA-512 與可重建 lockfile；⑧ `xk-ops-template`：範本自檢通過、**零實值（gitleaks 0 命中）**、`pg_hba` 範本首行為 `hostnossl … reject`、**`postgresql.conf.tls.template` 含 `ssl_min_protocol_version = 'TLSv1.3'`**（LOW-3）、反向代理範本 XFF 附加最右側、preflight 清單含 DB TLS 與「受信代理 CIDR 格式、禁 `0.0.0.0/0`」|
| **出口產物** | `xk-adm` 快照 SHA＋9 tarball 校驗值 → PENDING④；`xk-ops-template` SHA／Tree／摘要 → 新增鎖檔項 |

#### Wave 4｜`xk-app-rmp` 解除四項 PENDING 並鎖定真實 SHA（G4）

| 項目 | 內容 |
| --- | --- |
| **實作方式（建議）** | **逐項獨立 PR**（①→②→③→④→新增 ops 項），任一失敗不阻擋其他項；每個 PR 以 RMP 工作分支 → `dev`，同一 PR 內同步修改：`l1-lock.yaml`（真實 SHA、`approval: APPROVED`、新欄位）、`L1LockTest` 基線（其註解明定「核准須經審查過的基線變更」）、Maven Enforcer 禁用規則（由「禁止 xk-*」改為「僅允許鎖檔列載版本」）、`pom.xml` 匯入 `xk-bom`|
| **退役本地副本（F-6）** | 逐項以 L1 取代並刪除：`security/IpLiteral`（契約測試保留作消費端回歸）、`database/DatabaseTls、Postgres、TenantTransactions、DatabaseConfiguration` 中屬通用能力之部分、通用錯誤碼骨架（產品語意碼 `RmpErrorCode` 保留）；`infrastructure/` 由 `xk-ops-template` 鎖定 SHA 同步 |
| **架構驗收基準** | ① 鎖檔 SHA／Tree／校驗值與來源倉一致（整包同步檢查）；**GATE 2 依 C1-b 逐項重算 `git archive` SHA-256 與 Tree Hash，並驗證鎖定 commit 位於來源倉 `release/dev` 歷史且為雙父 `--merge` 產物**；② **RMP 既有 180 案例基準（S4-03）改以 L1 實際類別重跑，失敗 = 0、跳過 = 0、無回歸**；③ **`ResponseContract` 契約測試**以 L1 序列化全綠；④ **DB TLS 7 項規則碼**：Testcontainers 錯主機、錯 CA、無通道綁定皆拒連，應用無 DDL；⑤ **RLS 17 項＋§4.7 IDOR 全矩陣**逐案列證；⑥ **`IpLiteral` 27 筆零 DNS**＋IP-T-01～11、429；⑦ **ArchUnit R8** 零違規（RMP 無 L1 原始碼）；⑧ gitleaks 兩次 0 命中、無舊倉內容（N-5）；⑨ QA／SECURITY 確認首個技術切片（卡 01～06）|
| **出口產物** | RMP `docs/evidence/` 驗收紀錄；L1 實戰缺陷清單 → 啟動 G5 評估（§2.7）|

---

## 4. 董事長開倉核准單（One-Click Approval Checklist）

> **核准狀態：董事長 2026-12-13 `t701s2985` 方案 A 已核准 A1、B1～B3、C1～C6（C4 採 A），並採納品保與資安部 `SEC-MED-1`、`QA-MED-1` 附帶條件與 7 項 LOW 修補。**核准僅授權列載動作；每項動作之 PR 仍須 QA／SECURITY 覆核與 `CHAIRMAN-APPROVED <SHA>` 留言，AI 代理不自行合併。

### A. 核准「新開倉」

- [x] **A1**　新開 `xk2022/xk-ops-template`（Private；預設 `main`；1 次空倉初始化直推限 README／AGENTS／LICENSE／.gitignore；其後建 `dev／release/dev`，內容經 PR 進 `dev`）。**推薦：核准**

### B. 核准「既有骨架倉對齊標準化」

- [x] **B1**　`xk-base`：舊 `dev` 凍結為歷史標籤、**自乾淨 `main`** 新建 `release/dev`、依 §2.1 建 8 模組骨架（經 PR 進 `dev`）；歷史分支全保留。**推薦：核准**
- [x] **B2**　`xk-upms`：舊 `dev` 凍結為歷史標籤、**自乾淨 `main`** 新建 `release/dev`、依 §2.2 建三模組骨架。**推薦：核准**
- [x] **B3**　`xk-adm`：舊 `dev` 凍結為歷史標籤、**自乾淨 `main`** 新建 `release/dev`、依 §2.3 建 9 套件骨架。**推薦：核准**

### C. 治理與策略決策

- [x] **C1**　四倉依 XK-DOC-0046 §1.1 登記**免費私有庫補償控制例外**（F-7；**到期日 2027-01-12、不自動續期**、不得宣稱平台強制保護），附 §2.8 C1-a～C1-e 五項補強（SEC-MED-1）。**推薦：核准**
- [x] **C2**　共用庫目錄採**八項超集**（F-3；與 DOC-0048 §2.1、DOC-0071 皆不衝突）。**推薦：採超集**
- [x] **C3**　共用庫分支集採 **`main + dev + release/dev`＋工作分支**；`release/prod` 於 G5 通過後才建；不建 sit／uat。**推薦：核准**
- [x] **C4**　**舊 `dev` 原始碼處置（F-1）**：（A）**推薦**：舊 dev 凍結並記錄 SHA 為歷史基線；新骨架依 DOC-0075 契約**逐模組新寫**，舊碼僅供設計參考、不得整檔搬入，SECURITY 以歷史標籤 `archive/legacy-dev-2026-12-13` 所指舊 SHA 為基準做相似度檢查（**工具與量化門檻見 §2.9**，LOW-6）；（B）允許逐檔復用，但須逐檔登記來源並經 SECURITY 覆核。**推薦：A**
- [x] **C5**　**鎖檔 schema 升級**（新增 `tree、contract-version、scanned-by、artifacts` 與 `xk-ops-template` 項），並授權 Wave 4 於 RMP 同一 PR 同步修改 `L1LockTest` 基線與 Enforcer（F-4）。**推薦：核准**
- [x] **C6**　授權總經理依 §3 Wave 順序請工程開發部排定細卡；**停損規則**維持 XK-DEC-0012 §五（兩次 GATE 因 L1 缺陷退回或出現 HIGH 以上資安缺陷即凍結後續 Wave）。**推薦：核准**

**非本次拍板、但需追蹤**：SM-005 啟動時程與 npm scope 結論（F-8）；DOC-0075 對位差異 A-7 與目錄用字之修訂 PR；XK-DEC-0008「LeadFlow 首驗」與 RMP 首驗順序；兩舊案（Little Me、御品園）合約對通用底座複用之確認。

---

## 5. 零敏資自檢與實查證據索引

- 本檔僅含架構規格、治理條文引用、核准清單與執行回執；無實作碼、無開發卡；未合併任何 PR。v1.0 撰寫時全程唯讀；v1.1 之建倉／標籤／分支動作僅限 `t701s2985` 核准範圍（第 6 章），**零 Force Push、零刪分支、零新增協作者／Deploy Key／PAT／workflow scope**。
- 所有金鑰、帳密、Token 皆以 `<placeholder>` 表示；未寫入任何真實憑證、個資、商務敏感資料或特定客戶／雇主資料。
- 實查指令（皆唯讀）：`gh repo list xk2022 --limit 50 --json name,isPrivate,defaultBranchRef`；`gh api repos/xk2022/<repo>／branches／commits／tags／git/trees／branches/main/protection`；`xk-ops-template` 之 `GET repos` 回 404；對三倉 main 淺層 clone 後 `git archive --format=tar HEAD | sha256sum`（與鎖檔一致）；RMP `release/dev@63f0698` 淺層 clone 後讀取 `backend/l1-lock.yaml、L1LockTest.java、pom.xml、docs/evidence/S4-02.md、S4-03.md、docs/08_development/stage4-plan.md`。
- 總部庫 `main@8659e4c` 淺層 clone 位置：`/tmp/l1-bootstrap-spec/hq`；RMP：`/tmp/l1-bootstrap-spec/check-rmp`；三倉 main 驗算 clone：`/tmp/l1-bootstrap-spec/l1/`（皆可丟棄、未推送）。
- 自檢命令與結果見交付回報（正則 0 命中＋人工複檢）。

---

## 6. 四倉開倉／標準化執行回執與遠端拓撲（2026-12-13 約 22:10，Asia/Taipei；C1-c 首次基線）

> 依董事長 `t701s2985` 方案 A（A1、B1～B3、C4-A、QA-MED-1）執行；工作目錄 `/tmp/l1-bootstrap-exec/<repo>`，git 身分僅於各工作目錄設為 `xk2022`。全部以一般 `git push` 新增 ref，**未 Force Push、未刪除或覆寫任何既有分支**。下表 SHA 皆為 `git ls-remote --heads --tags origin` 遠端讀回值。

### 6.1 `xk2022/xk-ops-template`（A1：全新開倉）

| 項目 | 結果 |
| --- | --- |
| 建倉 | `gh repo create xk2022/xk-ops-template --private --disable-wiki --description "XK SYSTEM L1 Operations & Deployment Templates (non-JAR)"` |
| 屬性讀回（`gh api repos/xk2022/xk-ops-template`）| `private: true`、`visibility: private`、預設分支 `main`、`has_pages: false`、`has_wiki: false`、`has_projects: false`、`has_issues: true`、`fork: false`、forks 0 |
| 初始化（R9 新倉 1 次直推例外，已用畢）| 單一提交 `be16f66f131cd15e8ebdef9c5b4ffdebd6ef0169`（Tree `28724de28b2d633659d662d52ad2a37664ec0e8f`；`git archive` SHA-256 `c84201837882e2f48fa803e1e7f69b8afd0734b17b411deed09fe81c82f45145`），內容僅 `README.md、AGENTS.md、.gitignore`（零程式、零範本、零憑證／個資）|
| `main` | `be16f66f131cd15e8ebdef9c5b4ffdebd6ef0169` |
| `dev` | `be16f66f131cd15e8ebdef9c5b4ffdebd6ef0169` |
| `release/dev` | `be16f66f131cd15e8ebdef9c5b4ffdebd6ef0169` |
| 權限 | 協作者僅 `xk2022:admin`、Deploy Key 0 |

### 6.2 三既有倉標準化（B1～B3、QA-MED-1）

| 倉 | `main`（＝新 `release/dev`）| `main` Tree | 舊 `dev`（凍結、分支保留）| 歷史標籤 `archive/legacy-dev-2026-12-13`（tag 物件 → 指向）| 分支數（前 → 後）| 協作者／Deploy Key／邀請 |
| --- | --- | --- | --- | --- | :-: | --- |
| `xk-base` | `0ad3599daea29bba2dcc1a2bfb3ef1e993ff9092` | `066d731d51b3` | `a4942a25de418eab2689efae58026302089deac2` | `fec7b69014f6` → `a4942a2` | 12 → 13 | `xk2022:admin`／0／0 |
| `xk-upms` | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `6429702e1da9` | `87ecc19f200ea1bde366edf3680e0dd42cd63e8a` | `78442b593fec` → `87ecc19` | 9 → 10 | `xk2022:admin`／0／0 |
| `xk-adm` | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b` | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `96df9ae01e31` → `f15abbc` | 8 → 9 | `xk2022:admin`／0／0 |

- 標籤說明：`Frozen legacy dev baseline per Chairman t701s2985 C4-A / QA-MED-1; branch preserved, do not delete`（annotated）。
- `release/dev` 建立前以 `git ls-tree -r --name-only origin/main` 驗證三倉 `main` 皆僅 `AGENTS.md、README.md`，**未帶入舊 `dev` 任何原始碼或 `docs/evidence` 檔**。
- 分支數增加 1 即新 `release/dev`；既有 main、dev 與全部 SM／OPT／doc 歷史分支 SHA 不變。
- RMP `backend/l1-lock.yaml` 四項 `commit` 現值（三倉 `main` SHA）恰等於新 `release/dev` 起點，但**仍屬佔位追蹤值、維持 `PENDING`**（§2.6 ②），須待 Wave 1～3 實作經 PR 進 `release/dev` 並 PASS 後整項替換。

### 6.3 Wave 1 啟動條件確認

| 條件 | 狀態 |
| --- | --- |
| 董事長核准 A1、B1～B3、C1～C6 | ✅ `t701s2985` |
| `xk-base` 具 `main／dev／release/dev`、舊 `dev` 已凍結標籤 | ✅ |
| C1-a 例外登記（到期 2027-01-12）與 C1-d 憑證現況 | ✅ 已載本包；協作者／Deploy Key 實查合規 |
| 本修訂版（XK-DOC-0076）總部庫 PR 經 QA／SECURITY 複驗並 `--merge` 合入 | ⏳ 待複驗（不阻斷工程部開始 W1-A 工作分支，但 Wave 1 出口前須合入）|
| G0 ADR（鎖檔欄位命名 LOW-7、相似度門檻 LOW-6）| ⏳ Wave 1 出口（鎖定 SHA）前須定稿 |

**結論**：開倉／標準化前置已完成，**具備啟動 Wave 1 `xk-base` 條件**。注意：三倉 `dev` 仍為舊 SM 碼（已凍結標籤、不可 Force Push），Wave 1 首批工作分支請自 `release/dev`（＝乾淨 `main`）切出，PR 進 `dev` 的方式見 §6.4 D-1。

### 6.4 待總經理裁示（不阻斷建倉結果）

- **D-1 新骨架 PR 目標分支**：既有三倉 `dev` 仍為舊 SM 碼（已凍結標籤）。因禁止 Force Push，**推薦 A**：Wave 1～3 骨架工作分支自 `release/dev` 切出，**首個 PR 以「移除舊碼」PR 合入 `dev`**（`git rm` 舊樹＋相似度／gitleaks 證據，雙父 `--merge`），使 `dev` 回到乾淨狀態後再進骨架 PR；B：骨架 PR 直接以 `release/dev` 為整合基準（偏離 XK-DOC-0046 分支流，不推薦）。

## 7. 品保與資安部覆核意見修補對照（v1.0 → v1.1）

| 編號 | 修補內容 | 落點 |
| --- | --- | --- |
| SEC-MED-1 ① | 30 日例外登記，起日 2026-12-13、到期 2027-01-12，不自動續期 | §2.0 分支保護列、§2.8 C1-a、核准單 C1 |
| SEC-MED-1 ② | 消費端 GATE 2 重算 SHA-256／Tree、驗 `release/dev` 祖先與雙父 `--merge` | §2.8 C1-b、Wave 4 驗收 ① |
| SEC-MED-1 ③ | 每 Wave 出口與晉升前後遠端拓撲稽核 | §2.8 C1-c、§3.4 引言、Wave 0 出口、§6（首次基線）|
| SEC-MED-1 ④ | 不增協作者／Deploy Key／PAT／workflow scope | §2.8 C1-d、§6 實查 |
| SEC-MED-1 ⑤ | 異常直推或新協作者立即複核、升級觸發 | §2.8 C1-e、`xk-ops-template` AGENTS.md 第 5 條 |
| QA-MED-1 | 舊 `dev` 凍結為歷史標籤（留存不刪、禁 Force Push）；`release/dev` 一律自乾淨 `main` 建立 | §2.0 新增列、§2.1～§2.3 標準化動作、核准單 B1～B3、§6.2 |
| LOW-1 | 「1 次直推例外見 §2.6」更正為 §2.4 | §1.2 |
| LOW-2 | 相似度檢查改引核准單 C4-A 與 §2.9 | Wave 1 驗收 ⑧ |
| LOW-3 | DB TLS 伺服器端 `ssl_min_protocol_version = 'TLSv1.3'` 納入驗收與範本 | §2.4 目錄、Wave 1 ③、Wave 3 ⑧ |
| LOW-4 | 外部整合明確列舉（Pages／Wiki／Projects 關閉、Issues 保留）| §2.4 建倉規格、§6.1 讀回 |
| LOW-5 | 「6 項落差」更正為「8 項（F-1～F-8）」| §0 ③ |
| LOW-6 | 相似度工具（jscpd、`git diff --find-renames=50%`）與量化門檻 | §2.9、核准單 C4 |
| LOW-7 | 鎖檔欄位命名對照與 G0 ADR 定稿要求 | §2.5 |
