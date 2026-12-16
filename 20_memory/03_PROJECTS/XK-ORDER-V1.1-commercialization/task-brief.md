---
id: XKS-2026-0012
kind: project
title: XK Order V1.1 商業產品化任務頁
status: 待核准
version: "1.0"
source: "董事長 2026-12-16 17:54（Asia/Taipei）交辦｜XK Order V1.1 商業產品化"
visibility: internal
---

# XK Order V1.1 商業產品化任務頁

> **狀態：待核准**【待董事長核准後執行】｜本 PR 合併前不生效。

本頁為內部商業產品化任務的薄任務頁，不是客戶案件，不適用 [XK-DEC-0010](../../../10_decisions/XK-DEC-0010-gm-intake-mandatory-sop.md) 客戶立項的 6+3 需求表；沿用 [XKS-2026-0010](../../02_TASKS/active/XKS-2026-0010.yaml)、[XKS-2026-0011](../../02_TASKS/active/XKS-2026-0011.yaml) 非客戶任務的登記方式。任務編號 `XKS-2026-0012` 為暫編，待確認。

| 欄位 | 內容 |
| :-- | :-- |
| 任務編號 | `XKS-2026-0012`（暫編） |
| 任務名稱 | XK Order V1.1 商業產品化 |
| 進件來源 | direct（董事長直達，2026-12-16 17:54 Asia/Taipei） |
| 主責 | XK SYSTEM 總經理統籌 |
| 決策與價目表 | 研究庫 [XK Order V1.1 決策與完整價目表](https://github.com/xk2022/some-AI-talking-at-offline/blob/doc/xk-order-v1.1-20261216/20261216_XK-Order-V1.1/05_XK-ORDER-V1.1-DECISION-AND-PRICE-LIST.md)（研究庫 PR #2，合併後以 main 為準） |
| 衝突核對 | 研究庫 [XK Order V1.1 衝突核對報告](https://github.com/xk2022/some-AI-talking-at-offline/blob/doc/xk-order-v1.1-20261216/20261216_XK-Order-V1.1/xk-order-v1.1-conflict-review.md) |
| 目前狀態 | `COMMERCIAL_POLICY_APPROVED_PENDING_VALIDATION` |
| 目標狀態 | `COMMERCIAL_PRODUCT_CANDIDATE_READY` |

## 產品架構（不含價格）

XK SYSTEM 母品牌 → XK Order 核心產品 → XK Order Food（餐飲版本）／XK Order Fashion（服飾零售版本）；S0～S4 共用五階商品制度。價格只保存於私有研究庫，本頁不列金額。

## 範圍

1. 保存決策與價目表至研究庫，保留歷史版本。
2. 建立正式商業產品化任務（本頁）。
3. 核對既有價格、產品命名、合約與官網衝突。
4. 盤點 FoodFlow、Little Me、Foundation 可重用能力。
5. 驗證各方案建置及維運成本，優惠後仍須符合財務門檻。
6. 完成商品功能矩陣、交付限制、維運政策及驗收規格。
7. 完成法律、授權、稅務及優惠合規審閱。
8. 提出市場驗證及既有客戶過渡計畫。
9. 形成唯一正式價目表候選，提交董事長核准。

第 4～9 項由總經理依現行路由分派對應部門，部門回報 10 行以內。

## 授權邊界

- 本次不授權對外發布價格、修改既有合約、擅自報價、部署、採購或重新開發既有產品。
- 既有客戶原約有效；新增及續約採新制度。
- 正式發布須依公司治理及董事長核准程序執行。
- 零憑證、零金鑰、零連線字串、零客戶個資（XK-DOC-0023）。
