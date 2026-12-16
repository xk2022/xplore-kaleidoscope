---
id: XK-DOC-0066
kind: document
title: 共用技術資產與底座規範
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "2.0"
source:
  - "XK-DEC-0008：既有已確認底座責任與 Library／資料隔離方向"
  - "XK-DEC-0013／XK-DEC-0014：董事長已核 V2／三階段管理方向之候選紀錄；本次修訂仍待 B 級正式發布，非工程或最終 Head 核准"
related:
  - XK-DOC-0008
  - XK-DOC-0040
  - XK-DOC-0042
  - XK-DOC-0045
  - XK-DOC-0065
  - XK-DOC-0046
  - XK-DOC-0069
  - XK-DOC-0071
  - XK-DOC-0072
decision:
  - XK-DEC-0008
---

# 共用技術資產與底座規範

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：技術公版以 [architecture.md](architecture.md) 為準，本檔不另定規則。

> **V2.0 修訂候選**（`XKS-2026-0009`）：依 [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md) 記錄本次 B／A／A／B；本 PR 合併、遠端讀回及生效條件確認前，新條文不作工程執行依據。

本文件定義探索萬象科技（XK SYSTEM）全端應用系統（`xk-app-*`、`xk-shop-*` 與內部產品線）之共用技術底座、擴充模組邊界與資產抽離原則，確保一人精實團隊與 AI Agent（Codex）在跨專案開發時達成最高複用率且不重複造輪子。

> **AI 共用資產使用最高紅線**：
>
> 1. **共用底座優先原則**：新建任何具備權限控管、後台管理或資料庫 CRUD 的應用系統（如 `xk-app-*`）時，**嚴禁讓 AI 從零手寫統一回應封裝、RBAC 權限表或後台側邊欄框架**；必須優先基於 **`xk-base` ＋ `xk-upms` ＋ `xk-adm`** 進行擴充開發。
> 2. **三振法則（Rule of Three）**：新功能在第一個專案直接實作於業務模組；第二個專案用到時可複製微調；**原則上僅當第三個專案出現相同需求時，才允許抽離為共用技術資產**；本次已核准 BASE／UPMS／ADM 三庫 V2.0 全面工程重整，可於治理生效後先行，不以產品導入或 Registry 為工程前置；此例外不擴及 L2 或未確認業務功能，嚴禁過早抽象化。
> 3. **單體模組隔離優先（Modular Monolith）**：在單一專案內優先以獨立 Package 或內部子模組進行邏輯隔離，不預設架設私有遠端 Package Registry，避免 AI 陷入跨庫版本依賴衝突。
> 4. **CI 節流同步約束**：共用資產庫須引用 AGENTS 與 [XK-DOC-0046](development-workflow.md) 現行版本；僅核准 release 分支執行 CI/CD 或套件發布，禁止 schedule；工作分支安全保存不受完整測試門檻限制。

---

## 1. 核心三大底座（Core Foundation｜MVP 必備）

所有企業級應用系統（`R02`）與 AI SaaS 產品（`R06`）之標準起手式底座：

| 儲存庫名稱    | 技術定位                                           | 核心職責與標準化內容                                                                                                                                                                                    | 關聯規範                       |
| :------------ | :------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :----------------------------- |
| **`xk-base`** | **後端核心基礎框架**<br>(Java 21 / Spring Boot 4.2.x)    | 統一四欄位 JSON 回應封裝（`code / message / data / timestamp`）、語意字串錯誤碼（如 `VALIDATION_FAILED`／`AUTH_TOKEN_EXPIRED`，依 `XK-DOC-0040`）、標準分頁契約、基礎 Entity Audit 欄位（`createdAt` / `updatedAt`）及系統字典 Enum 介面。 | `XK-DOC-0040`<br>`XK-DOC-0065` |
| **`xk-upms`** | **可嵌入式身份與權限 Library／Starter**<br>(User & Permission Mgmt) | 管理使用者帳號、角色（Role）、部門／組織（多租戶隔離基礎）、動態選單樹及 RBAC 權限代碼（`p_{action}_{resource}`）驗證機制。                                                                             | `XK-DOC-0042`<br>`XK-DOC-0065` |
| **`xk-adm`**  | **管理後台系統底座**<br>(登入框架＋系統參數／字典) | 涵蓋標準管理後台登入框架（React + TS + Vite、Tailwind CSS + shadcn/ui + Lucide、動態側邊欄、按鈕級權限 `p_*` 與標準查詢／維護骨架）以及系統參數與字典設計；本次不包含獨立服務、集中 SSO 或 `xk-adm-backend` 實作。        | `XK-DOC-0035`<br>`XK-DOC-0065` |

---

## 2. 擴充四大業務模組藍圖（ADMIN 後台系統範圍，上限 7 模組）

為避免模組過度碎片化增加 AI 維護成本，**ADMIN 後台管理系統**之共用技術資產上限收斂為 **「核心 3 ＋ 擴充 4 ＝ 最多 7 個模組」**。上限計算的是頂層共用模組責任，不是庫內 Maven artifact 或 npm package；V2.0 的 8／3／9 套件仍在三核心庫之內。**TOM、FMS 等獨立領域系統與 ADMIN 屬平級關係，不歸納入 `xk-adm`，亦不計入此 7 模組上限**（依各領域需求獨立評估）。以下四項依實際專案需求逐步抽離：

