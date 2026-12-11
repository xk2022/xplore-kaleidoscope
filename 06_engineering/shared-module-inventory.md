---
id: XK-DOC-0072
kind: document
title: 共用模組 Repository 盤點
status: confirmed
version: "1.1"
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核；2026-12-11 編號重編與整併（SM-002）"
decision:
  - XK-DEC-0008
related:
  - XK-DOC-0066
  - XK-DOC-0071
  - XK-DOC-0069
---

# 共用模組 Repository 盤點

> **沿革**：原編號 `XK-DOC-0068` 與 [工程持久化與證據保存](engineering-persistence.md) 撞號，2026-12-11 重編為 `XK-DOC-0072`；內容不變，僅補充快照說明與連結。

本文件只記錄**現況證據**（SM-002）；底座定位與模組藍圖見 [共用技術資產與底座](shared-modules.md)（`XK-DOC-0066`），開發規則見 [共用模組開發規範](shared-module-development-standard.md)（`XK-DOC-0071`），進度見 [SM 任務卡](shared-module-roadmap.md)（`XK-DOC-0069`）。

**快照時間：2026-12-01**（SHA 為當時 main；之後異動須重新盤點，不得視為現況）。指定九庫皆有成功讀取紀錄。以下為 main 檔案樹級證據，不代表逐行審查或套件已發布。

| Repository | SHA 前八碼 | 現況 |
| --- | --- | --- |
| xplore-kaleidoscope | 01950fa5 | 公司規範 |
| xk-base | 50878ed0 | README，未見 Maven 工程 |
| xk-upms | 9a887951 | README，未見 Maven 工程 |
| xk-adm | abffd890 | README，未見 Maven 工程 |
| xk-app-logistics | 01fb1bae | UPMS SecurityConfiguration、V2 UPMS、V3 ADM migration |
| xk-app-rotaract | 4a771243 | SecurityConfig、AuthService、V3 scoped roles、V7 audit |
| xk-app-little-me | e1341ced | 產品 SecurityConfig |
| xk-app-leadflow | c673594d | main 未見 Maven 工程 |
| xk-delivery-longtong | 373b37c5 | main 未見 Maven 工程 |

三個共用庫授權已恢復；不得重建。Logistics 為抽離候選，Rotaract 為範圍授權參考；尚未確認程式碼相容性、授權、POM 依賴與安全行為。LeadFlow 未合併分支須另查。SM-002 深度盤點尚未結案；不得將檔案存在視為功能驗收。SM-003/004 前須補齊來源與依賴矩陣。
