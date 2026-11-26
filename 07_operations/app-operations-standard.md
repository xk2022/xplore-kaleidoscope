---
id: XK-DOC-0043
kind: document
title: APP 維運規範 v1.0
status: reference
source: doc/04_engineering/app-operations-standard.md
---

# APP 維運規範 v1.0

文件版本 1.0 · [原始文件](../doc/04_engineering/app-operations-standard.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-operations-standard.md)

以下為新案維運基準，實際服務水準、保留週期與預算由個案確認。

- 健康檢查沿用 /actuator/health；監控可用性、錯誤率、回應時間、容器資源、資料庫容量及備份結果。
- 日誌包含時間、服務、請求識別與錯誤摘要，避免記錄憑證及敏感資料。
- 正式資料庫至少每日備份，備份加密並保存於與主機不同的故障域；首次上線前執行還原演練。保留週期、RPO/RTO 依客戶需求確認。
- 發布前保留受測版本、資料備份與回復計畫；應用可切回已驗證映像。資料庫遷移須評估相容性，不以任意逆向 migration 作為預設回復方式。
- 記錄安全更新、異常處理、事故時間線及改善事項；定期檢查相依套件與存取權限。
- 交付維運手冊：系統網址、負責人、環境、版本、監控、備份還原、更新與緊急處理流程。不得在文件中存放密碼或金鑰。

[部署規範](../06_engineering/app-deployment-standard.md) · [測試規範](../06_engineering/app-testing-standard.md)
