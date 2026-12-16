---
id: XK-DOC-0039
kind: document
title: 文件問答整合與驗收
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.0"
source: "doc/99_archive/04_engineering/ai-integration.md"
decision: "2026-11-19.md"
related:
  - XK-PRJ-0002
  - XK-DOC-0023
visibility: internal
indexable: true
---

# 文件問答整合與驗收

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

[原始文件](../doc/99_archive/04_engineering/ai-integration.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/ai-integration.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

> **AI 開發與防幻覺工程紅線**：
>
> 1. **單文件檢索隔離**：首次試用版（MVP）每次僅讀取**單一選取文件**，檢索範圍嚴格限制於該文件，嚴禁跨文件混答或引入模型先驗知識。
> 2. **「查無依據」與「系統錯誤」嚴格分離**：找不到答案屬於正常的業務查詢結果（回傳 `code: "0000"`、`answer: "待確認"`、`references: []`），**絕不可抛出系統異常**；反之，解析失敗或 LLM API 逾時必須回傳明確錯誤，讓前端能清楚區分。
> 3. **測試安全與 Pending 邊界**：自動化測試一律使用合成資料與 Mock/測試替身（遵循 [資料保護](../00_governance/security-policy.md) `XK-DOC-0023`），嚴禁寫死真實 API Key；Spring AI 版本相容性與多供應商抽象層目前為 **`TODO Pending`**，未經確認前不得擅自重構架構。

---

## 1. 問答行為與 API 回應契約

文件解析後必須保留**文件識別（Document ID）**與**原文位置（段落／頁碼／章節）**；各檔案格式（Markdown / PDF / Word 等）的支援程度依產品庫實際解析測試紀錄為準。

| 問答情境                 | 系統與 API 預期行為                                                                                                                                      |
| :----------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **原文有明確答案**       | 精準回答問題，並於 `references` 附上可回查之支持原文位置。                                                                                               |
| **問題需要簡單合計**     | 計算並顯示合計結果，且於 `references` 逐一引用各項數字所在段落。                                                                                         |
| **文件沒有足夠依據**     | 視為正常查詢完成：業務狀態 `code` 回傳 `"0000"`，`answer` 固定為 `"待確認"`，`references` 回傳空陣列 `[]`（詳細結構見[API 回應契約](api-and-data.md)）。 |
| **解析或供應商呼叫失敗** | 回傳對應錯誤狀態與錯誤碼，確保前端與使用者能明確辨認「系統處理失敗」而非「文件資料不足」。                                                               |

## 2. 兩份文件的驗收方式（Acceptance Gate）

執行實測驗收時，必須對照[產品試用紀錄](../04_products/ai-assistant.md)（`XK-PRJ-0002`）逐題記錄**問題、預期與實際答案、引文位置及通過情形**：

1. **第一份文件測試（營收專章 `XK-DOC-0027`）**：依序詢問月目標（NT$100,000）、網站與 Java 收入合計（NT$75,000），以及文件未列的「實際收款金額」（驗證是否正確回覆 `"待確認"` 與 `references: []`）。
2. **第二份文件隔離重測**：更換第二份不同類型的文件重新提問，確認回答與引文完全切換為新文件內容，無前一份文件的殘留上下文。
3. **試用放行條件**：上述兩份文件全數通過並留存紀錄後，方可安排首位真實使用者試用。

## 3. 技術棧與環境規範

- **技術示範架構**：Week 03 採用 Spring AI、OpenAI 與 `pgvector` 進行整合示範；實際模型名稱、API 憑證與嵌入維度（Embedding Dimension）一律由實作庫環境變數（`.env`）注入，資料庫向量欄位維度必須與嵌入模型輸出嚴格一致。
- **待驗證項目（`TODO Pending`）**：Spring AI 版本相容性、多模型供應商抽象層（Provider Abstraction）目前列為待驗證；實際採用版本與真實模型驗收結果統一回寫至產品庫（`xk-ai-business-assistant`）。

## 關聯文件與決議

- [首次試用決議](../10_decisions/2026-11-19.md) · [產品試用紀錄入口](../04_products/ai-assistant.md)（`XK-PRJ-0002`） · [API 回應契約](api-and-data.md)
