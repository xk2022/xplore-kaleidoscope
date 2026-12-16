---
id: XK-DEC-0012
kind: decision
title: 共用模組 L1 底座抽離、發佈模式、語意錯誤碼、舊案回填與多租戶預設（Stage 4 共用模組 5/5 拍板）
status: confirmed
version: "1.0"
source: "董事長 2026-12-13 對「Stage 4 共用模組拆解與公司化產品規劃」之 5/5 關鍵取捨拍板（經 XK SYSTEM 總經理轉達）；XK 系統架構部分析草案（Little Me `release/uat@de55f52`、御品園便當 `release/uat@d625127` 唯讀比對）"
publication_status: effective
recorded_at: "2026-12-13T11:23:27+08:00"
effective_when: "doc/shared-modules-adr-and-final-plan PR 取得董事長核准並以標準雙父節點 --merge 實際合併 main、完成遠端讀回；以真實 merged_at（Asia/Taipei）記錄"
related: [XK-DEC-0008, XK-DEC-0009, XK-DEC-0011, XK-DOC-0074, XK-DOC-0066, XK-DOC-0071, XK-DOC-0069, XK-DOC-0072, XK-DOC-0040, XK-DOC-0045, XK-DOC-0023, DEC-2026-1211-02]
---

# XK-DEC-0012｜共用模組 L1 底座抽離、發佈模式、語意錯誤碼、舊案回填與多租戶預設

> **生效狀態：已生效**｜董事長 2026-12-13 5/5 拍板，PR #90 留 CHAIRMAN-APPROVED 6df458d；[PR #90](https://github.com/xk2022/xplore-kaleidoscope/pull/90) 已於 2026-12-13 11:32（台北）以標準雙親合併 commit `f776049` 合入 main。原 `publication_status: candidate` 為起草時狀態。


董事長於 **2026-12-13（Asia/Taipei）**就「Stage 4 共用模組拆解與公司化產品規劃」之 5 項關鍵取捨**全數拍板定案**（方案分別為 B、C、B、B、A，皆與首席軟體架構師推薦一致）。依 `XK-DEC-0009` R10「兩邊並記」，定案經 B 級 `doc/*` PR 寫入 `10_decisions/`。**本決議於本 PR 取得董事長核准並以標準雙父節點 `--merge` 實際合併 `main`、完成遠端讀回前，不視為已生效。**

- **決策日期**：2026-12-13
- **核准者**：董事長 陳祿元
- **撰寫者**：XK 系統架構部（ARCHITECT）；不自審、不自留 PASS，須由品保與資安部獨立覆核
- **完整規劃書**：[共用模組拆解與公司化產品規劃（定案版）](../06_engineering/shared-modules-product-plan.md)（`XK-DOC-0074`）

## 一、決策摘要

| # | 議題 | 定案 | 一句話 |
| --- | --- | --- | --- |
| D1 | L1／L2 抽離時機 | **方案 B** | 扶青 RMP 當第 3 案，同步抽出 L1；L2 等同業第 3 案 |
| D2 | 套件發佈模式 | **方案 C** | 先快照鎖 Commit SHA，SM-005 通過後升 GitHub Packages＋BOM／npm |
| D3 | 統一錯誤碼 | **方案 B** | 全公司採語意字串碼，取代 `xk-base` 數字碼 |
| D4 | 舊案回填 | **方案 B** | 兩案不刻意重構，遇變更／修補／升版逐模組漸進替換 |
| D5 | 多租戶預設 | **方案 A** | `xk-upms` 預設單租戶；選配 `xk-upms-tenant` 啟用 `FORCE ROW LEVEL SECURITY` |

## 二、背景（Context，共通）

1. **事實**：Little Me（`XKS-2026-0002`）與御品園便當（`XKS-2026-0003`）均已完成 Stage 4，後端皆為 Spring Boot 4.2.x＋PostgreSQL 17.x，底座類程式約占後端非空白行數 22%／28%，在 Auth／JWT／RBAC、DB TLS、限流、回應封裝、稽核、PII 等處高度同構但各自內建；公司骨架倉 `xk-base`／`xk-upms`／`xk-adm` 與兩案存在漂移（錯誤碼、資料表命名、後台骨架）。
2. **現行規範**：XK-DOC-0066 之三振法則（第三個專案出現相同需求才抽離）、「不預設架設私有 Registry」；XK-DOC-0071 之單租戶優先、GitHub Packages 僅為候選（須 SM-005 驗證）；XK-DOC-0066／0040 之錯誤碼為數字碼（`E04xx／E05xx／E1xxx`）。
3. **觸發**：扶青 RMP（`XKS-2026-0008`）即將成為第 3 個需要相同底座的專案，且須落實品保與資安部 MEDIUM-01（多租戶 `FORCE ROW LEVEL SECURITY`）。

