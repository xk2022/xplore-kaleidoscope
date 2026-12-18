---
id: XK-DOC-0008
kind: document
title: 工程規範
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.11"
source: "CMD-2026-ENG-FASTTRACK-V3; XK-DEC-0009; XK-DEC-0007; XK-DEC-0006; XK-DEC-0005 未取代部分; doc/99_archive/04_engineering/README.md"
decision:
  - XK-DEC-0002
  - XK-DEC-0003
  - XK-DEC-0005
  - XK-DEC-0006
  - XK-DEC-0007
  - XK-DEC-0008
---

# 工程規範

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）
> **指標**：分支與合併治理以 [development-workflow.md](development-workflow.md) 為準，本檔不另定規則。

V9 已依 [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43) 於 2026-12-08 14:42:39（Asia/Taipei）正式合併生效。

[原始文件](../doc/99_archive/04_engineering/README.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/README.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

本目錄為探索萬象科技（XK SYSTEM）所有程式碼儲存庫（`xk-website`、`xk-website-showcase`、`xk-app-*` 等）之最高技術與開發準則。**所有 AI Agent（如 Codex）在執行開發、重構、CI 設定或發布任務前，必須依下方順序與路由讀取對應規範並嚴格遵守。**

> **AI 工程執行、CI/CD 節流與防暴走最高紅線**：
>
> 1. **先讀目標庫環境**：動手寫程式前，**必須先讀取目標儲存庫（Target Repo）根目錄的 `README.md` 與 `AGENTS.md`**，確認啟動指令、技術棧版本、分支保護規則與本地驗證指令。
> 2. **GitHub 強制持久化**：依 [XK-DOC-0046 v1.12](development-workflow.md) 與 [XK-DOC-0068 v1.3](engineering-persistence.md) 安全檢查後受控 Push 並讀回；日常不強制 Mirror／Bundle／ZIP／Google Drive 雙重備份或永久保存全部歷史 CI Artifact。保存必要結果、失敗與重測、版本及驗收摘要；可選歷史封存不阻擋一般工程。保存與發布分別判定，完整品質、安全、營運備份及回滾門檻不變。
> 3. **DEV 與發布分權**：T1 優先適用下列快速通道。一般流程的合併權依 [XK SYSTEM 分支合併權限規範](development-workflow.md#21-xk-system-分支合併權限規範董事長-2026-12-16-1551-裁示)（董事長 2026-12-16 15:51 裁示，已生效）：dev、sit、uat 由 XK 工程開發部合併；release/dev、release/sit、release/uat、release/prod 及 main 只由總經理合併；所有release晉升及CI/CD另取對應管理授權，日常DEV不自動進入release/dev。main/dev/sit/uat／工作分支Push、PR、Merge與Draft不執行CI/CD；禁止schedule，CI取消過時執行、CD不取消。
> 4. **依賴凍結原則**：除任務單明確指定外，**嚴禁修改 `package.json` 或 `pom.xml` 新增或升級第三方依賴**，安裝套件一律使用鎖定檔指令（如 `npm ci`）。
> 5. **單一目的與規模上限**：一個工作分支與 PR 僅處理單一功能或缺陷，**嚴禁順手格式化或重構無關檔案**；若修改範圍需超過 **10 個程式碼檔案**或觸及全站共用核心，必須先暫停並回報請求確認。
> 6. **三次錯誤熔斷機制**：在本地修復同一個編譯、型別或測試錯誤時，**最多連續嘗試修正 3 次**；若第 3 次仍未通過，必須立即停止修改、還原無效變更並回報錯誤日誌請求人工介入。
> 7. **跨案複製必清邊界**：從既有專案或模板複製程式碼建立新案時，必須清查並替換 `<title>`／Meta、Favicon／OG Image、聯絡方式／地圖連結與頁尾版權署名，嚴禁殘留前一案資訊。
> 8. **授權邊界與誠實證據**：通過本地測試或 CI **不等於授權合併或部署**；規範內標註 `Confirmed` 為核准依據，`TODO Pending` 為待驗證方向（嚴禁當成定案實作）；未實際執行並留存證據的項目嚴禁標記為通過。

---

## 正式生效規則｜`CMD-2026-ENG-FASTTRACK-V3`

**最高工具管制紅線（2026-12-18 生效）**：所有人類成員與各中心 AI 一律禁止使用 Cursor，包含 Cursor IDE、Cursor CloudAgent 及任何 Cursor 付費額度。所有開發與 PR 任務僅可使用 Codex Cloud 或 Claude Code 等已核准的零額外成本管道。此禁令適用所有專案及兩種 AI 運作模式。

**[T1 快速通道](development-workflow.md#t1-快速通道)**：合約金額 NT$ 300,000 以下（含本數）的中小型專案採用 `dev` -> `release/uat` -> `release/prod` -> `main`。豁免 `sit`、`release/dev`、`release/sit` 及重型 GATE 1-3 紙本報告，無須另經 `uat` 分支。客戶僅在獨立 UAT 網址驗收。正式上線前須核對驗收結果、簽署的驗收單及 20% 尾款付清紀錄。

## 1. 依開發任務類型的強制閱讀順序（開案與全流程）

| 開發任務類型                  | 強制閱讀順序（SSOT）                                                                                                                                                                                                                                                                                                                                                                                                                       |
| :---------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **靜態網站或提案展示**        | 1. [網站 Repo 命名](website-repository-naming.md)（`XK-DOC-0049`）<br>2. [前後端程式碼風格 v1.1](code-style.md)（`XK-DOC-0065`）<br>3. [任務、分支與合併 v1.12](development-workflow.md)（`XK-DOC-0046`）<br>4. [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）                                                                                                                                                                 |
| **有收件或資料庫的業務系統**  | 1. [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）<br>2. [API 契約與資料變更 v1.1](api-and-data.md)（`XK-DOC-0040`）<br>3. [前後端程式碼風格 v1.1](code-style.md)（`XK-DOC-0065`）<br>4. [任務、分支與合併 v1.12](development-workflow.md)（`XK-DOC-0046`）<br>5. [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）                                                                                                        |
| **APP Web 應用系統**          | 1. [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`）<br>2. [APP 開發規範 v1.3](app-development-standard.md)（`XK-DOC-0042`）<br>3. [前後端程式碼風格 v1.1](code-style.md)（`XK-DOC-0065`）<br>4. [APP 部署規範 v1.4](app-deployment-standard.md)（`XK-DOC-0041`）<br>5. [APP 測試與品質規範 v1.3](app-testing-standard.md)（`XK-DOC-0044`）<br>6. [APP 維運規範 v1.0](../07_operations/app-operations-standard.md)（`XK-DOC-0043`） |
| **文件問答（RAG / AI 應用）** | 1. [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）<br>2. [文件問答整合與驗收](ai-integration.md)（`XK-DOC-0039`）<br>3. [API 契約與資料變更 v1.1](api-and-data.md)（`XK-DOC-0040`）<br>4. [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）                                                                                                                                                                               |

---

## 2. AI 單次任務快速路由（依當前工作讀取）

| 當前開發工作                | 必讀規範（SSOT）                                                                                                                                                                                 | 核心檢查重點                                                                                                           |
| :-------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------- |
| **開新專案與建立 Repo**     | [Repo 命名規範](website-repository-naming.md)（`XK-DOC-0049`）<br>[README 範本](website-project-readme-template.md)（`XK-DOC-0048`）<br>[共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`） | 確認五種前綴分類、統一首層結構（`frontend/`）；APP 專案優先沿用 `xk-base`、`xk-upms` 與 `xk-adm`；既有舊庫不觸發改名。 |
| **共用模組擴充、抽離與整合** | [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`）<br>[共用模組開發規範](shared-module-development-standard.md)（`XK-DOC-0071`）<br>[Repository 盤點](shared-module-inventory.md)（`XK-DOC-0072`）<br>[SM 任務卡](shared-module-roadmap.md)（`XK-DOC-0069`） | 先看 0066 總覽與三振法則；開發規則看 0071；現況證據看 0072；進度看 0069；不重複貼清單。 |
| **技術選型與系統分工**      | [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）<br>[APP 開發規範 v1.3](app-development-standard.md)（`XK-DOC-0042`）                                                                      | SEO 公開頁用 Next.js、權限互動系統用 React + Vite + Spring Boot；單應用與模組隔離優先。                                |
| **撰寫程式碼與命名**        | [前後端程式碼風格與命名規範 v1.1](code-style.md)（`XK-DOC-0065`）                                                                                                                                | TypeScript 零 `any`、React 元件 `PascalCase`、Java DTO 隔離 `@Entity`、布林屬性禁加 `is` 前綴、資源單複數規則。        |
| **後端 API 與資料庫變更**   | [API 契約與資料變更 v1.1](api-and-data.md)（`XK-DOC-0040`）                                                                                                                                      | `/api/v1`、統一 JSON 四欄位封裝、分頁與批次字典契約、Flyway 不可修改已套用版本、舊系統 `stg_*` 資轉隔離。              |
| **AI 文件問答與整合**       | [文件問答整合與驗收](ai-integration.md)（`XK-DOC-0039`）                                                                                                                                         | 單文件檢索隔離、缺依據回傳 `code: "0000"` 與「待確認」。                                                               |
| **Git 分支、PR 與 CI 設定** | [任務、分支與合併 v1.12](development-workflow.md)（`XK-DOC-0046`）                                                                                                                                | 分支命名、Draft PR 隔離、release-only CI/CD 與標準回報格式。                                                          |
| **測試驗收、頁尾與部署**    | [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）<br>[APP 測試規範 v1.3](app-testing-standard.md)（`XK-DOC-0044`）<br>[APP 部署規範 v1.4](app-deployment-standard.md)（`XK-DOC-0041`） | 正式版移除展示標記、頁尾署名規則、四環境隔離與鎖定 `commit SHA` 部署。                                                 |

---

## 3. 完整工程文件清冊

- [文件問答整合與驗收](ai-integration.md)（`XK-DOC-0039`）
- [API 契約與資料變更 v1.1](api-and-data.md)（`XK-DOC-0040`）
- [APP 部署規範 v1.4](app-deployment-standard.md)（`XK-DOC-0041`）
- [APP 開發規範 v1.3](app-development-standard.md)（`XK-DOC-0042`）
- [APP 測試與品質規範 v1.3](app-testing-standard.md)（`XK-DOC-0044`）
- [架構選擇與系統分工](architecture.md)（`XK-DOC-0045`）
- [任務、分支與合併 v1.12](development-workflow.md)（`XK-DOC-0046`）
- [測試、交付與發布](testing-and-release.md)（`XK-DOC-0047`）
- [XK SYSTEM 網站專案 README 範本](website-project-readme-template.md)（`XK-DOC-0048`）
- [XK SYSTEM 網站專案 Repo 命名規範](website-repository-naming.md)（`XK-DOC-0049`）
- [前後端程式碼風格與命名規範 v1.1](code-style.md)（`XK-DOC-0065`）
- [共用技術資產與底座規範 v1.1](shared-modules.md)（`XK-DOC-0066`，共用模組總覽）
- [雲端主機與部署平台規範候選](cloud-hosting-standard.md)（`XK-DOC-0067`，INFRA-002，待驗證）
- [工程持久化與證據保存 v1.2](engineering-persistence.md)（`XK-DOC-0068`，全產品適用）
- [SM 任務卡](shared-module-roadmap.md)（`XK-DOC-0069`，SM-001～012 進度）
- [共用模組開發規範 v1.1](shared-module-development-standard.md)（`XK-DOC-0071`，SM-001）
- [共用模組 Repository 盤點 v1.1](shared-module-inventory.md)（`XK-DOC-0072`，SM-002）
- [L1 公司底座模組邊界、倉庫結構與從扶青 RMP 抽出藍圖](xk-l1-foundation-module-blueprint.md)（`XK-DOC-0075`，草稿候選，對齊 XK-DOC-0074／XK-DEC-0012）
- [L1 公司底座首批開倉前置作業規格包 v1.1](l1-bootstrap-initiation-pack.md)（`XK-DOC-0076`，草稿候選，含 SEC-MED-1／QA-MED-1／7 LOW 修補與四倉開倉實證）
- [分支保護替代紀錄規範](branch-protection-substitute-record.md)（XK-DOC-0081，已生效，董事長 2026-12-16 核准 PR #115，補充 XK-DOC-0046 §1.1）；附[GitHub 方案與分支保護評估報告（2026-12-16）](github-plan-branch-protection-assessment-2026-12-16.md)

## 關聯決議與歷史依據

- **現行技術決議**：[2026-11-20 文件對齊決議](../10_decisions/2026-11-20.md)（`XK-DEC-0002`） · [2026-11-25 APP 工程規範決議](../10_decisions/2026-11-25.md)（`XK-DEC-0003`） · [2026-12-06 INFRA 與工程持久化決議](../10_decisions/2026-12-06.md)（`XK-DEC-0005`） · [2026-11-30 共用模組架構決議](../10_decisions/2026-11-30-shared-modules.md)（`XK-DEC-0008`）
- **歷史原稿（僅供溯源，勿直接引用）**：[Week 03 技術原稿](../doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-03)

非 T1 產品 main 僅在 release/dev、release/sit、release/uat、release/prod 發布里程碑完成後同步必要文件；日常異動留原分支，不合併程式分支、不觸發 CI/CD。公司及純文件庫仍依授權文件 PR 更新。

## INFRA-002 V8｜新決議優先

[正式管理決議 XK-DEC-0006](../10_decisions/2026-12-08-infra-002-v8.md) 授權一般工程安全Commit／Push及符合適用本機L0～L2、獨立覆核、固定Base／Head／候選Merge Tree且無整合阻擋的一般DEV PR／Merge Commit；不因任務單留白再逐案請示。發布、安全或法律hold與DEV整合分開，明確整合禁令仍有效。已確認且未變更有效的外部基線沿用，不重查或把403當無整合。必要工程紀錄依DOC0068保存，V8已依[PR #42](https://github.com/xk2022/xplore-kaleidoscope/pull/42)合併並讀回生效；V9 已依 PR #43 正式生效；本庫及其他產品均不因日常DEV授權取得Release／部署權。

## V9 品質證據候選

[L3 正式發布證據驗收](development-workflow.md#41-l3-正式發布證據驗收) 與[狀態契約](development-workflow.md#42-狀態契約與發布判定)為候選單一權威；Actions 可選，平台實際 Required Checks、L0～L2／L4、獨立覆核、安全及發布授權不減。歷史 AQG／403／失敗保留，不建立 Publisher／App／PAT。詳見 [V8→V9 精確差異](../10_decisions/2026-12-08-infra-002-v9.md#精確取代範圍及-v8--v9-差異)；[交接母版 v1.1](../11_templates/acceptance-and-handoff.md)分開驗收與發布狀態。

## Shared Foundation Master延續路由（本次B級候選）

同XKS0009／[ADR0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md)，不另立平行任務。139項去重能力資料唯一在[DOC0080 Catalog](shared-capability-catalog.md)；[DOC0066](shared-modules.md)管理頂層責任／三振／七模組，[DOC0071](shared-module-development-standard.md)§12管理依賴／實證／封裝及條件式抽離，[DOC0072](shared-module-inventory.md)記最新固定來源／保留矩陣／16優先三案／依賴技評。最新交辦只允必要唯讀1／1A／1B先行；正式合併讀回前不以候選開工程，完整規劃不自動核准新能力或封裝。

## 三階段戰略候選路由

- [主戰略](../04_products/product-development-strategy.md)／[產業路線](../04_products/industry-product-roadmap.md)：公司／產品責任，不作本次工程令。
- [DOC0074 技術設計候選](shared-modules-product-plan.md#三階段戰略技術設計候選2026-12-14)：六底座、A0～A4、全面命名映射與遷移；A 分類不等於品質 L0～L4。
- [DOC0080 Shared Capability Catalog](shared-capability-catalog.md)：承接原 PR #103 的138能力與148映射，新增CRM候選；本整合候選DOC0074 §8已改引用，禁止雙份正文。
- [DOC0069 整合路線](shared-module-roadmap.md)：V2／Enterprise／Golden Path／Foundation Rename 與工程停止點，沿用同一 XKS-2026-0009。
- [DOC0072 查核與衝突矩陣](shared-module-inventory.md#三階段戰略查核與規範衝突矩陣2026-12-14)：真實合併／缺證／基線、腦庫引用待辦；[ADR0014](../10_decisions/XK-DEC-0014-three-stage-product-strategy.md) 全案 pending，不擴 DEC0012 例外。

> **本輪發布前驗收狀態（2026-12-14）**：戰略Q1～Q4 A/A/A/A已核准，非最終Head合併令；PR104為主庫整合入口，吸收103有效規範／實證，能力資料唯一[DOC0080 Catalog](shared-capability-catalog.md)，原103／brain32分支不改不關不合。正式QA／Security待適用隔離角色，publication仍candidate；brain純引用更新外部基線UNKNOWN為獨立待辦，不繞過正式角色或實際必要依賴。
