---
id: XK-DOC-0067
kind: document
title: 雲端主機與部署平台規範候選
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "0.1"
source: "INFRA-002 文件專屬例外與 Cloud First 規劃方向"
related:
  - XK-DOC-0041
  - XK-DOC-0043
  - XK-DOC-0046
  - XK-DOC-0047
visibility: internal
indexable: true
---

# INFRA-002｜雲端主機與部署平台規範候選

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

本文件記錄負責人核准的 **Cloud First、免費優先規劃方向**及待驗證候選，不是平台商用合規、免費額度或部署許可的證明。既有 [APP 部署規範](app-deployment-standard.md) 與 [APP 決議](../10_decisions/2026-11-25.md) 繼續有效；APP PROD 仍以 VPS + Docker Compose 為既定方向，任何取代或例外須另依治理核准。公司官網及其他產品既有決議不受改變。INFRA-002 V7 方案 C 解除通用 NO_REMOTE；既有 BLOCKED_CI、產品安全、驗收與發布限制維持。平台候選不構成部署或採購授權。

## 平台候選與驗證門檻

| 層次 | 優先評估候選 | 未完成的驗證與限制 |
| --- | --- | --- |
| 靜態前端及邊緣功能 | Cloudflare Pages / Workers | Next.js 動態渲染、執行環境與相容性、自訂網域、商用條款、免費額度及超額行為待核實。 |
| 後端服務 | Render | Java 版本與容器、啟動時間、休眠、非持久檔案系統、出站與流量、商用條款及額度待核實；禁止定時 ping 規避休眠。 |
| PostgreSQL | Neon | 版本及擴充、連線、TLS、休眠、備份與還原、區域、免費商用條款和用量限制待核實。 |
| 圖片／物件儲存 | Cloudflare R2、其他相容物件儲存 | 上傳授權、公開讀取、容量、請求與流量、刪除、備份、資料所在地、商用條款及費用待比較；不得依賴後端容器本機檔案。 |

各平台均為候選，**商業條款、免費額度、帳戶資格、付款方式要求及超額行為尚未驗證，不得宣稱通過或保證零費用**。每次選用前由負責人查閱供應商現行官方條款及帳戶實際設定，記錄來源連結、查核日期、方案、用途、用量、限制與結論；任何不確定或無法防止額外支出者停止。來源：[Cloudflare 開發者文件](https://developers.cloudflare.com/)、[Render 免費方案](https://render.com/docs/free)、[Neon 定價](https://neon.com/pricing)、[Cloudflare R2 定價](https://developers.cloudflare.com/r2/pricing/)。

## 環境、成本與維運門檻

每產品及 DEV、DEMO、SIT、UAT、PROD 分別盤點帳戶與資源所有權、來源碼版本、網域、資料庫、儲存、秘密、權限與流量；資料庫及憑證不得跨環境共用。僅使用合成資料，禁止真實客戶資料，除非另經資料治理與個案授權。預先確認 HTTPS、存取控制、CORS、資料匯出／刪除、備份還原、回滾、故障處理與服務責任；正式環境仍須符合 [維運規範](../07_operations/app-operations-standard.md) 和 [發布驗收](testing-and-release.md)。

| 產品／環境 | 計畫上限 | 成本紀錄及處置 |
| --- | --- | --- |
| Little Me UAT | 7 天、現金支出 NT$0 | 啟動前逐項核對方案及免費用量、超額和付款設定；逐日記錄運算、DB、儲存、請求、流量及實際／預估費用。無法確保零支出即停止；付費、升級或新增支出須另獲核准。期滿停用及清理須另獲執行授權並依保留政策處理證據。 |
| 其他產品及環境 | 個案核准前不得產生支出 | 為前端、後端、DB、儲存、網域及備份建立預算、用量、負責人與超額處理；每月檢視與歸屬，費率和總成本待驗證。 |

## 跨產品子網域清冊

下列均為命名規劃，**未驗證網域權限、DNS、憑證或資源存在**；同名衝突、負責人、帳號與存續期限須於執行前確認。不可憑清冊建立 DNS 或部署。

| 產品／用途 | 規劃主機名稱 | 狀態 |
| --- | --- | --- |
| Little Me 商城 UAT | `little-me-uat.xplorekaleidoscope.com` | 候選，未建立 |
| Little Me 管理端 UAT | `little-me-admin-uat.xplorekaleidoscope.com` | 候選，未建立 |
| 其他產品 UAT | `<product>-uat.xplorekaleidoscope.com` | 命名模式，逐案核准 |
| 其他產品管理端 UAT | `<product>-admin-uat.xplorekaleidoscope.com` | 命名模式，逐案核准 |
| 其他環境 | `<product>-<environment>.xplorekaleidoscope.com` | 命名模式，逐案核准；避免與既有名稱衝突 |

## Little Me 優先雲端 UAT 候選

規劃先評估商城、管理端、Spring Boot API、獨立 PostgreSQL 與持久圖片儲存，依上述平台與成本門檻確認技術、商用資格及零支出可行性。7 天期限、兩個 UAT 主機名稱及零支出是規劃約束，不是部署授權或驗收結論；付費另核准。啟動前須解除適用阻擋並取得明確執行授權，鎖定受測雙庫 SHA，確認環境隔離、合成資料、存取控制、成本、停止與回滾方案。UAT 須留存版本、日期、測試者、結果及失敗重測證據，未測不得標記通過；不代表正式上線或客戶驗收。商業與交付狀態見 [CM-001](../doc/99_archive/05_projects/cm-001-little-me-commercial-delivery.md)。