## 三、決定、取捨與後果

### D1｜L1／L2 抽離時機：方案 B

- **決定**：以扶青 RMP 作為第 3 案實戰驗證，同步抽出 **L1 公司底座**——`xk-base` 8 個 artifact（`xk-bom`、`-contract`、`-web`、`-persistence`、`-datasource-tls`、`-security`、`-pii`、`-audit`）、`xk-upms` 3 個 artifact（`-core`、`-starter`、`-tenant` 選配）、`xk-adm` 前端 9 套 `@xk-system/*`（`tsconfig`、`eslint-config`、`design-tokens`、`api-client`、`auth-session`、`rbac`、`ui`、`admin-shell`、`i18n`）、非 JAR 之 `xk-ops-template`。**L2 行業模板**（電商、餐飲）等同業第 3 案出現再抽。
- **已否決**：A 嚴守三振法則、RMP 再自建一次（第三次重寫安全底座、漂移擴大）；C 只寫規格不抽程式（漂移持續、ROI 最低）。
- **後果**：（＋）RMP 起盤即用統一安全基線；資安修補一處修正。（－）Phase 1 需投入抽離與覆核工時；L1 首次發佈需嚴格雙覆核；RMP 交付節奏與 L1 品質綁定（以 §五 停損條款控管）。
- **範圍口徑**：首批不含 B10 `xk-adm-backend`（條件式，依 RMP 需求另行請示）與 F8 `storefront-kit`（屬 L2）。

### D2｜套件發佈模式：方案 C

- **決定**：Phase 1 初期採**原始碼快照鎖定 Commit SHA**，只准整包同步、不准局部修改，每次同步記錄來源倉、Commit SHA 與 Tree Hash；待驗證跑穩後升級為 **GitHub Packages＋Maven BOM／npm 正式發版**。
- **升版條件（全部成立才可啟動）**：① SM-005 驗證通過（權限、免費額度、成本；不購買付費資源）；② 扶青 RMP Phase 1 實戰驗證通過（含 DB TLS 實測與 17 項 RLS 測試）；③ 董事長核准啟用 Registry 並授權 release 發版（XK-DOC-0046）。
- **已否決**：A 長期快照（逐案同步易再漂移）；B 一步到位 Registry（被 SM-005 與發佈基礎設施卡住）。
- **後果**：（＋）不被 Registry 卡住、保留走向 JAR／套件依賴之路；與 XK-DOC-0066「不預設架設私有 Registry」一致。（－）過渡期需快照紀律（整包同步檢查）；升版時各案需一次切換依賴。

### D3｜統一錯誤碼：方案 B（語意字串碼）

- **決定**：全公司統一採**語意字串碼**（例：`AUTH_TOKEN_EXPIRED`），取代 `xk-base` 現行數字碼（`E0400`…）。回應仍為四欄位（`code／message／data／timestamp`），結構不變。
- **規則**：① 通用碼維持兩案現行單詞（`VALIDATION_FAILED`、`MALFORMED_REQUEST`、`UNAUTHORIZED`、`FORBIDDEN`、`NOT_FOUND`、`METHOD_NOT_ALLOWED`、`UNSUPPORTED_MEDIA_TYPE`、`INTERNAL_ERROR`）；② 領域碼採 `<領域>_<原因>`，全大寫底線；③ 碼一旦隨版本發佈即不得改名或重用，淘汰須標記 deprecated 並保留一個大版本；④ 對外不洩漏技術細節；⑤ `ErrorCode` 註冊表置於 `xk-base-contract`，並以契約測試（涵蓋兩案現行碼）把關。
- **已否決**：A 改採數字碼（兩案前端皆需改、回歸風險最高）；C 雙軌對照表（多一份需維護的對照）。
- **後果**：（＋）兩案已交付契約零改動；前端判斷與除錯可讀性高。（－）需修訂 XK-DOC-0040、XK-DOC-0066 之數字碼條文；`xk-base@dev` 候選版數字碼 `ErrorCode` 作廢重建（尚未正式發佈，無相容負擔）。

### D4｜舊案回填策略：方案 B（漸進替換）

