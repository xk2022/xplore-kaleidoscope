# IPoLa

## 基本資訊

| 欄位 | 內容 |
| --- | --- |
| 用途 | 流浪貓狗目擊、餵養與照顧紀錄協作 |
| 可證實狀態 | 後端核心 v0.1 已有實作與 H2 整合驗證文件；真實 MySQL、前端、照片上傳與正式部署未完成 |
| 負責人或團隊 | XK；具名產品與使用者驗收負責人待確認 |
| 儲存庫 | [codex-iPoLa](https://github.com/xk2022/codex-iPoLa) |
| 主要任務入口 | [後端決策、QA 與未完成項](https://github.com/xk2022/codex-iPoLa/blob/main/docs/backend-decisions.md) |
| 待辦回報入口 | 沿用上列主要任務來源；尚未指定主要任務時以[本卡待確認段](#下一里程碑與待確認事項)為暫時入口。接手及狀態改變時依[回報規範](https://github.com/xk2022/codex/blob/main/REPORTING.md)向執行總管回報；本卡只維護來源與必要摘要 |
| 狀態依據日期 | 2026-10-15 功能提交；2026-10-18 工程規範提交；QA 文件另載原驗證日期 |
| 索引查核日期 | 2026-11-13 |
| 查核 main | `261ed669f48dbd50c484ff252ac5ce61d2201847` |
| 候選下一里程碑 | 位置／內容規則定案，MySQL 可重現驗證與手機最小閉環方案 |
| 時程與授權 | 本輪僅 G1 登錄；後續驗證、開發與部署未啟動，日期待排 |

## 範圍

本案與 PET-GO 寵物媒合平台用途不同，分案追蹤。會員、動物與目擊／餵養紀錄是目前核心；活動範圍推估、自動辨識與動物合併不得當成既有成果。

## 資訊來源

- [後端 README](https://github.com/xk2022/codex-iPoLa/blob/main/backend/README.md)：API、暫定位置遮罩、圖片連結與尚未包含功能。
- [後端決策與 QA](https://github.com/xk2022/codex-iPoLa/blob/main/docs/backend-decisions.md)：原驗證與未完成項。文件記錄的測試不等於本輪重跑。

## 下一里程碑與待確認事項

- 確認訪客／登入者座標精度、照片與備註可見性、未辨識動物關聯及是否第一版需要照片。
- 驗證真實 MySQL migration、核心 API、權限、時間與中文資料；H2 通過不代替 MySQL 通過。
- 依決策安排手機登入、地圖／列表、新增紀錄與本人紀錄閉環；照片上傳、修改／刪除與公開上線條件分項驗收。

## 相關決策與追蹤

- [產品 Issues 入口](https://github.com/xk2022/codex-iPoLa/issues)：尚未建立本輪產品主要任務；待具體工作核准後建於產品庫，不在公司庫複製。

- 產品決策與驗證仍更新原 Repo；[跨案待辦](https://github.com/xk2022/codex/blob/main/WORKBOARD.md) 僅提供批准與排序入口。
