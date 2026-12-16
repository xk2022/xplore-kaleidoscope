# LF-002｜LeadFlow M1 規格 V0.1
> **狀態：已封存**｜僅供溯源，不作現行規範。

日期：2026-11-30；Draft，待核准。依據 [CM-004](leadflow.md)、[LF-001](leadflow-lf-001-validation.md)、[工程架構](../../04_engineering/architecture.md)。LF-001 實際基線與外部訪談未完成；本輪不建產品庫、不部署。

## PRD
M1 單一 XK workspace、單 OWNER，人工登錄潛在對象與有效商機、追蹤、替代方案報價、成交/失單。M2 才加入公開表單、STAFF、來源分析、外部訂閱；M3 共享多租戶與整合另核准。M1 保留受控資料匯出與退出、安全及備份為上線門檻。非目標：金流、發票、合約簽署、LINE/IG 自動讀取、附件、完整 CRM、財務台帳。成交不是收款。
需求：R01 潛在對象可建立、搜尋、封存，轉成商機須明確需求證據；R02 一對象可多商機，人工建立需來源、摘要及至少一種合法聯絡途徑（含 LINE 人工聯絡）；R03 商機階段 NEW→CONTACTED→QUOTED→WON/LOST，NEW/CONTACTED 可直接 LOST；QUOTED 可退 CONTACTED 並記原因，WON/LOST 終態，重開另案；R04 待辦獨立，允許多筆，完成/取消留歷史；R05 同一商機多報價版本，每版多替代方案，DRAFT→SENT→SUPERSEDED/VOID，已發送內容不可改，發送是人工記錄而非系統寄送；R06 成交須選擇已發送且未作廢/未過期的方案，保存金額快照及書面確認參考；失單須原因；R07 今日/逾期清單、有效商機及成交統計；R08 OWNER 匯出防 CSV 公式注入、稽核、受控刪除與備份還原。未有證據不得將候選對象算作詢問。
報價以 TWD 整數元、建置費與月維運分欄，方案不加總，報價有效日以台北日期含當日；新版本發送時舊版原子標記 superseded，草稿不影響有效版。成交不自動建立 GitHub repo 或財務收入。報價實際發送與成交確認均由 OWNER 明確操作。無報價成交暫不支援，待 LF-001 核准。
## UI/UX
桌面左側導覽：今日、潛在對象、商機、報價、設定；手機底部今日/對象/商機/報價/更多。今日顯示逾期、今日待辦、有效商機、成交金額（不含維運與收款）。列表搜尋、階段/來源篩選、分頁；詳情含需求、時間軸、待辦、報價；新增報價以方案卡編輯、版本預覽及明確發送紀錄；成交選方案並確認快照。失敗保留輸入、409 提示重新讀取不覆寫；空態、載入、401/403 清除私有畫面。390/768/1280px，鍵盤操作、可見焦點、44px 主要觸控、狀態不只靠顏色。禁止用合成資料補真實空態。
## ERD
```mermaid
erDiagram
 WORKSPACE ||--o{ MEMBERSHIP : has
 ACCOUNT ||--o{ MEMBERSHIP : joins
 WORKSPACE ||--o{ PROSPECT : owns
 PROSPECT ||--o{ LEAD : generates
 LEAD ||--o{ LEAD_EVENT : records
 LEAD ||--o{ FOLLOWUP : schedules
 LEAD ||--o{ QUOTE_REVISION : quotes
 QUOTE_REVISION ||--|{ QUOTE_OPTION : contains
 LEAD ||--o| WIN_SNAPSHOT : closes
 QUOTE_OPTION ||--o| WIN_SNAPSHOT : selected
 WORKSPACE ||--o{ AUDIT_EVENT : audits
```
UUID PK；業務表 workspace_id NOT NULL，所有關聯以 (workspace_id,id) 複合 FK 約束，唯一鍵含 workspace。account 為全域身份；membership unique(workspace_id,account_id)，M1 只 OWNER。prospect(name,contact_channel,contact_value,archived_at,version)；lead(prospect_id,source,summary,inquiry_at,stage,version,created_at)；lead_event(lead_id,from_stage,to_stage,reason,actor,occurred_at) append-only；followup(lead_id,due_at,status,completed_at,note,version)；quote_revision(lead_id,revision_no,status,sent_at,valid_until,version)，unique(workspace_id,lead_id,revision_no)，每商機至多一 SENT；quote_option(revision_id,label,setup_amount,monthly_amount,currency,scope_summary)，金額非負；win_snapshot(lead_id,revision_id,option_id,setup_amount,monthly_amount,currency,confirmed_at,evidence_ref)，唯一 lead，複合 FK 保證方案屬同一商機版本；audit_event(actor,action,target_id,occurred_at,result)，不存聯絡值/秘密。另 idempotency_receipt(workspace_id,actor_id,operation,key,request_hash,result_ref,created_at)，唯一範圍鍵；保留政策待核准。時間 UTC，日期台北。封存不等於刪除；個資刪除須受控且不任意破壞必要歷史。資料字典與 migration 於 LF-003 前核准。
## API 草案
同源 HTTPS Session、Secure/HttpOnly/SameSite Cookie、寫入 CSRF；OWNER 後端逐次驗權，workspace 取自 Session，拒絕客戶端指定租戶。JSON camelCase，UUID，ISO8601，TWD 整數；列表 page=0,size=20 max100，穩定排序 updatedAt DESC,id DESC（相關表須有 updated_at）。成功 200/201，400 驗證、401 未登入、403 無權、404 不存在或跨範圍、409 版本/狀態/重送衝突、429 限流、503 暫不可用；錯誤 {code,message,traceId,fieldErrors} 不回秘密。所有修改既有資料帶 expectedVersion；建立及狀態命令帶 Idempotency-Key，同 key 同 payload 回原成功收據，異 payload 409，先重驗權限；未知結果保留原 key，禁止自動換 key。
| Method / path（/api/v1） | 輸入與結果 |
| --- | --- |
| GET /me | 目前身份及 workspace |
| GET /prospects | q,page,size,archived；分頁 |
| POST /prospects | name,contactChannel,contactValue；201 id/version |
| PATCH /prospects/{id} | 可編輯欄位、expectedVersion |
| POST /prospects/{id}/archive | expectedVersion；保留歷史 |
| GET /leads | q,stage,source,page,size |
| POST /leads | prospectId,source,summary,inquiryAt；NEW |
| GET /leads/{id} | 詳情及目前版本 |
| PATCH /leads/{id} | summary/source 等核准欄位、expectedVersion；不改 stage |
| POST /leads/{id}/transitions | targetStage,reason,expectedVersion；CONTACTED/LOST/退回；QUOTED/WON 由專用命令 |
| GET /leads/{id}/events | 分頁歷史 |
| GET/POST /leads/{id}/followups | dueAt,note；建立待辦 |
| POST /followups/{id}/complete | expectedVersion |
| POST /followups/{id}/cancel | expectedVersion,reason |
| GET/POST /leads/{id}/quotes | options[{label,setupAmount,monthlyAmount,scopeSummary}],validUntil；新草稿 |
| PUT /quotes/{id} | 完整草稿替換、expectedVersion |
| POST /quotes/{id}/send-record | expectedVersion,expectedLeadVersion,sentAt；原子更新有效版與商機 |
| POST /quotes/{id}/void | expectedVersion,reason；不得作廢成交來源；若無有效版商機退 CONTACTED |
| POST /leads/{id}/win | quoteOptionId,expectedVersion,confirmedAt,evidenceRef；原子快照 |
| GET /dashboard | from,to；台北日期範圍；有效商機、成交建置費、待辦 |
| GET /followups | due=TODAY/OVERDUE/ALL,page,size |
| POST /exports | OWNER 受控 CSV 匯出，稽核；不公開永久下載 |
登入/登出/CSRF、受控初始 OWNER 與復原契約於 LF-003 安全設計確認，禁止預設密碼。send-record 不寄信；sentAt 不得未來，validUntil 不早於發送台北日期；成交需 QUOTED、有效方案且 confirmedAt 不早於發送、不晚於現在。交易鎖定 lead→revision→option，狀態/版本/歷史/收據同交易；已成交不可改來源金額。待辦逾期為 OPEN 且 due_at < now；今日為台北日期，逾期與今日可重疊，總數不可直接相加。成交統計依 confirmedAt，維運另列不當 MRR。
## 驗收
AC01 候選對象不計有效詢問；一對象兩商機。AC02 人工新增2分鐘內、30秒找到待辦（實測待做）。AC03 A/B 88k/148k 替代方案不相加，選 B 成交只計148k，維運另列；草稿不推進階段。AC04 新版發送後舊版不可成交，過期/作廢拒絕。AC05 併發成交只一次，重送不重複；409 保留輸入。AC06 未登入/越權/跨workspace/CSRF 拒絕，匯出防公式注入。AC07 手機/鍵盤及錯誤空態。AC08 PG17 migration、重啟、備份還原、資料退出、日誌遮罩。AC09 Dashboard 與原始資料對帳。AC10 合成資料 CI 與真後端 E2E，固定 SHA，正式 UAT 另記。
## 下一步
LF-003 候選 xk-app-leadflow Private，/frontend /backend，React+TS+Vite、Java21/Spring Boot、PG17/Flyway、Docker/CI。先核准 M1 範圍、聯絡資料保留、初始 OWNER、狀態例外、匯出/刪除政策與工時；LF-001 外部門檻仍未完成。API 為草案而非可執行 OpenAPI，LF-003 前補正式 schema 與測試。未修改官網、未建庫、未測試、未部署。
