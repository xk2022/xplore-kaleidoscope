---
title: 官網與現行系統介面健檢診斷報告 — 隆通（官網線＋貨運系統線）
project: XKS-2026-0006-longtong (XKS-2026-0006)
doc_id: S1-2
status: draft
version: v0.1
created_at: 2026-12-12
work_order: XKS-2026-0006 Stage 1（總經理 2026-12-12 交辦 SALES_AGENT）
location: xplore-kaleidoscope/20_memory/03_PROJECTS/XKS-2026-0006-longtong/
visibility: internal
---

# 官網數位體質與現行系統資產健檢診斷報告 — 隆通（XKS-2026-0006）

> 狀態：**草稿（DRAFT）｜內部文件｜【待董事長核准後對外提供】**｜依 `company-brain-docs/03_SKILLS/sales_marketing/website_audit.md` 五大維度（總分 100）與 `11_templates/website-audit-report-template.md` 結構產出。
> 合規：僅記錄公開網址與公開商號／公司名稱；**無**自然人姓名、電話、Email、地址、統編、憑證、報價或華威／遠雄資料。盤點時發現之既有敏感資料**一律去識別化描述，未收錄原文**（見 §6）。
> 誠實聲明：
> 1. 官網線受檢標的 `xk-lp-longtong-logistics` 是 **XK SYSTEM 自主規劃之提案展示頁**，非客戶委託、非客戶正式營運官網。客戶自有官網 `[待客戶提供]`（倉庫內查無紀錄）。
> 2. 評分依據為 2026-12-12（Asia/Taipei）**原始碼與文件閱讀**＋**公開頁 HTML 唯讀抓取**；**未執行 Lighthouse、未做實機手機測試**，故 §2 分數為「SALES 初評參考分」，待 DESIGN／QA 實測校正。
> 3. 系統線（`xk-app-logistics`、`xk-delivery-longtong`）為登入型業務系統，不適用官網五大維度計分，改以 §4、§5 現況健檢表呈現。

## 1. 基本資訊與現況盤點

| 欄位 | 內容 |
| :--- | :--- |
| 關聯任務／專案編號 | `XKS-2026-0006` ／ `XKS-2026-0006-longtong` |
| 客戶名稱（公開） | 官網線：隆通物流實業社；系統線：隆通貨運（正式全名 `[待官方登記查核]`） |
| 檢核網址（公開） | 官網線展示頁 https://showcase.xplorekaleidoscope.com/longtong-logistics/（HTTP 200）；系統線合成展示 https://showcase.xplorekaleidoscope.com/logistics/（HTTP 200）；系統線 UAT／正式網址：**尚無** |
| 檢核倉庫與版本 | `xk-lp-longtong-logistics` `main` @ `a9cbb6f`（公開快照 `af43789`）；`xk-app-logistics` `dev` @ `863ab60`（PR #40 已併入）、`main` @ `8815751`；`xk-delivery-longtong` `main` @ `5a72af0`、`dev` @ `56ef9ab` |
| 檢核日期與方式 | 2026-12-12（Asia/Taipei）｜唯讀盤點；未修改任何受檢倉庫 |
| 官網線總分（滿分 100） | **59 分（SALES 初評參考分，展示頁性質，見 §2）** |
| 一句話體質結論 | 官網線展示頁工程品質佳、無個資收集，但**定位為「理貨包裝批次需求整理」與系統線「貨運」業務是否吻合待確認**，且無正式聯絡管道、刻意不索引，尚不具接單轉換能力；系統線工程能力完整度高，**但目前無任何可供客戶開啟之 UAT 網址，正式派工與照片等政策仍 fail-closed**。 |

## 2. 官網線五大評估維度評分總表（`xk-lp-longtong-logistics`，SALES 初評參考分）

| 評估維度 | 滿分 | 參考分 | 現況摘錄（出處） | 主要扣分點 |
| :--- | :---: | :---: | :--- | :--- |
| 1. 第一印象與品牌信任度 | 25 | 13 | 首屏主標直接點出批次分箱情境、虛構範例批次單為主視覺、標示「XK SYSTEM 提案展示」（`frontend/src/app/page.tsx`） | 無客戶 Logo、無授權實景照片、無認證或服務實績；業務定位（理貨包裝）與「貨運」品牌是否一致 `[待客戶提供]` |
| 2. 行動裝置體驗（RWD） | 25 | 18 | 具 viewport；Playwright 驗收涵蓋 320／375／768／1024／1440 px 與 320、375 px 200% 文字（`README.md`、`VERIFICATION.md`） | 無一鍵撥號、LINE 浮動按鈕（因聯絡管道未提供）；未做實機測試 |
| 3. 詢價轉換路徑 | 20 | 8 | 批次需求單可新增品項、驗證、產生並複製摘要（`frontend/src/components/batch-form.tsx`） | **流程止於「複製摘要」**，無送出管道、無「帶著摘要聯絡隆通」CTA；頁面明示「已整理，尚未送達隆通」 |
| 4. 搜尋引擎基礎（SEO） | 15 | 7 | HTTPS、Title、Description、單一 H1、唯一圖片具 alt、canonical、OG 分享圖皆具備（公開頁 HTML） | 提案刻意 `noindex, nofollow`、`robots.txt` 全站 `Disallow`；無 JSON-LD 結構化資料；canonical 指向 Showcase 子路徑而非客戶網域 |
| 5. 載入速度與技術債 | 15 | 13 | Next.js 16 靜態匯出、無外部字型與第三方腳本；來源 CI 僅 `contents: read` | 未量測 Core Web Vitals；`site.ts` 預設網址仍指向已無法解析之舊子網域（需以 `SITE_URL` 覆寫），屬設定債 |
| **總計** | **100** | **59** | | 註：SEO 與轉換扣分多屬「提案展示」刻意設計，轉正式官網時可快速補齊 |

