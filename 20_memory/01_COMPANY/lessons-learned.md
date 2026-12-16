# XKSYSTEM 跨專案經驗沉澱與缺陷根因復盤庫 (lessons-learned.md)

* **維護者**：策衡 Marcus｜XK SYSTEM 總經理（於專案結案或觸發 `REWORK` / `FAILED` 熔斷時更新）
* **用途**：將實戰踩坑經驗轉化為組織記憶，作為日後起草 PR 優化 `company-brain-docs/03_SKILLS/` 之依據。

---

## 經驗紀錄總表 (Lessons Learned Log)

| 編號 | 日期 | 關聯專案/工單 | 問題／經驗類別 | 根因分析與最佳實踐摘要 | 是否已轉化為法典 PR |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `LL-2026-001` | 2026-12-11 | `ARCH-V2` | 雙庫治理與 Token 節約 | 靜態法典與動態記憶混放易造成 Context 膨脹與命名衝突；將規則收斂至 `company-brain-docs` 並按需載入微技能切片，可大幅降低單次任務算力消耗。 | 已納入 v2.0.0 |
| `LL-2026-002` | 2026-12-11 | `XKS-2026-0001`（永盛精密） | 開發派工流程與目錄規範疏漏 | Stage 3B 派工時總經理直接撰寫派工單交 Codex 執行，未先經工程開發部 `DEVELOPER_AGENT` 接收規範與交底，且倉庫 `AGENTS.md`、`stage3-codex-handoff.md` 與派工指令 `request.md` 均漏寫 `XK-DOC-0048` 八項固定首層目錄（`.github/workflows/`、`backend/`、`infrastructure/`、`tests/e2e/` 缺漏 `.gitkeep`），導致 PR #1（`1cbda99`）首層結構不完整。根因在派工關卡缺漏，非 Codex 違規。改善：立訂 `DEC-2026-1211-01`，強制 Stage 3+ 必經 `DEVELOPER_AGENT` 交底並更新 `XK-DOC-0056` v1.5，同時列為 `XKS-2026-0001` Stage 3C 獨立 QA 必修正項。 | 已更新 `XK-DOC-0056` v1.5 與 `DEC-2026-1211-01` |
