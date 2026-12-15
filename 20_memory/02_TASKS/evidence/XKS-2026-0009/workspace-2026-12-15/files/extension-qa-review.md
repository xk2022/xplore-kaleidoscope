# XKS-2026-0009 Enterprise Capability Extension 獨立技術QA（進行中）

本評閱者未修改候選、未寫遠端；獨立於撰寫者。正式QA_AGENT§5禁用Codex尚未獲本案例外，因此即使技術檢查通過，正式公司QA Gate維持FAIL／WAITING_TOOL_ROLE_DECISION，不將技術評閱冒充正式PASS。前輪72.5分不自動沿用；最終需綁本輪固定Head及Tree。

## 原始範圍與檢視來源

使用者最新範圍由root完整傳達，含Catalog A-H、16優先項、每能力欄位、只讀1／1A／1B先行與原Master保留；原始分類出現清單另存extension-qa-inputs.json。逐字分組計數A27／B14／C15／D12／E12／F31／G20／H5＝136（H含未具名、需證據才成立之其他領域占位）。同名跨責任不直接併；alias／adapter去重後的canonical數需由實際Catalog導出，不先假定136或137個獨立能力。

本輪差異基準：SSOT前候選560b6b73d1f2e026283ef5740052cb577fc55158；brain前候選bb854ca3b01659c4804184817cbba07ada4b8897。最終Head未凍結，尚不能正式套用本評閱。

## 已做只讀查核

- root新增ADR與DOC0066／0071／0069／0074保留原8／3／9、100分權重、V9／Merge／獨立覆核及Registry門檻；完整規劃不授權新artifact／Repo／依賴，三振例外未擴張。
- DOC0071§12明定三個獨立專案，禁止把三方法、子模組、測試、同產品分支算三案；EXTRACTION_ELIGIBLE與工程授權分欄，候選未實作不自動扣工程分。
- DOC0071與brain引用頁僅放行本輪必要唯讀Phase1／1A／1B；未放行工程改碼、Build或採用新依賴。兩治理庫的文件候選仍非生效。
- 已讀BASE／UPMS／ADM三份基線報告。基線如實區分metadata／骨架／有效實碼與歷史證據；特別保留BASE新舊成功碼/Problem/分頁差異、UPMS未整合有效程式與JDBC HIGH、ADM相同Tree但非祖先的歷史Squash來源與未完成Library封裝。
- 三工程clone獨立git status --porcelain均空，HEAD均保持純文件main。未有本輪工程修改；本角色未Build／install／test／Migration／audit／package。
- 已讀三產品固定pins：LittleMe87282a1d…、御品園1e4b924c…、RMP6d180d58…，供三案證據逐項比對；看到產品pin不代表16項都達三振。
- 修改差異diff --check目前PASS。原兩治理PR與工單／ADR續用，未見另開平行正式規範。

## 早期已回報

1. DOC0074§10先寫137類候選，但實際Catalog尚未產出；應以canonical數及alias覆蓋實際導出，不預定數量。
2. DOC0069前輪Phase1～6 NOT_RUN段落現保留為歷史，可接受，但本輪當前狀態需明確列只讀實際成果，不讓摘要讀者誤認新盤點全未執行。

## 尚待最終核對

Catalog全部原始輸入到canonical/alias/adapter映射、同義去重與生命週期／授權／三振證據欄完整性；16項每項三個獨立專案與來源實質責任／差異／測試，未達不得假稱抽離適格；依賴官方可取得性、LICENSE、transitive／公告與BOM／乾淨Build NOT_RUN分欄；本輪四項衡量指標與不自動扣未核准候選；GM回寫及最終固定SHA／Tree、差異檢查與PR COMMENT。

## Phase1A／1B實際資料核對（中途追加）

16優先項共16筆，分類3 APPROVAL_REQUIRED、8 DESIGN_ONLY、5 REJECTED_DUPLICATE；EXTRACTION_ELIGIBLE數為0。每項恰有3個不同產品repository evidence slot，三個pin的SHA／Tree與Git object讀回一致；122個source/test路徑在固定快照均存在，全部引用URL包含正確完整SHA。三產品clone獨立git status --porcelain均空。

