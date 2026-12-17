---
id: XK-DOC-0071
kind: document
title: 共用模組開發規範
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "2.1"
source: "既有 XK-DOC-0071 v1.2；XK-DEC-0012；XKS-2026-0009（暫稱 XK-SM-V2-MASTER）董事長 Q1=B／Q2=A／Q3=A／Q4=B 管理決策"
decision:
  - XK-DEC-0008
  - XK-DEC-0009
  - XK-DEC-0011
  - XK-DEC-0012
  - XK-DEC-0013
related:
  - XK-DOC-0066
  - XK-DOC-0069
  - XK-DOC-0072
  - XK-DOC-0045
  - XK-DOC-0040
  - XK-DOC-0046
  - XK-DOC-0068
  - XK-DOC-0074
---

# 共用模組開發規範 V2.0（治理修訂候選）

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

> **本輪發布前驗收限定**：2026-12-14戰略A/A/A/A僅核內容與候選協調，本次只文件，不執行工程／Build／本機封裝／固定快照交付。下列Phase工程條文為前輪V2設計及未來經相應啟動授權階段的規範，不是本輪完成聲明；文件生效也不等於此次工程開工令。正式QA／Security與最終Head核准仍待適用角色與董事長。

本規範補充 [APP 開發](app-development-standard.md)、[架構](architecture.md)、[API 與資料](api-and-data.md)、[測試與發布](testing-and-release.md)，保留未被本次正式 ADR 明確修訂之既有決議。`status: confirmed` 保留既有規範文件身分，不表示工作分支 V2 文字已發布；本次修訂以 `publication_status`、實際合併、讀回與生效證據判定。治理生效前，不得據此啟動工程重構。本次延續交辦明確允許Phase1／1A／1B必要唯讀盤點與技術評估先行；不含工程改碼、Build或新依賴採用。

> **沿革**：原編號 `XK-DOC-0067` 因撞號於 2026-12-11 重編為 `XK-DOC-0071`。本版在既有正式規範內修訂，不建立平行規範。採用依據、取捨及授權邊界見正式 ADR [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md)，工單為 `XKS-2026-0009`，暫稱 `XK-SM-V2-MASTER` 不代替正式配號。

## 0. 文件分工、範圍與生效門檻

