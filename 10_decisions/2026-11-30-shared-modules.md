---
id: XK-DEC-0008
kind: decision
title: 共用模組架構決議
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.1"
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核；2026-12-11 編號重編"
recorded_at: "2026-11-30"
related: [XK-DOC-0066, XK-DOC-0071, XK-DOC-0072, XK-DOC-0069, XK-DOC-0045]
---

# 共用模組架構決議

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

> **沿革**：原編號 `XK-DEC-0005` 與 [2026-12-06 INFRA-002 V7](2026-12-06.md) 之 `XK-DEC-0005` 撞號，2026-12-11 重編為 `XK-DEC-0008`；決議日期與內容不變。

2026-11-30 負責人核准公司級共用模組規範。沿用既有 BASE、UPMS、ADM Repository，採版本化 Library、產品獨立部署與資料隔離；領域 Common 按需建立。LeadFlow 為首個整合驗證產品。集中 SSO 暫緩。認證與實際技術版本維持既有 APP 決議；不購買資源、不重構既有產品。

## 文件對應

- 總覽：[共用技術資產與底座](../06_engineering/shared-modules.md)（`XK-DOC-0066`）
- 開發規則：[共用模組開發規範](../06_engineering/shared-module-development-standard.md)（`XK-DOC-0071`）
- 現況證據：[Repository 盤點](../06_engineering/shared-module-inventory.md)（`XK-DOC-0072`）
- 任務進度：[SM 任務卡](../06_engineering/shared-module-roadmap.md)（`XK-DOC-0069`）

## V2.0 後續修訂候選（2026-12-14）

[DEC-0013](XK-DEC-0013-shared-modules-v2.md) 僅於其B級PR正式生效後，對BASE／UPMS／ADM調整為先全面工程重整、完整八分支Library語意、庫內統一／跨庫獨立版本。歷史正文及原始核准完整保留；LeadFlow／RMP實戰門檻與未決順序、Registry條件、舊案回填、安全與法律阻擋不撤銷。DEC0012的實際合併與缺證詳 [DOC0072 Phase0](../06_engineering/shared-module-inventory.md#phase-0規範衝突與生效證據2026-12-14)，不以本次新覆核補認歷史PASS。
