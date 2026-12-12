---
title: Stage 1 架構技術補遺 — 舊系統／舊倉盤點對照（隆通 XKS-2026-0006）
project: XKS-2026-0006-longtong (XKS-2026-0006)
doc_id: S1-4
status: draft
version: v0.1
created_at: 2026-12-12
author_role: ARCHITECT_AGENT（XK 系統架構部）
work_order: XKS-2026-0006 技術盤點補遺（總經理 2026-12-12 派工，董事長核准方案 A）
source_inputs: 業務部《跨 8 倉 GitHub＋雙 Drive 盤點對照報告》（2026-12-12 22:51）；xk-app-logistics dev @ 863ab60 唯讀實碼核對
location: xplore-kaleidoscope/20_memory/03_PROJECTS/XKS-2026-0006-longtong/
visibility: internal
---

# Stage 1 架構技術補遺 — 舊系統／舊倉盤點對照（隆通 XKS-2026-0006）

> 【草稿】【內部文件｜嚴禁對外寄送】【待董事長核准後執行】
> 性質：補充 `stage1-audit-and-prd-draft.md` 第五節與第六節之技術背景，**不修改**既有 PRD／簽核欄；不新增 PASS。
> **自審迴避**：本檔由 ARCHITECT_AGENT 撰寫，**ARCHITECT 不自審、不在本 PR 留 PASS／FAIL**；須由 QA_AGENT／SECURITY_AGENT 獨立覆核，總經理確認後由董事長決定合併。
> 方法：全部為**唯讀**核對；未修改任何倉庫設定、未部署、未連線資料庫、未執行測試；對照基準 `xk-app-logistics` `dev` @ `863ab60`（2026-12-12 23:02 台北讀回仍同）。
> 合規：XK-DOC-0023 方案 B——本檔僅有檔案路徑、類別名、行號與設定旗標；無任何自然人資料、憑證、金額。

## 0. 結論先行

1. **2023 資安規則對照（7 項）**：**2 項符合**（首登強制改密、錯誤不洩漏堆疊）、**2 項以不同方式達成或更嚴**（密碼強度＝長度 15–128＋常見密碼黑名單；重設＝僅離線人工復原、無自助 token）、**1 項部分符合**（操作稽核：帳號／參數有，FMS／CRM 主檔無逐次歷程）、**2 項缺口**（錯誤鎖定門檻為 10 次而非 3 次；**無「不得與前 3 次相同」之密碼歷史**）。差異屬「有意採 NIST 式設計」或「未實作」，須列 NFR 由客戶確認後再決定是否調整，**皆不阻斷 12/28 UAT**。
2. **車輛規則**：**維修中禁派已實作且在 12/28 最小路徑內**（建議 UAT 增補一個反向案例）；**車頭／板車「常態多對多綁定主檔」未實作，且屬 LG-POL-001（拖板獨立占用，政策未核准）→ 12/28 之外，歸 M4／S-IN-09 與 Stage 3 規格鎖定**，不得塞入最小路徑。
3. **Spring Boot 演進**：舊平台 3.5.7（MySQL）→ 新倉 4.1.3（PostgreSQL 17＋Flyway）→ 公司標準 4.2.x；**「3.4.0」僅見於業務部引述之雲端文件，8 倉內查無，列待驗證**。D8 背景段落已備於 §3.4，可供總經理補登例外決議時引用（決議編號本檔不編造）。
4. **NAS（D4 佐證）**：盤點事實為「NAS 映像安裝、部署、資料庫建置多週未完成，且須 MIS 支援」；**根因（TLS／記憶體／網路／權限）盤點未記錄，本檔不臆測**。另發現 `xk-delivery-longtong` 部署計畫仍寫「STG 優先現有 NAS」，與 D4／A-08 衝突，須對齊。
5. **6 舊倉 R7**：6 倉均 private、未封存，**皆仍開啟 Squash＋Rebase**（與 R7 基準不符）；私有倉於現行 GitHub 方案**無法啟用分支保護／Rulesets（API 403）**。另 **xkbase-app 盤點時為 public，我 23:02 讀回為 private（匿名查詢 404）**，變更者與時點不明，須確認。
6. **範圍外提醒**：總部庫 `main` 上 `reconciliation-and-security-checklist.md` 與 `XKS-2026-0006.yaml` 含應去識別化之公司識別數字（PRD §5.4 已提 yaml；本次補列 checklist），請 SECURITY／總經理處置；本檔不重列內容。

