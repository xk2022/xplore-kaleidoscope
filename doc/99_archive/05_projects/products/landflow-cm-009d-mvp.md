---
id: XK-DOC-LDF-009D
kind: document
title: LandFlow MVP 範圍與研發投資
status: 已封存
version: "1.0"
---
# CM-009D｜MVP 範圍與研發投資
> **狀態：已封存**｜僅供溯源，不作現行規範。

2026-12-01。負責人要求執行 CM-009D，沿用前輪建議80h/新增現金0之內部PoC範圍；不等同正式商業開工。依 [成本](landflow-cm-009c-cost-model.md)、[市場](landflow-cm-009b-market-validation.md)、[規則](landflow-rule-engine-v1.md)、[驗收](landflow-acceptance-standard.md)。
## 任務與工時上限
| ID | 交付 | h |
|---|---|---:|
| LDF-001 | PageSpec schema、正負fixtures | 8 |
| LDF-002 | 元件與產業 registry、合成素材 | 12 |
| LDF-003 | 確定性 policy validator、錯誤報告 | 14 |
| LDF-004 | Next renderer、兩產業三風格 | 16 |
| LDF-005 | 離線 AI composer 輸入輸出與最多兩輪修復 | 8 |
| LDF-006 | build/E2E/axe/安全與驗收證據 | 12 |
| LDF-007 | 六站對照實測與結案 | 10 |
合計80h，機會成本140000 NTD。每階段記實際工時，40h檢查點、達80h停止並重新核准；不壓縮硬規則。CLI/TS/JSON Schema/Next 靜態 renderer；現有AI工具手動交換JSON，不使用付費API，不宣稱自動模型串接。只允許 SUMMARY_ONLY 及合成外部跳轉測試，不真實收件；不做登入、DB、Studio、多租戶、計費、正式發布。
## 開工與商業門檻
內部離線研究與商業MVP分開。CM-009B 尚無三家訪談、兩家共同痛點及一家書面付費意向；原商業開工門檻不得視為通過。工程開工須公司PR合併及負責人明確確認內部PoC可先行（如視為市場門檻例外，須記錄），不得建立新庫或開工於本次。付費交付優先。既有來源只作架構研究，自主新寫；未核准程式/素材禁止複製，第三方依賴需SBOM、授權、漏洞與鎖定檢查。20庫lockfile核心版本已查，完整授權仍未結案。
## 驗收
兩產業工程詢價/餐飲預留，各Modern/Heritage/Luxury，6/6最終硬規則及核心流程通過，首次>=5/6；同範圍人工對照總工時降低>=30%，含修復/測試/發布準備。實際AI生成與手寫fixture分開記錄；無實際AI證據不計首次生成KPI。G6a/G6b正式發布不適用離線PoC，僅模擬且不得標正式PASS/LIVE。未測不得PASS。記錄版本、命令、證據、工時及成本；超限縮範圍或停工。正式營運另核准。
## CI
前一提交1ab1451c222ef112add7e99a21659f51d65f0162 的 Knowledge quality run 46583924491 成功；本文件新提交須重新查核，不以舊CI合併。