- **決定**：Little Me、御品園便當**不刻意全面重構**；遇**二期變更、資安修補或升版**時，再逐模組漸進替換為 L1。規則見 §六。
- **已否決**：A 不回填（長期維護多套底座、修補要做多次）；C 集中全面回填（UAT／驗收期回歸風險高、工時集中）。
- **後果**：（＋）風險分散、成本可控（成本口徑依 `DEC-2026-1211-02` 由公司吸收、獨立記帳）。（－）過渡期兩套版本並存，須維護相容矩陣；資安價值較高之模組（DB TLS、ClientIp／限流、日誌遮罩）建議優先納入修補觸發。

### D5｜多租戶預設：方案 A

- **決定**：`xk-upms` 維持**預設單租戶**（對齊 XK-DOC-0071「單租戶優先」）；SaaS 多租戶專案（如扶青 RMP）掛載選配 `xk-upms-tenant` 即啟用 PostgreSQL `FORCE ROW LEVEL SECURITY`。
- **`xk-upms-tenant` 硬性要求**：① 租戶業務表帶 `tenant_id`，唯一約束與外鍵納入 `tenant_id`；② 啟用即 `FORCE ROW LEVEL SECURITY`；③ 應用連線帳號不得為表擁有者、不得具 `BYPASSRLS`；④ 連線以 `SET LOCAL app.tenant_id` 帶入，未帶入時預設拒絕；⑤ 隨附跨租戶洩漏與 IDOR 測試套件（以 RMP 17 項測試矩陣為基準）。
- **已否決**：B L1 全面 tenant-aware（單租戶專案背負 RLS 複雜度與效能成本）；C 每客戶一庫（無法滿足 RMP 多社團共用平台）。
- **後果**：（＋）單租戶專案零負擔；RMP 的 RLS 做法沉澱為可重用資產，落實 MEDIUM-01。（－）多一個需維護的選配模組；選配模組僅一個實戰樣本（RMP），穩定度需於 §五 退場條款控管。

## 四、對 XK-DEC-0008 之關係

XK-DEC-0008（沿用 BASE／UPMS／ADM、版本化 Library、產品獨立部署與資料隔離）**維持有效**；本決議在其框架內補充「L1 抽離時機、發佈節奏、錯誤碼與多租戶預設」。DEC-0008「LeadFlow 為首個整合驗證產品」與本決議「RMP 為 L1 首驗」之順序關係，列為待核示項（見規劃書第 7.2 節）。

## 五、三振法則破例界線與退場條款

XK-DOC-0066 三振法則：第三個專案出現相同需求才可抽離。本決議之性質與界線如下：

1. **性質**：RMP 為第 3 個需要相同底座的專案，L1 中**兩案已同構**之項目符合三振精神，僅「抽離與第 3 案同步進行」而非「第 3 案完成後再抽」，屬**時序破例**；`xk-upms-tenant` 與 `FORCE ROW LEVEL SECURITY` 範本在兩案無既有樣本，屬**新能力首建**，以 RMP 為唯一樣本、標示選配。
2. **界線**：
   - 破例**僅限** D1 所列首批清單（`xk-base` 8、`xk-upms` 3、前端 9 套、`xk-ops-template`）；清單外新增項目（含 B10 `xk-adm-backend`、F8、`xk-notify`、`xk-oss` 等）一律回到三振法則。
   - **L2 行業模板不破例**，須同業第 3 案出現。
   - L1 僅收「兩案已同構＋安全必要」項目，零業務規則、零客戶名稱；2 個以上客戶特有的規則不得升為 L1。
   - 不增加 XK-DOC-0066「核心 3＋擴充 4＝7」之模組數：首批 artifact 為三個核心倉內的 Maven Multi-Module 子模組與 npm 套件。
3. **退場／停損**：
   - RMP 連續兩次 GATE 因 L1 缺陷退回，或 L1 出現 HIGH 以上資安缺陷：凍結後續抽離，RMP 以現有快照鎖版繼續，回報總經理與董事長重新裁示。
   - `xk-upms-tenant` 於 RMP Phase 1 驗證（含 17 項 RLS 測試）未通過前，不得標示為穩定版、不得供其他專案採用。
   - SM-005 未通過或 Registry 條件不成立：維持快照模式，不升版、不購買付費資源。
   - 本破例**不得援引**為其他模組提前抽離之先例。

## 六、舊案漸進回填規則（D4 細則）

