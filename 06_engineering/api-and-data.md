---
id: XK-DOC-0040
kind: document
title: API 契約與資料變更
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.2"
source: "doc/99_archive/04_engineering/api-and-data.md"
decision: XK-DEC-0002
related:
  - XK-DOC-0039
  - XK-DOC-0023
---

# API 契約與資料變更

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

> **V2.0 修訂候選**（`XKS-2026-0009`）：依 [XK-DEC-0013](../10_decisions/XK-DEC-0013-shared-modules-v2.md) 記錄本次 B／A／A／B；本 PR 合併、遠端讀回及生效條件確認前，新條文不作工程執行依據。

[原始文件](../doc/99_archive/04_engineering/api-and-data.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/api-and-data.md)

> **AI 後端開發與資料安全最高紅線**：
>
> 1. **嚴禁修改已套用的 Flyway Migration**：任何已合併或已執行過的 `V*.sql` 檔案**絕對禁止直接修改**，修正 Schema 一律新增下一個遞增版本的 Migration 檔案。
> 2. **Actuator 安全暴露限制**：對外公開 Spring Boot Actuator 端點時，**僅允許開放 `/actuator/health`**，嚴禁暴露 `env`、`beans`、`heapdump` 等敏感端點（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`）。
> 3. **錯誤碼與訊息規範**：所有業務回應必須使用統一 JSON 封裝格式；`message` 必須為**可直接向終端使用者顯示的繁體中文**，且錯誤訊息應引導使用者採取下一步，嚴禁直接將 Java StackTrace 或資料庫原始錯誤拋給前端。

---

## 1. 路由與健康檢查端點

| 用途                   | 端點路徑           | 規範說明                                                  |
| :--------------------- | :----------------- | :-------------------------------------------------------- |
| **業務 API 根路徑**    | `/api/v1/...`      | 所有業務功能端點統一掛載於 `/api/v1` 版本前綴下。         |
| **前後端整合連線驗收** | `/api/v1/status`   | 前端啟動與整合測試時呼叫，驗證業務層正常運作。            |
| **服務健康檢查**       | `/actuator/health` | 採用 Spring Boot Actuator；對外公開時**僅限開放此端點**。 |

### 1.1 RESTful URL 與參數命名規範

- **URL 路徑命名**：統一掛載於 `/api/v1` 前綴下，使用**全小寫英文名詞複數形**，多單字以連字號 `-` 分隔（如 `/api/v1/users`、`/api/v1/order-items`），**嚴禁在 URL 中出現動詞**（如 `/getUsers`）。
- **層級與路徑參數**：指定單一資源使用路徑參數（`/api/v1/users/123`）；資源關聯層級**最多不超過 3 層**（如 `/api/v1/customers/1/orders`）。
- **JSON 與 Query 參數命名**：所有請求與回應的 JSON 欄位及 Query 參數一律採用 **小駝峰（`camelCase`）**，以英文字母開頭且語意清晰（如 `userName`、`createdAt`），嚴禁混用 `snake_case` 或 `PascalCase`。
- **HTTP 方法與複雜查詢原則**：
  - 標準專案正常使用標準 RESTful 動詞：`GET`（查詢）、`POST`（新增）、`PUT`／`PATCH`（更新）、`DELETE`（刪除）。
  - **複雜條件查詢**：`GET` 查詢參數建議不超過 5 個，且**嚴禁在 URL Query 中傳遞個資（如身分證字號、手機號碼、密碼）**；若查詢條件過多或含敏感條件，一律改用 `POST /api/v1/{資源複數形}/inquiry` 透過 Request Body 傳遞。
  - **受限防火牆相容模式（選用）**：僅當客戶端企業防火牆（WAF）明確封鎖 `PUT` 與 `DELETE` 方法時，才啟用 `POST` 搭配 `X-HTTP-Method-Override: PUT | DELETE` Header 進行方法轉換。

## 2. 統一 JSON 回應契約（Standard Response Envelope）

所有業務 API 回應（無論成功或失敗）均須包含以下四個頂層欄位，用戶端依 **HTTP 狀態碼** 與 **業務 `code`** 雙重處理結果：

| 欄位            | 類型                          | 格式與規範                                                                        |
| :-------------- | :---------------------------- | :-------------------------------------------------------------------------------- |
| **`code`**      | `string`                      | 成功固定為 `"0000"`；錯誤依下表語意字串碼規則。                                         |
| **`message`**   | `string`                      | 可直接顯示於介面的**繁體中文**提示訊息（失敗時應提供具體修正方向）。              |
| **`data`**      | `object` \| `array` \| `null` | 成功時放回傳資料；欄位驗證失敗時放欄位錯誤明細 Map；無資料或一般錯誤時為 `null`。 |
| **`timestamp`** | `string`                      | 帶 `+08:00` 時區的 ISO 8601 時間戳記（例如：`2026-11-24T10:00:00+08:00`）。       |

### 標準契約範例

**成功（HTTP 200）**

```json
{
  "code": "0000",
  "message": "成功",
  "data": { "id": 1001 },
  "timestamp": "2026-11-24T10:00:00+08:00"
}
```

**欄位驗證失敗（HTTP 400）**
_(註：欄位明細的鍵名由個案 API 契約定義)_

```json
{
  "code": "VALIDATION_FAILED",
  "message": "請確認輸入欄位",
  "data": { "quantity": "份數須為正整數" },
  "timestamp": "2026-11-24T10:01:00+08:00"
}
```

### 2.1 列表分頁契約（Standard Pagination）

所有支援分頁的列表查詢端點（`GET /api/v1/{資源複數形}`）一律採用統一請求與回應結構：

- **Query Request 參數**：
  - `page`（`integer`，選填，預設 `1`，從 `1` 開始）
  - `pageSize`（`integer`，選填，預設 `15`，建議範圍 `10～100`）
  - `sort`（`string`，選填，排序欄位名稱，如 `createdAt`）
  - `order`（`string`，選填，預設 `asc`，僅接受 `asc` 或 `desc`）

- **標準分頁 Response 範例（包裹於 `data` 內）**：

```json
{
  "code": "0000",
  "message": "成功",
  "data": {
    "items": [{ "id": 1001, "name": "範例項目 A" }],
    "total": 42,
    "page": 1,
    "pageSize": 15,
    "totalPages": 3,
    "hasNext": true,
    "hasPrevious": false
  },
  "timestamp": "2026-12-04T14:00:00+08:00"
}
```

### 2.2 靜態字典與選項載入規範（Dictionaries）

- **來源劃分原則**：系統固定狀態碼與選項（如訂單狀態 `OrderStatus`、角色類型 `MemberRole`）優先由後端 **Java Enum** 維護（實作統一 `CodeLabel` 介面提供 `code` 與 `label`）；若需由管理員動態維護的資料，則屬於一般 Entity CRUD，不歸類為字典。
- **單筆與批次查詢端點**：
  - 單筆查詢：`GET /api/v1/dictionaries/{dictionaryType}`
  - **批次查詢（推薦）**：`POST /api/v1/dictionaries/batch`（一次傳入 `{"dictionaryTypes": ["OrderStatus", "MemberRole"]}`，避免單一頁面發出多個重複請求）。
- **批次字典 Response 範例（對齊統一四欄位封裝）**：

```json
{
  "code": "0000",
  "message": "成功",
  "data": {
    "items": {
      "OrderStatus": [
        { "value": "PENDING", "label": "待付款" },
        { "value": "PAID", "label": "已付款" }
      ],
      "MemberRole": [
        { "value": "ADMIN", "label": "系統管理員" },
        { "value": "USER", "label": "一般使用者" }
      ]
    }
  },
  "timestamp": "2026-12-04T14:00:00+08:00"
}
```

- **前端快取建議**：字典資料屬於低頻變動資料，前端應快取於瀏覽器狀態或記憶體（TTL 建議 30 分鐘），避免每次開啟表單重複呼叫 API。

### 業務錯誤碼語意規則

| 錯誤碼 | 適用類別 | 典型 HTTP 狀態 | 說明 |
| :---------- | :---------------- | :---------------------------- | :-------------------------------------------------------------------------------------- |
| **`0000`**  | 業務處理成功      | `200`                         | 含「AI 文件問答查無依據，回覆待確認」（見[AI 整合](ai-integration.md) `XK-DOC-0039`）。 |
| `VALIDATION_FAILED`、`MALFORMED_REQUEST`、`UNAUTHORIZED`、`FORBIDDEN`、`NOT_FOUND`、`METHOD_NOT_ALLOWED`、`UNSUPPORTED_MEDIA_TYPE` | 通用請求錯誤 | `400` / `401` / `403` / `404` / `405` / `415` | 保持實際 HTTP 狀態與穩定語意。 |
| `INTERNAL_ERROR` | 伺服器內部錯誤 | `500` | 隱藏技術細節，僅顯示可操作提示。 |
| `<領域>_<原因>` | 領域業務規則錯誤 | `400` / `409` / `422` | 全大寫底線；具體業務碼由產品定義，不將業務規則移入底座。 |
| `<領域>_<原因>` | AI 或外部服務錯誤 | `502` / `503` / `504` | 按已確認契約註冊，不虛構新碼或服務。 |

錯誤碼以 `xk-base-contract` 公開 ErrorCode 契約註冊表及契約測試治理；已發布碼不得改名或重用，淘汰需 deprecated 並保留一個大版本。成功碼 `0000` 及 `code / message / data / timestamp` 四欄位契約保持；不自行將成功碼改名。舊數字錯誤碼遷移須有逐碼／HTTP／消費端相容證據，不能以未正式發版推定所有候選無相容負擔。舊案逐模組替換與各案核准保留，本次不改任何產品。

## 3. 資料庫變更規範（Flyway）

- **版本工具**：統一採用 **Flyway** 管理資料庫結構演進。
- **檔案命名格式**：嚴格遵循 `V<遞增整數>__<動詞_名詞>.sql`（雙底線分隔，例如：`V2__create_document_tables.sql`）。
- **不可變原則（Immutable）**：已套用的 Migration 版本嚴禁回頭修改，任何調整一律透過新增下一版 Migration 修正。
- **權限最小化隔離**：資料庫 Extension（如 `pgvector`）或結構變更由具備高權限的管理員帳號建立；應用程式執行期帳號**僅取得業務所需的最小資料操作權限**（禁止授予 `DROP` 或 `SUPERUSER` 權限）。
- **交付與驗證要求**：交付專案時必須明確記錄當前 Migration 版本號，並同時驗證 **(1) 空庫從頭初始化** 與 **(2) 從上一個支援版本平滑升級** 皆無錯誤。

---

## 4. 舊系統資料轉換（Data Migration）與外部介面盤點規範

承接既有系統改寫（`R02`）或跨系統資料整合（`R03`）專案時，AI 與工程師在設計資料匯入與介面串接時，必須嚴格遵守以下三段式隔離與盤點原則：

### 4.1 三段式資料轉換隔離（Staging Pattern）

- **嚴禁直寫正式核心表**：舊系統資料（如舊資料庫匯出、CSV / Excel 檔案、外部系統批次檔）**嚴禁直接寫入新系統的正式業務資料表（Core Tables）**。
- **標準三段式流程**：
  1. **來源抽取（Extract to Raw / Staging）**：先將原始資料完整匯入獨立的暫存中間表（命名統一加 `stg_` 前綴，如 `stg_legacy_members`），保留原始值與匯入批次編號（`batch_id`），不於匯入當下做不可逆截斷。
  2. **清洗、轉碼與異常隔離（Transform & Validate）**：在中間表執行欄位格式校驗、編碼轉換、外鍵關聯比對與重複資料檢查。**驗證失敗的紀錄必須標記錯誤原因並隔離至異常清單（`stg_error_log`）交由人工確認，不得靜默丟棄**。
  3. **交易式寫入核心表（Atomic Load）**：僅將驗證全數通過的乾淨資料，透過單一資料庫交易（Transaction）寫入新系統正式表，並確保轉檔腳本具備**冪等性（Idempotency）**（重複執行同一批次不會產生重複髒資料）。

### 4.2 跨系統介接與轉檔盤點清單（Integration Inventory）

啟動整合開發前，必須在個案技術規格中建立完整介面盤點表，逐項鎖定契約邊界：

| 盤點項目               | 強制確認內容                                                                                        |
| :--------------------- | :-------------------------------------------------------------------------------------------------- |
| **介接對象與方向**     | 外部系統名稱、資料流向（單向匯入 / 單向推送 / 雙向同步）與負責人窗口。                              |
| **傳輸協定與排程**     | REST API（遵循 `/api/v1`）、SFTP 檔案交換或資料庫只讀視圖；觸發頻率（即時 / 每日批次 / 手動觸發）。 |
| **環境與網路白名單**   | 區分測試環境（`STG`）與正式環境（`PRD`）端點、IP 白名單開通狀態與測試憑證隔離。                     |
| **異常重試與追版對帳** | 連線逾時重試上限（Retry Policy）、失敗告警通知方式，以及每日／每批次筆數與金額對帳機制。            |

## 關聯決議

- [2026-11-20 文件對齊決議](../10_decisions/2026-11-20.md)（`XK-DEC-0002`）

## AI 交付前自檢清單（API、DB & Migration Checklist）

- [ ] 所有業務 API 端點是否統一掛載於 `/api/v1` 前綴下，且健康檢查僅對外開放 `/actuator/health`？
- [ ] 所有成功與失敗 JSON 回應是否皆包含 `code`（字串）、`message`（繁體中文、無 StackTrace）、`data` 與 `timestamp`（`+08:00`）四個頂層欄位？
- [ ] 是否未修改任何已合併的 Flyway `V*.sql` 檔案，且新增檔名符合 `V<整數>__<動詞_名詞>.sql`（雙底線）？
- [ ] 是否已驗證空庫從頭初始化與從上一版升級皆無錯誤？
- [ ] 涉及舊系統資料匯入時，是否已建立獨立 `stg_*` 中間表清洗隔離（未直寫正式表）、具備冪等性且產出筆數對帳摘要？
- [ ] API URL 是否皆為小寫名詞複數形（- 分隔、無動詞、不超過 3 層），JSON 欄位皆為 camelCase，且敏感查詢條件未暴露於 URL Query？
