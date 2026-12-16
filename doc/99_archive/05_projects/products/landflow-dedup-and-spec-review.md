# CM-009A-V2｜模組去重與規格審查
> **狀態：已封存**｜僅供溯源，不作現行規範。

2026-12-01；In Review。20候選固定版本入口/發布契約已盤點，非完整程式審計。[資產](landflow-asset-audit.md) [元件](landflow-component-standard.md) [規則](landflow-rule-engine-v1.md) [驗收](landflow-acceptance-standard.md)。
## 去重決策
| Canonical module | 來源候選 | 保留差異 |
|---|---|---|
| SiteShell/Navigation | template,website,chengce,truck | 品牌、路由、footer環境契約 |
| SectionRenderer | template,chengce,website | 區塊排列、variant、token |
| Media/Provenance | march,hongjia,rui,esan,shengfengyang | alt、尺寸、授權與示意標示 |
| Catalog/Portfolio | template,honest,shengfengyang,hongjia | 分類資料、商品與案例不同語義 |
| FormCore | honest,chengce,campaign,guanghai | 欄位 schema、驗證、草稿、摘要、focus、copy |
| ScenarioAdapter | windows,hongjia,qingyun,taiyang | 情境、欄位保留/隔離、路由 |
| QuantityDateAdapter | march,yupinyuan,longtong,taiyang | 正整數字串、十進位、箱規、台北時區、各產業規則 |
| ActionRegistry | esan,yupinyuan,march,truck | 外部核准URL、地址匹配、未核准停用 |
| Content/SEO | website,truck,rui,yuan-guang | 語系、canonical、索引、basePath |
| Publisher | showcase | 固定SHA/digest、環境、審核、回滾 |
不直接合併各案 JSX 或 CSS；以純函數/狀態機與受信任 adapter 抽取，設計 variant 獨立。所有客戶事實、價格、圖片、聯絡網址及營業政策留專案設定。正式API收件不從摘要推導。來源授權/lock/完整測試未確認前禁止直接複製。Next renderer優先，Vite維持原站，框架遷移另核准。
## 規格靜態審查與修正
G0–G6 為階段門檻；G6 拆成 G6a 發布前核准與 G6b 發布後 smoke，避免要求未發布即通過線上驗收。狀態 DRAFT→VALIDATED→BUILT→VERIFIED→APPROVED→PUBLISHED_PENDING_SMOKE→LIVE；任何缺證據/錯誤 BLOCK，發布後失敗 rollback 或停用。PASS 必須帶 stage，不可把 schema PASS 當完整 PASS。硬規則 LF-R001–012 逐項對應下列案例，成本上限由可信任 context 提供，無上限設定禁止付費呼叫。R0/R1/R2 硬規則不得豁免；R3 創意也受硬規則約束；軟 WARN 僅人工具名理由，不改規則結果。
| Rule | 正例 | 負例 | Gate |
|---|---|---|---|
| LF-R001 | 已登錄元件與精確版本 | 未知欄位、duplicate key、舊policy | G0 |
| LF-R002 | 核准fact/asset | 虛構價格、無授權圖 | G0/G4 |
| LF-R003 | 唯一H1/anchor且可操作 | 320px溢出、遮擋 | G2 |
| LF-R004 | 已核准action且目標存在 | 死連結、焦點遺失 | G0/G2 |
| LF-R005 | 摘要清楚未送件 | 假成功、切換收件模式 | G0/G3 |
| LF-R006 | 展示noindex、正式核准canonical | 錯basePath/環境 | G1/G5 |
| LF-R007 | shell核准footer | AI刪署名或返回 | G2/G5 |
| LF-R008 | 純文字及核准asset | javascript URL、跨站asset、秘密 | G0/G5 |
| LF-R009 | 完整實測證據 | 測試跳過、validator crash | G1–G5 |
| LF-R010 | 核准同digest且smoke | digest改變、發布失敗 | G6a/G6b |
| LF-R011 | 允許路徑修復<=2輪 | 改policy/測試或第三輪 | G0–G5 |
| LF-R012 | 核准額度內 | 超額/缺額度 | 全程 |
靜態審查：12規則均有正負例及gate對應；非實際測試。可執行schema、validator、fixtures、CI、瀏覽器、授權、成本實測均待完成。規格驗收僅文件層，不能宣稱引擎可用。CM-009B/C/D仍為商業門檻，PoC開工須核准。