## 1. 2023 年密碼與鎖定資安規則 vs `xk-app-logistics` 現況

資料來源：2023-06 工作計畫書資安需求（業務部盤點 §3.4-4 所述，雲端原檔本次未重讀）；現況為 `dev` @ `863ab60` 實碼，路徑前綴 `backend/src/main/java/com/xksystem/logistics/upms/`。

| # | 2023 需求 | 現況實作（類別：行號） | 判定 | 架構意見 |
| :-: | :-- | :-- | :-: | :-- |
| 1 | 密碼至少 10 碼，含大小寫、數字、符號 | `PasswordPolicy`：長度 **15–128 字元**（:41）、Unicode NFC 正規化（:34）、輸入上限 512（:26）、常見密碼 SHA-256 黑名單（:20、:42，資源 `upms/passwords/common-passwords-sha256.txt`）。**無**大小寫／數字／符號組成規則 | 更嚴（長度）／不同方式（組成） | 屬「長度＋黑名單」設計（NIST 式）。若客戶堅持組成規則，須走 CR 並評估使用者體驗；建議 NFR 寫「長度與黑名單」並請客戶確認接受 |
| 2 | 首次登入強制改密 | `UpmsService.newAccount` 建帳即 `mustChangePassword=true`、臨時密碼 **15 分鐘**到期（:265–266）；臨時狀態下 `requireAdmin`／`authorizeCustomerManager` 等一律 403（:114、:253）；改密後 `authVersion++` 並撤銷全部 session（:201–202） | **符合** | UAT U1 已涵蓋；臨時密碼不入 Git 之規則須寫進 UAT runbook（承 C-04） |
| 3 | 錯 3 次鎖定一段時間 | `LoginThrottle`：視窗 15 分鐘（:12）、**第 10 次失敗**鎖 15 分鐘（:34）、最多 10,000 個鍵（:13）；鍵＝帳號＋authVersion（`UpmsService`:57–58）；未知帳號、停用帳號、被鎖定皆做等耗時比對（:59–65）。**記憶體實作，單 instance，重啟即清空** | **缺口（門檻 10≠3；無持久化）** | 3 次易被惡意鎖帳（DoS）；建議客戶確認門檻（可選 5 次＋遞增鎖定），並於多 instance 前改分散式（承 T-02）。UAT 前不改 |
| 4 | 不得與前 3 次密碼相同 | 僅檢查「新密碼≠目前密碼」（`UpmsService.changePassword`:199）；`upms_account` 僅存單一 `password_hash`（`V2__create_upms.sql`:10–12），**無密碼歷史表** | **缺口** | 需新 Flyway migration（歷史雜湊表）＋服務邏輯；屬 Phase 2／Stage 3 NFR，**不進 12/28** |
| 5 | 重設用一次性、有時效 token | **無自助重設**；`/api/v1/upms/accounts` 僅建立／更新（`AccountsController`:21–27），ADMIN 無改他人密碼 API。復原僅 `OfflineAccounts` 互動式主控台（:13–26）→ `UpmsService.recover`（:216–226）：產生臨時密碼 15 分鐘、強制改密、撤銷認證 | **不同方式（離線人工復原）** | 免寄信、攻擊面小，適合隔離 UAT；正式營運須決定是否要自助重設（會引入寄信與 token 儲存），列 Stage 3 追蹤 |
| 6 | 操作與設定異動留紀錄 | `upms_audit`（`V2`:19）記錄登入成功／失敗、建帳、改權、改密、登出、初始化、復原（`UpmsService`:69–75、:166、:187、:203、:225、:234）；ADM 參數／字典有 `AdmService.audit(...)`（:123 起）；訂單結案模組亦有紀錄。**FMS／CRM 主檔僅 `created_by／updated_by／version`，未見逐次變更歷程** | 部分符合 | 帳號與參數異動已稽核；車輛／司機／客戶主檔欄位級異動歷程列 Stage 3 追蹤 |
| 7 | 錯誤頁只顯示代碼 | `application.yaml`:39–41 `include-message: never`、`include-stacktrace: never`；API 以統一 `ApiEnvelope`（code＋簡短中文訊息；`UpmsErrors`） | 符合（含簡短訊息） | 無堆疊洩漏；若客戶要求「僅代碼」須確認簡短中文訊息可接受 |

