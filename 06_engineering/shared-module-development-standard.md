---
id: XK-DOC-0071
kind: document
title: 共用模組開發規範
status: confirmed
version: "1.2"
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核；2026-12-11 編號重編與整併（SM-001）"
decision:
  - XK-DEC-0008
related:
  - XK-DOC-0066
  - XK-DOC-0069
  - XK-DOC-0072
  - XK-DOC-0045
  - XK-DOC-0040
  - XK-DOC-0046
---

# 共用模組開發規範

本規範補充 [APP 開發](app-development-standard.md)、[架構](architecture.md)、[API 與資料](api-and-data.md)、[測試與發布](testing-and-release.md)，不取代既有決議。

> **沿革**：原編號 `XK-DOC-0067` 與 [雲端主機與部署平台規範候選](cloud-hosting-standard.md) 撞號，2026-12-11 重編為 `XK-DOC-0071`；內容規則不變，僅補充與 `XK-DOC-0066` 的分工。

## 0. 文件分工與優先順序

| 文件 | 定位 | 不重複的內容 |
| --- | --- | --- |
| [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`） | **總覽**：核心三底座、擴充模組藍圖（上限 7）、三振法則、底座優先紅線 | 各底座職責與清單只維護於此 |
| 本規範（`XK-DOC-0071`） | **怎麼開發**：責任與依賴、工程結構、發布與整合、資料與安全 | 不再重列底座清單與模組藍圖 |
| [Repository 盤點](shared-module-inventory.md)（`XK-DOC-0072`） | **現況證據**：九庫快照（SM-002） | 不寫規範，只寫證據與缺口 |
| [SM 任務卡](shared-module-roadmap.md)（`XK-DOC-0069`） | **進度**：SM-001～012 依賴與驗收 | 不寫規範，只寫任務與狀態 |

兩份規範文字出現差異時：**`XK-DOC-0066` 之底座定位與紅線為準**；原差異項已於 2026-12-11 經董事長拍板定案，詳見下方 §5。

## 1. 責任與依賴
XK-BASE 提供通用型別、錯誤、工具；UPMS 提供身份與權限；ADM（`xk-adm`）涵蓋管理後台登入框架與系統參數及字典設計（後續可規劃拆分為不同微服務）；TOM、FMS 屬與 ADMIN 平級之獨立領域系統，不歸納入 `xk-adm` 且不計入 ADMIN 七模組上限，依領域需求獨立評估。產品保有業務角色、資料範圍及流程。禁止共用模組反向依賴產品、循環依賴及複製已發布套件。
領域 common 僅在跨子模組有實際需求時建立，限純 Java 型別、常數、例外及值物件；不得含 Spring Bean、JPA 或業務流程。不另設 XK-COMMON。

## 2. 工程結構
沿用公司首層結構 frontend、backend、infrastructure、docs。後端採 Maven Multi-Module，按需求建立 common、contract、core、persistence、spring-boot-starter、test-support、bom、server。Contract 為公開介面；Core 不依賴 Persistence；Starter 組裝實作。Server 與 SSO 暫緩。禁止空模組。技術版本沿用 [架構](architecture.md)（`XK-DOC-0045`），實際版本須驗證；認證不預設 JWT。

## 3. 發布與整合
採 SemVer、不可變正式套件、固定版本及必要 BOM。GitHub Packages 僅為**候選**（與 `XK-DOC-0066` 「不預設架設私有遠端 Package Registry」一致），須先於 SM-005 驗證權限、額度與成本後才可啟用；不得購買付費資源。正式環境禁止 SNAPSHOT 或動態版本。PR 必須通過單元、整合、架構、相容性、安全與遷移測試；RC 先由 LeadFlow 驗證，再發布正式版。維護 CHANGELOG、整合指南、配置及相容矩陣。前端共用套件依需求建立，品牌與 API URL 不硬編碼。
分支、PR 與合併規則依 [任務、分支與合併](development-workflow.md)（`XK-DOC-0046`），本規範不另訂。

## 4. 資料與安全
產品獨立部署、資料隔離、單租戶優先。Migration 由模組提供設計、產品統籌唯一執行來源及版本順序；驗證升級與備份復原。後端強制授權、最小權限、預設拒絕；密碼安全雜湊、憑證不得入庫（依 `XK-DOC-0023` 方案 B），稽核不得洩漏敏感資料。若採 Token，驗證簽章、期限、issuer、audience。前端權限不取代後端。展示只用合成資料。既有正式交付不因本規範強制重構。

## 5. 董事長拍板定案（2026-12-11）

- **ADM 責任邊界（已定案）**：`xk-adm` 同時包含管理後台登入框架與系統參數／字典設計，後續可視系統演進規劃拆分為不同微服務。
- **TOM、FMS 與七模組上限（已定案）**：`XK-DOC-0066` 之七模組上限係針對 ADMIN 後台管理系統規劃；TOM 與 FMS 屬與 ADMIN 平級之獨立領域系統，不歸納入 `xk-adm`，亦不佔用 ADMIN 七模組上限。

詳見 [盤點](shared-module-inventory.md)、[任務卡](shared-module-roadmap.md)、[總覽](shared-modules.md) 與 [決議 XK-DEC-0008](../10_decisions/2026-11-30-shared-modules.md)。
