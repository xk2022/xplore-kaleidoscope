# XK SYSTEM 公司級核心 ER 藍圖（company-core-er-blueprint.md）

| 項目 | 內容 |
| :--- | :--- |
| **文件定位** | 公司級核心資料模型藍圖（邏輯 ER），供總經理（PM）快速判定每個經營與交付情境應派給哪個部門／員工，並作為後續工單、交接、簽核資料結構之基準 |
| **任務編號** | XS-53 |
| **主責角色** | `ARCHITECT_AGENT`（第 3 層架構部） |
| **審核** | 策衡 Marcus｜XK SYSTEM 總經理（公司總經理）；`ARCHITECT_AGENT` 產出依 `XK-ORG-002` 須經 `SECURITY_AGENT` ＋ `GM` 覆核 |
| **核准來源** | 董事長 2026-12-11 裁示：指派架構部補畫公司級核心 ER 藍圖並入庫 |
| **文件狀態** | `APPROVED`（正式版，生效日 2026-12-11） |
| **審核紀錄** | GM 審核：通過（董事長 2026-12-11 語音授權）｜SECURITY 獨立覆核：PASS（2026-12-11） |
| **覆核摘要（XS-54）** | 方案 B 全文掃描：零憑證／Token／密碼、零報價金額、零姓名以外個資、零 lookbook 照片，華威／遠雄僅見於紅線聲明；`CLIENT` 以 `drive_vault_url` 外連隔離。11 實體皆具 `id`／`created_at`／`updated_at`／`is_deleted`；19 條關聯與 SALES／DEVELOPER_AGENT／Codex／QA／SECURITY／OPS 權責分離符合最小權限與三層指揮鏈。`DEC-2026-1211-01`、`XK-DOC-0048` 八項首層目錄、`XK-DOC-0046` 標準 Merge Commit（`--merge`）記載正確。Mermaid erDiagram 以 mermaid-cli 實測渲染通過。 |
| **依據規範** | `03_SKILLS/architecture/system_and_db_arch.md`（資料庫設計鐵律）、`XK-ORG-001`、`XK-ORG-002`、`XK-DOC-0023` 方案 B、`XK-DOC-0048`、`DEC-2026-1211-01` |
| **資安聲明** | 遵循 `XK-DOC-0023` 方案 B：**零憑證、零報價底價、零敏感個資、零華威／遠雄資料**。客戶僅存品牌與聯絡人姓名；電話、Email、地址、憑證一律以 `drive_vault_url` 外連公司受控 Google Drive。本文件僅為邏輯模型，不含任何真實客戶聯絡資料或金額。 |

---

## 一、 公司級核心 ER 圖（Mermaid erDiagram）

> 所有實體均依 `system_and_db_arch.md` §3 資料庫設計鐵律，必備 `id`、`created_at`、`updated_at`、`is_deleted` 四個共通欄位。高頻查詢欄位（如 `status`、`stage`、`department_id`）實作時須建立複合索引。

