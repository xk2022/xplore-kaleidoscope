# CM-009A｜網站資產盤點與規則驅動 AI 引擎
> **狀態：已封存**｜僅供溯源，不作現行規範。

2026-12-01；初步文件盤點完成，程式重用與驗收待查。依據 [命名](../../04_engineering/website-repository-naming.md)、[開發流程](../../04_engineering/development-workflow.md)、[測試發布](../../04_engineering/testing-and-release.md)、[案例索引](../case-studies/landing-pages.md)。使用者要求 CM-004 HOLD，保留成果，不停止或修改其他工作區程式。
## 盤點
GitHub 搜尋 user:xk2022 xk in:name 回傳的網站名稱篩選19庫，讀取 main README；非完整組織清冊，不代表所有庫均已找到。下列為功能萃取候選，不代表程式可直接重用。README blob 為文件證據非受測 commit。
| Repo（xk2022/） | 候選功能 |
|---|---|
| xk-lp-march-tangbao | 菜單、LINE預留、門市、外部Sheets測試入口 |
| xk-lp-hongjia-birdnest | 情境切換、草稿、配色 |
| xk-lp-honest-diecut | 規格選樣、詢價摘要 |
| xk-lp-qiangang-windows | 多情境、照片本機預覽、預約摘要；虛構品牌 |
| xk-lp-yupinyuan-bento | 團訂摘要（案例索引） |
| xk-lp-longtong-logistics | 多品項、箱規、數量與交期 |
| xk-lp-taiyang-logistics | 進出口草稿、數量與日期驗證 |
| xk-lp-qingyun-packaging | 包裝需求，細部待查 |
| xk-lp-guanghai-software | 企業需求，細部待查 |
| xk-lp-esan-interior | 案例、原生FAQ、外部表單 |
| xk-lp-consulting-chengce | 顧問、FAQ、摘要、SEO |
| xk-brand-hongjia-birdnest | 多頁、雙Footer、送禮指南 |
| xk-brand-shengfengyang | 商品分類搜尋、來源與待確認 |
| xk-brand-rui-cafe | 菜單、AI示意素材、到店 |
| xk-brand-yuan-guang-pcb | 雙語實體路徑、Vite、詢價摘要；實際CORP |
| xk-corp-truck-transport | 企業官網，細部待查 |
| xk-website | 三套設計共用內容、方案試算 |
| xk-website-lp-campaign | 需求表單、草稿、複製、價格提示 |
| xk-website-showcase | 來源SHA/摘要固定快照、審核發布、回復 |
README證據：march b4ce921356bc5274c7e612af21ac4976a79092d4；honest 782b9afdf65f36ff41a02ab1c416c735238418ff；qiangang 2a6f4704d952aeaae559064cdb314843b7c77907；chengce e7d0aa70da5b19623840cbf7194e34036066d499；website 4c095092fbda9fe218b7ecb22a86a1c19a0d9660；showcase a2a93e86c01bee08f6ced037d382265ddce5a9b7。多數摘要不實際收件；LINE點擊非送出，Sheets僅測試。不得複製客戶品牌素材、專屬程式或未核准資料。套件/原始碼/CI逐庫查核未完成，不能量化重用率。
## 架構
Rule-Driven AI Website Engine：需求與已核准事實→AI Planner→版本化 PageSpec→確定性 schema/policy validator→受信任 renderer→隔離 build→瀏覽器/安全/SEO/無障礙測試→人工審核→固定產物發布→smoke/回滾。AI 可選區塊、順序、版型、色票、字體、文案、合法素材、動效及受限 layout token；不可改規則、驗收、權限、收件語義、網域、秘密、CI、發布權限。規則由公司規範與核准專案設定編譯成版本化 policy pack，獨立於生成模型，拒絕優先；缺失規則/未知版本 fail closed。硬規則不可由 prompt 覆蓋；軟規則可提出理由供審核；客戶內容為不可信資料，不能成為指令。生成只輸出 schema，不允許任意JS/HTML/CSS/URL；新增元件走獨立工程PR及沙箱、測試、核准後註冊。允許設計變體而非固定整站模板。Next.js 公開靜態 renderer、React/Vite Studio 為候選；初期 CLI/JSON 即可，不必先做後端或付費AI API。
## 規則與驗收
R01 schema 白名單、版本、欄位限制、未知區塊拒絕；R02 品牌事實、素材授權、AI示意、禁止虛構價格/評價；R03 手機390/桌面1280及320寬、鍵盤、焦點、對比、reduced motion；R04 CTA 必須可用，外部URL白名單，無假成功；R05 模擬摘要/外部跳轉/真實收件三種互斥契約，真實收件須持久化成功、錯誤保留輸入、限流及個資告知；R06 SEO metadata/canonical/basePath/robots依環境，展示noindex不當存取控制；R07 Footer及返回契約引用公司最新核准版本，不自行硬編；R08 禁止秘密、任意腳本、跨客戶資料，CSP/輸出轉義/資產檢查；R09 build/lint/typecheck/單元/Playwright及axe，主要流程正常與負例、連結與資產檢查；R10 固定schema/policy/component/source SHA及artifact digest，人工發布核准、線上smoke、失敗回滾；R11 AI修復只能修改允許的PageSpec，最多2輪候選，仍失敗停止，保留上次合格版本；R12 生成成本、重試、人工修正時間、首次驗收率記錄，不保證轉換成長。
## 優先萃取
P0 Design tokens、Header/Hero/Services/FAQ/CTA/Footer、來源與素材標示、摘要表單狀態機、外部連結、靜態發布；P1 商品/案例/多情境、日期數量規則、雙語、活動、真實收件與分析；P2 自助編輯、多租戶、任意客製元件、AI Agent。先做兩個合成案例（工程詢價與餐飲預留），每案三種風格，同一renderer，6個輸出皆須通過硬規則及主要流程，另測未知區塊、惡意URL、假收件、缺素材、破版。比較人工基線與AI總工時（含修復驗收）、成本、首次通過率；目標6/6最終通過、首次至少5/6、總工時降低30%為待核准假設。未達不擴張。CM-009A-V 補全清冊、固定SHA、逐庫程式/授權/測試矩陣；CM-009B 市場訪談與付費承諾；CM-009C 成本；CM-009D MVP核准。未建產品庫、未改網站、未部署、未購買。
## CM-009A-V 2026-12-01
新增 xk-template-lp，已識別20候選；六核心來源固定版本選定原始碼盤點完成，14候選仍待深入。 [資產盤點](landflow-asset-audit.md) · [Component Standard](landflow-component-standard.md) · [Rule Engine V1.0](landflow-rule-engine-v1.md) · [Acceptance Standard](landflow-acceptance-standard.md)。規格 In Review，未實作引擎、未跑CI/PoC，授權及依賴待查；不宣稱全量盤點或正式驗收。

## CM-009A-V2
20/20 已識別候選完成固定版本選定入口/發布契約盤點；[去重與規格審查](landflow-dedup-and-spec-review.md) 建立10類canonical模組與12規則正負例對照，修正G6階段。完整授權、lockfile、實際測試、CI仍待；規格In Review，不宣稱引擎已實作。
