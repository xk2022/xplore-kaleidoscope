---
id: XK-DOC-0062
kind: document
version: "1.0"
title: XK-KS-M3 品質報告
status: reference
---

# XK-KS-M3 品質報告

驗收基準為 M2 合併後、加入 M3 任務的 `69b3df52`。正式文件與登錄接受文件欄位、全庫唯一 ID、Schema、連結、引用及索引一致性六項檢查。提交前六項通過，11 項正反向測試通過，尚未通過的正式文件為 0 份。每次提交的 CI 結果見 [Knowledge quality](https://github.com/xk2022/xplore-kaleidoscope/actions/workflows/knowledge-quality.yml)。

## 適用範圍與例外

| 對象 | 檢查方式 |
| --- | --- |
| 正式 Markdown 與 YAML | 庫根與新版目錄的 Markdown、YAML 都納入。README、AGENTS、CHANGELOG 同樣驗證。YAML 清單逐筆列出項次。 |
| 既有版本欄位 | [68 筆既有路徑與 ID](legacy-versions.json)僅豁免缺少 metadata 版本。若有版本值即驗證，新增或改名的文件應填入版本。M2 遷移副本可從正文回查版號。 |
| 原稿與歷史快照 | `doc/` 維持 M2 基線。英文檔名整理後，庫內路徑及錨點亦涵蓋原稿與快照；metadata 仍依 M2 基線處理。 |
| 範例與平台設定 | `12_data/examples/` 依類型驗證 Schema，示例 ID 不登錄。隱藏目錄中的 Git／GitHub 設定不屬於知識文件。 |
| 外部與特殊連結 | 外部網址、程式碼範例略過。Markdown 目標驗證標題及 HTML 錨點；其他檔案只驗證路徑。 |
| 產生的 JSON | 四份索引含 generated 標記。CI 逐份比對正式 metadata，異動人工維護的資料須另行審閱。 |

## M4 建議

先讓 AI 以唯讀方式依正式 ID 查詢索引，回答時附文件路徑與版本。用已知答案、待確認決議、缺少來源三種案例驗收，並保留人工核准決議的流程。
