# Spring Boot 後端架構

XK AI Business Assistant 使用 Java 21、Spring Boot 3.5.14 與 Maven Wrapper，採模組化單體。Controller 處理 HTTP 與輸入驗證，Service 實作商業規則與交易，Repository 處理資料存取，對外回傳 DTO。建議產品目錄為 `backend/ai-business-assistant/`，套件根目錄為 `com.xplorekaleidoscope.aibusinessassistant`。

## 依賴與模組

| 階段 | Maven 依賴或模組 | 責任 |
| --- | --- | --- |
| 本機整合 | Spring Web、Validation、Actuator、Data JPA、PostgreSQL Driver、Flyway Core、Flyway Database PostgreSQL | API、健康狀態、資料連線、migration 與 schema 驗證 |
| 文件問答試用 | `document`、`ai`、`knowledgebase`，搭配 [Spring AI BOM 與 starter](03_ai-integration-architecture_整合技術架構規劃.md) | 文件解析、檢索、模型呼叫、來源引用 |
| 後續商業版 | `organization`、`user`、`conversation`、Spring Security | 組織範圍、角色、對話歷程與稽核 |

以領域組織 Controller、Service、Repository、Entity 與 DTO。共用程式限於錯誤處理、設定與橫跨模組的基礎能力。查詢使用分頁，更新在 Service 層建立明確交易邊界。外部模型呼叫與長時間文件解析在資料庫交易之外執行。

## 路徑與回應

| 用途 | 路徑 | 成功條件 |
| --- | --- | --- |
| 服務健康 | `GET /actuator/health` | 服務及啟用的健康指標正常時，HTTP 200 且 `status=UP` |
| 瀏覽器串接驗收 | `GET /api/v1/status` | 回傳以下 JSON，由產品前端讀取。此端點只驗證 API 契約與跨來源連線 |
| 文件問答 | `POST /api/v1/ai/rag` | 限定選取的文件，回傳答案與來源；格式見 AI 章 |

```json
{"status":"ok"}
```

```java
@RestController
@RequestMapping("/api/v1")
class StatusController {
    @GetMapping("/status")
    Map<String, String> status() {
        return Map.of("status", "ok");
    }
}
```

若加入 Spring Security，明確設定公開 status 的讀取規則與 CORS；Actuator 細節僅供內部維運。產品操作須檢查登入身分、資源所有權及可見範圍。全域錯誤處理應區分無效輸入、權限問題、找不到資源、上游失敗與逾時，回傳可追查的請求識別碼。

## 資料來源與環境

`application.yml` 的共用設定如下。由執行環境指定 `SPRING_PROFILES_ACTIVE=local` 或 `prod`。部署與本機使用相同的變數名稱。

```yaml
server:
  port: 8080
spring:
  datasource:
    url: ${DB_URL}
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}
  jpa:
    open-in-view: false
    hibernate:
      ddl-auto: validate
  flyway:
    enabled: true
management:
  endpoints:
    web:
      exposure:
        include: health
  endpoint:
    health:
      show-details: never
```

| API 執行位置 | `DB_URL` 範例 |
| --- | --- |
| 開發者電腦 | `jdbc:postgresql://localhost:5432/xk_ai_assistant` |
| Compose 內的 `api` | `jdbc:postgresql://postgres:5432/xk_ai_assistant` |

## Migration、文件與可觀測性

- Flyway 檔案放在 `src/main/resources/db/migration/`，例如 `V1__enable_vector.sql`。已執行的版本以後續 migration 修正。先準備 extension 與 schema，再由 Hibernate 驗證映射。
- 首次試用追蹤文件、chunk、原文位置與處理狀態。刪除文件時一併清理檢索資料。後續組織、使用者、對話與用量資料使用明確外鍵與範圍索引。
- 上傳時驗證類型、大小及權限；記錄解析失敗與重試狀態。API 日誌保留請求識別碼、耗時、結果，不寫入密鑰或完整文件。
- 本機與 CI 使用獨立資料庫。以單元測試驗證規則、以 PostgreSQL 整合測試覆蓋 migration、交易與查詢，再用 HTTP 測試確認回應與 CORS。

產品模組建立後，在含 `mvnw` 的目錄執行：

```bash
./mvnw --batch-mode clean verify
./mvnw spring-boot:run
```

啟動後可在另一個終端檢查：

```bash
curl --fail http://localhost:8080/actuator/health
curl --fail http://localhost:8080/api/v1/status
```

## 資料模型與測試分工

| 資源 | 重要關聯與資料 |
| --- | --- |
| 文件與知識庫 | 文件 ID、名稱、媒體類型、儲存位置、處理狀態與知識庫關聯。原始大檔由適合的檔案儲存服務管理 |
| 組織、帳號與成員（後續） | 以 membership 關聯 organization、user 與 role；建立租戶範圍、唯一性及索引 |
| 對話與訊息 | conversation 追蹤使用者與主題，message 追蹤角色、時間與內容。保存期限依資料用途決定 |

單元測試以 JUnit 與 Mockito 驗證 Service、Validation 與錯誤分支。Spring Boot 整合測試使用帶有 pgvector 的 PostgreSQL 驗證空庫 migration、實際寫入與重新讀取，保留各版本 migration 檔與驗收結果。