```mermaid
erDiagram
    DEPARTMENT ||--o{ EMPLOYEE : "配置"
    DEPARTMENT ||--o{ WORK_ORDER : "主責部門"
    EMPLOYEE ||--o{ WORK_ORDER : "承接"
    EMPLOYEE ||--o{ DISPATCH_HANDOFF : "交出願發出"
    EMPLOYEE ||--o{ DISPATCH_HANDOFF : "接收端收下"
    EMPLOYEE ||--o{ DELIVERABLE_ARTIFACT : "產出"
    CLIENT ||--o{ PROJECT : "委託"
    PRODUCT_LINE ||--o{ PROJECT : "對應或衍生"
    PROJECT ||--o{ PROJECT_SHARED_MODULE : "引用"
    SHARED_MODULE ||--o{ PROJECT_SHARED_MODULE : "被引用"
    PROJECT ||--o{ WORK_ORDER : "拆解為"
    PROJECT ||--o{ DISPATCH_HANDOFF : "交接紀錄"
    PROJECT ||--o{ APPROVAL_RECORD : "送簽"
    PROJECT ||--o{ DELIVERABLE_ARTIFACT : "產出"
    WORK_ORDER ||--o{ DISPATCH_HANDOFF : "依序交接"
    WORK_ORDER ||--o{ APPROVAL_RECORD : "觸發簽核"
    WORK_ORDER ||--o{ DELIVERABLE_ARTIFACT : "交付"
    DISPATCH_HANDOFF ||--o{ DELIVERABLE_ARTIFACT : "交接產物"
    APPROVAL_RECORD ||--o{ DELIVERABLE_ARTIFACT : "核准標的"

    DEPARTMENT {
        string id PK "部門代號"
        string dept_code "SALES / MARKETING / DESIGN / ARCHITECTURE / ENGINEERING / QA_SECURITY / OPERATIONS"
        string dept_name "部門中文名稱"
        string handbook_path "company-brain-docs 部門手冊路徑"
        boolean has_dedicated_agent "MARKETING 無獨立 Agent"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    EMPLOYEE {
        string id PK "員工代號"
        string role_code "角色代號或 Bot 名稱"
        string display_name "顯示名稱"
        string employee_type "GM / CODEX_ROLE_AI / STANDALONE_BOT / EXTERNAL_AGENT"
        string layer "第 2 層 / 第 3 層 / 外部載體"
        string department_id FK "所屬部門（GM 與獵頭 Bot 可為空或直屬 GM）"
        string reports_to_employee_id FK "匯報對象"
        string activation_mode "按需喚醒 / 常駐 / 外部派工"
        string reviewer_roles "獨立覆核人（依 XK-ORG-002）"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    CLIENT {
        string id PK "客戶代號"
        string brand_name "品牌或公司名稱（方案 B 可入庫）"
        string contact_name "聯絡人姓名（方案 B 僅允許姓名）"
        string industry "產業別"
        string drive_vault_url "敏感聯絡資料與憑證之外連（受控 Google Drive，僅連結）"
        boolean synthetic_flag "是否為合成測試客戶"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    PRODUCT_LINE {
        string id PK "產品線代號"
        string product_name "Little Me / 隆通 / FoodFlow / Rotaract / LandFlow"
        string product_type "自有產品 / 交付案 / 平台"
        string repo_refs "對應 Repository（多倉以逗號分隔）"
        string status "規劃中 / 開發中 / 交付中"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    SHARED_MODULE {
        string id PK "共用模組代號"
        string repo_name "xk-base / xk-upms / xk-adm"
        string purpose "底座定位"
        string inventory_status "盤點現況（依 XK-DOC-0072）"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    PROJECT {
        string id PK "專案代號 PROJ-YYYY-NNN-slug"
        string task_ref "對應工單 XKS-YYYY-NNNN"
        string project_name "專案名稱"
        string client_id FK "客戶"
        string product_line_id FK "產品線（客戶案可為空）"
        string project_type "LP / CORP / BRAND / SHOP / APP"
        string repo_url "獨立專案倉"
        string current_stage "Stage 1 / 2 / 3A / 3B / 3C / 交付"
        string status "狀態"
        boolean synthetic_flag "合成測試案"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    PROJECT_SHARED_MODULE {
        string id PK "關聯代號"
        string project_id FK "專案"
        string shared_module_id FK "共用模組"
        string reuse_scope "複用範圍與邊界"
        string compatibility_status "相容性確認狀態"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    WORK_ORDER {
        string id PK "工單代號 XKS-YYYY-NNNN"
        string project_id FK "專案"
        string title "工單標題"
        string level "T0 / T1 / T2 / T3 / T4"
        string stage "Stage 狀態"
        string department_id FK "主責部門"
        string owner_employee_id FK "主責員工"
        string reviewer_role "覆核角色"
        string status "狀態機（含 APPROVAL_PENDING / REWORK）"
        boolean approval_required "是否須董事長簽核"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    DISPATCH_HANDOFF {
        string id PK "交接紀錄代號"
        string work_order_id FK "工單"
        string project_id FK "專案"
        int sequence_no "交接順序"
        string stage_gate "SALES / DESIGN / ARCHITECT / SECURITY / DEVELOPER / CODEX / QA_SECURITY_GATE2 / GM_GATE3 / OPS"
        string from_employee_id FK "交出方"
        string to_employee_id FK "接收方"
        boolean independently_activated "是否獨立喚醒並留痕"
        boolean developer_briefing_done "DEVELOPER 交底完成（DEC-2026-1211-01）"
        boolean xk_doc_0048_structure_checked "XK-DOC-0048 八項固定首層目錄已交底"
        string handoff_doc_path "交接文件路徑"
        string status "待交接 / 已交底 / 已接收 / 退回"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    APPROVAL_RECORD {
        string id PK "核准單代號 APR-YYYY-NNNN"
        string project_id FK "專案"
        string work_order_id FK "工單"
        string approval_type "報價 / 合約 / 建倉 / 合併 main / 上線 / 對外寄送"
        string status "APPROVAL_PENDING / APPROVED / REJECTED"
        string decided_by "決裁者（董事長）"
        datetime decided_at "決裁時間"
        string doc_path "簽核文件路徑"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }

    DELIVERABLE_ARTIFACT {
        string id PK "產物代號"
        string project_id FK "專案"
        string work_order_id FK "工單"
        string dispatch_handoff_id FK "對應交接（可空）"
        string approval_record_id FK "對應核准單（可空）"
        string produced_by_employee_id FK "產出者"
        string artifact_type "PRD / 報價草案 / ER_API 規格 / PR / GATE2 測試紀錄 / 截圖"
        string artifact_path "檔案或 PR 連結"
        string evidence_hash "硬證據雜湊（可空）"
        boolean is_candidate "候選產物不得視為正式交付"
        datetime created_at
        datetime updated_at
        boolean is_deleted
    }
```