| 文件 | 唯一維護責任 |
| --- | --- |
| [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`） | 核心三底座定位、ADMIN 七模組上限、擴充藍圖、三振法則及適用例外 |
| 本規範（`XK-DOC-0071`） | Library 工程結構、artifact／workspace 封裝邊界、契約、驗收、版本及發布準備 |
| [Repository 盤點](shared-module-inventory.md)（`XK-DOC-0072`） | 固定時間與 SHA 的實際現況；保留歷史快照，不把目標當已實作 |
| [SM 任務卡](shared-module-roadmap.md)（`XK-DOC-0069`） | 實際任務、依賴、覆核及狀態；管理核准不等於工程完成 |
| [共用模組產品規劃](shared-modules-product-plan.md)（`XK-DOC-0074`）與正式 ADR | 採用依據、取捨、歷史路線及逐條修訂關係 |
| [Git 治理](development-workflow.md)／[工程持久化](engineering-persistence.md)（`XK-DOC-0046`／`0068`） | 三級寫入、分支、合併、V9 L0～L4、發布分權、外部安全基線及必要證據保存 |

本次決策為 **Q1=B 完整 V2 架構、Q2=A 完整八分支與 Library 驗收語意、Q3=A 庫內統一／跨庫獨立版本、Q4=B 三庫全面重構**。工程庫僅 `xk2022/xk-base`、`xk2022/xk-upms`、`xk2022/xk-adm`。全面重構涵蓋既有能力、契約、測試、套件工程與治理的完整重整，不代表刪除重寫所有程式或增加未確認業務功能。

治理修訂限 `xplore-kaleidoscope` 及 `company-brain-docs`；後者僅維護必要工程指引及正式規範引用，不複製本文技術正文。Phase 0／0A 先完成最新 main、AGENTS、索引、開啟中 PR 與生效證據查核、逐條衝突矩陣、正式 ADR、B 級 `doc/*` PR、獨立 QA／Security 覆核、候選 Head／Merge Tree／完整差異及董事長核准。AI 不得自行合併 B 級 PR。治理實際合併、遠端 Commit／Tree 讀回及生效條件確認，並取得對應工程啟動授權後，才可開始工程實作。Phase1／1A／1B必要唯讀基線及Phase0B目錄依最新交辦於本輪先行，原未執行標示只保留為前輪歷史，不擴張工程授權。

文件、索引、核准與實際合併不一致時，列精確衝突及缺口，不自行補認正式生效。矩陣區分「無衝突」「本次管理決策已授權修訂」「需額外管理決策」「歷史文字未同步」「證據不足」。

本次不授權修改 Little Me、FoodFlow、Logistics、Rotaract、LeadFlow 或其他產品程式；不新建 Repository、不採購、不付費升級、不部署、不修改外部整合設定、不啟用 Registry、不發布遠端套件、不建正式 Tag、不執行 release 晉升。新增現金支出 **NT$0**。`xk-adm-backend`、集中 SSO、獨立身分服務、微服務部署、L2 行業模板及新業務功能不在首批工程範圍。

## 1. 責任、依賴與能力保留

三底座及 ADMIN 與 TOM／FMS 的定位仍依 `XK-DOC-0066`。ADMIN「核心三＋擴充四」之七模組上限指資產／領域模組，不是庫內 Maven artifact 或 npm workspace 數量上限；本次拆包不擴增已核准領域能力。產品持有業務角色、資料範圍及流程，共用模組禁止客戶業務規則、反向依賴產品及循環依賴；保留現行「禁止複製已發布套件」限制，已發布者透過正式固定版本依賴消費，不以複製私改替代。

公開 API 與 SPI 分別列明穩定介面、擴充責任、可見性與相容政策；未宣告 exports 或 implementation package 不得成為消費端依賴。依賴圖須由實際解析與架構測試證明。UPMS 不得依賴 ADM；Contract 不依賴 Spring、Persistence 或產品；Core 公開領域契約不依賴持久化實作，由 Starter 組裝可替換實作。領域 common 僅在實際重用需求下建立純 Java 型別、常數、例外及值物件，不含 Bean、JPA 或業務流程，不另設 XK-COMMON。

能力保留矩陣至少記錄：能力、原始來源 Repo／Branch／Commit／Tree、實作與測試路徑、是否實際存在、目標模組、沿用／遷移／替換／淘汰、契約與資料影響、相容證據、回復方式及覆核。README、規劃或空介面不視為實作。未合併但有效分支與已核准候選同樣納入，禁止僅以 dev 為準遺漏成果。

重構不授權刪除有效能力。替換須證明等效行為、測試與相容性；淘汰須另列管理決策，未獲授權前保留來源與可回復路徑，不移除測試掩蓋缺失。舊產品漸進回填仍依 `XK-DEC-0012` 個案觸發、逐模組核准及回歸，本次不擴張為產品全面回填。

## 2. Library 分支、成熟度與版本

### 2.1 完整八分支

三庫均採 `main`、`dev`、`sit`、`uat`、`release/dev`、`release/sit`、`release/uat`、`release/prod`；不建立 develop 系列。沿用 `XK-DOC-0046` 最新命名 `<type>/<XS或XKS編號>-<slug>`、Conventional Commits 及全分支標準 Merge Commit；禁止 Squash、Rebase、Force Push、刪除歷史及工作分支自動刪除。

`main` 僅保留文件與發布索引，不放程式、測試、建置設定、Workflow 或產物。工作分支及 dev／sit／uat 的 Push、PR、Merge 不觸發 CI/CD；release-only 技術白名單不等於發布授權。治理採 B 級；工程保存採 C 級，DEV 持續整合僅在 `XK-DOC-0046` 適用 L0～L2、獨立覆核、固定 Base／Head／Merge Tree、實際 Required Checks、保護／有效補償及無整合阻擋等條件全部成立時執行。一般 DEV 授權不含 release/dev。

### 2.2 DEV／SIT／UAT／PROD 語意

Library 四階段表示**套件成熟度與消費端驗收階段**，不要求建立四套獨立營運服務。

| 階段 | Library 驗收意義 | 不得推認之事項 |
| --- | --- | --- |
| DEV | 模組適用 L0～L2、封裝與合成 Consumer Test；依條件整合 dev | 不代表 release/dev、Registry 發布或產品 UAT 已授權 |
| SIT | 固定候選跨模組／跨庫、Migration、乾淨消費端與依賴解析驗收 | 不以 fixture 成功代替真實產品整合 |
| UAT | 固定套件／快照由經授權消費端依範圍驗證；合成與真實產品驗收分開留證 | 未執行 LeadFlow／RMP 實戰不得標其 UAT 通過 |
| PROD | 已核准不可變正式版本的發布目標；具備發布證據、分權核准及實際驗收 | 本機封裝或治理完成均不等於正式發布 |

保留 V9 L0～L4、release-only、發布分權、獨立覆核、固定 SHA／Tree、有效保護或有限補償及實際 Required Checks。Library L3 查核固定來源、完整適用測試、安全、產物 Hash、消費環境適用性及發布前置；L4 須在**實際核准套件交付目標及消費環境**完成對應驗收，無營運服務時不虛構服務部署。Registry 未核准時只記快照／本機封裝實際結果，不標 Registry L4、RELEASE_READY 或 RELEASED。

### 2.3 SemVer 與快照過渡

同庫 Maven artifact 或 npm 發布套件統一 SemVer；BASE、UPMS、ADM 跨庫獨立版本，不強制同號升版。變更須更新庫內版本、CHANGELOG、相依鎖定及相容矩陣；依 API／ABI、型別、exports、配置及資料相容影響判定 major／minor／patch，不以拆包掩蓋 breaking change。正式依賴禁止浮動、動態版本或 SNAPSHOT。

保留 `XK-DEC-0012` 固定 SHA 快照過渡：每次交付記來源 Repo、完整 Commit SHA、Git Tree，整包同步，禁止在消費端局部修改共用內容；缺陷回來源庫修正後交付新 SHA。Git SHA 快照不等同 Maven `-SNAPSHOT` 浮動版本。上述禁止複製已發布套件，不取消DEC0012在Registry未啟用且條件成立時的固定整包SHA快照過渡；快照仍須依原授權、合法來源、整包同步與回源修正，不擴張為任意複製正式發布物。

GitHub Packages／Registry 仍須 **SM-005 權限、免費額度及成本驗證通過、RMP Phase 1 實戰（含 DB TLS 與完整 RLS）通過、董事長明確核准啟用 Registry 及對應 release 發版授權**，全部成立後始得依正式流程啟動。前輪V2設計所限的本機封裝與固定快照準備，僅可在未來取得相應工程啟動授權後執行；本輪均NOT_RUN。LeadFlow 首個整合驗證與 RMP L1 首驗之順序依正式決議及衝突矩陣確認；不得自行取消任一未完成實戰門檻，SM-005 與 RMP 另案授權執行。

## 3. Phase 1：工程基線盤點（本輪僅唯讀）

本輪先依明確唯讀授權逐庫確認 Repository ID／可見性、分支與 Tag、開啟及相關已關閉 PR、dev、有效工作分支、已核准候選及未整合成果。盤點實際 Maven／npm 模組與依賴圖、原始碼、API／SPI、Migration、測試、建置與套件內容；不以 README 計畫推認實作。

重構前固定各來源 Commit SHA／Git Tree，保存適用測試命令、工具與依賴版本、原始結果、失敗、未執行／不適用原因及回復方案。能力矩陣涵蓋舊候選與新架構衝突，不能因未合併而遺失有效成果。未取得或無法重建來源時保留 `SOURCE_RECOVERY_BLOCKED`／`NOT ATTESTED` 的實際範圍，不擴大停止其他安全獨立工作。

安全、法律、分發及發布阻擋逐項查證適用範圍、責任人、解除依據與有效期限；風險接受不自動跨庫或新套件繼承。SEC-01 依董事長 2026-12-17 09:09（Asia/Taipei）裁示適用全部專案，屬明示的全公司風險接受，見 [QUALITY_GATES.md §8 RA-2026-001](QUALITY_GATES.md#8-sec-01-全公司風險接受條文ra-2026-001)（候選，待董事長核准）；其他風險接受仍不自動跨庫繼承。遠端保存與外部整合基線依 `XK-DOC-0046` §3.1，沿用已確認、未變且有效證據；未知標 UNKNOWN／INTEGRATION_NOT_VERIFIED，不以 403 推認無整合，不擅改設定。

## 4. Phase 2：XK-BASE V2.0

保留 `backend/` Maven Multi-module，統一 `groupId=com.xk`、庫內 artifact 統一版本；沿用 `frontend`、`backend`、`infrastructure`、`docs` 首層責任，僅建立有實際內容之目錄及模組。

| 目標 artifact | 工程責任與驗收重點 |
| --- | --- |
| `xk-bom` | 僅管理依賴版本；不承載執行碼或替消費端加入未選用功能 |
| `xk-base-contract` | 純 Java 四欄位回應、錯誤碼、分頁、必要公開型別與 SPI；不依賴 Spring／JPA／產品 |
| `xk-base-web` | Web 契約適配、錯誤處理與必要 Web 安全整合；公開契約與框架實作分離 |
| `xk-base-persistence` | 共通持久化、稽核欄位等既有有效能力；不夾帶客戶 Schema 或流程 |
| `xk-base-datasource-tls` | 既有有效 DB TLS 與 Fail-Closed 基線、配置驗證與安全回歸 |
| `xk-base-security` | 已存在有效通用安全能力與可替換 SPI；不預設身分服務 |
| `xk-base-pii` | PII 保護與日誌遮罩；測試覆蓋洩漏防線 |
| `xk-base-audit` | 通用稽核與既有 append-only 防線；敏感資訊不入日誌／事件 |

以上為目標封裝，不建空模組、空測試或名義 artifact。Spring 功能採可選 Auto-configuration，驗證相依條件、自訂 Bean 覆寫、關閉功能及未引入功能時不載入；不得因套件存在即改寫宿主安全配置或執行 Migration。已選用安全／TLS功能的強制安全基線不得經設定關閉或降級；停用模組須有證據證明宿主仍滿足適用授權、隔離及TLS基線。

維持 `code`、`message`、`data`、`timestamp` 四個頂層欄位。語意字串**錯誤碼**依正式生效決議與 `XK-DOC-0040` 執行，通用詞與領域碼註冊、deprecated、禁止重用及既有消費端回歸須有契約測試。不得任意改變已核准成功碼、HTTP 語意、timestamp、分頁或 Dictionary 契約；差異先列相容矩陣及遷移證據。

Java／Spring 版本依 `XK-DOC-0045` 並查實可解析版本。保留有效安全及 DB TLS 基線，對適用 PostgreSQL 17.x 託管與測試連線驗證 `sslmode=verify-full`、`channelBinding=require`、RSA／ECDSA 憑證及禁用 Ed25519 規範，涵蓋錯誤主機名、無效憑證、通道綁定失敗等拒絕案例。Mock 不等於實際 DB TLS 證據。版本、漏洞與修補狀態重新查證，不以規劃中的預期版本當修補完成。

須有適用完整架構、契約、封裝、API／ABI 相容與乾淨 Consumer Test，證明 BASE 可單獨引用、Contract 純 Java 消費不拉入 Spring、可選 Spring 功能按配置載入。

## 5. Phase 3：XK-UPMS V2.0

採可嵌入 Library／Starter，`groupId=com.xk`、庫內統一版本；目標 `xk-upms-core`、`xk-upms-starter`、選配 `xk-upms-tenant`。預設單租戶，不部署獨立帳號服務。Identity、User、Role、Permission、Session、Credential、Group、Department、Organization、Tenant 等既有有效能力逐項盤點及沿用／遷移，不因簡化設計刪除；規劃中能力標未實作，不新增未確認功能。

Core 定義公開能力與 SPI；Starter 組裝配置並保留宿主替換點；Tenant 僅明確選用時啟用。認證機制、Token 演算法、Refresh 傳遞與撤銷策略依生效契約及保留矩陣凍結，不以重構擅自決定 JWT／Session 差異。集中 SSO、獨立身分服務與微服務部署另案。

多租戶依正式隔離規範驗收 PostgreSQL **FORCE ROW LEVEL SECURITY**，應用帳號非表擁有者、無 `BYPASSRLS`／超級使用者權限，缺少或不合法 tenant context 預設拒絕。完整跨租戶測試涵蓋查詢／新增／修改／刪除、關聯與批次存取、IDOR、連線池 context 清理、交易切換、Session／Credential 與權限隔離，以及正式 RMP 適用的 17 項 RLS 測試矩陣。逐案留命令與結果，未執行或未通過不標穩定；合成測試不取代 RMP 實戰及另案授權。

Migration 由模組提供設計、資源及支援範圍，產品負責**唯一執行來源、版本順序及執行授權**；Starter 不自行取得高權限或無條件執行。已套用 Migration 不改寫，升級新增版本，驗證空庫、支援版本升級及可實行還原路徑。

既有 JDBC HIGH 或其他阻擋以實際解析依賴、掃描資料時間、漏洞適用性、修補或核准控制證據重新判定。其中 SEC-01（pgJDBC 42.7.15 內嵌 SCRAM 3.2，CVE-2026-53712）依董事長 2026-12-17 09:09（Asia/Taipei）全公司風險接受 [QUALITY_GATES.md §8 RA-2026-001](QUALITY_GATES.md#8-sec-01-全公司風險接受條文ra-2026-001) 處理（候選，待董事長核准），SCA 結果標記為「已風險接受」，不得改成 PASS。改版、改 artifact、重構或更新宣告不自動解除。保留密碼安全雜湊、Token 簽章／期限／issuer／audience、Session 撤銷與 Refresh 重放等適用回歸；前端權限不取代後端授權。

## 6. Phase 4：XK-ADM V2.0

採 React、TypeScript、Vite 與 **npm Workspaces**，套件置 `frontend/packages/`；統一 `@xk-system/*` scope，同庫發布套件統一版本。取代適用範圍內 pnpm＋Turborepo 選型，既有 lock、腳本與契約依保留矩陣遷移，不對產品倉做連帶切換。

| workspace 套件 | 封裝責任 |
| --- | --- |
| `tsconfig` | 可被消費端引用的 TypeScript 設定與路徑 |
| `eslint-config` | 可引用 ESLint 設定、明確 peer／版本相容範圍 |
| `design-tokens` | 不綁產品品牌的 Token；無瀏覽器全域副作用 |
| `api-client` | 四欄位、錯誤碼與已確認 API；URL／transport 由宿主注入 |
| `auth-session` | 既有登入與 Session 契約、生命週期及安全儲存邊界 |
| `rbac` | 既有權限碼、Guard 與顯示控制；不取代後端授權 |
| `ui` | 有效通用元件、樣式及可存取性；無產品業務規則 |
| `admin-shell` | Layout、導覽、CRUD／Dictionary 擴充契約，不虛構 API |
| `i18n` | 可注入語系資源、型別與預設語系行為 |

建立 `frontend/apps/playground` 為隔離開發及驗收應用，只用合成資料、不外部部署。保留有效登入、Session、RBAC、CRUD、Layout、Dictionary 實作、契約與測試；依真實程式判定，不把示意畫面或 mock API 當後端能力完成。

套件提供必要型別輸出、`package.json` exports、entrypoint、資產與樣式載入說明；設定型交付可引用設定，執行型驗證可消費產物，不假設宿主會編譯原始碼。逐套件宣告 server-safe 或 browser-only；server-safe import／初始化不得依賴 `window`、`document`、`Storage` 或隱含讀取 `process.env`，環境由宿主 API 注入。Browser-only 入口與 server-safe 入口可分離，SSR／Node 匯入適用入口檢查不可省略。

React 等宿主框架採合理 `peerDependencies`，開發依賴分列，驗證安裝後不重複載入 React；相容版本範圍有實測依據。禁止硬編碼產品品牌、API URL、客戶資料、憑證或金鑰；Guard 不產生超出後端契約的授權保證。

以 `npm pack` 或等效本機方式檢查 tarball 實際檔案、exports、型別、樣式與授權內容；在不引用工作區原始碼、不使用 workspace symlink 或隱藏全域依賴的乾淨消費端，以打包產物安裝並建置。僅 monorepo 內建置不足以證明可交付。`xk-adm-backend` 保留責任設計，實作另案核准。

## 7. Phase 5：三庫整合與完整驗收

在三庫授權工程分支內建立隔離合成 Consumer Application／Fixture，不修改正式產品、不新建 Repo。各案記來源 Commit／Tree、套件版本與 Hash、環境／依賴、命令、原始結果、適用範圍及失敗／有效重測。

| 驗收項目 | 必要證據 |
| --- | --- |
| BASE 單獨引用 | 純 Java Contract、可選裝配、依賴方向及 API／SPI 邊界 |
| UPMS 單租戶 | 不掛 Tenant 之登入／Session／RBAC 等既有能力與安全回歸 |
| UPMS 多租戶 | 選配 Tenant、完整跨租戶／FORCE RLS、單租戶不受影響；實際 DB 權限與結果 |
| ADM 引用 | 真正 pack 產物之乾淨安裝、型別／exports／樣式／peer 與 server-safe／browser-only |
| 三庫契約 | 四欄位、語意碼、權限／Session、分頁／Dictionary 等前後端 API 與型別 |
| 乾淨建置 | 隔離 Maven local repository／npm cache 或等效乾淨環境，固定依賴與 Lock，留解析及建置結果 |
| Migration | 空庫、支援版本升級、資料相容及回復／備份還原；不可逆項明列停止及人工還原 |
| 相容與架構 | API／ABI、型別、配置及依賴邊界；破壞項有版本與遷移證據 |
| 安全與供應鏈 | 適用 SAST／SCA、秘密掃描、授權與分發、SBOM、套件內容及來源；HIGH／CRITICAL 適用性與處置 |

機器可讀相容矩陣至少記 schema 版本、三庫 Commit／Tree／版本、宿主 Java／Spring／Node／React／DB 版本、功能選項、案例 ID、命令、證據位置、結果及限制。採 PASS／FAIL／NOT_RUN／BLOCKED／NOT_APPLICABLE 明確狀態；NOT_APPLICABLE 附理由與覆核，不轉為 PASS。

合成 Consumer Test 不代表真實產品 UAT，也不補認 LeadFlow、RMP、SM-005、產品 TLS 或發布阻擋完成。適用 HIGH／CRITICAL、隔離失敗、重大契約破壞、法律／分發禁令或必要證據缺失皆為硬性門檻，不以其他測試或品質分數抵銷。

## 8. Phase 6：本機套件與固定快照交付準備

完成本機 Maven package／隔離 local install 與 npm pack／等效封裝，驗證產物可被乾淨消費端解析。交付 manifest 至少綁定 Source Commit SHA、Git Tree、產物 SHA-256、Dependency Lock／固定解析清單、SBOM、CHANGELOG、Migration Guide、機器可讀 Compatibility Matrix、Consumer Test Evidence、授權／分發限制及回復方案。不可只靠目錄或版本字串識別來源。

依 `XK-DOC-0068` 將必要產物與證據保存已授權持久位置；本機或到期 Artifact 不作唯一交付。未獲遠端套件發布或新媒介授權時，保留固定來源與重建指令，明列未保存產物的具體阻擋，不擅自把二進位放入文件 main、啟用 Registry 或擴張採購。源碼遠端保存不等於產物已保存，分開記錄。

本節為未來另案授權後的「發布準備」工程要求，本輪未執行，不宣稱已完成；不建正式 Tag、不晉升 release、不啟用 Registry、不遠端發版、不外部部署。SM-005、RMP 實戰依正式規範及另案授權完成；缺項維持 NOT_RUN／BLOCKED，不宣稱全部發布準備通過。

## 9. 可稽核品質評分（每一維度滿分 100）

同一權重表分別記錄**架構設計分數、工程成熟度、發布準備度**，三總分不能互相替代。設計依已審契約／依賴圖／取捨及風險；工程依固定來源之程式、測試、建置；發布準備依實際封裝、消費證據、持久化與發布前置。治理候選完成不轉為工程得分或發布 PASS。

各子項依權重採 `0`（未具備或缺必要證據）、`半分`（部分具備且明列缺口）、`滿分`（全部具備且獨立覆核），不憑整體印象填分。每筆附維度、規則、實際 URL／Commit／Tree、結果、缺口、評分者及獨立 QA／Security 覆核。未盤點維度記 `NOT_ASSESSED`、總分 `null`；已評估但未執行／缺證得 0，不能填預期分。NOT_APPLICABLE 不自動給分或縮小 100 分母，須列理由與已核准等效證據。

| 類別 | 權重 | 逐項規則與必要證據 |
| --- | ---: | --- |
| Repo 結構 | 10 | 結構／來源及能力盤點 5；實際模組／封裝入口及無空模組 5 |
| 架構與依賴 | 15 | 方向／無循環與反向依賴 5；API／SPI 及可選裝配 5；租戶與宿主邊界 5 |
| 契約與相容性 | 15 | 四欄位／錯誤碼／型別契約 5；API／ABI／exports 相容 5；能力保留及 Migration 相容 5 |
| 程式品質 | 15 | 適用 L0 靜態／型別／Lint 5；有效單元／契約測試 5；完整整合／失敗重測及可維護性 5 |
| 資訊安全 | 15 | 弱點／秘密掃描及有效處置 5；授權／Session／TLS 防線 5；RLS／PII／稽核及資料隔離 5 |
| 套件工程化 | 10 | 可重建且內容正確的 Maven／npm 產物 5；乾淨消費、型別／依賴／peer 及 Lock／SBOM 5 |
| Git 與發布治理 | 10 | 八分支／三級寫入／Merge Commit／固定候選及獨立覆核 5；遠端讀回、實際 Checks／保護及分權授權 5 |
| 文件與維護性 | 5 | CHANGELOG／Migration／整合及相容矩陣 2.5；責任、阻擋、回復及必要索引 2.5 |
| 跨庫整合 | 5 | 機器可讀三庫矩陣及隔離 Consumer Test 2.5；完整單／多租戶／前端消費與差異證據 2.5 |
| **合計** | **100** | 分別計算三維度；不預填任何實得總分 |

總分只是品質摘要，不是合併／發布授權。適用 HIGH／CRITICAL、隔離失敗、重大契約破壞或必要證據缺失，即使其他項滿分仍標對應 GATE FAIL／BLOCKED，不得計分抵銷。發布準備高分不代表 Registry、release 或部署獲准。

## 10. 每階段持久化、交付及停止條件

每個 Phase 依 `XK-DOC-0046`／`0068` 安全 Commit／Push 至核准工作分支，遠端讀回完整 SHA／Tree 並保存必要證據。保存不以全測試通過為前提；未通過標 WIP／FAIL／BLOCKED，不稱 DEV PASS。不把 Codex 工作區當唯一位置，不強制日常全庫雙備份。

治理用 B 級 PR，工程 C 級及符合條件之 DEV 持續整合；不因保存授權推定 release／Registry／部署授權。保存前檢查 staged／unstaged／untracked 及待推送歷史敏感資訊；具體阻擋列未保存對象、缺少證據、影響與最小補救，不停止其他安全獨立工程。

每 Phase 交付：完成與未完成；Repo／Branch／PR／Commit URL；Base／Head／候選 Merge Tree 與讀回；實際測試／Build／安全／封裝命令、環境及結果；能力保留矩陣；規範衝突與處理；三維度 100 分表與實得分／未評估；實際研發工時與成本（估算與實際分開、未知不捏造）；下階段依賴／阻擋；董事長最小決策清單。依既有 GM 規範同步工單、主狀態表／追蹤 Issue 與日誌，不建立平行治理體系。

Base、Head、Merge Tree 或來源能力改變時，重核受影響驗收與覆核，不沿用過時 PASS。治理未生效、來源或授權不明、有效能力恐遺失、重大契約破壞、隔離失敗、適用 HIGH／CRITICAL、法律／分發阻擋、必要證據缺失時，停止受影響整合／穩定宣告／發布，保留可回復成果；安全獨立盤點或修補仍可在既有授權內進行。

保留 `XK-DEC-0012` 對 RMP 連續兩次 GATE 因 L1 缺陷退回或 L1 出現 HIGH 以上缺陷之停損：凍結後續抽離並回報 GM／董事長，不擴大 L1、不解除既有 hold。三振法則其他模組及 L2 原則繼續適用，不引用本次決議提前抽離其他業務模組。

## 11. 交付前自檢

- [ ] 正式配號已依最新索引、分支與 PR 查重；治理合併、讀回及生效後才開始工程。
- [ ] 全部有效來源與未整合能力有 SHA／Tree、保留矩陣、相容與回復證據。
- [ ] 八分支、Library 成熟度、同庫統一／跨庫獨立版本及快照規則已核對。
- [ ] 無空模組、循環／反向依賴或產品硬編碼；API／SPI、型別／exports、可選裝配有實證。
- [ ] 單／多租戶、TLS、Session／RBAC、PII／Audit、Migration 及乾淨消費端逐項如實驗收。
- [ ] 各維度評分有證據及獨立覆核，安全／隔離／契約／證據門檻不以分數抵銷。
- [ ] 必要遠端 Commit／Tree、覆核、失敗／重測、manifest 及 GM 紀錄可讀回，缺項未標 PASS。
- [ ] 無產品修改、新 Repo、採購、部署、外部設定異動、Registry、遠端套件、正式 Tag 或 release 晉升；新增現金支出 NT$0。

## 12. Enterprise Capability Extension治理與Phase0B

139項能力Catalog唯一資料權威在[DOC0080](shared-capability-catalog.md)；覆蓋基礎技術、可靠性、品質工程、通用業務、UPMS、ADM、文件與台灣在地化、產業能力，逐項去重、合併同義並保留adapter差異。不因能力數量成立工程績效，不增平行規範。DOC0066仍管理核心3＋擴充4頂層責任上限；本擴充不擴大DEC0012首批清單或三振法則例外。

每筆Capability須有穩定資料ID、名稱／責任／非責任、Repo／package／artifact候選、適用產品與固定SHA重用證據、依賴方向、技術選型及替代、三振狀態、工程授權、安全／測試／相容門檻、估計維護成本／效益、生命週期與抽離／退場／淘汰條件。尚無落點時填待決，不自編新Repo或空模組。Catalog狀態不是已實作宣告；同義、共享責任及產品adapter需有映射，不能抹除不同安全邊界。

### 12.1 Phase1A優先16項與證據分類

優先Test Support、Idempotency、Observability、HTTP Integration、Cache、Validation、Crypto、Import、Notify、Workflow、Scheduler、Report、OSS、Time、Lock、Event。逐項需要三個獨立專案的Repository、固定Commit／Tree、規格／程式／核准需求路徑、相同共用責任、業務差異、既有測試及驗收、預期效益；三方法、子模組、測試或同產品不同分支不算三案。來源未查到標未見、未檢視標UNKNOWN，不把檔名相似或imports存在直接當重用成立。

| 分類 | 可表示事實／限制 |
| --- | --- |
| EXISTING_CAPABILITY | 有可定位共用實作，仍查實成熟度、相容與發布阻擋，不等於已穩定 |
| REFACTOR_EXISTING | 既有核准能力重構，範圍以實證與原授權為準 |
| EXTRACTION_ELIGIBLE | 三獨立專案具有實質相同責任；仍需明確工程授權、封裝價值與責任審查 |
| APPROVAL_REQUIRED | 新工程、架構、Repo或責任擴張須額外決策；不得先建模組 |
| DESIGN_ONLY | 僅規劃；不足三案保留候選，不預建空殼 |
| REJECTED_DUPLICATE | 同責任已有權威能力或可直接用既有技術，不新增重複模組；保留alias至canonical ID |

分類、工程授權與生命週期分欄；EXTRACTION_ELIGIBLE不自動授權，EXISTING_CAPABILITY也不解除既有finding。新候選能力先評是否屬既有package內部責任；只有三振成立、獨立封裝價值與明確工程授權才增Maven artifact／npm package。首批8／3／9清單維持。

### 12.2 Phase1B第三方依賴治理

按實際目標POM／package.json／lockfile及公司規範：JDK→Spring官方→PostgreSQL原生→已核准既有依賴→經驗證新增第三方。候選至少評JUnit／Testcontainers／ArchUnit／WireMock、Actuator／Micrometer／OpenTelemetry、RestClient／HTTP Interface、Spring Cache／Caffeine、Jakarta Validation、Java JCA／Spring Security Crypto、POI／Commons CSV／PDFBox、Spring Mail、Spring Scheduling／Quartz、NIO／S3相容SDK、Time／Clock、PostgreSQL／JPA Lock、Spring Events／Modulith及Catalog其他候選。

逐項列實際宣告版本、官方可取得性、支援／維護、授權與分發、傳遞依賴、公告與適用性、BOM相容、乾淨Build結果、採用理由及移除替代。不得以公司文字推定Boot4.2.x可用，也不得以官方metadata可取得推定乾淨Build、相容或安全已通過。本輪只讀評估Build記NOT_RUN；工程階段依授權完成必要解析與Build。禁重複框架，無新授權不得預設Redis、Kafka、RabbitMQ、Elasticsearch、付費Workflow引擎或外部服務。既有lock／依賴安全與LICENSE空缺原樣保留，不補認合法分發。

### 12.3 Phase4A條件式抽離的必要防線

| 能力 | 除原品質門檻外必驗 |
| --- | --- |
| Test Support | 合成資料、真實assertion與固定來源；mock不得冒充DB／租戶隔離／真TLS，測試工具與production依賴隔離 |
| Validation | 長度／Unicode／巢狀與批次容量、型別與domain分責、欄位錯誤不洩漏敏感輸入；前端驗證不代替後端 |
| Notify | 收件範圍與最小PII、模板／header注入、重送防重與provider失敗；不硬編碼客戶收件或觸發真通知 |
| Time | 注入Clock、UTC／時區／DST、過期邊界；不以可控客端時鐘作授權依據或自行推算台灣法定日曆 |
| Crypto | JCA／成熟實作優先，不自創算法；與Security及PII分責，key lifecycle與輪替／失敗行為有證據 |
| Lock | 不取代資料庫唯一、外鍵及check約束；並行、deadlock／timeout／lease失效策略實測 |
| Idempotency | 重複／並行／失敗重試、key scope／TTL、結果一致性與交易邊界 |
| Event | 交易邊界、提交／回滾、重複與亂序、交付語意；不得虛稱exactly-once |
| Scheduler | 重複執行、租約／時區／DST、失敗與重啟／補跑；不擅建外部排程服務 |
| HTTP Integration／Retry | 不對非冪等操作無條件重試；timeout、取消、敏感headers、SSRF與供應商失敗邊界 |
| Cache | 不作權限或交易資料唯一來源；tenant key／失效、撤權與過期測試 |
| Observability | 不記錄憑證、Token、真實敏感資料；基數、sampling與容量／關閉導出控制 |
| Import | 格式、檔案／批次容量、錯誤回報、暫存／隔離及交易邊界；拒絕公式／壓縮炸彈等適用案例 |
| OSS | 授權／隔離、大小與格式／路徑、惡意檔、下載與刪除權限；不放憑證或硬編碼bucket |
| Workflow | 通用狀態與產品流程分離，不硬編碼客戶審批／法規流程；相容與中途升版策略 |
| Report | 不繞過資料範圍／租戶授權；查詢容量、輸出檔隱私與注入、下載生命週期 |

Notify、OSS、Report、Import、Workflow若需新Repo或擴大既有三庫責任，只完成規劃並列管理決策，不能為迴避七模組或新庫核准而塞入BASE。產品保有業務角色、資料範圍政策及流程，UPMS不吸收客戶流程，ADM前端能力先歸既有九套件內部邊界。

### 12.4 Phase5及7擴充衡量

原100分權重不變。新增DESIGN_ONLY／待核准候選未實作不自動扣工程分；已納正式工程範圍的能力必須列適用並行／冪等／事件／排程與原契約隔離驗收。設計完成度、工程成熟度、發布準備度、能力覆蓋率分開：能力覆蓋率＝已有固定來源實作且證據成立的canonical能力數／明確凍結評估範圍數；另列Catalog欄位完整率與三振證據達標率，不用規劃項當已實作。未知項不得算分子，不藉把失敗列N/A縮分母。

Phase7路線圖依實證列既有能力、本輪核准重構、下一階段可抽離、待三振、不宜自建、第三方直用、需管理決策；各項標成本／風險／依賴／退場與覆核時機。此路線圖不構成新能力工程授權或Registry啟用。Phase6原固定來源、產物hash、Lock／SBOM／CHANGELOG／Migration／Consumer、SM005／RMP及管理授權條件全部保留。
