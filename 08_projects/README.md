---
id: XK-DOC-0010
kind: document
title: 專案總覽與索引
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.1"
source: "doc/99_archive/05_projects/README.md"
related:
  - XK-PRJ-0001
  - XK-PRJ-0002
  - XK-PRJ-0003
  - XK-DOC-0051
  - XK-DOC-0052
---

# 專案總覽與索引

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

[原始文件](../doc/99_archive/05_projects/README.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/README.md)

本目錄維護探索萬象科技（XK SYSTEM）之官網專案、技術展示案例與自主設計作品之定位、狀態及驗收證據入口。

> **AI 專案狀態判讀與對外溝通紅線**：
>
> 1. 本庫僅記錄專案定位、範圍、里程碑與公開驗證摘要；**精確程式碼版本、CI 狀態與未關閉之驗收缺口，一律以各實作 Repo 的 `README.md` 與 `ACCEPTANCE.md` 為準**。
> 2. **自主提案及畫面預覽不代表已受客戶委託或正式商業營運上線**，AI 向潛在客戶介紹作品時必須誠實標示作品性質（自主展示／概念提案／技術實驗），且展示前須先說明模擬表單邊界。

## 專案與子文件進度總表（截至 2026-12）

| 專案與類別                                                | 文件 ID       | 目前可核對的成果（已具備證據）                                                                                                                                                                                             | 下一個驗收重點                                                                                   |
| :-------------------------------------------------------- | :------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------- |
| **[XK 公司官網](official-website/overview.md)**           | `XK-PRJ-0001` | [xk-website](https://github.com/xk2022/xk-website) 已部署 `www.xplorekaleidoscope.com`（55 公開 URL、三風格 Design Collection、Modern 五服務子頁與 Showcase 分流）；目前維持 `noindex` 且尚有 DC-007／R01 效能與讀屏缺口。 | 關閉 Quotation TBT 效能缺口、補齊真人讀屏紀錄，並完成公開索引與法律條款核准。                    |
| **[作品集與展示證據](case-studies/overview.md)**          | `XK-DOC-0051` | 定義三類核心技術案例規格；Java 企業系統案例（`扶青萬花筒 v2.0`）已於 Showcase Hub 提供離線互動展示與 CSP 安全隔離驗證。                                                                                                    | 持續對照每項展示功能與實作版本，並補齊 AI 智慧應用展示案例（目前 Showcase AI 區為 0 件籌備中）。 |
| **[一頁式作品展示對照表](case-studies/landing-pages.md)** | `XK-DOC-0052` | 中央平台 [xk-website-showcase](https://github.com) 已發布 **23 件展示作品**（12 LP、4 BRAND、1 CORP、1 SHOP、5 APP），採 SHA-256 靜態快照與公開庫雙軌驗證。                                                                | 提案前確認對應展示網址、是否為概念提案／模擬表單，並逐案核對手機操作體驗。                       |
| **[自有產品](../04_products/README.md)**                  | `XK-DOC-0006` | `AI Business Assistant`（`XK-PRJ-0002`）已驗證前後端連線與重試；`服飾電商核心`（`XK-PRJ-0003`）已發布「衣序 SELECT」原型並完成本機混單 pilot。                                                                             | 分別完成兩份文件問答驗收與實體手機／金物流商業範圍確認。                                         |
