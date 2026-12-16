---
id: XK-DOC-0078
kind: document
title: XK SYSTEM 技術資產與產業產品化發展戰略 V1.0
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.0"
management_decision_status: confirmed
management_decision_date: "2026-12-14"
publication_approval_status: awaiting_final_head_approval
source: "董事長 2026-12-14 本次文件規劃授權；原始備案 d29780231e9a497edd69f0d1bc73e33a69ed84bc；V2 Master PR #103 固定 Head 70b580090ef21a49b9b569c19afd51f67e3cc9a0"
related: [XK-DOC-0079, XK-DOC-0080, XK-DOC-0074, XK-DOC-0069, XK-DOC-0072, XK-DEC-0014]
visibility: internal
indexable: true
---

# XK SYSTEM 技術資產與產業產品化發展戰略 V1.0

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

本文件記錄已核准的三階段公司戰略，文件發布仍為候選：由客戶委託開發，逐步累積可版本化技術資產、可組裝領域能力及可重複銷售的產業標準產品。三階段代表成熟度與投資門檻，可在不同能力上交錯進行，不是同時啟動的建庫清單或承諾時程。

**本次只授權公司文件規劃、唯讀查核及 B 級候選 PR。新增現金支出 NT$0；完成候選保存即停止，等待適用獨立覆核與董事長精確 SHA 核准。** 未執行產品／共用庫工程、Repository 改名／新建／刪除／搬遷、資料庫變更、新外部服務、Registry、套件發布、Tag、release 晉升、CI/CD、部署、採購或合約異動，不解除任何工程、安全、法律或發布阻擋。


## 2026-12-14 董事長正式管理決策（本輪權威狀態）

| 本次決策 | 已核准內容 | 未包含授權 |
| --- | --- | --- |
| Q1：A | Foundation → Module → Product 三階段發展戰略 | 不等於任何工程、產品立項或最終 Head 合併核准 |
| Q2：A | 長期六大 Foundation；現階段維持既有三核心 Repo；全面改名另案 | 不建六庫，不改 Repository／Artifact／Java／npm 名稱 |
| Q3：A | 139項 Capability 統一由 [DOC0080 Catalog](../06_engineering/shared-capability-catalog.md) 管理，其他文件僅摘要／引用 | 不是139項立即開發工單，不擴大三振例外或工程授權 |
| Q4：A | 協調 PR #104、#103、#32，保留有效成果、不重複建設；優先沿用 #104 | 不修改其他候選分支，不關閉／刪除／合併其他PR，不改寫歷史 |

來源為董事長本輪直接指令，經同工單 Issue #99／PR #104持久記錄。這組「戰略 Q1～Q4 A／A／A／A」與原 V2 Master B／A／A／B、Enterprise Q1 C／16項評估屬不同決策集合，原決策保留。內容管理已核准，正式文件仍為 publication candidate；未取得最終完整 Head 的董事長合併核准，也未補認正式 QA／Security。

## 一、已確認方向與候選邊界

已確認的管理方向來自[完整原始備案](../20_memory/01_COMPANY/foundation-to-product-three-stage-plan-2026-12-14.md)及本次交辦：維持既有三核心庫、保留 V2.0 全面重構與 Golden Path、規劃三庫全面命名重整、完整能力目錄與 16 項優先評估、八分支 Library 語意、庫內統一且跨庫獨立版本。這些管理方向不等於工程啟動或正式發布授權。

