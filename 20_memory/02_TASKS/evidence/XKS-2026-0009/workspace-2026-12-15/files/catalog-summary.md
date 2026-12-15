# Shared Capability Catalog 工作資料候選

延續 XKS-2026-0009；資料擬由根代理整合既有 DOC0074 附錄。此工作檔不是正式新文件，不新增 DOC/DEC 配號、Repository、artifact 或 npm package。

共 **137** 個canonical能力，映射 **147** 個具名輸入（含原Master能力保留），另保留『其他經實證領域』入列規則；16個優先能力全部有獨立priority標記。所有具名輸入0遺漏。

每筆具責任/非責任、落點候選、適用專案/缺證、依賴方向、技術與替代、三振與工程授權、安全/測試/相容門檻、維護成本假設/效益、生命週期及抽離/退場/淘汰條件。
此作者未進行三庫或產品實證，reuseEvidence=[]明確標NOT_INSPECTED，不能用資料預設值推定不存在或三振成立。根代理需把其他基線/16項實證與依賴矩陣合入。

## 去重與adapter分工

| 重複輸入 | Canonical ID | 保留的邊界 |
| --- | --- | --- |
| A Query／F Query | SFC-0016 | {"backend": "BASE或產品Repository查詢契約，實際資料範圍由後端強制", "frontend": "ADM api-client/現有workspace查詢狀態適配，不新增獨立Query package", "nonDuplication": "後端查詢權限與前端狀態機是同一能力的不同adapter，互不替代"} |
| A Data Scope／E Data Scope | SFC-0020 | {"backend": "UPMS core Policy SPI+選配tenant RLS，產品定義實際資料範圍", "frontend": "rbac/admin-shell僅呈現範圍或受控篩選，不產生授權", "nonDuplication": "A與E同一Data Scope ID；資料層過濾不得由前端Guard取代"} |
| C Test Support／F Test Utils | SFC-0042 | {"backend": "JVM測試來源/內部support候選，不自動新增JAR", "frontend": "frontend既有workspace內test-utils候選，不自動新增npm package", "nonDuplication": "Test Utils為前端adapter，同一Catalog能力；Test Fixtures/Consumer Test仍各有不同責任"} |
| A Audit／F Operation Log | SFC-0007 | {"backend": "通用最小化稽核事件、append-only與查詢契約", "frontend": "Operation Log為ADM受控唯讀呈現adapter，不建立第二套稽核來源", "nonDuplication": "安全稽核資料與UI檢索分責，但共用同一Audit權威事件來源"} |
| F Print／G Print | SFC-0106 | {"backend": "文件renderer輸出介面及可列印產物", "frontend": "ui/admin-shell的預覽/print CSS adapter", "nonDuplication": "F與G Print同ID，不建立兩個print套件；Label只組合既有Print"} |
| A Validation／G台灣Validation | SFC-0009 | {"general": "Contract不引Jakarta，Web或宿主提供輸入validator", "taiwan": "台灣格式規則作具來源的可選規則集；不驗真實身份或地址", "nonDuplication": "A與G Validation同ID，Document Validation另限檔案結構/解析風險"} |
| 台灣Calendar／Holiday | SFC-0127 | {"general": "依Time/Clock的版本化工作日Provider", "taiwan": "台灣國定假日/補班資料需官方來源、適用日期及授權", "nonDuplication": "Holiday與台灣Calendar同ID；非Time的第二套時間運算"} |
| F i18n／G Localization | SFC-0098 | {"frontend": "原@xk-system/i18n套件之語系資源/格式adapter", "backend": "純Java/宿主Locale契約；後端不依賴前端npm", "nonDuplication": "Localization與i18n同ID，不令Java依賴npm或將貨幣/稅務政策塞入i18n"} |

Crypto只評原Security/PII內原語責任，不新增Crypto artifact；HTTP Integration與前端api-client是不同平台adapter，Integration是產品對接組合，不另建HTTP框架。Retry／Resilience、Event／Outbox／Inbox、State Machine／Workflow責任各異不機械合併。

## 類別完整映射