## 3. 缺失清單與業務痛點對應（官網線）

| 編號 | 所屬維度 | 具體缺失 | 對業務接單的具體負面影響 | XK SYSTEM 改版解決方案 | 優先級 |
| :--- | :--- | :--- | :--- | :--- | :---: |
| W-01 | 1 品牌信任 | 業務定位與品牌對象未經客戶確認（展示頁主打理貨包裝批次需求；系統線為貨運派車） | 若定位錯誤，訪客看不到客戶真正的服務（如運輸、承接區域），詢價流失 | 訪談確認核心服務後重寫首屏價值主張與服務區段 | P0 |
| W-02 | 3 轉換 | 無正式聯絡管道與送出 CTA | 訪客整理完需求後無處送出，**轉換率為 0** | 客戶提供並確認正式管道後，加入電話／LINE／Email CTA（基礎方案維持純前端，不建後端收件） | P0 |
| W-03 | 1 品牌信任 | 無 Logo、實景照、證照或服務實績 | B2B 採購難以建立信任 | 取得授權素材後替換；無素材前保留原創排版 | P1 |
| W-04 | 4 SEO | `noindex`／`robots` 全站禁止、無結構化資料、無客戶網域 | 搜尋引擎無法收錄，無自然流量 | 轉正式網域時開放索引、補 `LocalBusiness` JSON-LD、sitemap 與 canonical 改客戶網域 | P1（上線時） |
| W-05 | 2 RWD | 缺行動端一鍵撥號／LINE 浮動鈕 | 手機訪客需手動抄寫聯絡方式 | 與 W-02 一併實作行動底欄 CTA，預留錨點捲動空間 | P1 |
| W-06 | 5 技術債 | 舊預設網址殘留、僅 `main` 分支（`LP` 預設應啟用 `dev`） | 誤用預設建置可能產生錯誤 canonical；分支治理未對齊 | 移除舊預設網址；開工前由 DEVELOPER_AGENT 補建 `dev` | P2 |
| W-07 | 合規 | 公開頁顯示商業登記資料（見 §6 R-01） | 與本部「地址、統編不入 Git」紅線不一致，且登記地址是否為實際收貨地未確認，可能誤導訪客 | 待董事長裁示保留或移除；正式版僅顯示客戶確認之對外資訊 | P0（裁示） |

## 4. 系統線介面與資產現況健檢（`xk-app-logistics`）

### 4.1 倉庫事實
| 項目 | 現況 | 出處 |
| :--- | :--- | :--- |
| 可見性／合併設定 | private；Squash／Rebase 關閉（R7 已套用） | GitHub 倉庫設定（2026-12-12 讀回） |
| 分支 | `main`、`dev`、`sit`、`uat`、`release/{dev,sit,uat,prod}` 皆存在；`dev` 領先 `main` 30 個提交 | `git` 唯讀比對 |
| 技術棧 | React 19.3.1／TypeScript／Vite 8.3.8；Java 21、Spring Boot 4.1.3；PostgreSQL 17.12；Flyway V1～V18；Modular Monolith | `README.md` |
| 模組 | UPMS（帳號角色）、ADM（字典參數）、CRM（客戶）、TOM（訂單草稿／受理）、FMS（車輛司機）、TMS（派工／執行／異常／完成） | `README.md`、`docs/02_requirements/feature-catalog.md` |
| 文件 | `docs/` 00～12 與 98_decisions 共百餘份（PRD、領域流程、資料模型、OpenAPI、UI/UX、交接、驗證、部署、維運、舊系統盤點） | `docs/README.md` |
| 隆通最小 UAT 切片 | 2026-12-09 決策採用；PR #40 於 2026-12-09 16:29（Asia/Taipei）併入 `dev`；隔離測試 `MvpUatFlowIT` 通過、前端 1,250 項通過 | `docs/98_decisions/2026-12-09-longtong-min-mvp.md`、`docs/09_testing/longtong-mvp-l3-evidence.md` |
| 驗收狀態 | **`NOT L3_PASS`**；僅 `PASS_LOCAL`；後端完整 verify、E2E 整包、獨立覆核、備份還原皆未執行 | `longtong-mvp-l3-evidence.md` |
| 部署 | **未部署、無公開網址、未建立帳號**；Railway 兩服務候選設定（`-Xmx300m`）已寫 | `docs/10_deployment/railway-uat.md` |
| 開啟中 PR | #35（LG-PRD-002V 政策整併，draft→`dev`）、#37（`main` 轉純文件治理，draft）、#38、#39（CI 探測，draft）；#36 已關閉未合併 | GitHub PR 列表 |

