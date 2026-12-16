---
id: XK-PRJ-0003
kind: project
title: 服飾電商核心｜產品規劃
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.0"
source: "doc/99_archive/05_projects/products/fashion-commerce.md"
project_source: "https://github.com/xk2022/codex-xk-apparel-store"
visibility: internal
indexable: true
---

# 服飾電商核心｜產品規劃

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

[原始文件](../doc/99_archive/05_projects/products/fashion-commerce.md) · [遷移時版本](https://github.com) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

> **AI 狀態判讀與展示紅線**：
>
> 1. **原型非正式上線**：「衣序 SELECT」為概念互動預覽，使用測試資料與模擬交易，本機 pilot 驗證結果**嚴禁宣稱為可營運商城**。
> 2. **部署成功非全項通過**：網頁部署與基本測試通過，**不等於手機觸控或無障礙驗收已全數完成**（依 `ACCEPTANCE.md` 為準）。

## 系統定位與規劃

涵蓋商品規格、庫存、購物車、訂單、金物流與後台的電商系統規劃，細節請參照[原始產品與架構筆記](../doc/99_archive/202611%5Bdbae396%5D/doc/02_fashion%20commerce%20core/preface.md)（僅供溯源）。

## MVP 進度對照

- **商品與購物車**：已發布「衣序 SELECT」預覽與 25 項 DOM／模型測試，手機與無障礙驗收待進行。
- **庫存與交易鎖**：本機 `dev:pilot` 已驗證防超賣與 Little Me 資料庫整合，生產環境 Migration 與高併發鎖定待測。
- **訂單與後台**：訪客模擬結帳已備妥，正式 RBAC 權限保護與完整狀態機待建置。
- **金流與物流**：目前僅為流程模擬，金流回調、COD、退款與電子發票等功能待串接。

## 證據入口

- **預覽**：[衣序 SELECT 展示](https://xk2022.github.io/codex-xk-apparel-store/)
- **紀錄**：[ACCEPTANCE.md](https://github.com/xk2022/codex-xk-apparel-store/blob/177ef857d987441c7e6bb9ba8bb3b9dc3306305a/docs/ACCEPTANCE.md)