1. **觸發條件（三擇一）**：二期變更需求觸及該模組；資安修補需同步修正；Spring Boot 或關鍵依賴升版。無觸發則不動。
2. **單位與順序**：一次只替換一個模組；建議優先序為 `xk-base-datasource-tls` → `xk-base-security`（ClientIp／限流）→ `xk-base-pii`（日誌遮罩）→ 其餘。
3. **個案核准**：每次替換需個案核准（SM-010）；UAT／驗收期間不得夾帶替換，除非屬資安修補且經總經理核准。
4. **回歸防線**：以既有整合測試（Little Me `DatabaseTlsTest`、`CrossLayerIsolationTest`；御品園 `DatabaseHostnameVerifierTest`、`AppendOnlyTriggerTest` 等）作為替換前後回歸基準，並重跑 SCA。
5. **契約相容**：兩案現行語意字串碼即為 D3 基線，替換不得改變對外錯誤碼與回應結構。
6. **成本與記帳**：依 `DEC-2026-1211-02` 由公司吸收、認列研發資產並獨立記帳，不轉嫁客戶。
7. **退場**：舊案進入終止維運或客戶終止時，不再回填，保留現狀。

## 七、配套架構治理規則（架構部設計門檻，非董事長拍板項）

1. 依賴只能往下：L3 → L2 → L1 → L0；L1 不得引用 L2／L3。
2. `xk-base-contract` 不得含 Spring Bean、JPA 或業務流程（XK-DOC-0071 §1）。
3. `xk-upms-*` 不得依賴 `xk-adm-*`；`xk-adm-backend` 可依賴 UPMS。
4. 模組間只透過 contract 互動；Migration 由模組提供設計、由產品倉統一排序執行（XK-DOC-0071 §4）。
5. 以 ArchUnit 或同等架構測試於 CI 驗證以上規則，禁止空模組。
6. 前端：server-safe 套件不得依賴 `window／document／Storage／process.env`；環境變數由應用層注入；套件 scope 沿用 `@xk-system/*`。
7. L1 全部原始碼零客戶名稱、零憑證、零真實個資；展示與測試只用合成資料。

## 八、對既有文件之影響與後續修訂

本決議生效後，下列文件相關條文**以本決議及 XK-DOC-0074 為準**，並以後續 B 級 `doc/*` PR 修訂原文（本 PR 不改動，以免混入大規模變更）：XK-DOC-0040（錯誤碼）、XK-DOC-0066（錯誤碼、三振法則破例、Registry 升級條件）、XK-DOC-0071（發佈、首驗產品）、XK-DOC-0069（SM 任務對應與狀態）、XK-DOC-0072（補兩案證據）。清單與依據見 XK-DOC-0074 第 7.1 節。

## 九、落點與生效邊界

| 項目 | 落點 |
| --- | --- |
| 正式決議（本檔） | `xplore-kaleidoscope/10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md` |
| 規劃書定案版 | `06_engineering/shared-modules-product-plan.md`（`XK-DOC-0074`） |
| 索引 | `10_decisions/README.md` 正式決議清單新增 `XK-DEC-0012` 一列 |

- **配號**：已核對 `main`（`3597276`）正式索引（既有 `XK-DEC-0001`～`0011`）、`XK-DOC-0001`～`0073`、開啟中 PR #87～#89 以及遠端 `doc/*` 分支內容，`XK-DEC-0012`、`XK-DOC-0074` 無衝突；合併前請品保復核。
- **合併方式**：標準雙父節點 `--merge`，禁 Squash／Rebase，保留分支；AI 不得自行合併 B 級 PR。
- **覆核**：撰寫者 ARCHITECT 不自審、不自留 PASS；由品保與資安部獨立覆核，董事長核准以 `CHAIRMAN-APPROVED <SHA>` 留存。
- **不授權範圍**：本決議不授權開立新倉、部署、採購、付費 Registry、修改既有專案程式碼或發版；各項仍依各自授權流程辦理（開立 `xk-app-rmp` 須董事長另行核准，由總經理控制）。

## V2.0 後續修訂候選（2026-12-14）

[DEC-0013](XK-DEC-0013-shared-modules-v2.md) 僅於其B級PR正式生效後，對BASE／UPMS／ADM調整為先全面工程重整、完整八分支Library語意、庫內統一／跨庫獨立版本。歷史正文及原始核准完整保留；LeadFlow／RMP實戰門檻與未決順序、Registry條件、舊案回填、安全與法律阻擋不撤銷。DEC0012的實際合併與缺證詳 [DOC0072 Phase0](../06_engineering/shared-module-inventory.md#phase-0規範衝突與生效證據2026-12-14)，不以本次新覆核補認歷史PASS。
