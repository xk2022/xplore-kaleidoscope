# 工程共用規範

開新網站先依[Repo 命名規範](website-repository-naming.md)選擇類型。技術實作以各 Repo 的套件設定與測試為準，下列狀態依公司技術決議整理。

| 項目 | 已採用的規則 | 待確認事項 |
| --- | --- | --- |
| 架構 | 產品先採單應用、單租戶。出現跨客戶資料隔離需求時重新評估 | 租戶、帳號與認證方案 |
| API | 業務 API 使用 `/api/v1`；JSON 欄位為 code、message、data、timestamp。前端整合使用 `/api/v1/status` | 個別業務錯誤碼依專案維護 |
| 健康檢查 | 使用 Spring Boot Actuator 的 `/actuator/health` | 各環境對外開放範圍 |
| 資料庫與建置 | Maven、Flyway 與 pgvector 已選用；資料庫變更以新 migration 交付 | 各產品基準版本以依賴樹驗證 |
| 交付 | GitHub Actions；官網第一階段採 GitHub Pages 靜態輸出，正式上線方向為 Vercel | 正式後端與資料庫託管方式 |

開始實作前閱讀目標 Repo 的 README 與工作指令；完成後回報實際測試、建置結果及對應提交。完整 API 範例、版本狀態與部署決議見下列文件。

## 原始依據

[2026-11-20.md](../archive/dbae396/doc/decisions/2026-11-20.md) · [05_github-workflow_開發與版本管理規範.md](../archive/dbae396/doc/01_business-plan/week-03/05_github-workflow_%E9%96%8B%E7%99%BC%E8%88%87%E7%89%88%E6%9C%AC%E7%AE%A1%E7%90%86%E8%A6%8F%E7%AF%84.md) · [01_nextjs-architecture_前端技術架構.md](../archive/dbae396/doc/01_business-plan/week-03/01_nextjs-architecture_%E5%89%8D%E7%AB%AF%E6%8A%80%E8%A1%93%E6%9E%B6%E6%A7%8B.md) · [02_springboot-architecture_後端技術架構規劃.md](../archive/dbae396/doc/01_business-plan/week-03/02_springboot-architecture_%E5%BE%8C%E7%AB%AF%E6%8A%80%E8%A1%93%E6%9E%B6%E6%A7%8B%E8%A6%8F%E5%8A%83.md) · [03_ai-integration-architecture_整合技術架構規劃.md](../archive/dbae396/doc/01_business-plan/week-03/03_ai-integration-architecture_%E6%95%B4%E5%90%88%E6%8A%80%E8%A1%93%E6%9E%B6%E6%A7%8B%E8%A6%8F%E5%8A%83.md) · [07_domain-hosting_網域、DNS、主機與部署架構規劃.md](../archive/dbae396/doc/01_business-plan/week-02/07_domain-hosting_%E7%B6%B2%E5%9F%9F%E3%80%81DNS%E3%80%81%E4%B8%BB%E6%A9%9F%E8%88%87%E9%83%A8%E7%BD%B2%E6%9E%B6%E6%A7%8B%E8%A6%8F%E5%8A%83.md)
