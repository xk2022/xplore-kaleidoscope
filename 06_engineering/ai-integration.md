---
id: XK-DOC-0039
kind: document
title: 文件問答整合與驗收
status: reference
source: doc/04_engineering/ai-integration.md
---

# 文件問答整合與驗收

文件版本 1.0 · [原始文件](../doc/04_engineering/ai-integration.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/ai-integration.md) · 原文待核事項見[遷移報告](../migration-report.md)

XK AI Business Assistant 首次試用每次選一份文件。解析後保留文件識別與原文位置，檢索限於目前選取的文件。回答附上可回查的段落；各檔案格式的支援程度依實際解析測試記錄。

| 情況 | 預期行為 |
| --- | --- |
| 原文有明確答案 | 回答問題並附上支持該答案的原文位置 |
| 問題需要簡單合計 | 顯示合計並引用各項數字所在段落 |
| 文件沒有足夠依據 | 成功回應 code 為 0000，answer 為「待確認」，references 為空陣列 |
| 解析或供應商呼叫失敗 | 顯示對應錯誤，使用者可辨認處理失敗與資料不足 |

## 兩份文件的驗收方式

以營收專章詢問月目標、網站與 Java 的收入合計，以及文件未列的實收金額。逐題記錄答案、引用與結果。換第二份文件重新提問，檢查答案與引用跟著改變。通過後安排首位使用者試用。

Week 03 以 Spring AI、OpenAI 與 pgvector 示範整合；模型名稱、憑證與嵌入維度依實作庫環境設定，向量欄位維度應與嵌入輸出一致。自動測試使用合成資料與測試替身。Spring AI 版本相容性、供應商抽象層為 TODO Pending；版本與真實模型驗收結果回到產品庫記錄。

[首次試用決議](../10_decisions/2026-11-19.md) · [產品試用紀錄入口](../04_products/ai-assistant.md) · [API 回應契約](api-and-data.md)
