---
id: XK-DOC-0070
kind: document
title: 公司文件存放分工（company-brain-docs 與 xplore-kaleidoscope）
status: confirmed
version: "1.0"
source: "董事長陳祿元 2026-12-11 指示"
approved_by: "董事長陳祿元"
approved_on: "2026-12-11"
effective_on: "2026-12-11"
related:
  - XK-DOC-0001
  - XK-DOC-0002
  - XK-DOC-0017
  - XK-DOC-0022
  - XK-DOC-0023
visibility: internal
---

# 公司文件存放分工

> **生效日期**：2026-12-11（Asia/Taipei）｜**核准人**：董事長陳祿元
> 本文件記錄董事長 2026-12-11 指示：AI 部門團隊的派工與日常文件，以 [xk2022/company-brain-docs](https://github.com/xk2022/company-brain-docs) 為準；所有開發準則與公司規範，以 xk2022/xplore-kaleidoscope（本庫）為準。

## 1. 分工原則

1. **AI 部門團隊的派工與日常文件**：以 `xk2022/company-brain-docs` 為準。
2. **所有開發準則與公司規範**：以 `xk2022/xplore-kaleidoscope` 為準。

## 2. 各庫存放內容

| 儲存庫 | 存放內容 | 代表文件（現行） |
| :-- | :-- | :-- |
| **[xk2022/company-brain-docs](https://github.com/xk2022/company-brain-docs)** | AI 部門團隊派工路由、員工名冊與角色職責、日常作業 SOP、部門子手冊與工作範本（含合約範本樣板） | `00_CHARTER/`、`01_EXECUTIVE/GM_ROUTING_MANUAL.md`、`05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md`（工程SSOT指標）、`02_ORGANIZATION/`、`03_SKILLS/` |
| **xk2022/xplore-kaleidoscope（本庫）** | 工程準則、發布規範、定價決策、資料保護、AI 使用規範，及其他正式公司規範與決議 | [AGENTS.md](../AGENTS.md)、[任務、分支與合併](../06_engineering/development-workflow.md)、[測試、交付與發布](../06_engineering/testing-and-release.md)、[定價策略](../03_services/pricing.md)、[資料保護](security-policy.md)、[AI 使用](ai-usage-policy.md)、[決議紀錄](../10_decisions/README.md) |

## 3. 衝突時的優先順序

- 兩庫文件內容衝突時，以 **xk2022/xplore-kaleidoscope 內 `status: confirmed` 之文件為準**。
- `company-brain-docs` 的草稿或待確認文件，不得覆寫本庫 confirmed 規範。
- 本庫內部同一議題有先後決議時，仍依[決議紀錄](../10_decisions/README.md)「後決議優先原則」判斷。
- 發現衝突無法判定時，不自行裁決，標註待確認並請示董事長。

## 4. 共通紅線（不變）

- 兩庫皆不得寫入憑證、密碼或權杖；客戶個資依[資料保護](security-policy.md)及董事長指定位置存放。銀行帳號與個人資料同樣不得寫入（此保護不變）。
- 金額（含報價金額、合約金額）與含金額之報價、合約草稿可以寫入兩庫。修訂日期 2026-12-11；修訂原因：董事長決定允許金額與含金額之報價、合約草稿進入 repo。
- 本分工只決定文件存放位置與依據來源，不改變合併、發布、部署及支出的既有核准權限。

## 5. 對應連結

- `company-brain-docs` 現行入口為 `01_EXECUTIVE/GM_ROUTING_MANUAL.md`、`05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md`；前輪brain PR32僅對後者提出共用模組引用候選，未合併。本輪主庫PR104整合全文，brain外部基線仍UNKNOWN且未推送；必要引用patch留主庫待有效基線後另案對齊，不複製正文、不改角色權限。
