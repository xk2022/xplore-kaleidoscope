# Spring AI 與文件問答

> **狀態：已封存**｜僅供溯源，不作現行規範。

## 試用邊界

XK AI Business Assistant 首版每次選取一份文件。使用者提問後，系統回傳答案及可核對的原文位置；文件缺少依據時回覆「待確認」。以第二份文件重複驗收，再安排第一位使用者試用。PDF、TXT、DOCX 各自依解析測試確認支援程度。企業帳號、多知識庫、用量配額及訂閱排在後續階段。[已採用決議](../../decisions/2026-11-19.md)

## Maven 與後端設定

文件實作基準採 Java 21、Spring Boot parent `3.5.14` 與 Spring AI BOM `1.1.7`。此配對取自 [Spring AI 1.1.7 的上游 POM](https://github.com/spring-projects/spring-ai/blob/v1.1.7/pom.xml)。TODO Pending：文件基準，產品庫建立後驗證（[決議第 5 節](../../decisions/2026-11-20.md)）。產品專案建立後，以 Maven Wrapper 驗證完整 dependency tree 與整合測試。

在產品 POM 的 `dependencyManagement` 匯入 BOM：

```xml
<dependencyManagement>
  <dependencies>
    <dependency>
      <groupId>org.springframework.ai</groupId>
      <artifactId>spring-ai-bom</artifactId>
      <version>1.1.7</version>
      <type>pom</type>
      <scope>import</scope>
    </dependency>
  </dependencies>
</dependencyManagement>
```

在 `dependencies` 加入 `org.springframework.ai:spring-ai-starter-model-openai` 與 `org.springframework.ai:spring-ai-starter-vector-store-pgvector`，由 BOM 管理版本。基礎 API 階段先驗證資料庫和 HTTP，進入 AI 階段才啟用這組依賴。

將下列設定合併到後端既有的 `spring` 節點。此例採用輸出 1536 維的嵌入設定，資料表向量欄位須一致：

```yaml
spring:
  ai:
    openai:
      api-key: ${OPENAI_API_KEY}
      chat:
        options:
          model: ${OPENAI_CHAT_MODEL}
      embedding:
        options:
          model: ${OPENAI_EMBEDDING_MODEL}
          dimensions: 1536
    vectorstore:
      pgvector:
        dimensions: 1536
        initialize-schema: false
```

| 後端環境變數 | 用途 |
| --- | --- |
| `OPENAI_API_KEY` | 由開發環境或部署平台注入；僅後端存取 |
| `OPENAI_CHAT_MODEL` | 使用該帳戶可呼叫、支援聊天的模型 ID |
| `OPENAI_EMBEDDING_MODEL` | 使用支援指定維度的模型，例如 `text-embedding-3-small`，並驗證實際回傳長度 |

Flyway 負責建立 starter 所需的擴充、`vector_store` 資料表、向量欄位與索引；AI 階段的資料表以 `V3__create_vector_store.sql` 建立，擴充由 `V1__enable_extensions.sql` 啟用（[決議第 8 節](../../decisions/2026-11-20.md)）。[部署架構](04_deployment-architecture.md)列出版本驗證方式。保留模型 ID、維度與索引版本，切換嵌入模型時重建索引並重新驗證檢索品質。

## 文件處理與 RAG

1. **上傳**：檢查格式、大小與存取權，建立文件 ID 及處理狀態。解析失敗時保留原因供重試。
2. **切段**：依標題、段落與頁碼切出 chunk，保留文件 ID、chunk ID、原始文字及定位資訊。長段可重疊切分。以實際文件校驗斷句、表格與頁碼。
3. **向量化**：將 chunk 批次送入 embedding 模型。以文件版本及 chunk ID 避免重試產生重複資料。
4. **檢索與回答**：先驗證選取文件的權限，再以文件 ID 限制查詢；後續多租戶模式加上 organization／knowledge base 範圍。預設為單應用，多租戶為後續階段（[決議第 4 節](../../decisions/2026-11-20.md)）。把命中的原文作為參考資料送入 chat。缺少足夠依據時回傳「待確認」。
5. **引用**：每一項來源可追溯至真實 chunk。PDF 使用可驗證的頁碼；純文字使用段落位置。刪除或替換文件時同步清理舊向量。

## API 契約

一般聊天使用 `POST /api/v1/ai/chat`；文件問答使用 `POST /api/v1/ai/rag`。文件上傳、刪除與處理狀態由 document 模組管理。首次試用以單文件問答作為驗收路徑。

```json
{"documentId":"example-01","question":"報名何時截止？"}
```

回應使用統一格式 `{code, message, data, timestamp}`（[決議第 7 節](../../decisions/2026-11-20.md)）。下列是有原文依據的合成測試回應：

```json
{
  "code": "0000",
  "message": "成功",
  "data": {
    "answer": "11 月 30 日截止。",
    "references": [{
      "documentId": "example-01",
      "chunkId": "p3",
      "location": "第三段",
      "excerpt": "報名截止日為 11 月 30 日。"
    }]
  },
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

已完成檢索但資料不足時，仍屬成功回應（HTTP 200）：

```json
{
  "code": "0000",
  "message": "成功",
  "data": {
    "answer": "待確認",
    "references": []
  },
  "timestamp": "2026-11-20T16:51:00+08:00"
}
```

模型逾時、限流或認證失敗以統一格式回報錯誤，`data` 為 `null`：

| 情境 | `code` | HTTP 狀態（建議） |
| --- | --- | --- |
| 模型逾時 | `E2001` | 504 |
| 供應商限流 | `E2002` | 503 |
| 供應商認證失敗 | `E2003` | 502 |

HTTP 狀態為建議值，實作時維護於錯誤碼清單。記錄模型名稱、耗時、請求識別碼與供應商實際回傳的用量；成本估算依當期模型單價計算。

## 驗收順序

先分別做一次 chat 與 embedding 連線測試，檢查維度，再完成一筆向量寫入與限定文件的檢索。用兩份內容不同的文件依序測直接問答、整合兩段資料、找不到答案三種情境。重新提問時，回答與引用都必須指向當次選取的文件。一般 PR 使用合成資料與測試替身；真實模型驗收獨立執行並記錄結果。

## 切段調校、提示詞與用量

切段 PoC 可先以約 800 tokens、重疊約 100 tokens 測試；先核對 splitter 的計量單位，再根據表格完整性、檢索命中率與成本調整。後端產生文件歸屬及定位 metadata。將檢索文字視為引用資料，將 system prompt、RAG context template 集中管理及版本化。

分開記錄 chat 與 embedding 用量。可依請求識別碼、模型、輸入／輸出 token、結果及時間追查成本。重試設定應區分暫時限流、逾時與長期認證失敗，保留回應狀態供追查。
