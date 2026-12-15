# XK-UPMS Phase 1 只讀工程基線

- 模式：只讀盤點；本輪未執行 build／install／test／Migration／SCA，未改任何遠端 ref、設定、PR、Tag。新增現金 NT$0。
- 查核日：2026-12-14 UTC；repo `xk2022/xk-upms` ID `1478104996`，private、default main，具 admin/push 讀回；all-state PR API回傳 `[]`，不是未合併成果不存在。
- 工作副本 `/workspace/engineering-baselines/xk-upms`；機器清冊 [upms-baseline.json](upms-baseline.json) 含全部refs、完整SHA/Tree、能力保留及逐檔blob/SHA256、135個歷史依賴身份、已保存原始測試證據與限制。

## 核心結論

**dev 是文件／規劃，不是有效工程來源。** `dev@87ecc19…` 只有 README、AGENTS、`doc/XK-UPMS Architecture Planning — Phase 1.md`；main/release/dev也只含文件。有效原始碼在永久未整合工作分支：`e02ff…`（原始正式來源保存）→ `91dcb…`（SM004安全／封裝修正）→ `b907…`（官方修補查核）→ `3777a09…`（workflow語法修正）。後三者相同runtime原始碼，3777對b907的backend差異為0。

可作後續能力盤點的最新完整工程候選為 [3777a09afcfc3256813506c8b8aaa09b006eef86](https://github.com/xk2022/xk-upms/commit/3777a09afcfc3256813506c8b8aaa09b006eef86)，Tree `30e9398474281a0a14d9e00d64d2fc62edc7a795`。這是**尚未整合、不能證明管理正式驗收通過**的候選；SM004摘要明載 `PENDING_MANAGEMENT_ACCEPTANCE`、`FUNCTIONAL_LOCAL_PASS_BLOCKED_SECURITY`。不得把重構理解為從空白dev刪除或忽略此分支的已實作能力。

另有 PoC `e8e3…`，不是上述正式工程線祖先，依賴非官方 `com.xk.poc:postgresql-scram:42.7.15-xk-poc.1`。必須保留來源／patch／授權紀錄作隔離參考，**不得合併或代替正式JDBC解除HIGH**。

## 全部遠端refs固定快照

| branch/tag | Commit SHA | Git Tree | main Java / test Java |
| --- | --- | --- | --- |
| `ci/SM-005E-upms-workflow-validation` | `3777a09afcfc3256813506c8b8aaa09b006eef86` | `30e9398474281a0a14d9e00d64d2fc62edc7a795` | 27 / 10 |
| `dev` | `87ecc19f200ea1bde366edf3680e0dd42cd63e8a` | `262c8e13173595348a108b1c1d05e32ebbcd8222` | 0 / 0 |
| `doc/SM-005E-upms-official-check` | `b90701649fe022bdf73e9a4e9098e5b994a112e9` | `05c65733c1692684bab2b64db4ffba565fa06fe6` | 27 / 10 |
| `doc/SM-INFRA-002-dev-initialization` | `2b5120c71610afb7a5dde55cb111d20c32eaf316` | `f123206a74cbab5b63a05c582bfcb5702c973d4a` | 0 / 0 |
| `doc/SM-INFRA-002-upms-branch-version` | `5210eae80a56a71b53ff2094ea3dc51cb9947f75` | `73fc59d77cc560dce8f97097b92ad7783b54595a` | 0 / 0 |
| `feat/SM-003-UPMS-scram-poc-preservation` | `e8e3d30c24e85296fff146192670d27eab9831ea` | `ecee935996733ae6c97a08628ff5d017d4eeb89c` | 27 / 10 |
| `feat/SM-003-UPMS-source-preservation` | `e02ff197c28cfc0c674e345f8b36ede862114750` | `673e06439e8b3a8cdfe113368caa1af650af6176` | 27 / 10 |
| `fix/SM-004C-upms-security` | `91dcb1a8a94c92a36320443705f6ab337af3a128` | `0f6e5ec3354ddd165e21d483d56cb5b8d67f4d9e` | 27 / 10 |
| `main` | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `6429702e1da9557f670d8b7e36691c5bd0dd9c88` | 0 / 0 |
| `release/dev` | `012c17ae72061b51bc6af3e9dce2df8792db4244` | `6429702e1da9557f670d8b7e36691c5bd0dd9c88` | 0 / 0 |
| `tag: archive/legacy-dev-2026-12-13` | `87ecc19f200ea1bde366edf3680e0dd42cd63e8a` | `262c8e13173595348a108b1c1d05e32ebbcd8222` | 0 / 0 |

僅一個註記archive tag：`archive/legacy-dev-2026-12-13`，tag object `78442b593fecdf9b0c087afb7f5bdf82b6c5e12c`，peeled commit等於dev。無正式版本tag。現況缺 `sit`、`uat`、`release/sit`、`release/uat`、`release/prod`；本輪未建分支。branch metadata均protected=false。不要為補八分支直接推共享分支或把程式併main。

## 實際工程、契約與依賴

最新工程候選為**單一 backend Maven可執行Spring Boot專案**，GAV `com.xk:xk-upms:0.0.0-SNAPSHOT`；不是已完成core/starter/tenant三artifact。27份main Java、10份test Java（含support），1份不可變Flyway V1，15張業務表。沒有frontend或npm套件，TypeScript在 `tests/contract` 使用固定ADM外部harness。`UpmsApplication`／Controller／JPA／JdbcTemplate／Security直接組裝，後續嵌入式Library需拆分並保留現有行為。

- POM明確：Java21、Boot4.2.0、pgJDBC42.7.15、bcprov-jdk18on1.87、固定 `com.xk:xk-base:0.0.0-SNAPSHOT`；Maven wrapper3.9.11、wrapper3.3.4。
- 歷史resolved/實體augmented身份135個（不含app root），包含 Spring7.1.0、Spring Security7.2.0、Hibernate7.4.15.Final、Flyway12.11.0、JDBC42.7.15、shaded SCRAM client/common3.2；不是本輪解析結果。
- BASE產物綁定為source `594adfc9265717c16900eb9c19ca12b38d9ec62b`／Tree `90c4a9f3cce6ec9404b9dee8aee79e1058c02d9c`，JAR `6a662afc02eab988eb050e9d5b24e9022b91451ec1c6b1144a28737ee18920f6`；保留source/POM/JAR綁定，不把同GAV snapshot當唯一可重建鎖定。
- 現行API `/api/v1`、four-field envelope、成功碼`0000`、數字錯誤碼`E0400…E1000`、PageResult七欄、CurrentUser九欄（含tenant/membership/organization），詳固定 [api-and-consumers.md](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/docs/api-and-consumers.md)。改語意碼需遷移／相容性證據，不能視為零破壞。
- V1 SHA256 `d494264bf36c554344d2e36edb3fda89ec73741c2dc868d14ac1704a26828a40`；已套用，不得回改。產品應統籌遷移順序；回復不能靠刪稽核／降級migration。本輪未驗升級／回復。

## 能力保留矩陣（提案，尚未工程變更）

| 能力 | 實際狀態 | 保留／遷移處理 | 固定程式證據 |
| --- | --- | --- | --- |
| Identity | IMPLEMENTED_SHARED_DOMAIN | MIGRATE_PRESERVE：Authenticated Principal/live Session/User/Membership/Tenant authority; not a dedicated Identity entity. | [IdentityAccessService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java)；[BearerAuthenticationFilter.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/BearerAuthenticationFilter.java) |
| User | IMPLEMENTED | MIGRATE_PRESERVE：User entity/repository/CRUD, activation, protected owner and no self escalation. | [UserEntity.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/entity/UserEntity.java)；[ManagementService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java) |
| Role | IMPLEMENTED | MIGRATE_PRESERVE：Tenant-scoped role CRUD, protected TENANT_OWNER, role assignments and last-owner concurrency. | [ManagementService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[ManagementConcurrencyTest.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/test/java/com/xk/upms/domain/identity/service/ManagementConcurrencyTest.java) |
| Permission | IMPLEMENTED | MIGRATE_PRESERVE：23 allowlisted permission codes, live permission resolution, grant subset checks. | [PermissionCatalog.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/PermissionCatalog.java)；[IdentityAccessService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java) |
| Session | IMPLEMENTED | MIGRATE_PRESERVE：Authentication_sessions, rotating refresh-token family, replay revoke, idle/absolute expiry and explicit revocation. | [AuthService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/AuthService.java)；[AuthenticationController.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/controller/AuthenticationController.java) |
| Credential | IMPLEMENTED_EMBEDDED | MIGRATE_PRESERVE：Argon2id password_hash plus refresh/StepUp hashes; not a standalone Credential domain/table. | [RuntimeConfig.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/RuntimeConfig.java)；[AuthService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/AuthService.java) |
| Group | PLAN_ONLY | PRESERVE_PLANNING_NO_NEW_FEATURE：Listed only in dev README roadmap; no Group class/API/table found in official source, PoC or reachable source-path history. | [README.md](https://github.com/xk2022/xk-upms/blob/87ecc19f200ea1bde366edf3680e0dd42cd63e8a/README.md) |
| Department | PLAN_ONLY | PRESERVE_PLANNING_NO_NEW_FEATURE：Listed only in dev README roadmap; no Department class/API/table found; Organization must not be silently renamed Department. | [README.md](https://github.com/xk2022/xk-upms/blob/87ecc19f200ea1bde366edf3680e0dd42cd63e8a/README.md) |
| Organization | IMPLEMENTED | MIGRATE_PRESERVE：Tenant-scoped parent hierarchy and membership organization association, composite FK isolation. | [ManagementService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[V1__create_identity_foundation.sql](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql) |
| Tenant | IMPLEMENTED_APPLICATION_ISOLATION_NO_RLS | MIGRATE_TO_OPTIONAL_TENANT_REQUIRES_DESIGN_AND_TEST：Existing code always tenant-scoped with memberships/composite FK/live authorization; no ENABLE/FORCE ROW LEVEL SECURITY or SET LOCAL implementation; cannot label stable V2 tenant. | [V1__create_identity_foundation.sql](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql)；[IdentityAccessService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/IdentityAccessService.java) |
| Membership | IMPLEMENTED | MIGRATE_PRESERVE：User↔Tenant membership, authorization_version, organization and roles; preserve even if not separately listed by new target modules. | [ManagementService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/ManagementService.java)；[V1__create_identity_foundation.sql](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/resources/db/migration/V1__create_identity_foundation.sql) |
| SecuritySupportingCapabilities | IMPLEMENTED | MIGRATE_PRESERVE：DB-persistent account/source throttling, trusted-proxy parsing, CSRF Secure HttpOnly refresh cookie, StepUp single-use grants, append-only transaction-bound audit, controlled offline bootstrap, production TLS fail closed. | [LoginThrottleService.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/domain/identity/service/LoginThrottleService.java)；[TrustedSourceResolver.java](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/backend/src/main/java/com/xk/upms/config/TrustedSourceResolver.java) |

Group／Department只在dev README路線圖，非既有已實作功能；保留設計資料，不補造能力、不擅自新增。Tenant目前是應用查詢／交易與複合FK隔離，V1與runtime source無ENABLE/FORCE RLS或SET LOCAL；V2預設單租戶＋選配tenant需另外設計與完整隔離測試，不得拿既有跨Tenant測試冒稱RLS17項通過。需保留Membership、Owner保護、撤銷、節流、StepUp及append-only audit等未列於新artifact名稱但實際有效的行為。

## 歷史驗收證據與本輪NOT_RUN

[SM004 final-summary](https://github.com/xk2022/xk-upms/blob/3777a09afcfc3256813506c8b8aaa09b006eef86/docs/evidence/sm004/final-summary.json)及其 `validation-evidence.tar.gz` 實際存在；本輪只讀archive 1527個members，18份JUnit suite XML分別屬online-verify-02與offline-verify-01，各9 suites共165 cases，fail/error/skipped皆0。兩輪同165案例，不是330。更早160／164案例歷史仍保留。

SM004另記錄46個packaged smoke斷言、89個OpenAPI靜態檢查、5個unique live-JS cases（每輪15子測試）、61個scanner合成回歸。這些是**歷史、指定來源、指定隔離環境**結果，不能累加成新的產品案例數或宣稱本輪PASS／真實產品UAT。本輪未重建Jar、未驗目前環境能重現、未做新SBOM／安全掃描；只讀驗證原始XML與既有摘要。

## 安全、法律與發布阻擋

1. **BLOCKED_SECURITY保持**：既有官方JDBC42.7.15實體內含SCRAM client/common3.2，GHSA-p9jg-fcr6-3mhf／CVE-2026-53712，HIGH、兩元件同一漏洞。2026-12-14 fresh GET再次確認[官方latest](https://github.com/pgjdbc/pgjdbc/releases/latest)仍REL42.7.15；[tag source:138](https://github.com/pgjdbc/pgjdbc/blob/REL42.7.15/pgjdbc/build.gradle.kts#L138)仍shaded3.2；[advisory](https://github.com/advisories/GHSA-p9jg-fcr6-3mhf)仍HIGH、未withdrawn、<=3.2、fixed3.3。這是當前metadata/source查證，非新binary/SCA結果，也非可達性豁免。
2. 正常TLS、既有42.7.14→15更新、BASE／UPMS重構、PoC使用3.4，均不自動解除官方候選HIGH。其他專案SCA風險接受單不自動適用本庫。原失敗／無效修補／scanner metadata失敗必須保留。
3. LICENSE只允許已授權XK內研；`LICENSE_REVIEW_PENDING`、external redistribution `NOT_GRANTED`。SM004精確metadata normalization／derived SBOM通過不等於法律分發核准。第三方wrapper、PoC patch原LICENSE/NOTICE不可刪改。
4. 正式MFA、NAT／正式proxy、正式環境、備份還原、管理驗收尚待；StepUp是密碼再驗證不是MFA。Dictionary Provider與完整GUI auth UX仍CONTRACT_PENDING／未完成；不得虛構API。
5. 不授權集中SSO、獨立身分服務、微服務部署、registry、remote package/tag/release、產品改碼。

## Git保存與外部整合基線

GitHub當下merge_commit=true，squash/rebase=false，delete_branch_on_merge=false。rulesets API為403「Upgrade to GitHub Pro or make public」方案限制原生證據，不是已完成保護／補償。workflow registry有active ID443563563；唯一既有run [47729959663](https://github.com/xk2022/xk-upms/actions/runs/47729959663) 為2026-12-07 doc push語法失敗，不能標CI_PASS。最新3777 YAML僅release/dev、release/prod非Draft同庫PR，要求外部fixed fixture fail-closed；尚未對齊完整四個release白名單，原始失敗留存。main/dev沒有workflow檔，不能據此說全repo完全停用Actions。

hooks GET仍403 UNKNOWN；安裝Apps、外部deploy/Agent/Autofix、DB分支/Migration/Preview、計費與超額控制未由本輪證實。原preservation records明言hooks/deployments UNVERIFIED，不補認安全基線PASS。純讀盤點可繼續；後續push/PR需依DOC0046/0068確認此repo有效一次性管理基線或最小補證，不擅改外部整合。

## 恢復方案與下一步

保留上表所有遠端refs與fixed trees；重構前以最新版正式工程來源建立新的受控工作分支並逐項遷移，不覆寫原分支、不force push、不刪archive tag。保留dev規劃文件、正式工程來源線、隔離PoC及歷史FAIL。恢復採新的審查修正／revert或重新引用固定已驗收source/artifact；不是reset共享歷史。本輪未執行復原演練，必要DB回復仍待驗。

下一階段依賴：治理正式合併並讀回／適用決策確認、UPMS有效來源選定、數字碼相容遷移、單租戶與選配tenant拆分、RLS與完整隔離、BASE API/SPI與固定產物、外部保存基線、HIGH與法律阻擋處理。上述未完成不阻止保存安全WIP，但不允許標穩定／正式發布。