**補充（現況之其他控制，供 NFR 登錄）**
- 雜湊：**PBKDF2-HMAC-SHA256、600,000 次迭代、16 byte salt**（`UpmsConfiguration`:19–21，`DelegatingPasswordEncoder` 前綴 `pbkdf2-sha256-v1`），**非 BCrypt**；符合現行業界建議，唯與公司預設「BCrypt／JWT」口徑不同，須於 Stage 3 登錄為既核決策（承 T-02）。
- Session：Cookie `XKSESSION` Secure／HttpOnly／SameSite=Lax／Path=/（`application.yaml`:30–37，且 `UpmsSecurityConfiguration`:34–38 缺任一即啟動失敗）；閒置 30 分鐘（`AuthController`:46、`UpmsSessions`:60）、**絕對 8 小時**（:59）、單帳號最多 3 個 session（:28）；登入換 session id（`AuthController`:44）；登出使當前 session 失效（`UpmsService.logout`:229–238）。
- CSRF：僅接受標頭 token（`UpmsSecurityConfiguration`:48–49，`HeaderOnlyCsrfRequestHandler`）；`/api/v2/**` 預設 denyAll（:61）。
- 限流：僅登入有限流；**無全域 Rate Limiting**（承 T-02）；ADM 保留字規則禁止以參數覆寫 `RATE_LIMIT`／`PASSWORD`／`SESSION` 等（`AdmService`:34）。
- 測試：`SecurityPolicyTest`、`UpmsIT`、`OfflineCommandTest`、`UpmsErrorsTest` 存在（唯讀確認檔名，未執行）。

**建議（供總經理／客戶決策，不代拆卡）**：①新增 NFR-SEC 清單，逐項標「符合／等效／缺口＋處置階段」；②缺口 3、4 於客戶確認後由 DEVELOPER 依 Stage 3 規格排程，**12/28 UAT 不修改認證行為**，以免破壞已通過之 IT。

## 2. 車頭／板車多對多綁定與維修中禁派：現況與階段歸屬

