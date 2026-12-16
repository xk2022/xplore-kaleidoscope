# CM-004｜XK-LeadFlow MVP 產品規劃 V1.0

> **狀態：已封存**｜僅供溯源，不作現行規範。

日期：2026-11-30；狀態：proposal／規劃完成，需求與付費待驗證。依據：[商業策略](../../01_company/business-model.md)、[架構](../../04_engineering/architecture.md)、[命名](../../04_engineering/website-repository-naming.md)。GitHub 搜尋 user:xk2022 leadflow in:name 未回傳既有庫，不代表不可見庫不存在；開案前再確認。候選 Repo xk2022/xk-app-leadflow（Private），本輪不建立。

## 1. 產品定位與驗證假設

商機管理與客戶轉換平台，從詢問到成交。首位使用者 XK 自身；目標小型服務商、裝修職人、B2B 製造與顧問等已有網站/LINE 詢價但以試算表或訊息追蹤的團隊。不是完整 CRM、ERP、行銷自動化。現有 LP/BRAND/CORP 只是潛在入口，並非已承諾客戶。

先用現行表單/試算表記錄兩週基線：詢問量、來源、回覆時間、漏追蹤、報價及成交。訪談至少3家（例如裝修、製造、顧問各一），請提供匿名實例，確認現行流程、頻率、痛點、決策者、替代工具、付費意願及試用承諾。至少2家確認重複痛點且1家願試用才進入外部產品實作；未達標先縮小範圍。未進行實際訪談，不捏造結果。

## 2. MVP 使用流程

網站表單或人工登錄 LINE/電話/IG → 新詢問 → 聯絡/資格確認 → 報價 → 追蹤 → 成交或失單。新詢問、已聯絡、已報價、成交、失單為固定階段；追蹤是有期限的獨立待辦而非階段。允許依核准轉移規則回到前一階段，必記歷史；失單原因必填，成交須有確認金額及日期。報價不等於合約或已收款。

| 模組 | MVP 範圍 |
| --- | --- |
| UPMS | 邀請帳號、OWNER/STAFF、登入、撤權；後端逐次授權 |
| Intake | 公開詢價表單、來源識別、成功收據、人工登錄、重送去重 |
| Leads | 聯絡方式、需求、負責人、階段、搜尋及篩選、歷史 |
| Follow-up | 下次追蹤時間、待辦、完成與逾期清單 |
| Quote | 報價版本、金額/幣別、日期、狀態、備註；手動記錄，不自動開票或發送 |
| Dashboard | 新詢問、逾期、階段分布、成交金額、來源及期間 |
| Data | 稽核、受控匯出、資料刪除/保留及退出流程 |

MVP 不做 LINE/IG 自動讀取、AI 評分、電子簽約、金流、自動寄信、複雜工作流、客製欄位、附件、跨租戶報表。CSV 匯出限 OWNER、需防公式注入與稽核；資料刪除/備份保留需核准。手機優先支援新增、追蹤與更新狀態。

## 3. 頁面與資料/API

頁面：登入、今日工作台、商機列表/看板、商機詳情、報價紀錄、追蹤待辦、來源/帳號設定、公開詢價表單。看板非必要拖曳，須有鍵盤可用狀態操作。

核心實體 workspace、account/membership、source/form、lead、lead_event、followup、quote_revision、audit_event。每筆業務資料具 workspace_id，FK/unique 包含範圍；伺服器從授權 Session 決定 workspace，不信任客戶端 tenant id。金額 decimal、幣別 TWD 起步、時間 UTC 儲存/台北呈現、版本樂觀鎖。聯絡方式最少必要；電話/email 至少一種，需求長度限制，不收身分證等敏感欄位。

候選 API：POST /api/v1/public/forms/{publicKey}/submissions；GET/POST /api/v1/leads；GET/PATCH /api/v1/leads/{id}；POST /api/v1/leads/{id}/transitions；GET/POST /api/v1/leads/{id}/followups；POST /api/v1/followups/{id}/complete；GET/POST /api/v1/leads/{id}/quotes；GET /api/v1/dashboard。契約在 LF-002 定版；寫入 CSRF（公開表單另採限流/來源驗證）、idempotency、版本衝突409、匿名/越權拒絕。公開 key 非管理憑證，伺服器映射表單與來源；成功只在 DB commit 後回傳，失敗保留輸入。跨站表單 CORS 精確白名單、限流、防垃圾與輸入驗證，不以 CORS 當認證。

## 4. 技術與部署

遵循公司單應用單租戶優先：Monorepo /frontend React+TS+Vite、/backend Java21/Spring Boot 4.2.x（2026-12-12 董事長裁示固定為公司標準，開工以 pom.xml 實測）、PostgreSQL17/Flyway、Docker、GitHub Actions。UPMS/ADM 只在授權及相容性確認後重用，不強制接入共用服務。初期 XK 單 workspace、外部試用各自獨立 DB/部署；workspace_id 為未來遷移準備，不宣稱已支援共享多租戶。共享部署需另核准並通過跨租戶負例、匯出/刪除/備份隔離與遷移驗收。候選 Render/Neon 或核准 Docker，實際成本及商用條款待查。Showcase 靜態合成資料獨立，不連真實 API。官網 Next.js 保持 SEO，正式表單對接另行核准，不修改官網現有入口。