### 1.1 關聯清單（共 19 條）

| # | 關聯 | 基數 | 說明 |
| :-: | :--- | :--- | :--- |
| 1 | DEPARTMENT → EMPLOYEE | 1:N | 部門配置員工；MARKETING 由 `SALES_AGENT` 行銷模式兼任 |
| 2 | DEPARTMENT → WORK_ORDER | 1:N | 工單主責部門 |
| 3 | EMPLOYEE → WORK_ORDER | 1:N | 員工承接工單 |
| 4 | EMPLOYEE → DISPATCH_HANDOFF | 1:N | 交出方 |
| 5 | EMPLOYEE → DISPATCH_HANDOFF | 1:N | 接收方 |
| 6 | EMPLOYEE → DELIVERABLE_ARTIFACT | 1:N | 產物產出者 |
| 7 | CLIENT → PROJECT | 1:N | 客戶委託專案 |
| 8 | PRODUCT_LINE → PROJECT | 1:N | 產品線對應或衍生專案（客戶案可空） |
| 9 | PROJECT → PROJECT_SHARED_MODULE | 1:N | 專案引用共用模組 |
| 10 | SHARED_MODULE → PROJECT_SHARED_MODULE | 1:N | 模組被專案引用（9＋10 構成 PROJECT ↔ SHARED_MODULE 多對多） |
| 11 | PROJECT → WORK_ORDER | 1:N | 專案拆解工單 |
| 12 | PROJECT → DISPATCH_HANDOFF | 1:N | 專案交接紀錄 |
| 13 | PROJECT → APPROVAL_RECORD | 1:N | 專案送簽 |
| 14 | PROJECT → DELIVERABLE_ARTIFACT | 1:N | 專案產物 |
| 15 | WORK_ORDER → DISPATCH_HANDOFF | 1:N | 工單依序交接 |
| 16 | WORK_ORDER → APPROVAL_RECORD | 1:N | 工單觸發簽核 |
| 17 | WORK_ORDER → DELIVERABLE_ARTIFACT | 1:N | 工單交付產物 |
| 18 | DISPATCH_HANDOFF → DELIVERABLE_ARTIFACT | 1:N | 交接所附產物 |
| 19 | APPROVAL_RECORD → DELIVERABLE_ARTIFACT | 1:N | 核准標的產物 |

### 1.2 派工交接鏈路（DISPATCH_HANDOFF.stage_gate 順序）