### 2.1 資料模型與檢核現況（`dev` @ `863ab60`）
| 面向 | 現況 | 證據 |
| :-- | :-- | :-- |
| 車輛主檔 | **單表 `fms_vehicle`**；以 `vehicle_type_id`（ADM 字典）區分車種，**無「車頭／板車」類別欄位**；狀態 `administrative_status ∈ AVAILABLE／MAINTENANCE／INACTIVE`（不存「使用中」） | `V6__create_fms_vehicle.sql`、`AdministrativeStatus` |
| 派工指派 | 每個任務一筆有效指派：`driver_id`＋`main_vehicle_id`＋`trailer_id`（可空，須≠主車）；保存快照；指派可 REVOKED／SUPERSEDED，**起訖時間與操作人**（`assigned_at/by`、`ended_at/by`）與事件表不可變 | `V9__create_tms_dispatch.sql`（`tms_assignment`、`tms_dispatch_event`） |
| 資源占用 | `tms_resource_reservation`（位置 DRIVER／MAIN／TRAILER）；**同一資源同時僅一筆有效占用**（部分唯一索引 `tms_reservation_active_resource`） | 同上 |
| 維修中禁派 | 派工時重檢：司機非在職值班或**任一車輛（含拖板）非 AVAILABLE → `MASTER_UNAVAILABLE`**；候選清單亦排除；建立後資源仍占用期間，禁止把車輛改為非 AVAILABLE（409「請先撤改派」） | `TmsService`:61、:123；`ProductionDispatchService`:151、:238；`VehicleService`:111；`TmsMasterDataGuard`:18–19；測試 `TmsIT`、`ProductionDispatchHttpIT`、`FmsVehicleIT`:275 |
| UAT 隔離閘門 | 合成派工 **trailer 必須為空**、只放行 `UAT_SYN_TRUCK` 主車 | `UatIsolatedSyntheticGate.combinationApproved` |
| 板車政策 | LG-POL-001 **拖板獨立占用＝未核准**；決策文件列為不在最小切片；路線圖 M4 | `docs/98_decisions/2026-12-09-longtong-min-mvp.md`:20、`docs/01_product/mvp-roadmap.md` |

**與 2025 舊規格（車輛管理 v1.0）對照**：
| 舊規格要求（盤點 §3.3-2） | 現況 | 落差 |
| :-- | :-- | :-- |
| 車頭／板車分開建檔 | 同表、以車種字典區分，無類別欄位 | 需 Stage 3 決定：加類別欄位（TRACTOR／TRAILER）或沿用字典＋規則 |
| 多對多綁定，記錄起訖與操作人 | **任務級**指派歷史已有（含起訖、操作人、快照）；**無獨立「常態綁定主檔」**（例如某車頭預設搭哪些板車、有效期間） | 若客戶要的是「任務級」→ 已大致滿足；若要「主檔級常態綁定」→ 新資料表＋流程 |
| 維修中不能綁定也不能派車 | 派車已擋；「綁定」無對應功能 | 派車面已符合 |
| 狀態變更留歷程 | 狀態可改且有 `version`、`updated_by`，**無狀態變更歷程表**；占用中禁改 | 缺逐次歷程（承 §1 第 6 項） |
| 保養提醒、里程、耗損 | 無（M5「保養」另定範圍） | 屬 Out-of-Scope（PRD 3.1.2） |

### 2.2 階段歸屬建議（以 DRAFT 提出，待 GM／董事長裁示）
| 需求項 | 建議歸屬 | 理由 |
| :-- | :-- | :-- |
| **維修中禁派車（主車）** | **12/28 UAT 之內（已實作）**；建議於 U5 增補**反向案例**：將合成車輛設為 `MAINTENANCE` → 派工應被拒（`MASTER_UNAVAILABLE`）；占用中改狀態應被擋 | 程式與 IT 已存在，補一步 UAT 即可向客戶展示舊規格重點；**不新增開發** |
| 維修中禁派（拖板） | **12/28 之外**（隨 LG-POL-001） | UAT 閘門禁拖板；邏輯已在，但無法於最小路徑驗證 |
| 車頭／板車**任務級**指派（含起訖、操作人） | 12/28 之外：M4／S-IN-09（LG-POL-001～003） | 政策未核准，fail-closed；DB 骨架已具備 |
| 車頭／板車**常態綁定主檔**（多對多＋有效期） | **Phase 2；先於 Stage 3 規格鎖定「是否需要」** | 需客戶以 LG-Q01／Q06 書面確認；現有 tms 模型可能已足夠，避免重複建模 |
| 車輛類別欄位（TRACTOR／TRAILER） | **Stage 3 規格鎖定項**（建議 T-09） | 影響 DB Schema、API 契約與推薦規則；越晚改越貴 |
| 狀態／主檔變更歷程 | Stage 3 NFR（建議 T-10） | 與 §1 第 6 項合併設計 |

## 3. Spring Boot 3.4.0 → 3.5.7 → 4.1.3 演進脈絡（補 D8）

