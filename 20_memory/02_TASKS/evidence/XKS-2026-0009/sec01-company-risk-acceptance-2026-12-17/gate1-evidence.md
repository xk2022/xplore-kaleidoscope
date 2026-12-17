# SEC-01 全公司風險接受條文（RA-2026-001）GATE 1 證據

- 案件：XKS-2026-0009｜總部庫 xplore-kaleidoscope｜分支 `doc/XKS-2026-0009-sec01-company-risk-acceptance` → PR 進 `main`
- Base：`origin/main` = `09a2c899a528397dd8781c93bea06642f682fcea`
- 依據：董事長 2026-12-17 09:09（Asia/Taipei）裁示「修改公司文件，全部專案掠過」（總經理轉達）
- 狀態：已核准（董事長 2026-12-17 09:09「修改公司文件，全部專案掠過」、09:10「直接合併」（Asia/Taipei），於總經理對話中裁示）；合併進 `main` 由總經理依董事長 09:10 裁示執行，合併進 `main` 時生效，工程開發部不合併
- 分支命名：任務指定 `docs/...`，但 XK-DOC-0046 §1 規定工作分支 type 限 feat、fix、doc、ci、hotfix，B 級文件一律 `doc/<XS或XKS編號>-<slug>`，故改用 `doc/` 前綴
- 執行者自測：XK 工程開發部（本檔為 GATE 1 自測證據，不構成獨立覆核）

## 1. 條文落點

正文只放一處：`06_engineering/QUALITY_GATES.md` §8（XK-DOC-0083，品保 GATE 主題唯一正文，GATE 2 由品保與資安部依本檔執行）。其他文件只加引用。未新增頂層目錄（XK-DOC-0048）。

## 2. 全倉搜尋與命中分類

搜尋（不分大小寫）關鍵字：SCRAM、CVE-2026-53712、53712、pgjdbc、42.7.15、SEC-01、channelBinding、BLOCKED_SECURITY；範圍為全倉（排除 .git）。

### (a) 正式規範：已補條文或引用

| 檔案 | 命中／相關位置 | 處理 |
| :-- | :-- | :-- |
| `06_engineering/QUALITY_GATES.md` | :59（技術公版 DB TLS）；§4 GATE 2 常駐必查項 | 新增 §8 條文正文 RA-2026-001；§4 第 3 項加引用；§7 加 v1.1 紀錄 |
| `10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md` | :44 §三第 4 項（限 Little Me、御品園兩案 SCA-EX-001，釋出後 14 天內升版） | §三第 4 項下加「後續裁示」引用，原文保留 |
| `06_engineering/shared-module-inventory.md`（XK-DOC-0072，upms 盤點正文） | :431-432「BLOCKED_SECURITY保持」 | 第 2 項下加「後續裁示」引用，原文保留 |
| `06_engineering/shared-module-development-standard.md`（XK-DOC-0071） | :101「風險接受不自動跨庫繼承」；:136「既有 JDBC HIGH…重新判定」 | 兩處加引用 |
| `06_engineering/shared-modules-product-plan.md` | :630「JDBC及既有安全hold…未解除阻擋適用整合／發布」 | 加引用 |

### (b) 不修改