`SALES → DESIGN → ARCHITECT → SECURITY → DEVELOPER（DEC-2026-1211-01 交底，含 XK-DOC-0048 八項固定首層目錄：README.md、AGENTS.md、.github/workflows/、docs/、frontend/、backend/、infrastructure/、tests/e2e/）→ Codex／外部代理 → QA／SECURITY（GATE 2 獨立驗收）→ GM（GATE 3 商業終審）→ OPS（交付、結案、續約）`

- 每一關須 `independently_activated = true` 並留下獨立交接文件；以「角色視角合併草擬」產出者須標記為未獨立覆核。
- Stage 3+ 開發派工若 `developer_briefing_done = false` 或 `xk_doc_0048_structure_checked = false`，禁止轉派 Codex 或其他外部代理。

---

## 二、 PM 快速派工判定矩陣（供總經理擔任 PM 使用）

| 經營與交付情境 | 對應核心實體 | 主責部門與員工 | 獨立覆核人 | 必備交底門檻 |
| :--- | :--- | :--- | :--- | :--- |
| **新客進件** | CLIENT、PROJECT、WORK_ORDER、DISPATCH_HANDOFF | SALES 部 `SALES_AGENT`（傳產名單可由 `傳產客戶獵頭專員` Bot 提供） | GM；PRD 另須 `ARCHITECT_AGENT` 確認技術可行性 | 需求訪談與 PRD 草案；客戶敏感資料僅存 `drive_vault_url`；名單本體不入 Repo |
| **報價合約** | WORK_ORDER（T4）、APPROVAL_RECORD、DELIVERABLE_ARTIFACT（報價草案） | OPERATIONS 部 `OPS_AGENT` | GM；**董事長核准（A）** | 簽核單 `APR-YYYY-NNNN` 進 `05_APPROVALS/pending/`，標註【待董事長核准後執行】；零報價底價；對外寄送須另行核准 |
| **架構選型** | PROJECT、SHARED_MODULE、PROJECT_SHARED_MODULE、DELIVERABLE_ARTIFACT（ER／API 規格） | ARCHITECTURE 部 `ARCHITECT_AGENT` | `SECURITY_AGENT` ＋ GM | 依 `XK-DOC-0045` 選型；藍圖先行三張 Mermaid（ER、狀態圖、時序圖）；共通 4 欄位 |
| **視覺與 Wireframe** | PROJECT、DISPATCH_HANDOFF（DESIGN）、DELIVERABLE_ARTIFACT | DESIGN 部 `DESIGN_AGENT`（行銷 SEO 結構由 MARKETING 模式協作） | GM；對外提案簡報呈董事長 | 凍結 PRD；視覺系統、Sitemap、Wireframe；揭露客戶名稱前須確認 |
| **Stage 3+ 開發派工** | WORK_ORDER、DISPATCH_HANDOFF（DEVELOPER → Codex） | ENGINEERING 部 `DEVELOPER_AGENT` 接收與交底後轉派 `Codex`（外部載體） | `QA_AGENT` ＋ `SECURITY_AGENT` | **必經 DEVELOPER 交底（`DEC-2026-1211-01`）**；含 `XK-DOC-0048` 八項首層目錄、`XK-DOC-0046` 標準 Merge Commit、`XK-DOC-0023` 方案 B；禁止 GM 略過 DEVELOPER 直派 |
| **PR 驗收** | DELIVERABLE_ARTIFACT（PR、GATE 2 測試紀錄）、DISPATCH_HANDOFF（GATE 2） | QA_SECURITY 部 `QA_AGENT`（功能、RWD）＋ `SECURITY_AGENT`（OWASP、機密掃描） | GM（GATE 3）；開發者不得自驗 | 硬證據：lint／tsc／test／build 紀錄與截圖；無證據不得 PASS；合併採 `--merge` |
| **正式上線／續約** | APPROVAL_RECORD、PROJECT、DELIVERABLE_ARTIFACT | OPERATIONS 部 `OPS_AGENT` | GM；**合併 main 與正式上線由董事長核准（A）** | GATE 2 通過紀錄；上線核准單；交付手冊、保固與續約方案；部署前不得產生未核准費用 |
| **異常熔斷** | WORK_ORDER（REWORK／blocked）、DISPATCH_HANDOFF、DELIVERABLE_ARTIFACT | GM 仲裁；技術缺陷退 `DEVELOPER_AGENT`，資安事件由 `SECURITY_AGENT` 審查 | `SECURITY_AGENT`；高風險資安例外升級董事長 | 停止下游派工；記錄根因至 `lessons-learned.md`；資安疑慮未排除不得續行 |