### 3.1 時間線與證據層級
| 時間（台北） | 版本／事件 | 證據層級 |
| :-- | :-- | :-- |
| 2025-01 | xkBase 後端 **Spring Boot 3.4.0**（計畫前端 Angular＋商用模板） | **僅業務部盤點 §3.4-1 引述雲端文件**；8 倉 `pom.xml`／文件 grep **查無 3.4.0** → **待驗證**，不當作事實引用 |
| 2025-10-28 起 | `xk-truck-platform`：**3.5.7**＋Java 21＋MySQL 8.x＋JWT，模組化單體 | `pom.xml`:30（BOM 3.5.7）、`README.md`:3、:38 |
| 2026-11-20 | 公司文件基準「Spring Boot 3.5.14／PostgreSQL 17」標 TODO Pending（待實作庫驗證） | 總部庫 `10_decisions/2026-11-20.md`:70；`doc/04_engineering/architecture.md`:27 |
| 2026-11-25 | `xk-app-logistics` LG-M1：採 **4.1.3**（Framework 7.0.11、Hibernate 7.4.15、Flyway 12.4.0、JDBC 42.7.14、PG 17.12），並記「3.5.14 為待驗證基準，4.1.3 可取得，不需降版」 | `docs/04_architecture/m1-versions.md`；提交 `fb85e79` |
| 2026-12-09 | 隆通最小 UAT 切片併入 `dev`（head `863ab60`） | 倉內歷史 |
| 2026-12-11～12 | 董事長裁示 **4.2.x（Java 21）為公司固定後端標準**；XS-68 三個 doc PR 已合併；OSS 支援至 2027-12-31 | `doc/04_engineering/architecture.md`:28；`20_memory/04_DAILY_LOG/2026-12-12.md`:35–46 |
| 2026-12-12 | 隆通立項：**保留 4.1.3 至驗收，維運期升 4.2.x**；例外決議編號 `[待確認]` | `project-initiation-assessment.md`:53、:123 |

注意：`xk-truck-platform` 之 `pom.xml` 最近一次提交（`9a967bf` 標 2026-05-18）顯示歷史曾被重寫（rebase），提交日期僅供參考，不作為版本升級日期之唯一依據。

### 3.2 驅動因素（皆有倉內證據）
1. **資料庫**：MySQL → PostgreSQL 17＋Flyway（舊平台無 migration、無 CI，盤點 §3.4-2；公司 DB TLS 標準以 PG 為前提）。
2. **架構重建**：舊平台測試覆蓋率 <5%、派工直接改狀態、列表／派單入口被註解（盤點 §3.4-2 引述 SOURCE_CODE_AUDIT E01–E12）；新倉重寫為 UPMS／ADM／CRM／FMS／TOM／TMS 模組並以 Testcontainers＋PG 17 驗證。
3. **認證模型**：舊 JWT → 新同源 Session＋CSRF（M2 決議 Q02，現況 §1）。
4. **標準追趕**：新倉開工（11-25）時公司基準仍為 3.5.14；12-11／12 公司標準才升至 4.2.x，導致本案「先於標準」而成為例外。

### 3.3 風險與升版條件
| 風險 | 說明 | 處置建議 |
| :-- | :-- | :-- |
| 4.1.x 支援終止日未查證 | 本次未取得官方 EOL（承 T-07） | 升版前查證；UAT 期（至 2027-01-15）風險低 |
| 小版本升級回歸 | Hibernate／Flyway／JDBC 由 Boot BOM 連動升版，可能影響 Flyway V1–V18 與 JPA 驗證 | **獨立 PR**、全量 `verify`＋`MvpUatFlowIT`＋空庫 migration＋DB TLS 回歸；不得混入 UAT 修補 |
| 兩套標準並存 | 隆通 4.1.3 vs 其他案 4.2.x | 例外登錄須含**範圍、期限（至驗收止）、升版責任人**；決議編號由 GM 補登，**本檔不編號** |
| 認證預設值變動 | 升版可能改變 Security 預設行為，而 §1 控制依賴自訂過濾器 | 升版回歸納入 §1 全部測試（`SecurityPolicyTest`、`UpmsIT`） |

