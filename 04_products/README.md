---
id: XK-DOC-0006
kind: document
title: 自有產品
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:34（Asia/Taipei）逐份核准裁示，登記於總部庫文件狀態核准 PR（doc/products-ratify-20261216）"
version: "1.1"
source: "doc/99_archive/05_projects/products/README.md"
related:
  - XK-PRJ-0002
  - XK-PRJ-0003
topic_authority: true
authority_for: ["品牌／頁尾／產品命名（產品線命名）"]
---

# 自有產品

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:34（Asia/Taipei）逐份核准裁示，登記於總部庫文件狀態核准 PR（doc/products-ratify-20261216）

[原始文件](../doc/99_archive/05_projects/products/README.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/README.md)

本目錄維護探索萬象科技（XK SYSTEM）自有產品線的規劃、實作儲存庫對應與驗收狀態。

> **AI 狀態判讀與對外溝通紅線**：
>
> 1. 本表為探索萬象科技（XK SYSTEM）自有產品線之當前進度總覽。對外介紹產品或撰寫提案時，**嚴禁超越下表「可驗證階段」的實際範圍**。
> 2. **「線上預覽部署成功」或「本機 pilot 通過」均不等於正式商業營運上線**；兩項產品目前皆未開放正式商業收費或訂閱。

## 自有產品進度與子文件總覽

| 產品與目標對象                                                                                      | 文件 ID       | 可驗證階段（已具備證據）                                                                                                                                                                                             | 下一個可驗收成果（Next Gate）                                                                          | 實作儲存庫與預覽                                                                                           |
| :-------------------------------------------------------------------------------------------------- | :------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------- |
| **[XK AI Business Assistant｜首次試用](ai-assistant.md)**<br>需要依企業文件查詢資料並回查原文的團隊 | `XK-PRJ-0002` | Next.js 與 Spring Boot 前後端連線、服務停止及恢復重試已有驗收紀錄；尚未開放訂閱計費。                                                                                                                                | 完成兩份不同企業文件之問答驗收（核對數值、引文與缺少依據時回覆「待確認」），並安排首位使用者試用。     | [xk-ai-business-assistant](https://github.com/xk2022/xk-ai-business-assistant)                             |
| **[服飾電商核心｜產品規劃](fashion-commerce.md)**<br>需要品牌官網與線上選購系統的服飾品牌           | `XK-PRJ-0003` | 1. 「衣序 SELECT」互動原型已發布公開預覽（模擬商品與交易，無真實金物流）。<br>2. 本機 `dev:pilot` 已完成「現貨＋預購混單 × Little Me 資料庫整合」（同 SKU 分開入袋、交易鎖扣庫存、預購到齊整單一次運費、取消回補）。 | 收集購物流程回饋，完成實體手機觸控與完整無障礙驗收，並確認首批正式商業交易範圍（含金物流與會員認證）。 | [codex-xk-apparel-store](https://github.com/xk2022/codex-xk-apparel-store)（線上預覽網址待工程開發部提供後補回） |

## 產品線命名（董事長 2026-12-16 定案）

- 在地商家數位開店包採**同一個品牌**，依產業分為兩條產品線：**XK Order Food**（餐飲）與 **XK Order Fashion**（服飾）。
- 對外使用前須先完成商標查核；查核完成前，名稱僅供內部規劃使用。
- 董事長 2026-12-16 確認 V1.1「在地商家精品數位開店」：以 **XK Order** 為核心產品，下分 XK Order Food 與 XK Order Fashion，採 **S0～S4 共用五階商品制度**；決策與價目表保存於研究庫 [XK Order V1.1](https://github.com/xk2022/some-AI-talking-at-offline/blob/doc/xk-order-v1.1-20261216/20261216_XK-Order-V1.1/05_XK-ORDER-V1.1-DECISION-AND-PRICE-LIST.md)，本頁不列價格。

## 長期產品化候選（不代表已開發／可售）

- [公司技術資產與產業產品化戰略 V1.0](product-development-strategy.md)（XK-DOC-0078，已生效）：三階段方向、投資與 KPI；與現有產品進度分開。
- [五大產業產品線規劃](industry-product-roadmap.md)（XK-DOC-0079，已生效）：Retail／Restaurant／Logistics／Sales／Membership；不授權新庫或立即開發。

原 AI Assistant 與衣序 SELECT 的既有實證狀態保留，不因新戰略升格商業上線；正式交付參考庫與歷史原型依候選產業路線分列。

> **本輪發布前驗收狀態（2026-12-14）**：戰略Q1～Q4 A/A/A/A已核准，非最終Head合併令；PR104為主庫整合入口，吸收103有效規範／實證，能力資料唯一[DOC0080 Catalog](../06_engineering/shared-capability-catalog.md)，原103／brain32分支不改不關不合。正式QA／Security待適用隔離角色，publication仍candidate；brain純引用更新外部基線UNKNOWN為獨立待辦，不繞過正式角色或實際必要依賴。
