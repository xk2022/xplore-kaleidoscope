---
id: XK-DOC-0072
kind: document
title: 共用模組 Repository 盤點
status: confirmed
version: "1.1"
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核；2026-12-11 編號重編與整併（SM-002）"
decision:
  - XK-DEC-0008
related:
  - XK-DOC-0066
  - XK-DOC-0071
  - XK-DOC-0069
---

# 共用模組 Repository 盤點

> **沿革**：原編號 `XK-DOC-0068` 與 [工程持久化與證據保存](engineering-persistence.md) 撞號，2026-12-11 重編為 `XK-DOC-0072`；內容不變，僅補充快照說明與連結。

本文件只記錄**現況證據**（SM-002）；底座定位與模組藍圖見 [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`），開發規則見 [共用模組開發規範](shared-module-development-standard.md)（`XK-DOC-0071`），進度見 [SM 任務卡](shared-module-roadmap.md)（`XK-DOC-0069`）。

**快照時間：2026-12-01**（SHA 為當時 main；之後異動須重新盤點，不得視為現況）。指定九庫皆有成功讀取紀錄。以下為 main 檔案樹級證據，不代表逐行審查或套件已發布。

| Repository | SHA 前八碼 | 現況 |
| --- | --- | --- |
| xplore-kaleidoscope | 01950fa5 | 公司規範 |
| xk-base | 50878ed0 | README，未見 Maven 工程 |
| xk-upms | 9a887951 | README，未見 Maven 工程 |
| xk-adm | abffd890 | README，未見 Maven 工程 |
| xk-app-logistics | 01fb1bae | UPMS SecurityConfiguration、V2 UPMS、V3 ADM migration |
| xk-app-rotaract | 4a771243 | SecurityConfig、AuthService、V3 scoped roles、V7 audit |
| xk-app-little-me | e1341ced | 產品 SecurityConfig |
| xk-app-leadflow | c673594d | main 未見 Maven 工程 |
| xk-delivery-longtong | 373b37c5 | main 未見 Maven 工程 |

三個共用庫授權已恢復；不得重建。Logistics 為抽離候選，Rotaract 為範圍授權參考；尚未確認程式碼相容性、授權、POM 依賴與安全行為。LeadFlow 未合併分支須另查。SM-002 深度盤點尚未結案；不得將檔案存在視為功能驗收。SM-003/004 前須補齊來源與依賴矩陣。

---

<a id="三階段戰略查核與規範衝突矩陣2026-12-14"></a>

## 三階段戰略查核與規範衝突矩陣（2026-12-14）

本節為本次候選之唯讀事實與衝突登記，不自行變更原規範效力。公司方向、技術設計、能力與工程路線分別依 DOC0078／0074／0080／0069；本節不維護第二份規則。查核時間以 2026-12-14 UTC 表示。

### 固定查核來源與範圍

- SSOT main：`d29780231e9a497edd69f0d1bc73e33a69ed84bc`，Tree `248bdf29d73420d91c006745cc94e3d6c817eee6`；與本次指定備案 Commit 相同，原備案全文已讀且不修改。
- brain main：`3aaa89181347a59e90df83c40074af53b1327930`，Tree `d687fac9b3dd083fdce524ab958453b0819f9028`。
- 主庫讀 README、AGENTS、治理格式／分級、各產品／工程／決議／工作索引，DOC0040／0045／0046／0048／0049／0066／0068／0069／0070／0071／0072／0074／0075／0076／0077、DEC0008／0009／0011／0012、INFRA001／002；相關商業模式、定價、IP／合約母版、產品與 RMP 規劃。
- brain 讀 README、四份 CHARTER、GM 指引、組織／角色／部門、商業／合約／財務、工程／品質及相關 skill；全樹未列 AGENTS，依實際 README 路由，不猜路徑。CTO／產品經理無獨立正式編制，需求與架構依既有 SALES／GM／ARCHITECT 分工。
- V2 Master／Enterprise／Golden Path 另完整讀 PR #103 固定來源，不能只讀 main：Head `70b580090ef21a49b9b569c19afd51f67e3cc9a0`、Tree `6d45975f25bd50ee263400480c0904a368eec416`；brain #32 Head `fd7ea86e02341647a01c6762d50e25440a2cedda`、Tree `3b327f091e43ef622b1381d6bd085871cf0c80e3`。兩者 `merged_at=null`，既有 138 canonical／148 aliases／48 三案紀錄及第三方候選是來源證據，本輪未重測 runtime。
- 本地 Git HTTPS clone 因 proxy 連線失敗；關閉該 proxy 的一次唯讀檢查亦無 DNS。改用已連接 GitHub API 取得固定 SHA 文字快照，不偽裝成完整 clone／歷史原件。本機 Git snapshot 只作 diff 檢查，不作公司來源 SHA；遠端正式保存使用 GitHub Git tree／commit／ref API，等價受控 branch push，不上傳本機 snapshot commit。

### 實際合併及正式生效條件查核

下列皆為 GitHub 真實 `merged_at`，不是候選文件日期；Tree 是 Merge Commit 的樹。V8／V9 歷史合併方式不追溯改寫，全公司現行標準 Merge Commit 要求保留。

| PR／範圍 | merged_at UTC | Merge SHA | Tree／效力差異 |
| --- | --- | --- | --- |
| [#36 INFRA-001](https://github.com/xk2022/xplore-kaleidoscope/pull/36) | 2026-12-04T08:15:08Z | `3bd01dbe6eece83321ac53e6b1187dd9e6b3ad71` | `b73c23bd6875df4e52b166b7378e0cda694eff38`；三項各降80%是目標，非本輪成果 |
| [#42 V8](https://github.com/xk2022/xplore-kaleidoscope/pull/42) | 2026-12-07T17:03:42Z | `e0c6c6fadedf897463291f8dc8cf82a515de15e1` | `5950b051263876b6ddcbe8276f629d59e967af2d`；安全保存與DEV持續授權，Release各自核准 |
| [#43 V9](https://github.com/xk2022/xplore-kaleidoscope/pull/43) | 2026-12-08T06:42:39Z | `c6663118ad290793cbd19b3cb00167610b852b21` | `c68bd5ee9ff93af3de581ec16d0f1a65205ccc8b`；工具無關L3，AGENTS已記正式生效，舊索引candidate文字漂移 |
| [#33 共用模組](https://github.com/xk2022/xplore-kaleidoscope/pull/33) | 2026-12-11T08:52:28Z | `57da2ae568e1a4aaaadf9e2cdf10323c8606f521` | `98407ff619e20b5d7dfcbc09f6f40a2b9b3497fa`；DEC0008治理範圍，不是套件發布 |
| [#50 禁Squash/Rebase](https://github.com/xk2022/xplore-kaleidoscope/pull/50) | 2026-12-11T09:02:57Z | `14d5b9fd9eb9588f7f3ce287248eb2db4e2e0ad9` | `3764748490430014beaee3e7dd2b467406877891` |
| [#52 DEC0009](https://github.com/xk2022/xplore-kaleidoscope/pull/52) | 2026-12-11T15:05:00Z | `80a68f60ecdb5c2a1a0ea249357c5e695458e8fb` | `3e064209ddea49fe1f86be257d145ecc5222f90f`；有QA/Security與精確Head核准，舊索引仍稱candidate |
| [#53 SB4.2](https://github.com/xk2022/xplore-kaleidoscope/pull/53) | 2026-12-11T16:09:26Z | `71f417829b800dd86e4f7063f4ab2de7d4a58a5a` | `b49cf3f7563ea73e438626572d7c2e63f9166381`；採公司技術基準，不把文件列的外部版本／CVE視為本輪官方驗證 |
| [#72 DEC0011](https://github.com/xk2022/xplore-kaleidoscope/pull/72) | 2026-12-12T14:47:20Z | `1054f2d5fa9908c6970defc0a7ca467c15554f65` | `4e0b966e0b343692b96c9b413080107304095327`；已合併；本輪未取得完整精確Head核准／獨立覆核證據，不補認治理PASS |
| [#90 DEC0012](https://github.com/xk2022/xplore-kaleidoscope/pull/90) | 2026-12-13T03:32:13Z | `f776049faab5b33529f6376b64af7802bbe0d1d5` | `d235c9d37b608fc5158e7d27b14af8ef7f476333`；有核准 `6df458dc69855a3db5591b641efa6ed65a26a2fe`，未見完整QA/Security，publication candidate文字保留缺證 |
| [#94 DOC0075](https://github.com/xk2022/xplore-kaleidoscope/pull/94) | 2026-12-13T11:40:12Z | `8659e4c8d648f47eb0a028bb90b59ef67c89a36a` | `8a6a6070a90f695400388601475f5352e4a027fd`；已合併藍圖與實際工程分開 |
| [#101 DOC0076](https://github.com/xk2022/xplore-kaleidoscope/pull/101) | 2026-12-13T14:12:19Z | `9f69d3043b10c2b6b8f324b98d60b5ef7a62f624` | `10cfcbaa9eccf3ee1404c7af69de99b0fa4534b5`；既有開倉回執不因本輪禁止新庫而改寫 |
| [#102 DOC0077](https://github.com/xk2022/xplore-kaleidoscope/pull/102) | 2026-12-13T14:18:39Z | `66486f1ffdff140e97d9d7d5ed4a0035adc83466` | `e8d2394630d917e8a4a1558891bd24cb3f7ce3cb`；原歷程治理範圍保留 |

### 逐項衝突矩陣與本輪處置

「保留」代表不擅自解封；候選項待正式覆核與核准，不直接修改產品或原法律權利。

| # | 現行／已保存依據 | 候選／差異 | 本輪結論、責任與停止點 |
| --- | --- | --- | --- |
| C01 | DOC0066／0071 三振法則 | 全Catalog可能被誤讀全部抽離 | 全面規劃不等於抽離；逐項三案＋工程令；Catalog不授權 |
| C02 | ADMIN 核心3＋擴充4＝7 | 六Foundation與多Capability | 分類／庫內Artifact不增頂層名額；TOM/FMS平級例外不廣推 |
| C03 | DEC0012首批8／3／9與Ops Template | Enterprise／Storefront／Integration／Testing | 不擴例外；Tenant新能力首建選配與兩案同構時序分列 |
| C04 | DOC0049 §12沿用xk-模組；網站五前綴 | Foundation／Module／Product新分類 | 新舊映射僅候選；corp／brand／shop／文件等合法類別保留，不改名或改正則 |
| C05 | DOC0074／0075 L0～L3架構 | 本次目標L0～L4；品質也有L0～L4 | 採A0～A4及明確對照，不改品質命名、不全庫替換 |
| C06 | Foundation/Core技術責任 | Commerce／CRM／產業功能 | A2/A3承接，客戶特例留A4，不進Core |
| C07 | 單租戶優先、產品獨立部署 | Tenant／SSO／SaaS | Tenant僅選配且須實證；中央入口與統一SaaS另案，不共DB |
| C08 | 八分支與四release | Library八分支可能被當部署環境 | 保留Library成熟度／消費驗收語意，沒有8套環境或自動release權 |
| C09 | DOC0075/0076舊跨庫版本描述 | V2庫內統一、跨庫獨立 | 管理方向保留，候選未生效前不改工程；BOM不以project.version綁UPMS |
| C10 | SemVer／不可變產物 | 全面座標／Package改名 | 評估破壞版本及相容／遷移；不覆寫舊產物、不建Tag或發布 |
| C11 | SM005＋RMP實戰＋董事長Registry/release核准 | Golden Path先行 | 合成驗收不替代Registry／真實首驗門檻；未核准用固定SHA快照 |
| C12 | DEC0008 LeadFlow首驗 | DEC0012 RMP為L1首驗 | 兩決策均保留，先後或並行待最小核示；本輪不改派 |
| C13 | main DOC0040/0066數字碼與四欄位；實際產品語意碼 | BASE SUCCESS/Problem十欄、DEC0012語意碼 | 四欄位結構與語意註冊需正式相容取捨；不以候選取代現約API |
| C14 | 產品1-based page/pageSize/total | BASE0-based page/size/totalElements | 列契約阻擋；先固定Consumer基線，不自行裁決或改前後端 |
| C15 | UPMS有效來源在未合併分支；Tenant無FORCE RLS來源判讀 | 新Foundation Identity穩定宣稱 | 未合併來源與17項驗證未通過，不宣稱穩定或全面採用 |
| C16 | ADM現有整包與API數字碼 | 9套可安裝前端SDK | 9套是目標不是已封裝；須真tarball／exports／peer與Consumer驗收 |
| C17 | DOC0075/0076原抽取／新寫策略 | V2保留既有效能力＋全面重構 | 保留能力矩陣，合法來源與相容取捨先行；不可為新命名刪除有效能力 |
| C18 | xk-pay既有金流物流庫存退款範圍 | Commerce／Payment／Notify等新分類 | Catalog作責任映射，未核准拆責前不建兩套相同功能 |
| C19 | Retail庫存／出貨 | Restaurant每日配額／製作取餐 | Product各自狀態機，不強行合併通用Order流程 |
| C20 | V9已實際merge、README／索引仍稱候選 | 工具無關品質驗收 | 以真merge／AGENTS為當前查核入口；歷史文字及AQG/403保留，不補CI/L3/L4 PASS |
| C21 | DOC0046／0068 B級PR＋分級持久化 | 長期戰略易被誤讀工程概括授權 | 只文件候選；標準Merge Commit、獨立覆核及董事長精確SHA，AI不合併 |
| C22 | 舊DOC0069 Registry先於Starter／前端 | V2三庫本機重構與Golden Path先行 | 候選時序分列；V2治理未生效不跳原門檻，新能力另授權 |
| C23 | QA/SECURITY禁Codex（brain現行） | 本次隔離子代理可做技術評閱 | 不冒正式角色雙PASS；待適用覆核／工具決策，不自行改制度 |
| C24 | 來源／分發合法性、pgJDBC HIGH及既有安全／合約hold | 全面改名與新能力規劃 | hold保留；目錄、技術評閱、DEV保存或文件merge均不解除 |
| C25 | 既有客戶交付及IP | 標準產品授權／原始碼買斷 | 不立即重構、不改現約／費率／收款；共用與客戶／第三方／資料權利分列 |
| C26 | 主庫SSOT與brain派工角色 | 另寫完整戰略或新增CTO/PM | 主庫正文唯一；brain僅引用，原角色權責／工具不變 |
| C27 | PR103 DOC0074 §8是原候選Catalog | 新DOC0080能力目錄 | 唯一責任遷出候選；原固定Head保留歷史；合併前同步修訂原ADR0013與PR103／brain32路由中「Catalog唯一權威DOC0074」引用，只遷正文責任、不改Master管理決策；交疊未重審不得雙份合併 |
| C28 | 主庫既有人工外部基線 | brain UNKNOWN、管理API不可讀 | 主庫可依有效未變基線安全保存；brain不套用主庫結論、不推送；最小patch附後 |
| C29 | brain BIZ001 Angular及75%敘述 | 工程正式選型及財務僅觀察 | 新引用只路由權威，保留差異待原責任人處理；不宣稱毛利已達標 |
| C30 | brain公司名稱／索引及DOC0070版本路徑漂移 | 本次XK SYSTEM與最新真實樹 | 不改法定名稱或猜補版本；以固定SHA與真路徑查核，不以索引缺漏當文件不存在 |

### 外部整合安全基線與實際觀察

依 DOC0046 §3.1，主庫 PR #42／#43 已有管理者人工確認純文件庫本次遠端操作副作用及解除 INTEGRATION_NOT_VERIFIED 的紀錄；本輪僅文件、未改設定／權限／整合，沿用其有效範圍，不把人工確認寫成 API PASS。適用 ref／事件為主庫一般 doc/* 保存與文件 PR，不含 release、CI/CD、部署、新服務、Registry 或計費動作。若異常觸發或設定／權限改變即停止沿用並重驗受影響項目。

本輪 API 有限觀察：兩庫 main/protection 為403；rulesets為403方案／權限限制；hooks／workflows集合／actions permissions 被connector URL白名單400限制，不能推定不存在。主庫舊workflow `431116732` state=deleted，最新可見run是舊failure；brain actions/runs count=0不證明無外部整合。平台實際Required Checks、保護／有限補償及發布門檻待合併前管理證據，未知不當PASS。

brain PR #32 原外部基線 UNKNOWN，本次未取得完整管理確認，不嘗試推送／PR以測試有無副作用，不更改任何外部整合設定。最小補救：管理者提供 Repository ID／可見性、責任人、時間與證據、doc/* Push／PR事件適用範圍、Actions／Hooks／Apps／部署／Agent／自動DB／計費及超額控制、失效與重驗條件；不得包含Secrets值。已完成最小引用候選，待基線成立後才受控保存腦庫B級分支與PR；不影響主庫安全候選保存。

### company-brain-docs 對齊結果與可持久引用候選

已確認既有 GM、ARCHITECT、DEVELOPER、SALES／OPS、QA／SECURITY 路由；未新增 CTO／PM 編制或平行制度。唯一必要修改目標為既有 `04_BUSINESS/BUSINESS_AND_CATALOG.md`（歷史ID與無YAML依其DOCUMENT_GOVERNANCE保留）。現有README已路由此檔，不需新建戰略正文。依賴順序為主庫候選確定／覆核／核准生效，再將brain引用對齊正式版本；候選期必須標pending並指向精確Head。

以下為**尚未套用至brain的最小引用內容**，僅為安全替代保存的待辦patch正文；不構成腦庫已異動或已保存PR。取得有效基線後應把下文追加至既有目錄並改成主庫已核准固定版本連結；不另外複製戰略正文。

```markdown

## 四、 技術資產與產業產品化戰略引用入口（V1.0 候選）

本節為引用索引候選，未經本庫 B 級文件 PR 獨立覆核、董事長核准、標準 Merge Commit 合併與遠端讀回前，不構成新制度。公司戰略正文以 `xk2022/xplore-kaleidoscope` 為唯一權威來源，本庫不複製主企劃、能力目錄、產品路線或技術設計全文。

候選查閱以本次公司文件 PR 所列固定 Head SHA 與 Tree 為準；合併後依下列路徑查閱 `main`，並核對狀態、正式生效條件及後續 ADR。`pending` 或仍待合併的內容只能作規劃參考，不取代現行規範。

| 查閱目的 | 唯一正文位置（`xplore-kaleidoscope`） | 使用方式 |
| --- | --- | --- |
| 公司三階段戰略、投資優先序、商業模式與 KPI | `04_products/product-development-strategy.md` | GM 進行經營排序與董事長決策呈報時引用；標準產品候選不視為開發、報價或採購授權。 |
| 五大產業產品線與客製化邊界 | `04_products/industry-product-roadmap.md` | 沿用既有 SALES／GM 需求與規格凍結流程；不新增平行產品制度。 |
| Foundation、Repository／Artifact 邊界與命名遷移 | `06_engineering/shared-modules-product-plan.md`（XK-DOC-0074） | 依既有 ARCHITECT、DEVELOPER 分工查閱；實際工程須有獨立工單與適用授權。 |
| 共用能力、重用證據與成熟度 | `06_engineering/shared-capability-catalog.md` | 只作能力候選與證據索引，不因列入目錄就建立 Artifact 或 Repository。 |
| V2.0 Master、Enterprise Capability Extension、Golden Path 與停止點 | `06_engineering/shared-module-roadmap.md`（XK-DOC-0069） | 工程規則仍依既有 `ENGINEERING_STANDARDS.md` 指向之公司 confirmed 規範；既有阻擋與客戶交付順序保留。 |
| 管理決策、候選與生效查核 | [公司決議索引](https://github.com/xk2022/xplore-kaleidoscope/blob/main/10_decisions/README.md) | 核對實際合併 PR、merged_at、Commit 與生效條件，不僅憑 `status: confirmed` 字樣判斷。 |

角色與審查沿用 [ORG_AND_RACI](../02_ORGANIZATION/ORG_AND_RACI.md)、[GM 派工路由](../01_EXECUTIVE/GM_ROUTING_MANUAL.md) 及 [品質關卡](../05_DELIVERY_AND_QUALITY/QUALITY_GATES.md)。本次任務中的 CTO、首席架構師或產品策略顧問稱呼，僅表達本次規劃視角，不建立新員工編制或權限；正式組織中未列獨立 CTO／產品經理角色。B 級文件仍依既有隔離覆核與董事長核准流程；技術評閱不得冒稱正式 QA／Security Gate 通過。

財務與合約仍依 [報價與毛利指引](PRICING_AND_PROFITABILITY.md)、[合約與維運](CONTRACT_AND_SUPPORT.md) 及其所引公司正式規範。戰略中的授權、維運、模組、SaaS 與原始碼買斷僅為收入模式規劃，不自行更改現行報價、請款、保固、智慧財產權或既有合約；不得將主觀重用率、預估工時或毛利觀察線寫成實際營運成果。
```

## 本次配號與文件驗收範圍

新 DOC0078／0079／0080 與 DEC0014 均為pending候選。配號查核固定兩庫main與全部open Head，373個去重Markdown blob首35行（含55個archive檔），373成功／0失敗／目標號0命中；現行DOC最大0077、main DEC0012、open候選DEC0013。原PR103 DOC0072 L44／L223及ADR0013 L88已有388／390可達Commit全歷史／archive配號陳述；本輪API compare確認main只多原備案一筆，brain未變。沿用該歷史來源基線並補查新增差異，未聲稱本輪重跑全Git歷史。

歷史已刪DOC號的原逐Commit命令／清冊未在本輪取得，原歷史證據明列DEC最大但無歷史DOC逐列清冊；此限制保留待正式覆核。歷史DEC0100／0101為原決議已明示測試樣本，不當正式配號。未掃首35行後引用／非Markdown歷史測試樣本作新的正式ID；合併前若有新文件或Head變更須重查受影響配號。

文件驗收限本次新增／追加：metadata與候選狀態、變更內部連結／錨點、術語責任與來源、原備案內容不變、Catalog能力ID／alias與16項／48來源紀錄保存、無程式／workflow／產品／資料庫變動、秘密與未授權資料檢查、git diff --check。既有歷史壞連結／未生效敘述不批次改寫，實際造成授權或責任疑義者已列上方矩陣。產品Build／Consumer／安全實測／L3／L4／CI/CD均NOT_RUN；文件檢查不冒稱產品驗收通過。

正式QA／Security尚待適用隔離角色；Codex隔離技術評閱只作文件改善證據，不冒用正式角色或自審PASS。固定Base／Head／Tree與實際驗收結果由本案PR持久記錄；候選合併樹僅在main未變且無其他候選合入時等於本案Head Tree，Base或Head改變即失效重驗。主庫保存完成不代表腦庫PR已成立；腦庫仍待外部整合基線。