### 3.4 建議補入 D8 例外決議之背景段（供 GM 引用）
> 隆通系統線新倉 `xk-app-logistics` 於 2026-11-25 依實際可取得之正式版本採用 Spring Boot 4.1.3（Java 21、PostgreSQL 17＋Flyway），當時公司文件基準 3.5.14 尚屬待驗證；其後 2026-12-11／12 董事長裁示公司標準為 4.2.x。為不在驗收期間引入框架變更風險，本案保留 4.1.3 至驗收簽核（建議基線 2027-01-15）止，驗收後以獨立 PR 升 4.2.x。舊平台（Spring Boot 3.5.7＋MySQL）僅作參考，不遷移資料（M01 全新啟用）。例外決議編號：`[待 GM 補登]`。

## 4. NAS 多週部署失敗紀錄 → 佐證 D4「NAS 不列 STG／PRD 候選主機」

> D4 對應 PRD §6.1 第 4 項（隔離 UAT 環境與主機選型核准）；本節只提供**客觀事實＋架構推論**，並明確標示兩者。**不含**任何位址、帳號、網域、憑證資訊（相關雲端文件本次未開啟）。

### 4.1 客觀事實（出處為業務部盤點報告，雲端原檔本次未重讀）
| # | 事實 | 出處 |
| :-: | :-- | :-- |
| F1 | 2025-11 規劃「12 月上線」：以 NAS＋Docker Compose 部署 MVP，**四週計畫、目標 2025-12-28** | 盤點 §2.1、§3.4-3 |
| F2 | 「12 月交付」每週驗收表中，**「NAS 映像檔安裝、部署、資料庫建置」多週標 ⚠️ 未完成** | 同上 |
| F3 | 該文件並提及**需 MIS 支援**；另有「MIS 協助」文件（內容未開啟，疑涉基礎設施資訊） | 盤點 §2.1 |
| F4 | 舊平台有 `docker-compose.yml`，但**無 migration、無 CI**（`xk-truck-platform`） | 盤點 §3.4-2；倉內檔案 |
| F5 | 現行資安檢核：雲端存在疑似 NAS 登入憑證之文件（未開啟），**換密完成前不得將 NAS 列為 STG／PRD 候選** | `reconciliation-and-security-checklist.md`:53、:62、:69 |
| F6 | 新倉文件：**沒有可驗證的現有主機／NAS 規格、資料量、維運責任** | `codex-xk-logistic/docs/L4_OPERATIONS_AND_COST.md`:7 |

### 4.2 盤點未記錄之面向（不推論）
**失敗根因（TLS／記憶體／網路／權限）在盤點中均無紀錄**；本檔不補寫原因。若董事長要正式引用「為何失敗」，須由 MIS／當時負責人書面補述。

### 4.3 架構推論（非事實，供 D4 決策參考）
| 面向 | 風險 | 與標準之關係 |
| :-- | :-- | :-- |
| DB TLS | 自管 PG 須自行管理 CA、伺服器憑證（RSA／ECDSA）、輪替與 `verify-full`＋`channelBinding=require` 驗證 | 公司 DB TLS 標準（PR #72）強制 |
| 遠端存取暴露 | NAS 管理介面或遠端入口一旦外露，風險等同整個辦公網；L4 文件已列「NAS 管理介面不得公開」 | `L4_OPERATIONS_AND_COST.md`:22 |
| 可用性／備份 | 單機、電力與線路單點；「NAS 不是備份的同義詞」；RPO／RTO 未定（LG-Q10） | `L4`:17；T-08 |
| 容量 | 規劃情境 27 GB／30 日、1095 日約 985 GB（含一份完整備份約 2 TB），尚非實測 | `xk-delivery-longtong/03_architecture/lg-prd-003-deployment-plan.md`:3 |
| 維運人力 | 部署多週受阻且需外部 MIS，缺專責維運 | F2、F3 |
| 商業用途／合規 | 自架與受管平台之條款、資安責任不同 | A-08 |

