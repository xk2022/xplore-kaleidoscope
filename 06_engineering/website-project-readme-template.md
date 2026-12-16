---
id: XK-DOC-0048
kind: document
title: XK SYSTEM 網站專案 README 範本
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.4"
source: "XK-DEC-0009; doc/99_archive/04_engineering/website-project-readme-template.md"
decision: [XK-DEC-0009]
related:
  - XK-DOC-0023
  - XK-DOC-0046
  - XK-DOC-0047
  - XK-DOC-0049
  - XK-DOC-0071
visibility: internal
indexable: true
---

# XK SYSTEM 網站專案 README 範本

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

[原始文件](../doc/99_archive/04_engineering/website-project-readme-template.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/website-project-readme-template.md)

> **AI 網站初始化與 Showcase Hub 規範紅線**：
>
> 1. **結構統一、依類型適用原則**：所有新建網站專案的程式分支（`LP`、`CORP`、`BRAND`、`SHOP`、`APP`）**採用統一的首層目錄命名**，前端套件與資產集中於 `frontend/`；純前端靜態專案亦須保留 `frontend/index.html`。各目錄是否必備依 [§2.1 專案類型目錄適用表](#21-專案類型目錄適用表xk-dec-0009-r5r4)：`APP`／`SHOP` 全端倉八項必備；`LP`／`CORP`／`BRAND` 不適用之目錄可於 README 標 `N/A`、免塞空目錄；`.github/workflows/` 於骨架階段為選配（R4）。
> 2. **展示部署雙軌隔離**：作品集展示統一由中央 Hub（`xk2022/xk-website-showcase`）發布，個別專案原則上不自行開啟 GitHub Pages。**私有儲存庫（Private Repo）必須交付經審查且鎖定 SHA-256 的靜態成品 ZIP（`staticArtifact`）**，嚴禁將私有 Repo 設為公開或要求跨庫讀取憑證。
> 3. **概念提案（`proposal`）防誤認紅線**：凡狀態為 `proposal` 的案件，必須設定 `indexable: false`（保留 `noindex` 並排除於 Sitemap），且畫面與文案必須明確標示「概念提案・非官方網站，未代表正式客戶委託」。

---

## 1. 使用原則

- 每個網站專案 Repo 都必須包含根目錄 `README.md` 與 `AGENTS.md`。
- 每個網站專案保留獨立的原始碼 Repo，並嚴格依照 [網站 Repo 命名規範](website-repository-naming.md) 命名。
- 所有作品集展示網站統一透過 `xk2022/xk-website-showcase`（`https://showcase.xplorekaleidoscope.com/`）建置與發布。
- `README.md` 必須明確區分**原始碼位置**、**作品集展示網址**及**正式營運網址**；反映實際交付狀態，嚴禁填寫尚未確認或不存在的網址，嚴禁公開任何 API Key、密碼或 Token（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。

---

## 2. README.md 標準範本（可直接複製使用）

````markdown
# <專案正式名稱>

用一句話說明網站的主要用途與提供的服務。

## 專案資訊

| 項目       | 內容                                                                                                                       |
| ---------- | -------------------------------------------------------------------------------------------------------------------------- |
| 專案名稱   | <專案正式名稱>                                                                                                             |
| Repository | `xk-<類型>-<主題>`                                                                                                         |
| 網站類型   | Landing Page (`LP`) / Brand Website (`BRAND`) / Corporate Website (`CORP`) / E-commerce (`SHOP`) / Web Application (`APP`) |
| 專案狀態   | `proposal` / `development` / `production` / `portfolio` / `archived`                                                       |
| 主要使用者 | <主要使用網站的對象>                                                                                                       |
| 核心用途   | <使用者透過網站主要完成的事情>                                                                                             |
| 專案性質   | 客戶委託 / XK 自主規劃 / 內部專案                                                                                          |
| 最後更新   | `YYYY-MM-DD`                                                                                                               |

## 網站用途

### 專案目標

說明本網站建立的目的，以及希望解決的營運問題。

### 主要使用者

- 一般消費者 / 企業客戶 / 潛在客戶 / 內部管理人員（依實際對象保留）

### 核心功能

- 功能一。
- 功能二。
- 功能三。

### 功能限制與邊界

說明目前尚未提供或不包含的功能（例如：僅在本頁產生詢價摘要、無真實後端收件、模擬交易不收款等），避免閱讀者誤認網站具備尚未實作的能力。

## 網站網址

| 類型         | 網址                                              |
| ------------ | ------------------------------------------------- |
| 作品集展示   | `https://showcase.xplorekaleidoscope.com/<slug>/` |
| 正式營運網站 | 依實際已驗證網址填寫（無則刪除此列）              |
| 提案展示     | 依實際已驗證網址填寫（無則刪除此列）              |

## 中央展示部署（XK Showcase Hub）

所有作品集展示網站統一透過中央 Hub 管理（`https://github.com/xk2022/xk-website-showcase`）：

| 項目                   | 設定                                                                         |
| ---------------------- | ---------------------------------------------------------------------------- |
| 展示部署 Repository    | `xk2022/xk-website-showcase`                                                 |
| 展示平台與網域         | GitHub Pages（`https://showcase.xplorekaleidoscope.com`）                    |
| 本專案展示路徑（Slug） | `/<slug>/`（小寫英數字與連字號，全站唯一，不一定等於 Repo 主題名）           |
| 完整展示網址           | `https://showcase.xplorekaleidoscope.com/<slug>/`                            |
| 交付與建置模式         | 公開來源 `Git-built` / 私有來源經審查之 `staticArtifact` ZIP（SHA-256 鎖定） |

### 中央登記與更新流程

1. 確認個別網站 Repo 之測試、靜態匯出（Next.js `frontend/out/` 或 Vite `frontend/dist/`）與子路徑資源檢查通過。
2. 於 `xk-website-showcase` 的 `config/showcases.json` 登記專案資訊（若為私有 Repo，須先產出並審查靜態壓縮檔與 `SHA-256`、`sourceSha`）。
3. 執行 Showcase Hub 建置與公開驗證 Workflow（`resolve-sources` → `build-showcases` → `verify-publication`），確認公開 HTTPS 資產與頁面無誤後才算發布完成。

## 專案交付資訊

| 項目     | 內容                                                                 |
| -------- | -------------------------------------------------------------------- |
| 交付類型 | 正式網站 / 概念提案 / 作品集展示 / 內部系統                          |
| 專案狀態 | `proposal` / `development` / `production` / `portfolio` / `archived` |
| 展示狀態 | 未登記 / 已登記 / 已發布                                             |
| 維護狀態 | 持續維護 / 暫停維護 / 停止維護                                       |
| 部署管理 | XK Showcase Hub（或註明獨立正式環境）                                |

> 注意：作品集展示已發布，不代表網站已受客戶正式委託、交付或正式營運。

## 技術架構

_(僅列出本專案實際使用的技術，不適用之項目請刪除)_

| 項目                      | 技術或服務                             |
| ------------------------- | -------------------------------------- |
| Frontend                  | Next.js / React + Vite / 純靜態 HTML（依前端技術治理政策 V1.0；例外 Vue 3／Angular） |
| Backend                   | Spring Boot / 不適用                   |
| Database                  | PostgreSQL / 不適用                    |
| Styling                   | Tailwind CSS / CSS                     |
| Testing                   | Vitest / Playwright / Node test runner |
| Runtime & Package Manager | Node.js 24.x / `npm`                   |
| Hosting                   | XK Showcase Hub / Vercel / VPS         |

## 專案目錄結構

```text
<repo-name>/
├── .github/workflows/        # 選配：骨架階段可省略，授權後由 ci/* 加入
├── docs/
├── frontend/
│   ├── package.json
│   ├── src/
│   └── public/
├── backend/
├── infrastructure/
├── tests/e2e/
├── AGENTS.md
└── README.md
```

- 首層目錄適用依專案類型（見下方 XK-DOC-0048 §2.1 適用表）：`APP`／`SHOP` 八項必備（未啟用目錄可用 `.gitkeep` 保留）；`LP`／`CORP`／`BRAND` 不適用目錄可在本 README 標 `N/A`，不必建立空目錄；`.github/workflows/` 骨架階段選配。
- 純前端專案亦保留 `frontend/`（靜態 HTML 入口置於 `frontend/index.html`）；工作流程與跨元件文件留於根目錄。

## 本機開發與驗證

- **環境需求**：Node.js 24.x、`npm`（以下指令於同一個 shell 執行）

```bash
cd frontend
npm ci
npm run dev
```

```bash
# 程式碼檢查與正式建置（依專案實際設定調整）
npm run lint
npm run typecheck
npm test
npm run build
```

## 靜態展示建置規範（Showcase Hub 合規要求）

1. **靜態輸出**：必須支援靜態網站匯出（Next.js 預設 `frontend/out/index.html`；Vite 預設 `frontend/dist/index.html`）。
2. **相對／子路徑隔離**：網站資源必須正確支援獨立展示子路徑（例如 `/march-tangbao/_next/static/`），**嚴禁將資源寫死為網域根目錄絕對路徑**，避免多站共用網域時互搶資源。
3. **SEO 與索引控制**：
   - `Canonical URL` 與 `Open Graph URL` 必須指向本專案專屬展示路徑，不可全部指向 Showcase 首頁。
   - 若狀態為 `proposal`（概念提案），必須設定 `noindex` 並於 `showcases.json` 標記 `indexable: false`。
4. **靜態與環境限制**：GitHub Pages 僅託管純靜態檔案；若需登入、資料庫或真實收件，必須串接獨立後端或約定之第三方服務。

## 測試與驗收

- **驗證範圍**：桌面與手機響應式版面、導覽與內部連結、表單與互動邊界、靜態資源載入、子路徑正確性、SEO／Meta 標籤及基本無障礙檢查。
- **驗收紀錄**：實測步驟、受測尺寸、執行結果與對應 `commit SHA` 統一記錄於 `docs/ACCEPTANCE.md`（或 `VERIFICATION.md`）。

## 相關文件

- `website-repository-naming.md`：XK SYSTEM 網站專案 Repo 命名規範
- `website-project-readme-template.md`：XK SYSTEM 網站專案 README 範本
- `xk2022/xk-website-showcase`：中央展示與部署 Repository
````

---

## 2.1 專案類型目錄適用表（XK-DEC-0009 R5／R4）

| 專案類型 | `README.md` | `AGENTS.md` | `docs/` | `frontend/` | `backend/` | `infrastructure/` | `tests/e2e/` | `.github/workflows/` |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `APP`、`SHOP`（全端倉） | 必備 | 必備 | 必備 | 必備 | 必備 | 必備 | 必備 | 必備（骨架階段選配，見下） |
| `LP`、`CORP`、`BRAND` | 必備 | 必備 | 必備 | 必備 | 無後端可標 N/A | 無部署資產可標 N/A | 無 E2E 可標 N/A | 選配 |
| 共用庫（`xk-base`、`xk-upms`、`xk-adm` 等） | 依 [XK-DOC-0071](shared-module-development-standard.md) 工程結構（沿用公司首層 `frontend`、`backend`、`infrastructure`、`docs`），不適用本表 | | | | | | | |
| 純文件倉（`xplore-kaleidoscope`、`company-brain-docs` 等） | 不適用本表 | | | | | | | |

- **標 N/A 的方式**：在 README 增列「目錄適用性」小節，逐項寫明 `N/A` 與原因（例如：「`backend/`：N/A，純靜態頁無後端」）；**實際有後端、部署資產或 E2E 測試者仍須建立並維護對應目錄**，不得以 N/A 規避。
- **`.github/workflows/`（R4）**：骨架階段為選配，可由網頁或建倉範本建立；不為 CLI Token 補開 `workflow` scope；真正 CI 僅經授權後由 `ci/*` 分支加入（依 [XK-DOC-0046](development-workflow.md) §1.5、§4.3）；骨架階段不因缺少 workflow 檔阻擋 PR #1。
- 預設分支集依 [XK-DOC-0046](development-workflow.md) §1.4：`APP`／`SHOP`／`SAAS` 八分支；`LP`／`CORP`／`BRAND` 精簡版（`main` + `dev` + `feat/*`）。

---

## 3. 專案狀態（`status`）標準定義

所有網站專案同一時間僅指定一個主要狀態，必須嚴格依實際交付目的與驗證進度選用：

| 狀態           | 英文代碼      | 定義與使用限制                                                                                            |
| :------------- | :------------ | :-------------------------------------------------------------------------------------------------------- |
| **提案展示**   | `proposal`    | 用於提案、概念驗證或客戶確認，尚未正式交付；**必須加上非官方提案警語並停用搜尋引擎索引（`noindex`）**。   |
| **開發中**     | `development` | 正在開發、測試或調整階段。                                                                                |
| **正式上線**   | `production`  | 已完成正式交付並上線提供服務（持續維護中亦維持此狀態；**已完成但尚未正式上線者嚴禁標為 `production`**）。 |
| **作品集展示** | `portfolio`   | 主要交付目的為作品集或自主展示專案（正式網站不會僅因被收錄進作品集而改標為 `portfolio`）。                |
| **已封存**     | `archived`    | 已停止維護或不再持續使用（不代表 Repo 必須刪除）。                                                        |

---

## 4. 不同網站類型的 README 撰寫重點

AI 或工程師在為不同前綴的儲存庫初始化 `README.md` 時，必須在「網站用途與核心功能」區塊補齊對應類型的必要說明：

### 4.1 Landing Page（`xk-lp-*`）

- 推廣活動或服務名稱
- 目標客群（Target Audience）
- 主要行銷目的
- 主要轉換行動（Primary CTA）
- 表單或聯絡方式（須明確標示僅產生本機摘要或真實收件）

### 4.2 Corporate Website（`xk-corp-*`）

- 公司或企業簡介
- 主要服務項目
- 服務區域
- 合作流程
- 聯絡方式

### 4.3 Brand Website（`xk-brand-*`）

- 品牌定位
- 品牌故事
- 主要產品系列
- 品牌特色
- 銷售通路或購買資訊（外部賣場導購或門市資訊）

### 4.4 E-commerce（`xk-shop-*`）

- 商城經營主體
- 商品類別
- 購物流程（含現貨／預購規則）
- 訂單及付款功能（**必須明確標示為模擬交易或真實金流**）
- 配送或售後服務規則

### 4.5 Web Application（`xk-app-*`）

- 系統使用對象與角色定義
- 核心業務流程
- 主要功能模組
- 使用者權限邊界
- 資料管理及系統整合方式（API / 資料庫）

---

## 5. README 維護時機與更新規則

- **必須同步更新的時機**：
  1. 專案建立初始化時（完成基本資訊與網站用途）。
  2. 網站網址、Showcase Slug 或中央展示部署設定異動時。
  3. 專案狀態（`status`）改變或專案正式封存（`archived`，須說明停止維護情況）時。
  4. 新增重要功能模組，或技術架構有重大異動時。
- **不需記錄於 README 的項目**：不需在 README 流水帳記錄每一次微小程式修改，詳細變更軌跡一律透過 Git Commit、Git Tag 或版本變更紀錄（Changelog / `ACCEPTANCE.md`）管理。

---

## 6. 文件適用邊界（Boundary Rules）

本規範僅定義網站專案 `README.md` 的資訊結構與維護原則。**以下機密、商業或深度技術細節嚴禁直接寫入公開 Repo 的 `README.md`**，應依各自專屬文件或私有管理規範處理：

- 內部服務方案細節與報價代碼／底價
- 真實客戶管理資訊與聯絡個資
- 完整商業需求規格書（PRD）
- 詳細 UI/UX 設計系統規範
- 內部 API 完整契約與資料庫實體結構（ERD / Schema）
- 正式環境部署憑證與維運操作手冊
- 資安防護細節與權限控管策略

> **核心分工原則**：`README.md` 的目的是讓閱讀者與 AI 快速理解專案定位、交付狀態、技術架構與展示網址，**不取代完整的專案規格或技術文件**。每個網站保留獨立的原始碼 Repo，所有作品集展示網站統一交由 `xk2022/xk-website-showcase` 集中管理建置與發布。

## INFRA-002 V7 分支導航

main 為純文件入口；上列程式目錄及啟動指令適用 dev 或核准程式分支，不適用 main。README 必須列出實際分支連結、環境、版本 Tag/SHA、驗收及發布索引；AGENTS 在 main 與程式分支均提供適用導航。只有 release 分支可執行 CI/CD；依 [開發規範](development-workflow.md) 裁減環境。Showcase 既有發布綁定須另行遷移核准。

## 版本修訂紀錄｜v1.3（2026-12-11）

- 依董事長 2026-12-11 拍板（[XK-DEC-0009](../10_decisions/2026-12-11-git-governance-fixes.md) R4、R5）：紅線 1 由「一體適用」改為依專案類型適用；新增 §2.1 專案類型目錄適用表；`.github/workflows/` 骨架階段改選配。其餘章節不變；須經 B 級 PR 與董事長核准合併後生效。

## 共用模組 V2.0 適用補充（候選）

> **V2.0 修訂候選**（`XKS-2026-0009`）：依 [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md) 記錄本次 B／A／A／B；本 PR 合併、遠端讀回及生效條件確認前，新條文不作工程執行依據。

Library README 應區分「目標規劃／既有實作／實測證據」，列套件、依賴、來源分支／SHA／Tree、相容矩陣、成熟度及發布索引；不得套用網站 production 或四套服務概念。目錄依 DOC-0071 實際需求，不建立空模組。三共用庫八分支見 DOC-0046 §1.4，main 仍純文件。
