---
id: XK-DOC-0045
kind: document
title: 架構選擇與系統分工
status: 已生效
version: "1.4"
source: "doc/99_archive/04_engineering/architecture.md"
decision:
  - "2026-11-20.md"
  - "2026-11-25.md"
related:
  - XK-DOC-0023
  - XK-DOC-0040
  - XK-DOC-0042
  - XK-DOC-0066
  - XK-DOC-0071
visibility: internal
indexable: true
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 核准 [PR #116](https://github.com/xk2022/xplore-kaleidoscope/pull/116)（前端技術治理政策 V1.0）；PostgreSQL 17.x 依 [XK-DEC-0011](../10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md)"
topic_authority: true
authority_for: ["開發規範／技術公版", "前端政策"]
---

# 架構選擇與系統分工

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 核准 [PR #116](https://github.com/xk2022/xplore-kaleidoscope/pull/116)（前端技術治理政策 V1.0）；PostgreSQL 17.x 依 [XK-DEC-0011](../10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md)

[原始文件](../doc/99_archive/04_engineering/architecture.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/99_archive/04_engineering/architecture.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

> **AI 架構選型與權限最高紅線**：
>
> 1. **前端框架依「XK SYSTEM 前端技術治理政策 V1.0」分流**（見下文）：公開內容與 SEO 導向（`LP`、`BRAND`、`CORP`）優先採用 **Next.js**（純前端部署採靜態匯出）；需登入與角色權限控管的互動系統（`APP`、AI 文件助理、管理後台）優先採用 **React + TypeScript + Vite** 搭配 Spring Boot。Vue 3 與 Angular 依該政策第 4、5 條作為例外或指定型技術。若企業同時需要公開官網與作業後台，**兩者必須分離選型**，嚴禁混用或用純 SPA 承載公開 SEO 頁面。
> 2. **後端零信任權限檢查**：前端僅依權限控制選單與按鈕顯示；**後端必須對每一次 API 請求獨立驗證操作權限與資料存取範圍**。AI 文件問答系統在執行檢索與生成回答前，**必須先驗證使用者對目標文件的讀取權限**。
> 3. **Pending 版本基準誠實原則**：後端版本已固定為 **Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31；2026-12-12 董事長裁示固定為後續所有專案標準版本，取代已於 2026/06/30 結束免費支援的 3.5.x）**，不得回退 3.x；資料庫已正式鎖定為 **PostgreSQL 17.x**（2026-12-12 董事長核准，XK-DEC-0011）；下表標註為 `TODO Pending` 的軟體版本（Spring AI、pgvector 等）為設計基準，**實際開案或修改既有 Repo 時，必須以該目標儲存庫的 `pom.xml` / `package.json` 實測驗證版本為準**。

---

## XK SYSTEM 前端技術治理政策 V1.0

> 董事長 2026-12-16 核定。本政策為公司前端選型的最高依據；本文件其他前端敘述與本政策不一致時，以本政策為準。

1. React + TypeScript 為公司預設前端生態系。
2. Next.js 為公開網站、品牌官網、電商及 SEO 導向產品的優先框架。
3. React + Vite 為管理後台及操作型系統的優先框架。
4. Vue 3 為核准例外技術，依客戶需求及商業效益採用。
5. Angular 為指定型技術，依客戶既有架構或標案需求採用。
6. 新專案原則上沿用公司 Starter Kit。
7. 既有專案不因公版更新而強制遷移。
8. 技術例外由系統架構部評估，總經理覆核。

## 1. 新案前端選型矩陣

| 主要業務需求                                     | 指定前端技術                                          | 適用專案類型與驗收標準                                                                                                                                                                                                        |
| :----------------------------------------------- | :---------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **公開內容需搜尋引擎收錄（SEO）與社群分享預覽**  | **Next.js**<br>（純前端部署採靜態產生與匯出）         | `LP`、`BRAND`、公開的 `CORP` 企業形象官網（類型代碼依[命名規範](website-repository-naming.md)）。<br>**驗收重點**：檢查輸出 HTML 原始碼是否包含主要文案、Title、Description 與 OG 分享資訊（即使串接詢價 API 仍維持此選型）。 |
| **使用者登入後依角色與資料權限執行互動業務流程** | **React + TypeScript + Vite**<br>搭配 **Spring Boot** | `APP`、AI 文件助理、企業客戶專區或管理後台。<br>**驗收重點**：使用不同權限帳號實測可執行的操作與可讀取的資料隔離邊界。                                                                                                        |

## 2. 系統元件分工與驗收界線

接案與規劃前，必須先確認「資料要送到哪裡、是否需要持久化保存」，再決定引入的系統元件：

| 使用者目標動作           | 必要系統元件                        | 可驗收的完成標準（DoD）                                                                      |
| :----------------------- | :---------------------------------- | :------------------------------------------------------------------------------------------- |
| **產生可複製的詢價摘要** | 瀏覽器表單 + 頁面記憶體             | 畫面可即時修改與一鍵複製摘要；重新整理頁面後草稿清空，無後端依賴。                           |
| **正式提交詢問或表單**   | 前端 + 收件端點（或約定第三方服務） | **僅在收到實際收件成功回應後才顯示成功提示**；失敗時必須保留使用者已輸入內容（嚴禁假成功）。 |
| **建立並追蹤業務案件**   | 前端 + 業務 API + 關聯式資料庫      | 建立後可依角色權限查詢同一案件及其最新狀態變更。                                             |

- **職責邊界**：前端負責畫面呈現與輸入即時回饋；後端負責請求參數驗證、業務規則執行與資料庫操作；**所有第三方服務憑證（API Key）一律由服務端環境變數提供**，嚴禁暴露於前端程式碼中（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。

## 3. 技術公版（技術棧決策狀態基準）

> 本節是「開發規範／技術公版」主題的正文：後端 Spring Boot 4.2.x（Java 21）、資料庫 PostgreSQL 17.x、DB TLS（`sslmode=verify-full`、`channelBinding=require`）。其他文件只放連結。

| 決策狀態                         | 工程基準與限制                                                                                                                                                                                           |
| :------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`Confirmed`（已核准）**        | 產品架構先採**單應用（Modular Monolith）、單租戶**；工具鏈採用 **Maven、Flyway、`pgvector` 及 GitHub Actions**；**Node.js 24.x** 已於官網正式採用。<br>**後端版本固定**：**Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31；2026-12-12 董事長裁示固定為後續所有專案標準版本，取代已於 2026/06/30 結束免費支援的 3.5.x）**（對齊 `xk-base@dev`）。                                                      |
| **`Confirmed`（已核准）** | **PostgreSQL 17.x** 正式鎖定為標準資料庫版本（**2026-12-12 董事長核准 [t508u]**，[XK-DEC-0011](../10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md)）：最新小版 `17.12`，官方支援至 **2029/11/08**，小版本隨官方安全修補滾動更新；**18.x**（支援至 2030/11/14）列為 2027 下半年新案評估選項；**19.0** 剛發布不採用。已於 **Little Me** 與**御品園**以 PostgreSQL 17.12 實作驗證。<br>資料庫連線安全（生產與測試託管資料庫強制）：TLS `sslmode=verify-full`＋`channelBinding=require`；DB 伺服器 TLS 憑證限 **RSA／ECDSA**（禁用 Ed25519，防範 `CVE-2026-53712`／SCRAM-SHA-256-PLUS 降級）；pgJDBC 維持最新修補版並定期 OSV 掃描。 |
| **`TODO Pending`（待實作驗證）** | **Spring AI 1.1.7、`pgvector` 0.8.5** 為產品文件基準，須在實作庫驗證依賴與整合相容性（Spring AI 須驗證與 Spring Boot 4.2.x 相容，必要時升版）；認證方案與實際託管驗證仍待確認（APP 部署方向依 2026-11-25 決議執行）。 |

## 4. 多租戶升級評估門檻

- 當遇到**多家客戶共用同一套部署**、**合約明訂強資料隔離**，或需要**企業組織成員、角色權限與訂閱制**時，必須先記錄對資料模型（ERD）、權限控管與資料庫遷移（Migration）的影響評估報告，**交由負責人正式決議是否引入多租戶架構**，AI 嚴禁擅自導入多租戶設計。

## 關聯文件與決議

- [APP 開發規範 v1.0](app-development-standard.md)（`XK-DOC-0042`） · [網站 Repo 命名規範](website-repository-naming.md)
- [技術決議](../10_decisions/2026-11-20.md) · [APP 決議](../10_decisions/2026-11-25.md)
- 共用底座總覽見 [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`）；共用套件整合另見 [共用模組開發規範](shared-module-development-standard.md)（`XK-DOC-0071`）

## AI 交付前自檢清單（Architecture Checklist）

- [ ] 公開內容與 SEO 頁面（`LP`、`BRAND`、`CORP`）是否採用 Next.js 並檢查輸出 HTML 包含完整文案與 Meta 資訊？
- [ ] 需登入與角色權限控管的互動系統（`APP`、管理後台）是否採用 React + Vite + Spring Boot？
- [ ] 後端是否採固定版本 Spring Boot 4.2.x（Java 21），未回退 3.x？
- [ ] 資料庫是否採 PostgreSQL 17.x，且生產／測試託管連線為 `sslmode=verify-full`＋`channelBinding=require`、DB 伺服器 TLS 憑證為 RSA／ECDSA（非 Ed25519）？
- [ ] 後端是否對每一次 API 請求獨立驗證操作權限與資料讀取範圍（零信任原則）？
- [ ] 單純產生前端摘要的表單，是否已確認未發送無效網路請求且重新整理後草稿清空？

## 共用模組 V2.0 適用補充（候選）

> **V2.0 修訂候選**（`XKS-2026-0009`）：依 [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md) 記錄本次 B／A／A／B；本 PR 合併、遠端讀回及生效條件確認前，新條文不作工程執行依據。

BASE／UPMS／ADM 為可嵌入 Library／Starter 與前端套件，使用既有三庫，依 DOC-0071 完整工程基線與相容契約；不推定集中認證服務、SSO、微服務部署或新增業務能力。選配 tenant 的工程設計已在本次範圍內；實際產品採用仍依多租戶評估與產品授權，未通過 FORCE ROW LEVEL SECURITY 及完整跨租戶測試不得標穩定。現行 Java／Spring Boot／PostgreSQL 與 TLS 基線保留，實際版本可取得性與漏洞修補須工程重驗。