抽查Idempotency：LittleMe CheckoutService及YPY PublicOrderService確有請求key／內容指紋及重用拒絕程式；RMP對應規格存在idempotency_keys／principal_ref／TTL及錯誤碼，但文件明示draft待QA／Security複驗。原評估將其列SPEC_ONLY／APPROVAL_REQUIRED，未把錯誤碼或三方法等同第三個獨立實作，判定符合證據範圍。

依賴評估26組＋25個npm直接宣告／lock項；26組clean_build及full_resolved_sca均NOT_RUN，top-level clean_environment_build／resolved_dependency_graph亦NOT_RUN，new_dependency_adoption_authorized=false。官metadata/POM200沒有升格成相容或工程PASS；JDBC/BOM差異、Junit版本覆寫、License/分發及Modulith相容未證保持缺口。26組皆有替代與退出計畫欄，是否採用仍待正式授權。

以上是路徑／固定來源／宣告及抽樣語意檢查，不是重跑任何產品測試、編譯、依賴安裝、完整SCA或UAT。完整Catalog仍待生成後做coverage／dedup／狀態核對。

## Catalog原始候選獨立核對

catalog-candidate.json有137個unique canonical ID與key、147筆具名input映射（A-H原始135具名＋Master保留12），H「其他經證據確認領域」另作admission rule而不虛造空能力。對extension-qa-inputs.json的136個分類出現逐項normalize（含G台灣前綴、空白）後missing=[]。所有alias映射ID/key有效。

9組去重群均保留adapter責任：Audit/OperationLog、Validation/TaiwanValidation、backend/frontend Query、A/E DataScope、TestSupport/TestUtils、AdminShell/CRUD/Layout、i18n/Localization、F/G Print、Calendar/Holiday。抽讀各群責任/非責任與adapter描述，後端授權、台灣特化與前端呈現未相互替代。Canonical logical dependencies325條、137節點，獨立DFS為0循環/0不存在引用；此為候選邏輯圖，不是已解析runtime dependency graph。

原作者未做實證的reuseEvidence=[]及NOT_INSPECTED透明，原始27 REFACTOR_TARGET_EVIDENCE_PENDING/110 DESIGN_ONLY不是已實作分類。根代理仍需把三庫與16優先實證結論合入最終Catalog，不可把原空證據候選直接當已完成實證Catalog。本角色待整合與固定Head後重新核對欄位及四項指標。

## 根代理整合後資料再核（尚待最終Head）

已讀catalog-integrated.json與catalog-fully-resolved.json，並獨立實作43個JSON-pointer fieldDefaults只在缺欄時賦值的展開；138筆展開後與fully-resolved逐值完全一致。DOC0074唯一JSON區塊與catalog-integrated逐值一致。所有必要能力欄位、138個ID/key唯一、148個具名映射、16個優先標記成立，0不存在引用、326條候選邏輯邊獨立DFS0循環。fieldDefaults只是同資料內精確相同值之正規化，無欄位意圖遺失。

原A-H136分類出現完整覆蓋；原135具名＋Master保留12＋新從既有UPMS實碼保留的IdentityMembership1＝148映射，去重得138canonical。SFC0138身份成員關係與H產業Membership明確分責，沒有新增業務或artifact授權。DataScope／Query等後端策略改為宿主注入，不存在BASE候選邏輯依賴UPMS的反向邊。

最終canonical分類為29 REFACTOR_EXISTING、102 DESIGN_ONLY、5 REJECTED_DUPLICATE、2 APPROVAL_REQUIRED；優先16項的『新抽離／獨立封裝提案分類』與既有實作本身分類分欄，未將Cache字典局部實作/TestSupport classifier擴成新通用artifact。Group/Department／i18n有明確未實作／未完成限制，原例外未擴張。

sharedImplementationEvidence中implemented=true的canonical筆數29，除以明確凍結全Catalog138＝21.01%。此分子可含局部實作、POM／test classifier或shared app內部能力，只代表固定來源存在證據，文字明示非功能完成、穩定或工程品質分。29來源presence未把Idempotency錯誤碼、Observability traceId、Group/Dept規劃或i18n不存在填入。

已對Catalog reuseEvidence所有70個unique固定共用庫source/test/doc URL，以各完整SHA的git cat-file -e獨立驗路徑，0不存在。前述16×3 evidence與122產品路徑亦0錯。根代理目前改動文件的相對連結decode後0錯（先前upms-baseline.json失效鏈已修）。本輪整合候選技術資料檢查可通過，仍需固定Head及最後Git/JSON/YAML/範圍驗證；正式公司QA Gate仍FAIL／工具角色待決。

