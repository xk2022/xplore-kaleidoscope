---
id: XK-DOC-0038
kind: document
title: 工程文件索引
status: confirmed
version: "1.0"
source: "doc/04_engineering/README.md"
decision:
  - "2026-11-20.md"
  - "2026-11-25.md"
visibility: internal
indexable: true
---

# 工程文件索引

[原始文件](../doc/04_engineering/README.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/README.md) · 原文待核事項見[遷移報告](../migration-report.md)

> **AI 執行工程任務啟動準則**：
>
> 1. **先讀目標庫環境**：動手寫程式前，**必須先讀取目標儲存庫（Target Repo）根目錄的 `README.md` 與 `AGENTS.md`**，確認啟動指令、技術棧版本、分支保護規則與本地驗證指令。
> 2. **嚴格按任務類型循序閱讀**：依下表判斷本次任務類型，並按指定順序讀取對應工程規範後再行規劃實作。
> 3. **狀態與證據隔離**：規範內標註 `Confirmed` 表示已有核准依據；`TODO Pending` 表示方向或版本仍待驗證（嚴禁當成定案實作）。各產品庫的實際版本與驗收結果一律由該庫自行維護（如 `docs/ACCEPTANCE.md`）。

## 依開發任務類型的強制閱讀順序

| 開發任務類型                  | 強制閱讀順序（SSOT）                                                                                                                                                                            |
| :---------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **靜態網站或提案展示**        | 1. [網站 Repo 命名](website-repository-naming.md)<br>2. [開發流程](development-workflow.md)<br>3. [網站驗收與發布](testing-and-release.md)                                                      |
| **有收件或資料庫的業務系統**  | 1. [架構選擇](architecture.md)<br>2. [API 與資料](api-and-data.md)<br>3. [開發流程](development-workflow.md)<br>4. [整合驗收](testing-and-release.md)                                           |
| **APP Web 應用系統**          | 1. [APP 開發](app-development-standard.md)<br>2. [APP 部署](app-deployment-standard.md)<br>3. [APP 測試](app-testing-standard.md)<br>4. [APP 維運](../07_operations/app-operations-standard.md) |
| **文件問答（RAG / AI 應用）** | 1. [架構選擇](architecture.md)<br>2. [AI 整合](ai-integration.md)<br>3. [API 契約](api-and-data.md)<br>4. [試用與交付檢查](testing-and-release.md)                                              |

## 關聯決議與歷史依據

- **現行技術決議**：[公司技術決議](../10_decisions/2026-11-20.md) · [APP 決議](../10_decisions/2026-11-25.md) _(註：確認對應的 `XK-DEC-XXXX` ID 後建議同步更新於 YAML `decision` 欄位)_
- **歷史原稿（僅供溯源，勿直接引用）**：[Week 03 技術原稿](../doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-03)
