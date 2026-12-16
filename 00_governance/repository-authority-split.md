---
id: XK-DOC-0070
kind: document
title: 公司文件存放分工（company-brain-docs 與 xplore-kaleidoscope）
status: confirmed
publication_status: effective
version: "1.1"
source: "董事長陳祿元 2026-12-11 指示"
effective_when: "本次v1.1補充依XK-DEC-0016精確版本核准及正式程序生效；原v1.0已生效分工保留"
related:
  - XK-DOC-0001
  - XK-DOC-0002
  - XK-DOC-0017
  - XK-DOC-0022
  - XK-DOC-0023
visibility: internal
---

# 公司文件存放分工

> **生效狀態：已生效**｜生效時間 2026-12-15 17:36（台北）。依據：董事長核准 [PR #111](https://github.com/xk2022/xplore-kaleidoscope/pull/111)（[`CHAIRMAN-APPROVED 26bbf42`](https://github.com/xk2022/xplore-kaleidoscope/pull/111#issuecomment-7730185772)），合併 commit `2ccc677`，[正式生效證據](https://github.com/xk2022/xplore-kaleidoscope/blob/4358857f2dc478a91133df38011662f675c39c15/20_memory/02_TASKS/evidence/XKS-2026-0011/publication-2026-12-15.json)，[Issue #110](https://github.com/xk2022/xplore-kaleidoscope/issues/110) 記錄總部治理 EFFECTIVE。原「候選／pending」字樣為起草時狀態，屬歷史文字。董事長 2026-12-16 裁示：已核定文件一律標示已生效並註明核定日。

> **生效日期**：2026-12-11（Asia/Taipei）｜**核准人**：董事長陳祿元
> 本文件記錄董事長 2026-12-11 指示：AI 部門團隊的派工與日常文件，以 [xk2022/company-brain-docs](https://github.com/xk2022/company-brain-docs) 為準；所有開發準則與公司規範，以 xk2022/xplore-kaleidoscope（本庫）為準。

## 1. 分工原則

1. **MODE A／GROK_BOT的AI部門派工、角色與日常協作**：以PCS及 `xk2022/company-brain-docs` 操作索引為準；MODE B／DIRECT_AI依董事長任務授權及公司正式規範，不強制Bot專屬角色、工具、派工或GATE。兩模式及行為授權詳[DOC0046 §1.3](../06_engineering/development-workflow.md#13-單帳號-pr-覆核格式xk-dec-0009-r3)。
2. **所有開發準則與公司規範**：以 `xk2022/xplore-kaleidoscope` 為準。

## 2. 各庫存放內容

| 儲存庫 | 存放內容 | 代表文件（現行） |
| :-- | :-- | :-- |
| **[xk2022/company-brain-docs](https://github.com/xk2022/company-brain-docs)** | AI 部門團隊派工路由、員工名冊與角色職責、日常作業 SOP、部門子手冊與工作範本（含合約範本樣板） | `00_CHARTER/`、`01_EXECUTIVE/GM_ROUTING_MANUAL.md`、`05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md`（工程SSOT指標）、`02_ORGANIZATION/`、`03_SKILLS/` |
| **xk2022/xplore-kaleidoscope（本庫）** | 工程準則、發布規範、定價決策、資料保護、AI 使用規範，及其他正式公司規範與決議 | [AGENTS.md](../AGENTS.md)、[任務、分支與合併](../06_engineering/development-workflow.md)、[測試、交付與發布](../06_engineering/testing-and-release.md)、[定價策略](../03_services/pricing.md)、[資料保護](security-policy.md)、[AI 使用](ai-usage-policy.md)、[決議紀錄](../10_decisions/README.md) |

## 3. 衝突時的優先順序

- 各庫衝突時，以公司權威庫內適用且已正式生效之規範及董事長權責內明確裁示判讀。須核對核准、版本、覆核、實際生效及適用範圍；不能僅因在main或標記confirmed便補認生效。GROK_BOT專屬限制不擴作DIRECT_AI通用限制。
- `company-brain-docs` 的草稿或待確認文件，不得覆寫本庫 confirmed 規範。
- 本庫內部同一議題有先後決議時，仍依[決議紀錄](../10_decisions/README.md)「後決議優先原則」判斷。
- 發現衝突無法判定時，不自行裁決，標註待確認並請示董事長。

## 4. 共通紅線（不變）

- 兩庫皆不得寫入憑證、密碼或權杖；客戶個資依[資料保護](security-policy.md)及董事長指定位置存放。銀行帳號與個人資料同樣不得寫入（此保護不變）。
- 金額（含報價金額、合約金額）與含金額之報價、合約草稿可以寫入兩庫。修訂日期 2026-12-11；修訂原因：董事長決定允許金額與含金額之報價、合約草稿進入 repo。
- 本分工只決定文件存放位置與依據來源，不改變合併、發布、部署及支出的既有核准權限。

## 5. 對應連結

- `company-brain-docs` 現行入口為 `01_EXECUTIVE/GM_ROUTING_MANUAL.md`、`05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md`；前輪brain PR32僅對後者提出共用模組引用候選，未合併。本輪主庫PR104整合全文，brain外部基線仍UNKNOWN且未推送；必要引用patch留主庫待有效基線後另案對齊，不複製正文、不改角色權限。

## 6. PCS／CB適用範圍索引補充（2026-12-15候選）

PCS及Company Brain維護MODE A／GROK_BOT的協作、角色、路由與專屬GATE；MODE B／DIRECT_AI回指本庫公司正式規範、董事長任務授權及[DEC0016](../10_decisions/2026-12-15-ai-governance-modes-and-authorization.md)。不複製DOC0046正文、不另建平行SSOT。所有模式均保留公司正式安全、工程、法律、客戶保密、資料管理及各任務更嚴格的保存限制；存放分工不是客戶資料、帳務或憑證入Git的一般授權。

各庫保存條件分別判定；PCS／CB基線UNKNOWN時只保留最小索引候選與交接，不借用HQ基線推送。HQ正式生效與相關庫索引待保存分開記錄，不把未同步誤稱已完成，也不自行新增三庫必同時合併的生效條件。原§5之brain待辦為其查核時點紀錄，不改為已解除。
