---
id: XK-PRJ-0002
kind: project
title: XK AI Business Assistant｜首次試用
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.0"
source: "doc/99_archive/05_projects/products/ai-assistant.md"
project_source: "https://github.com/xk2022/xk-ai-business-assistant"
decision: "2026-11-19.md"
related:
  - XK-DOC-0027
  - XK-DOC-0029
  - XK-DOC-0030
visibility: internal
indexable: true
---

# XK AI Business Assistant｜首次試用

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

[原始文件](../doc/99_archive/05_projects/products/ai-assistant.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/ai-assistant.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

> **AI 狀態判讀與對外揭露紅線**：
>
> 1. **產品階段邊界**：本產品（對應服務代碼 `R06`）目前處於**內部試辦與問答驗收階段**，尚未開放付費訂閱。AI 嚴禁對外宣稱「已正式商業營運」或「已具備完整多租戶訂閱功能」。
> 2. **連線通過 ≠ 問答通過**：目前僅完成「Next.js 與 Spring Boot 連線、後端停止及恢復重試」之基礎設施驗證；兩份文件問答與首位使用者試用**仍屬待執行／待補登狀態**，未補登證據前嚴禁改寫為已完成。

---

## 1. 第一版（MVP）範圍與核心規則

- **使用對象**：需要依企業內部文件回答問題並精準回查原文段落的團隊。
- **核心行為規範**：
  1. 第一版每次讀取**單一份文件**。
  2. 回答時必須明確指出**原文段落與來源位置**。
  3. 當文件缺乏依據或缺少實際紀錄時，**必須明確回覆「待確認」**，嚴禁自行推論或編造數字（同步遵循[共用 AI 規則](../06_engineering/ai-integration.md)）。
- **排除範圍**：多組織管理、權限分級、訂閱計費與用量管理（一律留待本次試用驗證後再行排程）。

## 2. 首次試用與問答驗收清單（Acceptance Criteria）

執行驗收時，必須逐題記錄**來源位置、預期答案、實際答案、文件版本及通過情形**：

| 步驟       | 測試項目                        | 驗收通過標準（DoD）                                                                                                                                               | 當前狀態                              |
| :--------- | :------------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------ |
| **Step 1** | 營收專章數值與引文測試          | 讀取[商業模式與營收目標](../02_business/business-model.md)（`XK-DOC-0027`），正確回答月目標（NT$100,000）與網站＋Java 收入合計（NT$75,000），並精準引用對應段落。 | **待補登**                            |
| **Step 2** | 企劃試算 vs. 實際紀錄防幻覺測試 | 詢問「實際收款金額」時，系統能明確區分「企劃試算假設」與「缺少實際收款紀錄」，並依規回覆「待確認」。                                                              | **待補登**                            |
| **Step 3** | 跨文件泛化重測                  | 更換第二份不同類型的企業文件重新執行問答，完整記錄問題、答案、引文與結果。                                                                                        | **待補登**                            |
| **Step 4** | 首位真實使用者試用（Pilot）     | 完成上述兩份文件驗收後，安排第一位目標使用者進行實際操作試用並記錄回饋。                                                                                          | **待執行**（前置條件：Step 1–3 通過） |

## 3. 實作進度與證據入口

- **已完成基礎驗證**：Next.js 前端與 Spring Boot 後端連線、後端異常停止及恢復重試機制（已有驗證紀錄）。
- **關聯文件**：[試用決議](../10_decisions/2026-11-19.md) · [公司里程碑](../01_company/roadmap.md)（Week 05） · [共用 AI 規則](../06_engineering/ai-integration.md)
- **程式與實測證據**：[實作與驗收畫面](https://github.com/xk2022/xk-ai-business-assistant/blob/1c0b68f1df03133e305a2034e1fb36c6ff799d6d/docs/verification/README.md) · [產品 CI](https://github.com/xk2022/xk-ai-business-assistant/actions/runs/44882313510)