**結論**：F2～F6 足以支持「**NAS 不列 STG／PRD 候選**」；NAS 僅可依 XK-DOC-0046 §4.1 作為**核准隔離環境的 L3 測試證據執行場所**，不等同 UAT／STG／PRD 主機。

### 4.4 需對齊之文件衝突（唯讀發現）
- `xk-delivery-longtong/03_architecture/lg-prd-003-deployment-plan.md`:2 仍寫「**STG 優先現有 NAS 或本機獨立容器**」，與 D4／A-08 不一致。該倉 R7 未套且有 2 個 OPEN PR（#7、#2），建議 R7 與此文字一併處理（D7）。

## 5. 6 個舊倉補套 R7 鎖倉檢核清單（**待董事長後續核准執行；本次未修改任何設定**）

**R7 基準**（對照已套用之 `xk-app-logistics`／`xk-lp-longtong-logistics` 讀回與 XK-DOC-0046 Merge 策略）：`private=true`、`archived=false`、`allow_squash_merge=false`、`allow_rebase_merge=false`、`allow_merge_commit=true`、`delete_branch_on_merge=false`（保留分支）；一律標準雙父節點 `--merge`。

### 5.1 現況讀回（2026-12-12 23:0x 台北，唯讀 `gh api repos/xk2022/<repo>`）
| # | 倉庫 | private | archived | 預設 | squash | rebase | merge | 刪除已合併分支 | 分支數 | OPEN PR | 與 R7 差異 |
| :-: | :-- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-- |
| 1 | xk-lp-taiyang-logistics | 是 | 否 | main | **開** | **開** | 開 | 關 | 8 | 0 | squash、rebase 須關 |
| 2 | codex-xk-logistic | 是 | 否 | main | **開** | **開** | 開 | 關 | 11 | 0 | 同上 |
| 3 | xk-delivery-longtong | 是 | 否 | main | **開** | **開** | 開 | 關 | 8 | **2（#7、#2，base=dev）** | 同上；先與 PR 負責人確認 |
| 4 | xk-corp-truck-transport | 是 | 否 | main | **開** | **開** | 開 | 關 | 9 | 0 | 同上；與隆通**無關聯**（作品集） |
| 5 | xk-truck-platform | 是 | 否 | main | **開** | **開** | 開 | 關 | 2 | 0 | 同上；2025 舊約舊軌 |
| 6 | xkbase-app | **是（見 5.3）** | 否 | main | **開** | **開** | 開 | 關 | 3（含 gh-pages） | 0 | 同上；舊軌前端 |

統計：**6／6 皆差 2 項（squash、rebase 未關）**；6／6 已符合 private、未封存、merge commit 開、不自動刪分支；**0／6 已達 R7**。對照基準倉 `xk-app-logistics` 為 `squash=false｜rebase=false｜merge=true｜delete_branch=false`。

### 5.2 分支保護與 Rulesets
6 倉＋基準倉 `xk-app-logistics` 查詢 `branches/main/protection` 與 `rulesets` 皆回 **HTTP 403「Upgrade to GitHub Pro or make this repository public」**。→ 現行方案下**私有倉無法啟用分支保護**，R7 實質只靠「關閉 Squash／Rebase」＋流程紀律（覆核留言、不自行合併 main）。是否升級方案或以其他方式強化，列董事長裁示（**不建議為此把倉改 public**）。Secret scanning／push protection 狀態查詢結果為空（未啟用或無權限），未驗證。