---

## 三、 公司現有盤點快照（2026-12-11）

### 3.1 七大部門與員工

| 部門（DEPARTMENT） | 員工（EMPLOYEE） | 類型 | 獨立覆核人（XK-ORG-002） |
| :--- | :--- | :--- | :--- |
| —（第 2 層） | `XK SYSTEM 總經理`（策衡 Marcus｜XK SYSTEM 總經理） | 第 2 層經營與調度中樞 | 董事長 |
| SALES | `SALES_AGENT` | 法典按需 AI 員工 | GM（PRD 加 ARCHITECT） |
| MARKETING | 無獨立 Agent；由 `SALES_AGENT`（行銷任務模式）主責，DESIGN 協作 | — | GM |
| DESIGN | `DESIGN_AGENT`（骨架檔 `DESIGNER_AGENT.md`） | 法典按需 AI 員工 | GM |
| ARCHITECTURE | `ARCHITECT_AGENT` | 法典按需 AI 員工 | SECURITY ＋ GM |
| ENGINEERING | `DEVELOPER_AGENT` | 法典按需 AI 員工 | QA ＋ SECURITY |
| QA_SECURITY | `QA_AGENT`、`SECURITY_AGENT` | 法典按需 AI 員工 ×2 | GM |
| OPERATIONS | `OPS_AGENT` | 法典按需 AI 員工 | GM |
| 直屬 GM | `傳產客戶獵頭專員` | 實體獨立 Bot（匯報 GM） | GM |
| 外部載體 | `Codex`（`Default environment`，經 gpt-relay `/codex`） | 外部開發代理執行載體（2026-12-11 至 2027-01-05 優先） | DEVELOPER 交底；QA ＋ SECURITY 驗收 |

- 合計：**7 部門、7 位法典按需 AI 員工、1 位實體獨立 Bot（傳產客戶獵頭專員）**，另列第 2 層總經理與外部載體 Codex。
- 首席私人管家屬第 1 層董事長幕僚與行政轉發入口，不列入總經理轄下員工。

### 3.2 五條產品線（PRODUCT_LINE）

| 產品線 | 對應 Repository（xk2022） |
| :--- | :--- |
| Little Me | `xk-app-little-me`、`xk-shop-little-me`、`xk-app-little-me-inventory` |
| 隆通 | `xk-delivery-longtong`、`xk-lp-longtong-logistics` |
| FoodFlow | `xk-app-foodflow` |
| Rotaract | `xk-app-rotaract` |
| LandFlow | `xk-landflow` |

### 3.3 三個共用模組（SHARED_MODULE）

| 共用模組 | 盤點現況（`XK-DOC-0072`，快照 2026-12-01） |
| :--- | :--- |
| `xk-base` | README，未見 Maven 工程 |
| `xk-upms` | README，未見 Maven 工程 |
| `xk-adm` | README，未見 Maven 工程 |

> 共用模組深度盤點（SM-002）尚未結案；檔案存在不代表功能驗收。

### 3.4 進行中專案（PROJECT／WORK_ORDER）

| 工單 | 專案 | 性質 |
| :--- | :--- | :--- |
| `XKS-2026-0001` | `PROJ-2026-001-yongsheng-cnc` | 合成測試案 — **已封存（測試用，不再更新）**（2026-12-12 董事長裁示） |
| `XKS-2026-0002` | `PROJ-2026-002-little-me` | 全新客戶售前案 |

---

## 四、 使用與維護

- 本藍圖為**邏輯模型**，尚未建立實體資料庫；若落地為資料表，須經 Flyway migration 並由 `SECURITY_AGENT` 與 GM 覆核。
- 組織、產品線或共用模組異動時，由 `ARCHITECT_AGENT` 更新第三節快照並同步關聯。
- 法典索引：`company-brain-docs/02_ORGANIZATION/ORG_AND_RACI.md`、`company-brain-docs/03_SKILLS/architecture/system_and_db_arch.md`。