## 最終固定Head技術結論

SSOT：Head70b580090ef21a49b9b569c19afd51f67e3cc9a0，Base63c8584a6e0133a313a72ffe245a948fad693b01；Head Tree與實際Merge Tree均6d45975f25bd50ee263400480c0904a368eec416。累計24文件，extension對前Head13文件；20frontmatter／1YAML／291相對鏈／381標題檢查0錯，diff --check及clean tree PASS。

brain：Headfd7ea86e02341647a01c6762d50e25440a2cedda，Base3aaa89181347a59e90df83c40074af53b1327930；Head Tree與實際Merge Tree均3b327f091e43ef622b1381d6bd085871cf0c80e3。1文件、5標題檢查0錯，diff --check及clean tree PASS。

固定Head內嵌Catalog重新解析：138能力／148映射、136原始輸入分類全覆蓋、43default展開必填完整、16×3獨立產品槽、326邏輯邊0循環／0dangling、29來源存在或局部證據計21.01%，沒有把完整率當品質100。26組依賴cleanBuild／SCA仍NOT_RUN。最終驗證摘要檔extension-qa-final-validation.json，SHA256 b3aeab72b7850beac0010d3198a5e66ece47b7117c3ac05f329458fc62d49054。

最終技術內容與資料檢查PASS；正式公司QA Gate FAIL／WAITING_TOOL_ROLE_DECISION。不得冒充正式QA PASS。獨立Codex技術角色未編輯候選或遠端；需董事長明示本案覆核工具例外或另派授權QA，且仍需Security、董事長精確Head核准與所有實際合併條件。本輪77.5是新Head之設計規範技術完備度，非沿用原72.5，非工程成熟度或發布分。

| 類別 | 技術規範候選實得／權重 | 本輪證據與限制 |
| --- | ---: | --- |
| Repo結構 | 10／10 | DOC0072三庫全Ref／來源與能力保留5；DOC0071／0074原8／3／9封裝入口與無空模組規則5。 |
| 架構與依賴 | 12.5／15 | DOC0074三庫候選圖與138節點326邊邏輯DAG、宿主注入5；API／SPI具體介面尚未逐庫凍結2.5；tenant／host／browser邊界5。 |
| 契約與相容性 | 10／15 | 四欄位／成功碼／語意碼規則5；SUCCESS／Problem／分頁／ABI映射仍待凍結2.5；保留／Migration來源已列而相容出口未實證2.5。 |
| 程式品質 | 7.5／15 | L0、單元契約、完整整合／失敗重測均有設計；V2逐模組實測案例目錄仍未建立，三子項各2.5。 |
| 資訊安全 | 12.5／15 | 固定宣告與官方公告／法律查核仍有限2.5；Auth／Session／TLS規則5；RLS／PII／Audit隔離規則5。 |
| 套件工程化 | 10／10 | Maven／npm實際內容封裝設計5；乾淨消費／exports／peer／Lock／SBOM驗收設計5，非產物已完成。 |
| Git與發布治理 | 7.5／10 | 八分支／三級寫入／Merge／固定候選5；原生Checks／保護與正式覆核工具角色仍未決2.5。 |
| 文件與維護性 | 3.75／5 | 原Master工程CHANGELOG／Migration／Compatibility仍待產出1.25；責任／風險／回復／索引2.5。 |
| 跨庫整合 | 3.75／5 | 機器可讀相容矩陣設計2.5；全模式Consumer尚缺完整逐案測試設計目錄1.25。 |
| 合計 | 77.5／100 | 本輪重新評估，未沿用前輪72.5；不對新增DESIGN_ONLY／待核准候選未實作扣工程分。 |

驗證工具自身一次把verifiedProjects字串陣列誤按物件讀取造成AttributeError，已修檢查器以實際schema重跑；候選資料不需修改，最後結果如上。沒有把工具解析失敗記成工程產品FAIL或虛構已重跑Build。

完整待貼留言：extension-qa-comment-ssot.md、extension-qa-comment-brain.md；主責應保存必要結論與Hash於原PR，本報不作唯一工作區交付。
