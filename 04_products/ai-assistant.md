---
id: XK-PRJ-0002
kind: project
title: XK AI Business Assistant｜首次試用
status: reference
source: doc/05_projects/products/ai-assistant.md
project_source: https://github.com/xk2022/xk-ai-business-assistant
---

# XK AI Business Assistant｜首次試用

文件版本 1.0 · [原始文件](../doc/05_projects/products/ai-assistant.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/ai-assistant.md) · 原文待核事項見[遷移報告](../migration-report.md)

第一版每次讀取一份文件，回答時指出原文段落。文件缺乏答案時回覆「待確認」。

1. 以營收專章詢問月目標與網站、Java 收入合計，核對數值及引用段落。
2. 詢問實收金額，確認系統能辨別企劃試算與缺少的收款紀錄。
3. 更換第二份文件重測，記錄問題、答案、引文與結果。
4. 完成兩份文件驗收後，安排第一位使用者試用。訂閱與用量管理留待驗證後排程。

[試用決議](../10_decisions/2026-11-19.md) · [公司里程碑](../01_company/%E7%B6%93%E7%87%9F%E9%87%8C%E7%A8%8B%E7%A2%91.md)

## 實作進度與試用結果

使用對象是需要依企業文件回答問題並回查原文的團隊。目前已有 Next.js 與 Spring Boot 的連線、後端停止及恢復重試紀錄。兩份文件的問答驗收與首位使用者試用結果仍待補登；執行時逐題記錄來源位置、預期與實際答案、版本及通過情形。

[實作與驗收畫面](https://github.com/xk2022/xk-ai-business-assistant/blob/1c0b68f1df03133e305a2034e1fb36c6ff799d6d/docs/verification/README.md) · [產品 CI](https://github.com/xk2022/xk-ai-business-assistant/actions/runs/44882313510) · [共用 AI 規則](../06_engineering/ai-integration.md)
