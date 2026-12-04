---
id: XK-DOC-0050
kind: document
title: XK 專案總覽
status: confirmed
version: "1.1"
source: "doc/05_projects/README.md"
related:
  - XK-PRJ-0001
  - XK-PRJ-0002
  - XK-PRJ-0003
visibility: internal
indexable: true
---

# XK 專案總覽

[原始文件](../doc/05_projects/README.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/README.md)

> **AI 專案狀態判讀紅線**：
>
> - 本庫僅記錄專案定位、範圍、里程碑與公開驗證摘要；**精確程式碼版本、CI 狀態與未關閉之驗收缺口，一律以各實作 Repo 的 `README.md` 與 `ACCEPTANCE.md` 為準**。
> - **自主提案及畫面預覽不代表已受客戶委託或正式商業營運上線**，AI 向潛在客戶介紹作品時必須誠實標示作品性質（自主展示／概念提案／技術實驗）。

| 專案與類別                                                  | 文件 ID       | 目前可核對的成果（截至 2026-12）                                                                                                                                                                                           | 下一個驗收重點                                                                                   |
| :---------------------------------------------------------- | :------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------- |
| [公司官網](official-website/overview.md)                    | `XK-PRJ-0001` | [xk-website](https://github.com/xk2022/xk-website) 已部署 `www.xplorekaleidoscope.com`（55 公開 URL、三風格 Design Collection、Modern 五服務子頁與 Showcase 分流）；目前維持 `noindex` 且尚有 DC-007／R01 效能與讀屏缺口。 | 關閉 Quotation TBT 效能缺口、補齊真人讀屏紀錄，並完成公開索引與法律條款核准。                    |
| [技術案例](case-studies/overview.md)                        | `XK-DOC-0051` | 定義三類核心技術案例規格；Java 企業系統案例（`扶青萬花筒 v2.0`）已於 Showcase Hub 提供離線互動展示與 CSP 安全隔離驗證。                                                                                                    | 持續對照每項展示功能與實作版本，並補齊 AI 智慧應用展示案例（目前 Showcase AI 區為 0 件籌備中）。 |
| [作品集展示中心（Showcase）](case-studies/landing-pages.md) | `XK-DOC-0052` | 中央平台 [xk-website-showcase](https://github.com) 已發布 **23 件展示作品**（12 LP、4 BRAND、1 CORP、1 SHOP、5 APP），採 SHA-256 靜態快照與公開庫雙軌驗證。                                                                | 提案前確認對應展示網址、是否為概念提案／模擬表單，並逐案核對手機操作體驗。                       |
| [自有產品](products/overview.md)                            | `XK-DOC-0053` | `AI Business Assistant`（`XK-PRJ-0002`）已驗證前後端連線與重試；`服飾電商核心`（`XK-PRJ-0003`）已發布「衣序 SELECT」原型並完成本機混單 pilot。                                                                             | 分別完成兩份文件問答驗收與實體手機／金物流商業範圍確認。                                         |