## 5. 試行定價與單位經濟

| 方案 | 月費 NT$ | 候選界線 |
| --- | ---: | --- |
| Starter | 499 | 1帳號、1表單、每月100筆新詢問 |
| Professional | 999 | 3帳號、3表單、每月500筆 |
| Business | 1,499 | 5帳號、5表單、每月1000筆 |

首期只驗證 Professional 999，14天受邀試用（不自動扣款）；人工開立合法收款憑證及續約，不開發自動計費。設定費0–5,000依導入範圍；所有價格/配額待訪談，非公開承諾。資料配額不得造成既有資料不可讀或遺失，超限明確提示及人工處理。外部付費前完成條款、隱私、取消、匯出與支援界線。

假設每獨立客戶主機/DB直接成本224–800/月（僅規劃情境，非供應商報價），999收入扣除主機後199–775，尚未扣支援/稅/其他成本；若每月支援0.5h按1750/h計則再扣875，可能虧損。不可將低價獨立部署當可規模化模式。以共享基礎成本1500/月、每客戶變動100/月、支援0.25h×1750=437.5假設，999方案每客戶貢獻461.5，至少4客戶覆蓋固定成本（未含研發、稅、獲客）；共享架構尚未核准。付費前實測成本，必要時調價或限制支援。

## 6. 工作包與資源

| ID | 交付 | 工時假設 |
| --- | --- | ---: |
| LF-001 | 自用基線、3家訪談、付費意願與範圍核准 | 6 |
| LF-002 | PRD、UI流程、ERD、API、授權與驗收規格 | 8 |
| LF-003 | 私有Repo、工程基線、登入/授權/CI | 12 |
| LF-004 | 詢價入口、商機、階段歷史 | 16 |
| LF-005 | 追蹤、報價、Dashboard | 16 |
| LF-006 | 安全、整合測試、隔離部署及自用 | 16 |
| LF-007 | 受邀外部試用、條款及首筆訂閱驗證 | 6 |

合計80h（估算，不含重大重工、外部等待或共享多租戶）。按1750/h機會成本140,000；10%資源配置若總可用工時每週20h，LeadFlow僅2h/週，80h需40週；若要2027-03自用，必須重新核准工時或縮減範圍，不以AI生成速度取代驗收。先執行 LF-001，重大實作不超過兩項；未核准不建庫、不購買、不部署。時程目標2月訪談、3月自用、4月外部試用、5月付費驗證，依資源與門檻重排。

## 7. 驗收與商業 KPI

公開表單成功落庫且重送不重複；錯誤保留輸入；人工詢問與來源可追溯；階段變更、報價版本及追蹤到期正確；逾期與 Dashboard 可對帳；匿名/越權/跨workspace負例、CSRF、限流、秘密與日誌遮罩；手機及鍵盤操作；備份還原、匯出及退出演練。CI、受測SHA、實際環境及UAT分開記錄。外部真實資料前取得告知及授權。

2027-06目標：XK連續4週自用、至少10筆合法真實商機（不足則如實記錄）、3家訪談、1家外部付費並實際入帳；追蹤每週活躍、回覆時間、逾期率、轉換率（成交/同批有效商機）、MRR、支援工時與直接成本。無付費或留存證據則停止擴張。未實測、未訪談、未建Repo、未修改產品或官網；本次只完成規劃。

## 8. LF-001 執行進度

[自用需求與市場驗證紀錄](leadflow-lf-001-validation.md)：2026-11-30 完成內部文件盤點、P0/P1 候選、兩週基線與訪談設計。實際基線、三家訪談、共同痛點、試用承諾及範圍核准尚未完成，LF-001 進行中。未建立產品庫或部署。

## 9. LF-002 執行進度

[PRD、UI/UX、ERD 與 API 草案 V0.1](leadflow-lf-002-specification.md) 已建立；M1 自用優先，待負責人核准及 LF-001 驗證。尚未建立產品庫、實作或部署。

## 10. LF-003 進度

2026-11-30 已確認既有 Private [xk-app-leadflow](https://github.com/xk2022/xk-app-leadflow) main 初始 README，建立 [Draft PR #1](https://github.com/xk2022/xk-app-leadflow/pull/1)，head 411fb1e2962ffbebfdf48aacff1eb48f7461e874。React/Java/PG17、空 workspace migration、預設拒絕、Compose、CI 候選已提交。尚未實測，lockfile、OWNER 初始化/登入、正式 OpenAPI、資料字典、E2E 及 TLS 待補；不得進 LF-004 或正式部署。LF-001 外部驗證仍待完成。

## 11. LF-003B 進度

2026-11-30 建立 [Draft PR #2](https://github.com/xk2022/xk-app-leadflow/pull/2)，head 52aef3bfeea7bf250bf43635bd25573904aa7f33，基於 #1。OpenAPI 3.1 JSON 24 業務操作、12 表資料字典、V2–V5 SQL 設計稿及契約規則已提交；V1 不變，未啟用新 migration。未執行 OpenAPI validator、PG17 SQL 或 CI，身份契約、稽核不可變 guard、重播完整收據及 migration 實際順序仍須驗證，尚未合併或正式定版驗收。LF-003C 待執行；LF-004 不得提前開工。