V2 Master／Enterprise 位於 [PR #103](https://github.com/xk2022/xplore-kaleidoscope/pull/103)，Head `70b580090ef21a49b9b569c19afd51f67e3cc9a0`；brain 對齊位於 [PR #32](https://github.com/xk2022/company-brain-docs/pull/32)，Head `fd7ea86e02341647a01c6762d50e25440a2cedda`。兩者查核時未合併，不作現行規範。既有 Q1 B／Q2 A／Q3 A／Q4 B 及 Enterprise Q1 C／16項唯讀評估方向保留，原決策全文依固定 Head 回查，不另立工程 Master。

三階段戰略與六大 Foundation 長期方向已依上述 Q1／Q2 核准，現階段維持三庫。A0～A4 架構分類、五大產業產品線的立項與實作、`xk-foundation-*／xk-module-*／xk-product-*` 分類細節及新收費產品仍依相應候選與另案授權判定。`com.xk` groupId、`@xk-system` scope 為保留候選；本輪不擅自轉為 confirmed。

DEC-0011／0012 的 main 合併事實、管理決策及覆核缺證分列於[衝突與查核矩陣](../06_engineering/shared-module-inventory.md#三階段戰略查核與規範衝突矩陣2026-12-14)。未改寫舊 publication_status，亦不因其尚標 candidate 就否認實際合併。

## 二、Stage 1：Foundation 核心技術底座標準化

建立統一、穩定、可版本化、可重用的開發底座，先完成既有三庫責任與契約收斂。

| 已核准長期底座方向 | 責任 | 現階段載體及投資界線 |
| --- | --- | --- |
| Foundation Core | 後端契約、Web、Persistence、DB TLS、Security、PII、Audit、BOM | `xk-base`；不收訂單、客戶計價或客戶專屬流程 |
| Foundation Identity | 身分、組織、認證、授權；單租戶預設、Tenant 選配 | `xk-upms`；SSO／集中身份另案，不預設中央認證服務 |
| Foundation Admin | Admin Shell、前端 SDK、RBAC、表單表格與設計系統 | `xk-adm`；保留既定 9 套件方向，Admin 後端不自動納入 |
| Foundation Storefront | 顧客前台元件、主題、產業模板、SEO、無障礙 | 先在既有產品／Template 驗證，不新建庫 |
| Foundation Integration | 外部 HTTP、事件與適配器基礎 | 先能力邊界驗證；領域支付／物流契約在 Module 或 Product |
| Foundation Testing | 測試支援、合成資料、Consumer Test 與驗收 | 開發／測試用途，不進營運依賴；先沿用既有載體 |

規劃 `xk-base → xk-foundation-core`、`xk-upms → xk-foundation-identity`、`xk-adm → xk-foundation-admin`；Repository、Maven Artifact、Java Package、npm Package 納入同一遷移評估。保留原庫 ID、歷史、PR 與分支，不刪除重建。[技術設計](../06_engineering/shared-modules-product-plan.md#三階段戰略技術設計候選2026-12-14)為命名映射與相容性唯一正文。

Infrastructure、DevOps、Developer Tools 優先沿用 Template。Storefront／Integration／Testing 只有重用證據、獨立維護價值與正式工程授權均成立，才可提獨立建庫決策。

成功標準：固定來源 SHA／Tree、責任與契約可測、來源／分發合法性清楚、可重建封裝與相容／安全驗收、Golden Path 合成 Consumer 通過適用登入／權限／CRUD／API／Migration／單租戶及選配 Tenant 測試。RMP／LeadFlow 首驗順序依既有衝突待核示，不能以本戰略自行改派。未實測者保持 NOT_RUN。

## 三、Stage 2：Module 共用商業與技術能力產品化

候選領域為 Commerce（商品、價格、訂單、交易、庫存）、CRM、OSS、Notify、Payment、Report、Import、Workflow、Scheduler、RAG。採 **Package → Artifact → Repository**：先產品內責任隔離；確有跨消費端契約及獨立版本維護收益才評估 Artifact；最後才評估獨立 Repository。成熟度提高不自動授權抽離。

優先評估 Test Support、Idempotency、Observability、HTTP Integration、Cache、Validation、Crypto、Import、Notify、Workflow、Scheduler、Report、OSS、Time、Lock、Event。[完整能力目錄](../06_engineering/shared-capability-catalog.md)承接 PR #103 的 138 canonical 與 148 個具名輸入映射，保留資料庫、交易、事件、可靠性、UPMS、ADM、文件、在地化及 DX 候選；新增 CRM 僅規劃，未虛構第三案或測試成果。

遵守三振法則、既有責任與 ADMIN 核心 3＋擴充 4 上限。DEC-0012 僅既定 8／3／9 與 template 的時序破例及 Tenant 首建選配，不延伸至目錄所有候選；TOM／FMS 平級例外也不能廣推。三案須為獨立且實質同需求，RMP 草稿或同一產品不同分支不得灌算。

商品庫存與餐飲每日配額、出貨與製作流程保留不同契約；不將全部商業功能塞入 Core，不將客戶專屬規則強行通用化。第三方依賴須逐項確認版本、授權、傳遞依賴、安全、維護、成本及退出方式，不因目錄列名就引入服務。

成功標準：真實 Consumer 採用、固定三案證據或有效限定例外、實際契約／安全／相容測試、可衡量維護收益與維護責任人。沒有使用者的空 Repo／Artifact 不能算成功。

## 四、Stage 3：Product 產業標準產品化

以營運模式建立五條候選線：**XK Retail、XK Restaurant、XK Logistics、XK Sales、XK Membership**。標準功能、產業選配、客製界線、客群與參考產品詳見[產業路線](industry-product-roadmap.md)，本文件不重複維護功能清單。

客戶交付 App 以產品能力組裝並保留品牌與業務差異。顧客前台採共用元件＋產業模板＋客戶品牌客製；管理後台採共用 Admin Shell／權限／表格／表單＋產業擴充；後端採 Foundation＋Module＋產業專屬業務組裝。各客戶現階段獨立部署與資料隔離，不跨產品直讀資料庫。中央入口、SSO 與統一多租戶 SaaS 留後續獨立評估。

成功標準：標準功能有付費需求與可重複交付證據，具合約／IP 邊界、升級回滾、相容與隔離測試、維護責任及實際客戶採用。產品線候選不等於新 Repo 核准、已商業上線或立即開發。

## 五、投資與交付優先序

1. Little Me、御品園、隆通貨運及其他既有客戶交付依原順序優先；不為導入新版底座立即重構或延後既有 UAT／合約義務。
2. 先處理影響重用的契約、安全與合法來源阻擋，再用 Golden Path 驗證既定三庫重構；本次僅形成啟動建議。
3. 依 16 項唯讀證據及實案需求逐項選擇 Module 投資；沒有第三案或有效例外不抽離。
4. 產業標準化先從有現存交付樣本的 Retail／Restaurant 驗證，再看 Logistics，Sales／Membership 依需求與授權評估；這是候選研發順序，不覆蓋客戶交付排序或 RMP 既定首驗議題。
5. SaaS、集中身份、獨立新底座及新增依賴，只有需求、維護能力、成本與核准成立才另案啟動。

不承諾未估算的交期或研發預算。公司共用研發與客戶客製工時分帳；既有公司吸收的研發成本決策保留，不轉嫁為未經書面同意的客戶追加款。

## 六、商業模式與資產邊界

依[現行商業模式](../02_business/business-model.md)、[定價規範](../03_services/pricing.md)及[既有合約母版](../11_templates/stage2-ops-mandatory-contract-template.md)執行，維持 R01～R06 分類。本文件只規劃未來收入結構，不變更現行價格、合約金額、收款時程、保固或責任上限。

| 收入模式 | 候選交付／計價責任與前置條件 |
| --- | --- |
| 客戶初始建置費 | 環境初始化、品牌設定、資料移轉與既定範圍驗收；依正式報價與合約 |
| 標準產品授權費 | 明訂使用範圍、期間、版本、升級與終止；標準產品可售及 IP 條款須另核 |
| 客製化開發費 | 客戶專屬需求獨立範圍與驗收；變更須書面確認，避免和標準能力重複計費 |
| 每月維運費 | 依既有 SLA／保固／支援範圍；不把產品更新默認為免費無限服務 |
| 進階功能模組費 | 功能啟用、相容範圍、第三方成本與維護另行明訂 |
| 未來 SaaS 訂閱費 | 僅成熟後評估；先隔離、訂閱／用量、成本、資安、隱私及退出設計，不啟用計費 |
| 原始碼買斷 | 先辨識可讓與部分、第三方限制、公司共用底座保留與授權；不默認轉讓全部共用資產 |

| 資產類別 | 權利及資料治理界線 |
| --- | --- |
| 公司共用技術資產 | Foundation／Module／標準產品中公司有合法權利部分；依合約授權客戶使用，共用資產不隨個案默認讓與 |
| 第三方依賴 | 權利仍屬原權利人，遵循開源／商業授權與 notices；不可宣稱為公司自有或買斷 |
| 客戶專屬程式 | 依各案實際已簽契約與款項／交付條件判定，不自行改權利歸屬 |
| 客戶資料 | 客戶權益與授權用途優先；隔離保存，不放進共用庫、公司規範庫或合成測試 |

## 七、可量測 KPI 與決策方法

全部基準值、目標值與觀察期目前為 **待量測／待核定**，不以規劃預估冒充營運成果。GM 依既有營運／工程分工彙整，每個實際交付里程碑取樣；未有資料分母的比率記 N/A，不記 0% 或 100%。

| KPI | 定義／證據與量測邊界 |
| --- | --- |
| 新專案初始化工時 | 從核准初始化開始至首個可重現 Consumer 環境的實際工時，分離等待與返工；工單／工時紀錄 |
| 重複功能開發工時 | 事前標記相同責任之功能，記實際建置、接入、回歸及維護工時；節省值需可比歷史基準 |
| 實際共用模組採用率 | 有固定合法版本且實際接入的適用產品數／經評估適用產品數；列產品與依賴證據 |
| 正式依賴版本可追溯率 | 具來源 SHA／Tree、正式版／快照及 lock／BOM 的依賴數／應追蹤依賴數；排除僅文件宣告 |
| Consumer Test 通過率 | 固定候選實際通過案例數／全部適用案例數；未跑、失敗及豁免分列，不刪分母 |
| 安全與相容性 | 未解決 finding 嚴重度／修復時間、契約破壞及升級回歸；不以一個主觀總分取代 |
| 每案維護成本 | 同觀察期間修補、升級、支援、服務費實際成本，區分公司研發與客戶維護 |
| 專案毛利 | 依既有財務口徑與實收／實際成本計算；不更改報價或把預估收入當入帳 |
| 標準產品實際客戶採用數 | 有合法授權、正式交付／驗收證據之獨立客戶數；展示、內測與同客戶分支分列 |

不以 Repository／文件／程式碼行數、主觀重用比例或評分作成功指標。先量測真實基準，再由董事長依維護性、交付效率及商業價值核定目標與投資。

## 八、文件責任與審查順序

| 唯一正文 | 責任／既有角色分工（不新增組織授權） |
| --- | --- |
| 本文件（DOC-0078） | 公司方向、投資、商業模式與 KPI；GM 彙整呈董事長 |
| [產業路線（DOC-0079）](industry-product-roadmap.md) | 客群、產業功能、產品化條件；依既有 SALES／GM／ARCHITECT 協作 |
| [技術產品化設計（DOC-0074）](../06_engineering/shared-modules-product-plan.md) | Foundation、命名遷移、架構及組裝；ARCHITECT 職責 |
| [能力目錄（DOC-0080）](../06_engineering/shared-capability-catalog.md) | Capability ID、別名、責任、證據與成熟度；實證原件仍留 DOC-0072／產品庫 |
| [工程路線（DOC-0069）](../06_engineering/shared-module-roadmap.md) | 同一 V2 Master、SM 任務、授權停止點；GM／工程依既有流程 |
| [查核矩陣（DOC-0072）](../06_engineering/shared-module-inventory.md#三階段戰略查核與規範衝突矩陣2026-12-14) | 現況、衝突及缺證；不重複設置規範正文 |
| [ADR 候選（DEC-0014）](../10_decisions/XK-DEC-0014-three-stage-product-strategy.md) | 分列管理確認、戰略候選與待授權項，不取代原 DEC-0013 Master |
| 原始備案 | 原路徑原內容保留，連結本案追溯，不覆蓋歷史討論 |
| company-brain-docs | 僅必要索引／引用方式，正文以本庫為唯一權威；不新增 CTO／PM 平行角色 |

同一議題仍由既有工單 `XKS-2026-0009`／[Issue #99](https://github.com/xk2022/xplore-kaleidoscope/issues/99)追蹤。原 PR #103／#32 不因本案自動核准或關閉；本輪已在 #104 整合 #103 的有效獨立規範與實證，DOC-0074 §8完整清單遷至 Catalog，ADR0013等路由同步；原#103／#32保留未改動。#104可作主庫唯一整合發布入口，原兩PR不必機械先合併；若日後採用其他候選改動，先對當時main重核重疊責任與固定Hash，不重複套入。正式門檻：適用獨立 QA／Security、固定 Base／Head／候選 Merge Tree、實際 Required Checks 與保護／有效有限補償、董事長 `CHAIRMAN-APPROVED <SHA>`、標準雙父節點 Merge Commit 與遠端讀回。AI 不自行合併。

## 九、最小待董事長確認清單與下一步

1. Q1／Q2戰略與六底座方向已核准，不重複請示；五產品線的正式立項／開發及架構細節依實際必要範圍另核，現階段均不新增庫。
2. 是否採用 Foundation／Module／Product 命名分類及全面遷移候選；實際改名、套件與 Java namespace 變更仍另授權。
3. Q3／Q4的Catalog唯一責任與候選協調已核准並整合，不重複請示；仍需符合現行工具政策的獨立 QA／Security 或精確例外，以及最終Head的合併核准。
4. RMP／LeadFlow 首驗順序與原 V2 重大 API／錯誤碼／分頁相容取捨，連同合法來源、安全與 Registry 前置條件，於工程啟動前最小化逐項核定。
5. 第一次實際 KPI 取樣範圍與觀察期；收費／IP／SaaS 契約另案審核，維持現約。

下一階段先補正式覆核、效力與來源／安全缺證，再針對固定三庫版本提出 Golden Path 與命名影響唯讀盤點及工程啟動卡。只有原 Master 治理生效、各項工程授權與實際阻擋條件均滿足，才可依原路線啟動；新增能力逐項核准。本次在文件整合、獨立評閱證據與發布前驗收保存後停止；正式角色覆核無法取得時明列待覆核，不進工程。
