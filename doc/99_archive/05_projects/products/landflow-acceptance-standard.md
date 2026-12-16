# LandFlow Acceptance Standard V1.0（In Review）
> **狀態：已封存**｜僅供溯源，不作現行規範。

每次生成固定 PageSpec、policy、registry、renderer、依賴 lock、source SHA、artifact digest、環境；報告記命令、版本、日期、實際結果、失敗證據。任何硬規則未測/失敗/錯誤均禁止發布。自動檢查不代替人工審核。
| Gate | 驗收 |
|---|---|
| G0 | JSON schema、語義、未知元件、版本、惡意輸入、跨站資產負例 |
| G1 | npm ci、lint、typecheck、unit、static build、根/子路徑、資產/連結 |
| G2 | Playwright 320/390/768/1280、200% zoom、鍵盤、焦點、reduced motion、無主要操作遮擋 |
| G3 | 合法/非法表單、草稿保留、摘要失效、剪貼簿拒絕、外部跳轉；無真實收件假成功 |
| G4 | axe 無未處置違規、人工對比/閱讀順序/觸控、素材及事實審核 |
| G5 | 安全掃描、秘密、CSP相容、環境SEO、核准footer、禁止未核准網路 |
| G6 | 人工核准精確digest、隔離發布、線上smoke、失敗回滾 |
PoC：合成工程詢價/餐飲預留各3風格，6站同renderer；最終6/6、首次至少5/6、核心流程100%、總工時降低30%為目標非結果。測惡意URL、未知元件、假收件、缺素材、破版、舊policy、跨站asset、validator crash、超重試/預算、digest變動、發布失敗。記錄人工對照基線及總工時/費用。未執行 PoC、CI 或瀏覽器測試。
## V2 審查修正
G6a 為發布前核准固定digest；G6b 為發布後 smoke，未通過不得標 LIVE，回滾或停用。見 [規格審查](landflow-dedup-and-spec-review.md)。
