# 扶青平台／扶青萬花筒

## 基本資訊

| 欄位 | 內容 |
| --- | --- |
| 用途 | 社籍、活動、商家、優惠與社群協作 |
| 可證實狀態 | 已有前後端成果並整合 main；後續規則需求確認、真實串接與使用者驗收仍有待辦 |
| 負責人或團隊 | XK；具名產品與使用者驗收負責人待確認 |
| 儲存庫 | [codex-xk-rotaract](https://github.com/xk2022/codex-xk-rotaract) |
| 主要任務入口 | [需求總表](https://github.com/xk2022/codex-xk-rotaract/blob/main/docs/REQUIREMENTS_MASTER.md)、[工程待辦](https://github.com/xk2022/codex-xk-rotaract/blob/main/docs/ENGINEERING_BACKLOG.md) |
| 待辦回報入口 | 沿用上列主要任務來源；尚未指定主要任務時以[本卡待確認段](#下一里程碑與待確認事項)為暫時入口。接手及狀態改變時依[回報規範](https://github.com/xk2022/codex/blob/main/REPORTING.md)向執行總管回報；本卡只維護來源與必要摘要 |
| 狀態依據日期 | 2026-10-20 需求總表；2026-10-21 整併紀錄（Asia/Taipei） |
| 索引查核日期 | 2026-11-13 |
| 查核 main | `b3b34539edc3ddf18a813b6cd950ec4d5caa4604` |
| 候選下一里程碑 | 02 規則需求確認與剩餘風險證據清單可供批准 |
| 時程與授權 | 本輪僅 G1 登錄；後續新增串接、正式設定與 UAT 安排未因本卡而啟動，日期待排 |

## 範圍

舊扶青職業網與目前平台按同一產品演進追蹤，不將舊 Repo 額外算作另一客戶案。需求、30 個工作包與待決內容保留原產品總表；此卡只提供跨案入口。

## 資訊來源

- [需求總表](https://github.com/xk2022/codex-xk-rotaract/blob/main/docs/REQUIREMENTS_MASTER.md)：2026-10-20 確認版，保留 10 項業務與 9 項工程待確認／追蹤。
- [整併紀錄](https://github.com/xk2022/codex-xk-rotaract/blob/main/docs/BRANCH_INTEGRATION_2026_10_21.md)：來源分支已整合；舊總表的「待合併」快照不得直接視為當前狀態。文件中的本地掃描限制與遠端 CI 結果要分開核對。
- [安全修補紀錄](https://github.com/xk2022/codex-xk-rotaract/blob/main/docs/BACKEND_SECURITY_REMEDIATION.md)：已完成的 pgJDBC 修補不重複排入新任務，剩餘風險以有效報告為準。

## 下一里程碑與待確認事項

- 先提出規則決策包、實際剩餘風險與所需外部資料；正式環境、帳務、品牌、管理者與 UAT 人選依原產品待決項確認。
- 新增畫面先不串接的原界線仍需依具體批准變更；不因已有 API 或展示頁就宣稱全站整合與正式上線完成。
- 收藏持久化、年度模型及模組串接依產品工作包相依安排，不在公司索引另建重複任務。

## 相關決策與追蹤

- [產品 Issues 入口](https://github.com/xk2022/codex-xk-rotaract/issues)：尚未建立本輪產品主要任務；待具體工作核准後建於產品庫，不在公司庫複製。

- [串接與驗收順序](https://github.com/xk2022/codex-xk-rotaract/blob/main/docs/2027/43-api-handoff-and-integration-plan.md)、[UAT 登錄](https://github.com/xk2022/codex-xk-rotaract/blob/main/docs/2027/44-feedback-and-change-register.md)。
- [跨案待辦](https://github.com/xk2022/codex/blob/main/WORKBOARD.md) 僅引用此卡與產品工作包。