### 5.3 特別注意
1. **xkbase-app 可見性不一致**：業務部盤點（22:51）記為 **public**，且含 `frontend/.env`、`frontend/.env.production` 已入庫（我以 `git ls-files` 僅確認**檔名存在**，未讀值）與商用模板疑慮（R-05）。我於 23:02 讀回 `private=true`、匿名存取 404，repo `updated_at` 為 22:59（台北，晚於盤點）。**推測盤點後被改為 private，但無事件紀錄可佐證**，需確認操作者與時點。轉 private 不等於風險解除：歷史 commit 仍含 .env，建議 SECURITY 評估是否需輪替其中任何金鑰、並決定歷史清理。
2. **xk-lp-taiyang-logistics**：另案 XKS-2026-0005，倉內含應去識別化之自然人資料（盤點 R-04）；R7 與去識別化獨立處理。
3. **舊軌兩倉**（xk-truck-platform、xkbase-app）：若董事長決議「正式終止」（盤點「新」項），**封存（archived）比 R7 更強**（唯讀）；兩者擇一，勿同時各做一半。
4. 套用 R7 **不影響既有分支與歷史**，僅限制日後 PR 合併方式；xk-delivery-longtong 之 2 個 OPEN PR 於 R7 後仍可用 merge commit 合併。

### 5.4 待核准後之執行步驟（草案，**本 PR 不執行**）
1. 董事長逐倉或整批核准（建議先排除 xk-delivery-longtong 直到 2 個 PR 處置、xkbase-app 直到 5.3-1 釐清）。
2. 每倉**執行前**再讀回一次設定，存證。
3. 設定（每倉一次）：`gh api -X PATCH repos/xk2022/<repo> -F allow_squash_merge=false -F allow_rebase_merge=false -F allow_merge_commit=true -F delete_branch_on_merge=false`。
4. **執行後**再讀回比對，並記入日誌；失敗不重試其他途徑，回報董事長。
5. 把 R7 狀態更新回 `20_memory` 專案檔與 D7 追蹤。
6. 另案：Drive 2026-12-06 證據封包（檔名含 private 字樣）之存取範圍檢核、`xk-app-logistics` `main` 落後 `dev` 30 個提交與 `sit`／`uat`／`release/*` 整理（承 A-05、T-06；目前 `dev`＝`863ab60`、`main`＝`8815751`）。

## 6. 對 PRD／後續階段之回饋（不改動既有檔）

| 編號 | 建議追蹤項 | 對應 |
| :-: | :-- | :-- |
| T-09 | 車輛類別（車頭／板車）資料模型與常態綁定主檔是否需要（需 LG-Q01／Q06 客戶核准） | §2 |
| T-10 | 主檔／狀態逐次變更歷程（FMS／CRM）與 NFR-SEC 清單（含密碼歷史、鎖定門檻、自助重設與否） | §1 |
| T-11 | 例外決議背景採 §3.4；升版回歸清單納入 §1 測試 | §3、C-05 |
| T-12 | STG／PRD 不列 NAS；對齊 `xk-delivery-longtong` 部署計畫文字 | §4、D4、D7 |
| T-13 | 6 舊倉 R7（或封存）與分支保護之方案決策；xkbase-app 可見性與 .env 歷史處置 | §5 |

**建議 UAT 增補（不新增開發）**：U5 後加一步「合成車輛改 MAINTENANCE → 派工被拒；恢復 AVAILABLE → 可派」，由 QA 納入 UAT 指南草稿。

## 7. 覆核請求與紅線聲明

- **請求**：QA_AGENT 覆核引用之行號與結論是否與 `863ab60` 一致；SECURITY_AGENT 覆核 §1、§5.3 與零敏資；總經理確認後呈董事長。**ARCHITECT 不自審，本 PR 不含 PASS。**
- 未做事項：未重讀雲端原檔、未實測任何功能、未連線資料庫、未修改 6 舊倉設定、未合併任何 PR。
- 紅線：禁用 Codex；不對外寄送；零自然人資料、零憑證原文、零金額；僅經工作分支→PR，合併採標準雙父節點 `--merge`（禁 Squash／Rebase、保留分支），由董事長核准後合併。
