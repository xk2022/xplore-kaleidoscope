# 隆通／物流平台

## 基本資訊

| 欄位 | 內容 |
| --- | --- |
| 用途 | 運輸訂單、貨櫃、車輛、司機與調度管理 |
| 可證實狀態 | 舊 Truck 有既有實作；新版 Logistic 仍是待確認規格草案，尚無新版程式 |
| 負責人或團隊 | XK；具名業務確認與維運負責人待確認 |
| 儲存庫／資料 | [新版 codex-xk-logistic](https://github.com/xk2022/codex-xk-logistic)、[舊 xk-truck-platform](https://github.com/xk2022/xk-truck-platform)、[隆通原始文件](https://drive.google.com/drive/folders/16SEZL_Bdt9FePcj1Pu3P8yNE8aN1Wz9c) |
| 主要任務入口 | [D01～D10 與驗收條件](https://github.com/xk2022/codex-xk-logistic/blob/main/docs/06-decisions-and-acceptance.md) |
| 待辦回報入口 | 沿用上列主要任務來源；尚未指定主要任務時以[本卡待確認段](#下一里程碑與待確認事項)為暫時入口。接手及狀態改變時依[回報規範](https://github.com/xk2022/codex/blob/main/REPORTING.md)向執行總管回報；本卡只維護來源與必要摘要 |
| 狀態依據日期 | 2026-10-15 新版規格；2026-10-18 工程規範提交 |
| 索引查核日期 | 2026-11-13 |
| 查核新版 main | `5ddd29d6b60a4a4464531a60a78ec802a969e0e8` |
| 候選下一里程碑 | 三個典型作業案例、MVP 與新舊接續決策可驗收 |
| 時程與授權 | 本輪僅 G1 登錄；規格決策與新版開發另按具體交辦批准，日期待排 |

## 範圍

舊 Truck 與新版 Logistic 按同一業務案的不同實作階段追蹤，不拆成兩個客戶案。舊前端與共用模組視為來源資產，不代表可直接搬用或已取得所有模板授權。

## 資訊來源

- [新版文件入口](https://github.com/xk2022/codex-xk-logistic/blob/main/docs/README.md)：明載規格草案尚未確認、尚未實作。
- [差異分析](https://github.com/xk2022/codex-xk-logistic/blob/main/docs/02-gap-analysis.md)：區分可參考業務、既有實作與缺口。
- [決策與驗收](https://github.com/xk2022/codex-xk-logistic/blob/main/docs/06-decisions-and-acceptance.md)：D01～D10 及 A01～A14。

## 下一里程碑與待確認事項

- 以進口、出口、國內三個真實作業案例確認多櫃／多段、欄位、撤改派、車司機占用與釋放。
- 明確單公司／多公司、角色資料範圍、司機手機／照片需求與第一版功能。
- 確認技術與認證、資料遷移來源、沿用／重寫界線，以及主機、網域、儲存與備份預算。
- 舊排程日期不當成已完成或新版承諾；未收斂的資料模型與業務規則先決策，再估工期。

## 相關決策與追蹤

- [產品 Issues 入口](https://github.com/xk2022/codex-xk-logistic/issues)：尚未建立本輪產品主要任務；待具體工作核准後建於產品庫，不在公司庫複製。

- [雲端交接](https://github.com/xk2022/codex-xk-logistic/blob/main/docs/07-cloud-handoff.md)。
- 本卡不複製 D01～D10 的細項任務；[跨案待辦](https://github.com/xk2022/codex/blob/main/WORKBOARD.md) 引用產品決策入口。