| 類別 | 輸入名稱 | Canonical ID |
| --- | --- | --- |
| A | Contract | SFC-0001 |
| A | Web | SFC-0002 |
| A | Persistence | SFC-0003 |
| A | Datasource TLS | SFC-0004 |
| A | Security | SFC-0005 |
| A | PII | SFC-0006 |
| A | Audit | SFC-0007 |
| A | BOM | SFC-0008 |
| A | Validation | SFC-0009 |
| A | Time | SFC-0010 |
| A | Serialization | SFC-0011 |
| A | Crypto | SFC-0012 |
| A | Cache | SFC-0013 |
| A | Lock | SFC-0014 |
| A | Idempotency | SFC-0015 |
| A | Query | SFC-0016 |
| A | Transaction | SFC-0017 |
| A | Migration | SFC-0018 |
| A | Concurrency | SFC-0019 |
| A | Data Scope | SFC-0020 |
| A | Soft Delete | SFC-0021 |
| A | Sequence | SFC-0022 |
| A | History | SFC-0023 |
| A | Batch | SFC-0024 |
| A | Archive | SFC-0025 |
| A | Datasource | SFC-0026 |
| A | Reconciliation | SFC-0027 |
| B | HTTP Integration | SFC-0028 |
| B | Retry | SFC-0029 |
| B | Resilience | SFC-0030 |
| B | Event | SFC-0031 |
| B | Outbox | SFC-0032 |
| B | Inbox | SFC-0033 |
| B | Messaging | SFC-0034 |
| B | Scheduler | SFC-0035 |
| B | Task | SFC-0036 |
| B | Lease | SFC-0037 |
| B | Checkpoint | SFC-0038 |
| B | State Machine | SFC-0039 |
| B | Compensation | SFC-0040 |
| B | Dead Letter | SFC-0041 |
| C | Test Support | SFC-0042 |
| C | Test Fixtures | SFC-0043 |
| C | Consumer Test | SFC-0044 |
| C | Database Test | SFC-0045 |
| C | Architecture Test | SFC-0046 |
| C | Security Test | SFC-0047 |
| C | Observability | SFC-0048 |
| C | Mock | SFC-0049 |
| C | Seed | SFC-0050 |
| C | Codegen | SFC-0051 |
| C | Preflight | SFC-0052 |
| C | Lint | SFC-0053 |
| C | SBOM | SFC-0054 |
| C | Release | SFC-0055 |
| C | Scaffold | SFC-0056 |
| D | OSS | SFC-0057 |
| D | Notify | SFC-0058 |
| D | Payment | SFC-0059 |
| D | RAG | SFC-0060 |
| D | Import | SFC-0061 |
| D | Report | SFC-0062 |
| D | Document | SFC-0063 |
| D | Workflow | SFC-0064 |
| D | Integration | SFC-0065 |
| D | Search | SFC-0066 |
| D | Geo | SFC-0067 |
| D | Billing | SFC-0068 |
| E | Policy | SFC-0069 |
| E | Data Scope | SFC-0020 |
| E | Delegation | SFC-0070 |
| E | Invitation | SFC-0071 |
| E | MFA | SFC-0072 |
| E | Device | SFC-0073 |
| E | Consent | SFC-0074 |
| E | Service Account | SFC-0075 |
| E | Access Review | SFC-0076 |
| E | Federation | SFC-0077 |
| E | Impersonation | SFC-0078 |
| E | Account Lifecycle | SFC-0079 |
| F | tsconfig | SFC-0090 |
| F | eslint-config | SFC-0091 |
| F | design-tokens | SFC-0092 |
| F | api-client | SFC-0093 |
| F | auth-session | SFC-0094 |
| F | rbac | SFC-0095 |
| F | ui | SFC-0096 |
| F | admin-shell | SFC-0097 |
| F | i18n | SFC-0098 |
| F | Forms | SFC-0099 |
| F | Data Table | SFC-0100 |
| F | Charts | SFC-0101 |
| F | Upload | SFC-0102 |
| F | Feedback | SFC-0103 |
| F | Hooks | SFC-0104 |
| F | Utils | SFC-0105 |
| F | Query | SFC-0016 |
| F | Test Utils | SFC-0042 |
| F | Print | SFC-0106 |
| F | Config | SFC-0107 |
| F | Dictionary | SFC-0108 |
| F | Feature Flag | SFC-0109 |
| F | Announcement | SFC-0110 |
| F | Preference | SFC-0111 |
| F | Menu | SFC-0112 |
| F | Job | SFC-0113 |
| F | Health | SFC-0114 |
| F | Operation Log | SFC-0007 |
| F | Export Center | SFC-0115 |
| F | Maintenance | SFC-0116 |
| F | Dashboard | SFC-0117 |
| G | Excel | SFC-0118 |
| G | PDF | SFC-0119 |
| G | CSV | SFC-0120 |
| G | Template | SFC-0121 |
| G | Barcode | SFC-0122 |
| G | Label | SFC-0123 |
| G | Image | SFC-0124 |
| G | Watermark | SFC-0125 |
| G | Print | SFC-0106 |
| G | Document Validation | SFC-0126 |
| G | 台灣 Calendar | SFC-0127 |
| G | 台灣 Address | SFC-0128 |
| G | 台灣 Validation | SFC-0009 |
| G | 台灣 Currency | SFC-0129 |
| G | 台灣 Invoice | SFC-0130 |
| G | Tax | SFC-0131 |
| G | Bank | SFC-0132 |
| G | Logistics | SFC-0133 |
| G | Holiday | SFC-0127 |
| G | Localization | SFC-0098 |
| H | Commerce | SFC-0134 |
| H | Food Ordering | SFC-0135 |
| H | Transport | SFC-0136 |
| H | Membership | SFC-0137 |
| 原Master既有能力保留 | Identity | SFC-0080 |
| 原Master既有能力保留 | User | SFC-0081 |
| 原Master既有能力保留 | Role | SFC-0082 |
| 原Master既有能力保留 | Permission | SFC-0083 |
| 原Master既有能力保留 | Session | SFC-0084 |
| 原Master既有能力保留 | Credential | SFC-0085 |
| 原Master既有能力保留 | Group | SFC-0086 |
| 原Master既有能力保留 | Department | SFC-0087 |
| 原Master既有能力保留 | Organization | SFC-0088 |
| 原Master既有能力保留 | Tenant | SFC-0089 |
| 原Master既有能力保留 | CRUD | SFC-0097 |
| 原Master既有能力保留 | Layout | SFC-0097 |

