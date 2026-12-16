---
id: XK-TPL-SECURITY-STAGE3-ARCH-AUDIT
kind: template
title: Stage 3 資安部必做產出：架構資安審查與敏感資料掃描報告模板
department: QA_SECURITY (SECURITY_AGENT)
stage: Stage 3（系統架構與 UI/UX 設計 — 架構安檢）
mandatory: true
status: draft
governing_docs:
  - XK-DEPT-006（QA_SECURITY.md）
  - owasp_security_audit.md（資安部技能切片）
  - SECURITY_AND_PRIVACY.md（XK-DOC-0023 Plan B）
  - XK-DEC-0009 R2（技術規格與安檢報告落點專案倉 docs/）
---

# Stage 3 架構資安稽核報告（資安部必做模板）

> **【Stage 3 必須製作（必做產出）】**
> - 本模板為 `SECURITY_AGENT` 於 Stage 3 針對系統架構設計書（`ARCHITECT`）與 UI/UX 規格書（`DESIGN`）執行架構安檢之**必須製作**標準母版。
> - **R2 檔案落點規範**：填寫完成之專案實作《Stage 3 架構資安稽核報告》，必須放置於該專案獨立程式倉的 `docs/` 目錄下（總部庫 `xplore-kaleidoscope` 僅留索引，不雙頭維護）。
> - **獨立客觀與紅線原則**：`SECURITY_AGENT` 不得審查自己參與設計之系統模組；**禁止自行批准中高風險資安例外**，凡發現中高風險漏洞或敏感資料違規入庫，必須直接判定 `FAIL` 阻擋進入開發拆卡，並升級 `GM` 與董事長裁決。

---

## 專案與審查基本資訊

- **專案名稱**：`[填入專案名稱]`
- **專案任務編號**：`XKS-YYYY-NNNN`
- **目標專案 Repo**：`xk2022/xk-<type>-<topic>`（已獲董事長確認）
- **受審檔案清單**：
  - 架構設計書：`docs/[架構規格書檔名].md`
  - UI/UX 規格書：`docs/[UIUX規格書檔名].md`
- **獨立審查人 (`Reviewer`)**：`SECURITY_AGENT`｜**審查日期**：`YYYY-MM-DD`
- **最終安檢結論**：`[PASS / FAIL（阻擋進入 DEVELOPER 拆卡，退回修正並升級 GM／董事長）]`

---

## 一、 程式碼與架構資安四項檢查清單（OWASP 基礎安檢）

| 編號 | 檢查項目 | 審查標準（依 `owasp_security_audit.md`） | 審查結果 (`PASS/FAIL/N/A`) | 審查說明與佐證 |
| :---: | :--- | :--- | :---: | :--- |
| **SEC-01** | **存取控制與認證（Broken Access Control）** | 確認 `/api/admin/**` 所有管理與敏感端點皆受 Spring Security（或本案授權框架）角色權限保護，無未授權存取（IDOR）漏洞。 | `[待填]` | `[填入架構圖／API 契約查核結果]` |
| **SEC-02** | **注入與跨站攻擊（Injection & XSS）** | 確認後端設計全面採用參數化查詢、無原生字串拼接 SQL；前端（React／Next.js／Vue 3／Angular 等）無濫用 `bypassSecurityTrustHtml` 等不安全 HTML 注入導致 DOM XSS 風險。 | `[待填]` | `[填入查詢規範與前端消毒機制查核結果]` |
| **SEC-03** | **CORS 與安全標頭** | 確認後端 CORS 僅允許指定正式網域（**禁止生產環境使用 `*`**），並於架構中明確配置 `CSP`、`X-Frame-Options` 等基本安全標頭。 | `[待填]` | `[填入網域白名單與標頭配置查核結果]` |
| **SEC-04** | **檔案上傳限制** | 若系統具備圖片／型錄／附件上傳功能，架構必須明確驗證**副檔名白名單**、**MIME Type** 與**檔案大小上限**。 | `[待填]` | `[填入上傳防呆規格，若無上傳功能標註 N/A]` |

---

## 二、 Git 倉庫敏感資料掃描（對照 `SECURITY_AND_PRIVACY.md`）

> **零容忍紅線**：若掃描發現任一違規項目，**立即判定 `FAIL`**，並要求立即撤除敏感資料且**清除 Git 歷史紀錄**。

| 掃描項目 | 零容忍規範 | 掃描結果 (`PASS / FAIL`) | 命中路徑／備註 |
| :--- | :--- | :---: | :--- |
| **Production / UAT 憑證與金鑰** | 零出現正式憑證、API Key、Private Key | `[待填]` | `[無命中 / 列出檔案與行號]` |
| **資料庫密碼與 JWT Secret** | 零出現明文 DB 密碼、連線字串密鑰、JWT Secret | `[待填]` | `[無命中 / 列出檔案與行號]` |
| **財務與稅務敏感資訊** | 零出現銀行帳號、公司統編、內部報價底價 | `[待填]` | `[無命中 / 列出檔案與行號]` |
| **客戶個資與主業隔離** | 零出現姓名以外之客戶個資（電話／地址／Email／證號）；零出現主業（華威／遠雄）資料 | `[待填]` | `[無命中 / 列出檔案與行號]` |

---

## 三、 資安稽核報告彙整（漏洞風險等級、掃描結果與修復建議）

### 3.1 敏感資料掃描總結

- **掃描範圍（Branch / Commit SHA）**：`[填入分支與最新 SHA]`
- **總體掃描結果**：`[零違規 PASS / 發現違規 FAIL（須清除 Git 歷史）]`

### 3.2 發現項目、漏洞風險等級與修復建議

| 項目編號 | 風險等級 (`Critical / High / Medium / Low`) | 對應檢查項 | 問題檔案／架構章節 | 具體風險描述 | 修復建議與責任部門 |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `SEC-F01` | `[等級]` | `SEC-01` | `[檔案或章節]` | `[描述潛在漏洞或設計缺口]` | `[具體修補建議｜ARCHITECT / DESIGN]` |

### 3.3 放行與升級紀錄

- [ ] 四項程式碼與架構資安檢查已逐一核對完成。
- [ ] Git 倉庫敏感資料掃描結果為零違規（無須清除歷史紀錄）。
- [ ] 無未解之 `Critical`、`High` 或 `Medium` 風險漏洞（若有則必須判定 `FAIL` 並升級 `GM` 與董事長裁決，嚴禁自行放行例外）。
- **Stage 3 安檢放行狀態**：`[PASS（可交 GM 彙整後進入 DEVELOPER 拆卡） / FAIL（退回修正）]`
