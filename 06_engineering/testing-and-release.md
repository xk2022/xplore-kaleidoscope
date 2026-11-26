---
id: XK-DOC-0047
kind: document
title: 測試、交付與發布
status: reference
source: doc/04_engineering/testing-and-release.md
---

# 測試、交付與發布

文件版本 1.0 · [原始文件](../doc/04_engineering/testing-and-release.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/testing-and-release.md) · 原文待核事項見[遷移報告](../migration-report.md)

| 交付類型 | 實際執行 | 留存證據 |
| --- | --- | --- |
| 網站展示 | 以約定手機與桌面寬度檢查導覽、鍵盤焦點與主要按鈕。走一次合法輸入、錯誤輸入、返回修改。若約定僅產生摘要，核對網路請求與重新整理後的狀態。 | 測試尺寸、步驟、結果、對應 commit |
| 業務 API | 核對成功與失敗的 HTTP 狀態、code、欄位明細。聯合啟動前後端，檢查 health、瀏覽器呼叫 status、跨來源設定與失敗畫面。 | 契約測試、整合測試結果 |
| 資料與 AI | 在測試資料庫執行 Flyway。使用向量儲存的產品，載入 Spring context 並實際查詢 vector。用測試替身與合成文件做自動測試，再記錄真實模型試用結果。 | migration 版本、測試報告、問答與來源 |
| 純文件 | 檢查改名後的相對連結、附件、索引及範例格式。 | 受驗版本與檢查範圍 |

執行目標庫提供的 lint、型別檢查、測試及正式建置。分別記載通過、失敗、未配置或未執行，以及具體原因。

## 發布核對

官網第一階段使用 GitHub Pages 靜態匯出，確認專案路徑、深層網址與資產連結。Vercel 是正式上線方向，實際部署需取得環境與驗收證據；正式後端與資料庫託管仍為 TODO Pending。APP 新案依 [APP 部署規範](app-deployment-standard.md) 及 [2026-11-25 決議](../10_decisions/2026-11-25.md)：個人非商業 DEMO 採 Vercel Hobby + Render Free + Neon Free，客戶驗收另用合規環境，PRD 採 VPS + Docker Compose，實際部署待驗證。其他專案依各自發布設定。

記錄發布環境、commit、部署紀錄、網址與主要流程實測結果；容器交付時記錄映像 digest，涉及資料變更時一併記錄 migration 及相容的回復方式。[部署決議](../10_decisions/2026-11-20.md)

APP 自動化品質門檻詳見 [APP 測試規範](app-testing-standard.md)。