### 4.2 介面現況（依原始碼與文件閱讀，未啟動實機）
| 角色／入口 | 既有畫面 | 健檢觀察 |
| :--- | :--- | :--- |
| 共用 | 登入、本人帳號與改密、錯誤／無權限頁 | 同源 HTTPS＋Secure Cookie；無預設帳號（首個 ADMIN 須互動初始化），符合資安要求 |
| ADMIN | 帳號管理、字典／參數、客戶、訂單、車輛、司機 | 功能完整；UAT 前須在 `VEHICLE_TYPE` 新增 `UAT_SYN_TRUCK` 才能派車（操作門檻，需 UAT 指南引導） |
| DISPATCHER | 客戶／司機／車輛管理、訂單工作台（草稿、正式受理）、調度工作台（指派、撤改、歷史） | 桌面優先；拖板占用、規則推薦、主管例外未開放 |
| DRIVER | 「本人運輸任務」手機頁：出發回報、運輸途中、已抵達（不含照片） | 手機優先；E2E 以桌面／Pixel 7 模擬驗證，**未經實體手機驗收** |
| 隔離驗收建置 | `/__005__/` 司機照片執行工作台（test-only） | 一般產品不載入；正式政策 BLOCKED |
| 合成展示 | Showcase `/logistics/` 離線合成互動 | 非 UAT；不得作為客戶驗收入口 |

### 4.3 系統線缺失與業務影響
| 編號 | 缺失 | 對驗收／營運的影響 | 建議處置 | 優先級 |
| :--- | :--- | :--- | :--- | :---: |
| S-01 | 無可開啟之 UAT 網址與測試帳號 | 12/28 客戶無法開始 UAT | 董事長核准 Railway 建置後，依 UAT 指南初始化（帳密不入 Git） | P0 |
| S-02 | L3 未通過（完整 verify、E2E、獨立覆核未做） | UAT 前品質門檻不足 | 架構部第五節審查時列為 UAT 前置條件 | P0 |
| S-03 | CI 仍綁 `main`，與 XK-DOC-0046 V9 不一致 | 發布流程風險 | 另以 `doc/*`／CI PR 修正（不在 SALES 範圍） | P1 |
| S-04 | 營運政策 LG-Q01～Q10 未書面核准 | 正式派工、照片、釋放、結案無法開放；上線範圍受限 | 列入客戶待確認清單，設定書面核准截止 | P0（上線） |
| S-05 | 合成派工啟用條件依資料庫名稱判斷 | 若誤將正式資料放入同名庫，合成代碼資源可被指派 | 環境隔離檢核納入第五節 | P1 |
| S-06 | 拖板獨立占用、推薦、例外等「方案 B 核准差異」未實作 | 與 LG-POL-001～003 落差 | 依 PRD Out-of-Scope／後續工作包處理，避免混入 12/28 範圍 | P1 |

## 5. 資產盤點落差（三倉關聯、重疊與斷點）

| 項目 | `xk-app-logistics` | `xk-delivery-longtong` | `xk-lp-longtong-logistics` | 落差／斷點 |
| :--- | :--- | :--- | :--- | :--- |
| 角色 | 產品原始碼主倉（唯一系統交付倉） | 商務／治理／驗收文件庫（不含原始碼） | 官網線展示頁 | 職責清楚，但兩系統倉文件互相引用不同日期基線 |
| 時程 | 12/18 核心可測、12/28 UAT 開始（2026-12-09 決策） | 路線圖目標 12/30 核心上線（2026-11-30，已標「不承諾日期」） | — | **兩倉時程不一致**；需以立項評估檔基線（待董事長確認）統一 |
| 範圍 | 最小切片明確延後照片、拖板、例外、結案 | LG-POL-001～007 為「方案 B 核准政策」，含照片與拖板 | 批次需求整理，與貨運系統無功能關聯 | 方案 B 政策範圍 vs 12/28 最小切片需於 PRD 明確切分 |
| 驗收計畫 | UAT 指南（一頁）、L3 筆記 | `05_testing/acceptance-plan.md`「未執行」 | 48 項 Playwright 已驗收 | 系統線缺正式 UAT 驗收紀錄格式與客戶簽核欄 |
| 合併設定 | R7 已套用 | **Squash／Rebase 仍開啟**（未在本次授權處置範圍） | R7 已套用 | `xk-delivery-longtong` 尚未對齊 R7 |
| 商務資料位置 | 無 | 存有商業條件文件（`01_commercial/`、`06_operations/`） | 無 | 與「商務資料留總部庫」三倉分流原則是否相符 `[待董事長確認]`（本報告不重列內容） |

