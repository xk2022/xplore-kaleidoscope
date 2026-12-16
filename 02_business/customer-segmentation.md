---
id: XK-DOC-0028
kind: document
title: 客戶分類
status: 待核准
version: "1.0"
source: "doc/99_archive/01_company/customer-segmentation.md"
visibility: internal
---

# 客戶分類

> **狀態：待核准**【待董事長核准後執行】｜尚無董事長核准證據；待董事長確認或補登核准證據。

[原始文件](../doc/99_archive/01_company/customer-segmentation.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/99_archive/01_company/%E5%AE%A2%E6%88%B6%E5%88%86%E9%A1%9E.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

> **AI 狀態提示（`status: pending`）**：本文件目前為「系統代號選型參考草案」，**尚未經公司正式決議（`confirmed`）選定最終代碼標準**。Codex 在設計資料庫 Schema、CRM 欄位或訂單狀態機時，嚴禁自行從下表擇一實作，必須先向負責人確認採用標準並記錄於 `10_decisions/`。

## 1. 銷售與 CRM 系統標準（依客戶漏斗階段）

適用於業務開發、CRM 系統的客戶狀態欄位：

- **未成立客戶（尚未簽約或成交）**：
  - `LD`（Lead）：潛在客戶（剛取得名單）。
  - `PR`（Prospect）：準客戶（有初步接觸與需求）。
  - `OP`（Opportunity）：銷售機會（已報價或進入洽談，但尚未成交）。
- **已付款客戶（正式成交並收款）**：
  - `CL`（Client / Closed-Won）：正式客戶／已成交客戶。
  - `AC`（Active Customer）：活躍／正式客戶（已完成交易並啟用服務）。

## 2. 財務與訂單系統標準（依付款狀態）

適用於會計、電商後台或訂單管理系統，直接反映金流狀態：

- **未成立客戶（未付款／訂單未生效）**：
  - `UN`（Unpaid）：未付款。
  - `PN`（Pending）：待處理／待付款（訂單已建立但未完成支付）。
  - `DR`（Draft）：草稿（報價中，尚未成立正式訂單）。
- **已付款客戶（已收款／訂單生效）**：
  - `PD`（Paid）：已付款。
  - `CM`（Completed）：已完成（款項結清且訂單成立）。

## 3. 2 碼精簡對照建議表（待決議確認）

| 系統應用情境       | 未成立客戶代號     | 已付款客戶代號 | 說明                                     |
| :----------------- | :----------------- | :------------- | :--------------------------------------- |
| 業務／CRM 客戶名單 | `PR`（Prospect）   | `CL`（Client） | 最直覺區分「準客戶」與「正式客戶」       |
| 電商／訂單管理系統 | `PN`（Pending）    | `PD`（Paid）   | 清楚區分「待付款（未成立）」與「已付款」 |
| 一般進銷存／ERP    | `NC`（Non-closed） | `PD`（Paid）   | 結合「未成交」與「已付款」的狀態         |