H「其他經證據確認的領域能力」保留入列規則而非虛構Other空模組；新領域有固定SHA證據後在同一Catalog追加穩定ID。

## 初版16項索引

| 評估順序 | 能力 | ID | 目前證據狀態 |
| --- | --- | --- | --- |
| 1 | Test Support | SFC-0042 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 2 | Idempotency | SFC-0015 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 3 | Observability | SFC-0048 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 4 | HTTP Integration | SFC-0028 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 5 | Cache | SFC-0013 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 6 | Validation | SFC-0009 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 7 | Crypto | SFC-0012 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 8 | Import | SFC-0061 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 9 | Notify | SFC-0058 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 10 | Workflow | SFC-0064 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 11 | Scheduler | SFC-0035 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 12 | Report | SFC-0062 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 13 | OSS | SFC-0057 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 14 | Time | SFC-0010 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 15 | Lock | SFC-0014 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |
| 16 | Event | SFC-0031 | NOT_INSPECTED；等待Phase1A固定SHA實證合入 |

## 驗證

Catalog結構/覆蓋檢查PASS；137記錄所需欄位齊備，16優先標記唯一、ID唯一、具名輸入全部映射、無新增封裝/Repo授權、未填造專案數或測試PASS。JSON SHA-256 `9469bab655d4dc6399b895ca57ce1db5ee0db2ac539bb30fb00a369e65f8fe41`。

工程/Build/安全/Consumer測試未在Catalog撰寫執行；資料結構PASS不是工程或正式治理Gate PASS。