## 6. 資安與個資檢核（去識別化警示）

> 以下皆為盤點時發現之既有風險，**僅以類型描述，三份 Stage 1 文件均未收錄原文**。

| 編號 | 位置（倉庫／檔案） | 去識別化描述 | 風險 | 建議 |
| :--- | :--- | :--- | :--- | :--- |
| R-01 | `xk-lp-longtong-logistics`：`frontend/src/config/company.ts`、`docs/requirements/PROJECT_BRIEF.md`、`frontend/tests/pages.spec.ts`；公開展示頁 | 偵測到原始碼、需求文件與測試含**商業登記之自然人負責人姓名、登記地址與統編**；其中登記地址與統編**亦顯示於公開展示頁** | 雖屬公開商工登記資料，但與 SALES 紅線「地址、統編嚴禁寫入 Git」不一致；且地址是否為實際收貨地未確認 | 待董事長裁示：保留（並註明依據）或由 DEVELOPER_AGENT 開 PR 移除／改為「待業主確認」；已發布快照更新須另經 Hub 流程 |
| R-02 | `xk-lp-longtong-logistics`：`docs/requirements/PROJECT_BRIEF.md` | 偵測到**他案（太陽國際物流）之聯絡人姓名與疑似含電話號碼之網址**，原文作為「避免誤用」說明 | 跨客戶資料混存 | 建議去識別化改寫為「他案窗口不得引用」，不保留姓名與號碼 |
| R-03 | `xk-delivery-longtong`：`01_commercial/`、`06_operations/` | 交付文件庫內存有合約金額、付款比例與收款狀態等商業條件 | 私有倉，但與三倉分流與「PRD 不含金額」原則有張力 | `[待董事長確認]` 是否移回總部庫 |
| R-04 | `xk-app-logistics` 歷史公開期 | 該倉 2026-12-12 前曾為 public；立項評估檔已註明內容僅含客戶名與合成資料、無金額無憑證 | 公開期間副本無法回收 | 已轉私有；無需額外動作 |
| R-05 | 三倉 | 以電話／Email 樣式掃描三倉追蹤檔，未發現真實電話或 Email（命中者經人工確認為測試數值） | 低 | 維持；正式環境密碼僅存平台變數 |
| R-06 | `xk-app-logistics` | `.env.example`、`environment.example` 僅含變數名稱；README 明示不提交 `.env`；無預設帳密 | 低 | 維持 |

## 7. 改善建議與優先級（銜接 Stage 1 PRD 與 Stage 2）

| 優先級 | 線別 | 建議 | 責任 |
| :---: | :--- | :--- | :--- |
| P0 | 系統 | 核准並建立隔離 UAT 入口（S-01）、補齊 L3 前置驗證（S-02），以趕上 12/28 合成資料 UAT | 董事長核准 → DEVELOPER／QA |
| P0 | 系統 | 取得 LG-Q01～Q10 書面核准時程；確認客戶 UAT 負責人 | 董事長／客戶 |
| P0 | 官網 | 訪談確認官網線業務定位與正式聯絡管道（W-01、W-02） | SALES（經董事長核准後聯繫） |
| P0 | 雙線 | 裁示 R-01～R-03 去識別化處置 | 董事長 |
| P1 | 系統 | 統一兩倉時程基線；`xk-delivery-longtong` 對齊 R7；CI 對齊 V9 | GM／DEVELOPER |
| P1 | 官網 | 轉正式官網時開放索引、補結構化資料、行動 CTA（W-04、W-05） | DESIGN／DEVELOPER |
| P2 | 官網 | 清除舊預設網址、補建 `dev` 分支（W-06） | DEVELOPER |

## 8. 合規與交付前檢核
- [x] 本報告未含自然人姓名、電話、Email、地址、統編、憑證或華威／遠雄資料。
- [x] 未含報價、單價、毛利、合約金額、付款條件或交期承諾。
- [x] 受檢三倉僅唯讀盤點，未修改、未開 PR、未部署。
- [ ] 對外提供本報告（或客戶版）前須經董事長核准【待董事長核准後執行】。
- [ ] §2 參考分待 DESIGN／QA 以 Lighthouse 與實機校正。