| 檔案 | 命中位置 | 不修改原因 |
| :-- | :-- | :-- |
| 06_engineering/architecture.md | :73、:78、:96 | 技術公版 DB TLS（verify-full、channelBinding、RSA／ECDSA）規範，未規定 SEC-01 阻擋；補償控制照常強制 |
| 06_engineering/development-workflow.md | :87、:251、:308 | 泛稱 BLOCKED_SECURITY 狀態契約，未點名 SCRAM／CVE；RA-2026-001 已載明 SEC-01 相關判定以條文為準 |
| `06_engineering/shared-module-development-standard.md` | :122 | DB TLS 驗證要求，非阻擋 |
| `06_engineering/shared-modules-product-plan.md` | :112-121、:173、:503 | DB TLS 設計與 pgJDBC 42.7.15／SCA-EX-001 鎖版記載 |
| 06_engineering/shared-capability-catalog.md | :136、:137 | DB TLS 測試要求 |
| 06_engineering/xk-l1-foundation-module-blueprint.md、06_engineering/l1-bootstrap-initiation-pack.md | 多處 | channelBinding／scram-sha-256 伺服器設定或 pgJDBC 42.7.x 版本，非阻擋 |
| `06_engineering/shared-module-inventory.md` | :77、:245、:374、:591、:1040、:1238、:1354、:1616、:1929 | 2026-12-14 唯讀盤點的時點紀錄；於 :432 後統一加引用，歷史紀錄保留 |
| 10_decisions/README.md | :58 | 決議索引摘要 |
| 10_decisions/2026-12-08-infra-002-v9.md | :29 | 泛稱 BLOCKED_SECURITY 狀態 |
| 11_templates/pre-merge-checklist.md | :95、:122 | DB TLS 檢查項 |
| 11_templates/stage3-security-mandatory-arch-audit-template.md | :46、:77 | 此處 SEC-01 指 OWASP「存取控制與認證」，與本案 SEC-01（CVE-2026-53712）編號同名但不同事項 |
| doc/99_archive/04_engineering/architecture.md | :30 | 已封存歷史文件 |
| 20_memory/**（36 檔，清單如下） | — | 總經理維護的動態記憶、專案歷程、UAT 例外單、日誌與 XKS-2026-0009 保存證據（含 upms-baseline.md／.json 保存快照），屬歷史／證據紀錄；upms-baseline.md 的正式盤點正文已在 `06_engineering/shared-module-inventory.md` 處理 |

20_memory/** 命中清單：

- `20_memory/02_TASKS/active/XKS-2026-0002.yaml`
- `20_memory/02_TASKS/active/XKS-2026-0003.yaml`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/adm-baseline.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/adm-baseline.md`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/base-baseline-api.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/base-baseline.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/base-baseline.md`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/catalog-candidate.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/catalog-fully-resolved.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/catalog-integrated.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/dependency-assessment.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/dependency-assessment.md`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/dependency-official-docs.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/dependency-official-metadata.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/dependency-source-poms.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/extension-security-comment-ssot.md`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/extension-security-review.md`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/shared-foundation-v2-complete.diff`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/upms-baseline.json`
- `20_memory/02_TASKS/evidence/XKS-2026-0009/workspace-2026-12-15/files/upms-baseline.md`
- `20_memory/03_PROJECTS/PROJ-2026-002-little-me/SEC-EX-LM-UAT-001.md`
- `20_memory/03_PROJECTS/PROJ-2026-002-little-me/stage4-pr-tracking.md`
- `20_memory/03_PROJECTS/PROJ-2026-002-little-me/uat-deployment-change-ticket-and-precheck.md`
- `20_memory/03_PROJECTS/PROJ-2026-003-yupinyuan-bento/SEC-EX-YPY-UAT-001.md`
- `20_memory/03_PROJECTS/PROJ-2026-003-yupinyuan-bento/uat-deployment-change-ticket-and-precheck.md`
- `20_memory/03_PROJECTS/XKS-2026-0006-longtong/stage1-arch-legacy-addendum.md`
- `20_memory/03_PROJECTS/XKS-2026-0006-longtong/stage1-audit-and-prd-draft.md`
- `20_memory/03_PROJECTS/XKS-2026-0006-longtong/stage2-contract-draft.md`
- `20_memory/03_PROJECTS/XKS-2026-0006-longtong/stage2-quotation-draft.md`
- `20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/project-initiation-assessment.md`
- `20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/stage1-audit-and-prd-draft.md`
- `20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/stage1-intake-6plus3-form.md`
- `20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/stage2-visual-proposal-deck-draft.md`
- `20_memory/03_PROJECTS/XKS-2026-0008-rotaract-rmp/stage3-architecture-db-api-spec-draft.md`
- `20_memory/04_DAILY_LOG/2026-12-12.md`
- `20_memory/04_DAILY_LOG/2026-12-14.md`

## 3. GATE 1 結果

| 檢查 | 結果 |
| :-- | :-- |
| 相對連結檢查（變更文件全部相對連結與錨點） | 通過：變更後 48 個相對連結、0 個失效；Base 版本同 5 檔 41 個連結、0 個失效；新增 6 個 RA-2026-001 連結（含錨點）全部可解析 |
| Gitleaks --no-git 全倉 | 0 命中（no leaks found） |
| Gitleaks git 模式 origin/main..HEAD | 0 命中（no leaks found） |
| Gitleaks git 模式 origin/main 全歷史（參考） | 0 命中；未發現既有 40 位 SHA 誤判 |
| 程式測試 | 不適用（純文件變更） |

Gitleaks 版本 8.30.1。未改寫歷史、未加 allowlist 或排除規則。最終 Head SHA 以 PR 本文為準（本證據檔提交後 Head 會更新）。

## 4. 狀態更新後重跑 GATE 1（總經理覆核 PR #125 後）

- 依總經理覆核意見，6 份檔案的「候選，待董事長核准」改為已核准／已生效，並移除「生效前 SEC-01 維持原狀／維持阻擋」條件句。
- 相對連結檢查：6 檔共 49 個相對連結（含錨點），0 個失效。
- Gitleaks --no-git 全倉與 git 模式 origin/main..HEAD：結果見 PR #125 留言與更新後 PR 本文；兩者皆須 0 命中。