| 模組代號        | 定位與職責                   | 適用服務分類  | 抽離與啟動時機                                                                                                                               |
| :-------------- | :--------------------------- | :------------ | :------------------------------------------------------------------------------------------------------------------------------------------- |
| **`xk-oss`**    | **統一檔案與物件儲存模組**   | 全系統通用    | 封裝圖片與 PDF 上傳、預覽、匯出及本地磁碟／雲端 S3（R2）儲存切換（對接 `p_upload_*` 權限）。                                                 |
| **`xk-rag`**    | **AI 文件解析與檢索核心**    | `R04` / `R06` | 從 `xk-ai-business-assistant`（`XK-PRJ-0002`）成熟後抽離，封裝文件切片、pgvector 檢索、來源引用溯源與「待確認」防幻覺契約（`XK-DOC-0039`）。 |
| **`xk-notify`** | **多管道訊息通知與收件模組** | `R01` / `R03` | 統一封裝 Email SMTP、LINE Messaging API 與 Webhook 推播，供官網詢價收件或系統狀態告警使用。                                                  |
| **`xk-pay`**    | **電商交易與金物流核心**     | `xk-shop-*`   | 待 `codex-xk-apparel-store`（`XK-PRJ-0003`）進入正式商業交易階段時抽離，封裝金流回調驗簽、庫存交易鎖與退款狀態機。                           |

---

## 3. 共用技術資產 vs. 視覺展示模板邊界

- **功能底座（本文件管理）**：`xk-base`、`xk-upms`、`xk-adm` 等負責「後端邏輯、權限控管與後台操作骨架」。
- **視覺版型（`05_brand/` 與 `xk-website-showcase` 管理）**：一頁式行銷頁（`xk-lp-*`）與企業官網（`xk-corp-*`）之視覺設計與區塊元件，由 `xk-website-showcase`（`XK-DOC-0052`）集中展示管理，不混入後端功能底座。

---

## 4. 文件分工與索引（共用模組文件群）

V2.0 庫內 artifact／package 工程清單統一見 [DOC-0071](shared-module-development-standard.md)；庫內統一 SemVer、跨庫獨立版本；快照鎖定 SHA／Tree 整包同步。Registry 仍須 SM-005、RMP 實戰及董事長啟用與 release 授權全部成立，不得由本次核准推定。

本文件為共用模組**總覽**；底座清單與模組藍圖只在本文件維護，其他文件以連結參照、不重複貼清單：

| 文件 | 定位 |
| :-- | :-- |
| [共用模組開發規範](shared-module-development-standard.md)（`XK-DOC-0071`） | 責任與依賴、工程結構（Maven Multi-Module）、發布與整合、資料與安全 |
| [共用模組 Repository 盤點](shared-module-inventory.md)（`XK-DOC-0072`） | 九庫現況證據快照（SM-002） |
| [SM 任務卡](shared-module-roadmap.md)（`XK-DOC-0069`） | SM-001～012 依賴、驗收與狀態 |
| [共用模組架構決議](../10_decisions/2026-11-30-shared-modules.md)（`XK-DEC-0008`） | 2026-11-30 負責人核准之決議依據 |

兩邊文字有差異時，以本文件之底座定位與紅線為準；2026-12-11 董事長拍板定案已同步更新於本文件與 `XK-DOC-0071` §5。

> **沿革**：v1.2（2026-12-11）依董事長拍板明訂 `xk-adm` 同時涵蓋登入後台框架與參數／字典設計（後續可拆微服務），並釐清七模組上限僅針對 ADMIN 後台系統、TOM／FMS 與 ADMIN 平級不納入 `xk-adm`；v1.1（2026-12-11）新增本節並對齊 `XK-DOC-0046` 現行版本。

---

## AI 交付前自檢清單（Shared Modules Checklist）

- [ ] 新建 `xk-app-*` 系統時，是否已優先沿用 `xk-base`、`xk-upms` 與 `xk-adm` 之結構與契約，未重複手寫基礎權限或回應封裝？
- [ ] 若擬將業務程式碼抽離為新共用模組，是否已確認符合「三振法則」（至少三個專案有明確重複需求）？
- [ ] 共用模組內是否嚴格零包含特定客戶名稱、真實憑證或業務硬編碼（Hardcoded Business Logic）？

## 5. Enterprise Capability Catalog的責任與授權（本次候選）

完整規劃所有能力，不等於核准artifact／package／Repo或新增第三方依賴；不擴大DEC0012首批清單或三振破例。139項能力唯一資料在[DOC0080 Catalog](shared-capability-catalog.md)，本文件只管理頂層責任／三振／七模組；[DOC0071 §12](shared-module-development-standard.md)管理實證、依賴、封裝與條件式抽離，DOC0072記固定來源證據，不複製平行目錄。

ADMIN核心3＋擴充4仍是責任邊界；完整Catalog可列超出這七項的候選，但需新頂層模組、Repo或責任擴張者全部APPROVAL_REQUIRED，不以規劃名目自動增加核准上限。原OSS／Notify／RAG／Payment藍圖本身不等於此次可實作；Import、Report、Workflow等不因候選完整性變成BASE職責。先使用既有package或成熟技術，三振、獨立封裝價值、合法來源與明確工程授權全具備才抽離；禁止空模組。
