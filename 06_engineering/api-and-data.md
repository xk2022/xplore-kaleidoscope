---
id: XK-DOC-0040
kind: document
title: API 契約與資料變更
status: reference
source: doc/04_engineering/api-and-data.md
---

# API 契約與資料變更

文件版本 1.0 · [原始文件](../doc/04_engineering/api-and-data.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/api-and-data.md)

業務 API 使用 `/api/v1`。前端整合驗收呼叫 `/api/v1/status`；服務健康檢查使用 Spring Boot Actuator 的 `/actuator/health`。對外公開 Actuator 時依決議僅開放 health。

業務 JSON 回應包含字串 code、可顯示的繁中 message、物件／陣列／null 的 data，以及帶 +08:00 時區的 ISO 8601 timestamp。以下為契約示例。

**成功（HTTP 200）**

```json
{"code":"0000","message":"成功","data":{"id":1001},"timestamp":"2026-11-24T10:00:00+08:00"}
```

**欄位驗證失敗（HTTP 400）**

```json
{"code":"E0400","message":"請確認輸入欄位","data":{"quantity":"份數須為正整數"},"timestamp":"2026-11-24T10:01:00+08:00"}
```

欄位明細的鍵名由個案 API 契約定義。用戶端依 HTTP 狀態與業務碼處理結果。錯誤碼範圍依決議建議區分通用請求 E04xx、伺服器 E05xx、業務 E1xxx、AI 或外部服務 E2xxx；對外訊息應可供使用者採取下一步。

## 資料庫變更

採用 Flyway。新增 migration 可依 `V<遞增整數>__<動詞_名詞>.sql` 命名，例如 `V2__create_document_tables.sql`。已套用的版本以新 migration 修正。資料庫擴充由具權限帳號建立；應用帳號只取得服務所需權限。交付時記錄 migration 版本，測試空庫初始化及從上一個支援版本升級。[公司 API 與 Flyway 決議](../10_decisions/2026-11-20.md)
