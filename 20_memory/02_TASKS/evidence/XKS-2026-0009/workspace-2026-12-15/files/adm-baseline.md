# XK-ADM Phase 1 唯讀工程基線

查核時間：2026-12-14T14:26:47.028705+00:00。本次只做固定來源、文件、Git object、既有證據讀回與清單整理；未安裝依賴、未執行測試／Build／Audit／封裝、未修改工程、未變更分支／設定／外部整合，新增現金支出 NT$0。這不是工程重構或治理生效聲明。

## 固定來源與 Repository

Repository [xk2022/xk-adm](https://github.com/xk2022/xk-adm)，ID 1478105432，Private，預設 main。

| 基線 | Commit SHA | Git Tree | 實際內容 |
| --- | --- | --- | --- |
| main／release/dev | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b0526cf7f0bf1100b39c1399e9529` | 僅 README.md／AGENTS.md 兩檔，無工程 |
| dev | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `45239c22f47b72acd2e58743f83047f75ada7689` | 175檔，React前端工程、測試與既有證據 |
| SM-005D auth candidate | `a50cf5de963149e2dea90ef3d46baaffd532b1b3` | `45239c22f47b72acd2e58743f83047f75ada7689` | Tree與dev完全相同，非dev祖先是歷史Squash所致 |
| archive tag object | `96df9ae01e318d32e0553c4ebb11110e5d62342f` | target `45239c22f47b72acd2e58743f83047f75ada7689` | annotated archive/legacy-dev-2026-12-13 指向同一dev；非正式版本Tag |

[固定工程樹](https://github.com/xk2022/xk-adm/tree/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded)；[固定AGENTS](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/AGENTS.md)。本次clone先遇sandbox proxy連線失敗，再以已授權網路成功取得完整Git history；`git fsck --full --strict` exit0，工作副本維持main且clean。未checkout其他分支，以git show／ls-tree／diff讀取遠端tracking refs。

## 分支、Tag、PR與未整合成果

共9個遠端分支；永久分支實存只有main、dev、release/dev，未見sit、uat、release/sit、release/uat、release/prod，亦無develop系列。所有API分支列表protected=false。所有分支與Tag固定如下；不得刪除來源分支或從舊文件分支整支覆蓋dev。

| Ref | Commit | Tree | 保存判讀 |
| --- | --- | --- | --- |
| `dev` | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `45239c22f47b72acd2e58743f83047f75ada7689` | Tree等同dev |
| `doc/SM-INFRA-002-adm-branch-version` | `505b3fcd6d97825d70b35bc917c97eb795ab08f1` | `c769c20a7c3635208637f688baacd2f617ed9821` | 僅治理文字候選 |
| `doc/SM-INFRA-002-dev-initialization` | `efd345893b58c228e7d4f2902d50ed4f72f4ba51` | `7cb59e06363364b64eaf5997fa850cfcf17b2945` | 僅治理文字候選 |
| `feat/SM-003-ADM-source-preservation` | `92b92c8319f886b38b4b169f863b7139910bc4d9` | `81c85de7aa7d9d8929dd47c6f0a6e4238936b6e9` | 保留歷史來源與原始證據 |
| `feat/SM-004B-adm-integration` | `d4dc4d06e4922621331d846cbab0d244cb43a0cc` | `454c3945bace6422562538e58f570cb5cdcd9778` | 保留歷史來源與原始證據 |
| `feat/SM-005B-adm-dev-integration` | `eed88fb33a0e92db1ecd68ecf173df6ed27b0593` | `95fb7ad02195caeb41c56e73e42c13437ed6971c` | 保留歷史來源與原始證據 |
| `feat/SM-005D-adm-auth-dictionary` | `a50cf5de963149e2dea90ef3d46baaffd532b1b3` | `45239c22f47b72acd2e58743f83047f75ada7689` | Tree等同dev |
| `main` | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b0526cf7f0bf1100b39c1399e9529` | 純文件錨點 |
| `release/dev` | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `fd6e8b8e280b0526cf7f0bf1100b39c1399e9529` | 純文件錨點 |
| `tag:archive/legacy-dev-2026-12-13` | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded` | `45239c22f47b72acd2e58743f83047f75ada7689` | Tree等同dev |

所有既有來源枝的前端路徑集合均包含於dev，沒有發現「舊枝有而dev完全無相同路徑」的前端檔案；這只是路徑集合檢查，不宣稱所有舊行為相容。SM-003→SM-004→SM-005B→SM-005D版本差異與原始測試/失敗仍須保留；歷史Squash使來源枝非dev祖先，不可據此誤判未整合或直接重新合併。SM-005D整棵Tree與dev完全相等，可直接證明該候選已保留於dev。

兩個PR均closed且有merged_at，沒有開啟中的PR：

| PR | 固定Base | 固定Head | 實際合併Commit／時間UTC | 結果Tree |
| --- | --- | --- | --- | --- |
| [#2](https://github.com/xk2022/xk-adm/pull/2) | `cb64824ada05e182a7c61060745cf337fd1d1b68` | `a50cf5de963149e2dea90ef3d46baaffd532b1b3` | `f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded`／2026-12-07T06:12:25Z | `45239c22f47b72acd2e58743f83047f75ada7689` |
| [#1](https://github.com/xk2022/xk-adm/pull/1) | `5ff44662ba9f12ac2cfd12f179d71fd1a40b0c2a` | `eed88fb33a0e92db1ecd68ecf173df6ed27b0593` | `cb64824ada05e182a7c61060745cf337fd1d1b68`／2026-12-07T01:42:31Z | `95fb7ad02195caeb41c56e73e42c13437ed6971c` |

PR #2有綁定a50cf5d的COMMENTED獨立技術審查（review6216443262），不是另一GitHub身分的APPROVED。本次不重審舊合併授權；舊PR明載條件式Squash並保留來源，實際dev提交為單親。未來依最新SSOT採標準Merge Commit，不能沿用舊Squash文字。dev README仍聲稱SM-005D「尚未合併」，與PR #2及Tree一致性不符，列歷史文字未同步。

## 實際套件與版本

單一 `frontend/package.json`，`@xk-system/admin-starter@0.0.0`、`private:true`、ESM；Node engine24.x、.nvmrc24。本機只讀版本命令得到Nodev24.22.3、npm11.19.1；repository採npm lockfile v3，無pnpm-lock／packageManager／npm workspaces。pnpm可執行檔存在於環境，但本次未執行，也不是本庫選定工具。

| 直接依賴 | package宣告 | lock實際版本 |
| --- | --- | --- |
| `react` | `^19.2.0` | `19.3.1` |
| `react-dom` | `^19.2.0` | `19.3.1` |
| `lucide-react` | `^0.577.0` | `0.577.0` |
| `@axe-core/playwright` | `^4.11.0` | `4.14.1` |
| `@eslint/js` | `^9.39.0` | `9.39.5` |
| `@playwright/test` | `^1.58.0` | `1.65.2` |
| `@tailwindcss/vite` | `^4.2.0` | `4.3.5` |
| `@testing-library/jest-dom` | `^6.9.0` | `6.9.1` |
| `@testing-library/react` | `^16.3.0` | `16.3.3` |
| `@testing-library/user-event` | `^14.6.0` | `14.6.14` |
| `@types/node` | `^24.0.0` | `24.19.4` |
| `@types/react` | `^19.2.0` | `19.3.3` |
| `@types/react-dom` | `^19.2.0` | `19.3.0` |
| `@vitejs/plugin-react` | `^5.1.0` | `5.2.0` |
| `eslint` | `^9.39.0` | `9.39.5` |
| `eslint-plugin-react-hooks` | `^7.0.0` | `7.1.1` |
| `eslint-plugin-react-refresh` | `^0.4.26` | `0.4.26` |
| `globals` | `^17.0.0` | `17.15.0` |
| `jsdom` | `^28.0.0` | `28.1.0` |
| `prettier` | `^3.8.0` | `3.10.2` |
| `tailwindcss` | `^4.2.0` | `4.3.5` |
| `typescript` | `~5.9.3` | `5.9.3` |
| `typescript-eslint` | `^8.56.0` | `8.74.0` |
| `vite` | `^7.3.0` | `7.3.8` |
| `vitest` | `^4.0.0` | `4.1.12` |

[package.json](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/package.json) SHA-256 `021db8383956a145ea23930dda1a924d9cceee41e477c7cccd865a112b663546`；[package-lock](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/package-lock.json) SHA-256 `0e8aaa48f839b628554f32a34c2b49eddf221049d0824080a49912566d84cc46`。React／react-dom仍列一般dependencies而非peerDependencies；未見內部@xk套件相依。Vite建置為應用，沒有library build、exports／types／files、宣告輸出（tsconfig noEmit=true）或本機npm pack/乾淨消費端驗收。本庫無backend、Migration、Maven工程；DB執行責任N/A，不能據此宣稱資料庫或跨租戶測試通過。

## 既有能力保留矩陣

以下以程式檔查證，未以README規劃推定實作。

| 能力 | 實際狀態與證據 | 遷移／保留建議 | 限制 |
| --- | --- | --- | --- |
| API與HTTP契約 | `IMPLEMENTED_LEGACY_CONTRACT`：四欄回應、runtime validator、分頁、型別守衛、GET/POST/PUT/DELETE、Abort及安全錯誤訊息；[api.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/types/api.ts)、[http-client.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/lib/http-client.ts) | 移至api-client；保留嚴格驗證，另設語意錯誤碼相容遷移 | 只接受0000/E數字碼與+08:00 timestamp，拒絕語意錯誤碼；存在import.meta.env耦合 |
| 登入與Session | `IMPLEMENTED_WITH_HOLDS`：Login/CurrentUser/記憶體Bearer/HttpOnlyRefresh/CSRF/401一次重試/403權限重載/登出確認/跨分頁WebLocks；[auth-session.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/auth-session.ts)、[AuthProvider.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/AuthProvider.tsx)、[LoginPage.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/LoginPage.tsx) | 移至auth-session；保留因果順序、撤權、租戶一致性與瀏覽器安全限制 | 預設未啟用；依賴既有UPMS API；Secure Context WebLocks不支援時拒絕；非SSO服務 |
| RBAC | `IMPLEMENTED_UI_ONLY`：hasPermission/Any/All、未載入與未知權限預設拒絕、精確p_action_resource比對；[PermissionProvider.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/PermissionProvider.tsx)、[PermissionGuard.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/PermissionGuard.tsx)、[use-permission.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/use-permission.ts) | 移至rbac；保留後端權威及撤權時受保護內容移除 | 前端Guard不替代後端授權；語意與UPMS契約需相容驗證 |
| CRUD框架 | `IMPLEMENTED_COMPONENT_AND_NARROW_USER_ADAPTER`：查詢/分頁/排序/載入/空/錯誤/重試/權限按鈕；Users查詢建立名稱更新與密碼Step-up軟停用；[StandardCrudPage.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/crud/StandardCrudPage.tsx)、[auth-session.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/auth/auth-session.ts)、[UserManagementPage.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/UserManagementPage.tsx) | 保留泛型介面與回呼，按ui/admin-shell/api adapter責任遷移 | 匯出/刪除等通用按鈕不代表後端API存在；Users無啟用、硬刪除或匯出API |
| Layout與導覽 | `IMPLEMENTED_COMPONENT_STATIC_NAV`：可收合sidebar、行動drawer、focus trap/Escape、breadcrumb/header actions/navItems注入；[AdminLayout.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/layout/AdminLayout.tsx)、[IdentityConsole.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/IdentityConsole.tsx) | 遷移admin-shell/ui；品牌與宿主導覽以可配置介面處理 | 沒有router套件、動態選單API、menu管理CRUD或後端menu服務 |
| Dictionary | `IMPLEMENTED_CACHE_ADAPTER_CONTRACT_PENDING`：批次字典Adapter、30分鐘TTL、併發合併、失效重載、依User/Tenant/Membership/Org/Permissions隔離；[DictionaryProvider.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/DictionaryProvider.tsx)、[dictionary-cache.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/dictionary-cache.ts)、[dictionary-adapter.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/features/dictionary/dictionary-adapter.ts)、[IdentityConsole.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/IdentityConsole.tsx) | 保留正式可替換契約及快取；不憑空補後端API | 舊預設POST dictionaries/batch adapter存在；IdentityConsole明確注入pendingAdapter，正式service未確認 |
| 設計tokens與基礎UI | `IMPLEMENTED_APPLICATION_CSS`：集中theme色彩與字體、btn/field/card等共用類；[index.css](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/styles/index.css)、[StandardCrudPage.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/components/crud/StandardCrudPage.tsx) | 遷移design-tokens/ui並允許宿主品牌配置 | 非獨立design-tokens包；元件及App仍含XK品牌字樣，需分類可配置 |
| DEV展示 | `IMPLEMENTED_DEV_ONLY`：合成商品記憶體CRUD/CSV/角色與狀態展示、DEV條件式動態載入；[DevelopmentDemo.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/DevelopmentDemo.tsx)、[demo-data.ts](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/pages/demo-data.ts)、[App.tsx](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/frontend/src/app/App.tsx) | 遷移隔離playground與fixtures，保留Production排除測試 | 展示功能不能視為產品實作或產品UAT |
| i18n | `NOT_IMPLEMENTED`：未見i18n資源/包/locale provider；未見實作檔 | 規劃集中既有中文文案與翻譯API；不得宣稱已多語 | 需明確i18n最小契約與驗收，沒有現成實作 |
| Menu管理 | `NOT_IMPLEMENTED_BEYOND_STATIC_NAV`：僅NavigationItem[]與手機menu按鈕；未見實作檔 | 規劃可選宿主導覽契約；不授權自建menu後端 | dynamic menu、menu CRUD、權限樹服務未實作 |
| Job／排程管理 | `NOT_IMPLEMENTED`：字典TTL scheduler僅為快取timer，非Job引擎；未見實作檔 | 只列未來能力選項，另案確認需求及授權 | 沒有Job backend/frontend console，不能列保留已實作能力 |

特別是字典：cache、Provider、可替換adapter確有實作，但IdentityConsole預設pendingDictionary明確拒絕；不能把舊adapter呼叫路徑視為已存在官方service。使用者管理真實adapter僅使用既有Users query/create/name-update及Step-up soft-disable；generic CRUD匯出按鈕與DEV CSV不代表正式匯出API。

## 前端能力選項目錄（規劃，非新增授權）

- **tsconfig**：現有frontend/tsconfig.json；共享編譯設定；現有noEmit不輸出型別。
- **eslint-config**：現有frontend/eslint.config.js與prettier設定；共享lint設定；與runtime包分離。
- **design-tokens**：現有styles/index.css；從應用CSS抽離且允許宿主品牌。
- **api-client**：現有types/api.ts與http-client.ts；API型別/驗證/transport；須分server-safe與Vite/browser耦合。
- **auth-session**：現有AuthSession/AuthProvider/LoginPage；Browser-only生命週期，UI可組合。
- **rbac**：現有PermissionProvider/Guard/hook；UI授權消費；後端權威。
- **ui**：現有CRUD/基礎樣式/表單/對話框組合；React peerDependencies與可存取性。
- **admin-shell**：現有AdminLayout/IdentityConsole組合；宿主注入路由/導覽/品牌；非動態menu服務。
- **i18n**：未實作；語言資源/provider待明確設計。
- **playground**：現有DevelopmentDemo可遷移；隔離DEV驗收應用，非對外部署。
- **dictionary契約與快取**：現有features/dictionary；保留能力；歸屬api-client/ui或未來獨立包需設計確認，未授權新增第十包。
- **menu／job／系統參數／通知／檔案／設定／audit UI**：本盤點未證實實作；只列規劃選項；不得新增未確認業務或假造API。

上述歸屬僅供V2設計對照，不宣稱已建立目標artifact，不授權新增第十個套件或額外業務。server-safe候選為純API型別／驗證／transport核心，現有http-client依import.meta.env，須拆除Vite耦合後再驗證；AuthSession／React hooks／Layout依賴DOM/WebLocks，屬browser-only。中文文案目前散在元件，i18n能力尚未實作。

## 本次驗證與歷史證據區分

本次僅執行Git完整性／Tree與檔案集合比較、runtime版本讀取、保存的JSON與gzip結果解讀、雜湊核對。SM-005D受測輸入manifest38項逐blob SHA-256均與當前dev一致；這證明來源連續性，不是本次重新測試或漏洞資料庫仍無命中。

| 項目 | 保存的歷史證據 | 本次狀態 |
| --- | --- | --- |
| typecheck／lint／2種Production build | SM-005D commands及acceptance記exit0 | NOT_RUN；只讀回 |
| Vitest | raw JSON98 total／98pass／0fail | NOT_RUN；不加計原74或覆核重跑24 |
| Browser | raw3（1隔離leaf-pin TLS＋2真HTTPS/PG GUI）＋原8；0unexpected／skip／flaky | NOT_RUN；只讀回，合成隔離環境不等於產品UAT |
| 原契約元件 | 保存3case＋strict typecheck | NOT_RUN |
| npm audit | 歷史0公告命中，範圍npm registry依賴 | NOT_RUN；不是新SCA、完整OSV或平台稽核 |
| SBOM | SM-004保存CycloneDX1.5、295 installed components | 未重建；版本/供應鏈狀態未重新確認 |
| npm pack／乾淨消費端／exports | 未找到有效套件驗收 | NOT_RUN／缺口 |
| 遠端CI | 本次Actions runs API total_count=0 | 不得稱CI_PASS |

固定證據：[acceptance](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/acceptance.json)、[unit raw](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/unit-results.json.gz)、[GUI raw](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/real-gui-results.json.gz)、[既有browser raw](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/existing-e2e-results.json.gz)、[受測輸入](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/tested-inputs.json)、[歷史獨立覆核](https://github.com/xk2022/xk-adm/blob/f15abbc60e2f8aeeb5e0b8385232ba13f4c6bded/docs/evidence/sm005d/independent-review.json)。歷史報告中的工作區路徑不保證舊artifact bytes仍存在；本輪沒有重建dist或重算歷史產物digest。

## 安全、法律、分發、治理阻擋

- **CONTRACT／BLOCKED_FOR_STABLE_DICTIONARY_AND_UNDEFINED_APIS**：正式Dictionary/其他業務CRUD/API缺值；不要將Adapter與DEV展示當已實作後端。
- **CONTRACT_COMPATIBILITY／MIGRATION_REQUIRED**：existing isApiResponse regex and HTTP success code are legacy0000/Edddd; semantic errors currently rejected。
- **SECURITY／UPMS_REVALIDATION_REQUIRED**：歷史UPMS pgJDBC HIGH與MFA/NAT gates保留；ADM npm audit歷史0命中不解除，也非本次新掃描。
- **LEGAL_DISTRIBUTION／LICENSE_REVIEW_PENDING**：root LICENSE與package license未配置；private保存不等於對外分發授權。
- **PACKAGING／NOT_READY**：單一Vite應用；缺workspaces/packages/playground/exports/types/peerDependencies/npm-pack clean-consumer證據。
- **GIT_GOVERNANCE／OLD_TEXT_UNSYNCHRONIZED**：main只有README/AGENTS，AGENTS V7 pending；dev歷史四分支/Squash/NO_REMOTE文字與最新SSOT不同，舊紀錄保留但不可再執行。
- **PLATFORM／INTEGRATION_NOT_VERIFIED**：main/dev protected=false；rulesets403方案限制，protection403 integration權限；外部hooks/apps/deployment/billing完整現行管理確認缺，不能推定全部停用。
- **RELEASE／NOT_AUTHORIZED_NOT_READY**：無正式release/tag/package/deploy；archive tag只是歷史基線，非正式版本。

遠端設定已讀回 `allow_merge_commit=true`、Squash/Rebase=false、自動刪枝false、auto-merge=false。main／dev保護資訊protected=false；main protection API403 Resource not accessible by integration，rulesets403要求Pro或public。沒有改設定／升級／改公開。工作流原始碼僅非draft PR base=release/dev或release/prod，不含push/dispatch/schedule；現行main沒有workflow。Connector拒絕workflows collection與tags collection（400），因此workflow enabled狀態未補認；Tag以clone的Git refs核對。歷史hooks/deployments403仍為UNVERIFIED，未取得涵蓋Apps、Review Agent、DB Preview、計費的完整現行管理證據。

## 保存與恢復、下一步

本輪沒有工程改動，不存在需要回復的工程提交。固定dev、所有來源枝及archive tag均保留；未來重構先建立逐能力相容與淘汰證據，失敗用經覆核revert PR回復固定Tree，禁止reset／force／刪歷史。不同來源Commit但相同Tree必須分別記錄；不要將歷史Squash產生的非祖先狀態當成程式遺失。

工程重構仍依治理正式合併與讀回、生效條件及本輪授權邊界決定啟動。現有已核准內容不等於已穩定套件；不得標記100分、release-ready、正式UAT或發布完成。本盤點不自評工程成熟度，也不是獨立QA/資安PASS。現金支出0；本輪精確人時與Token計費未提供遙測，標未留存，不借用歷史10–14小時估算充當本輪工時。

機器可讀細項：`adm-baseline.json`；API讀回摘要：`adm-remote-evidence.json`。檔案僅在本機形成，須由主責按既有治理路徑安全Commit／Push並讀回，才能稱遠端交付。
