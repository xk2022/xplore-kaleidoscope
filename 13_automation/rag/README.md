---
id: XK-DOC-0065
kind: document
version: "1.0"
title: 混合檢索與唯讀 Knowledge Agent
status: reference
---

# 混合檢索與唯讀 Knowledge Agent

從儲存庫根目錄使用 Python 3.12 與具有 FTS5 的 SQLite。建置及查詢皆在本機執行，不需要 API 金鑰。公司正式依據仍在 Git；資料庫及評估檔可從同一版本重新建立。

```bash
python -m pip install -r 13_automation/requirements.txt
rag=13_automation/rag/interface.py
python "$rag" build
python "$rag" ask 'APP 正式營運的後端怎麼部署？'
python "$rag" ask '首位使用者試用前需完成幾份文件驗收？' --kind project
python "$rag" tool lookup_service '{"code":"R03"}'
python "$rag" tool lookup_project '{"id":"XK-PRJ-0002"}'
python "$rag" tool lookup_decision '{"id":"XK-DEC-0003"}'
python "$rag" tool retrieve_document '{"id":"XK-DOC-0027"}'
python "$rag" tool search_knowledge '{"question":"brand colors","tag":"品牌","limit":5}'
python 13_automation/rag/evaluate.py
python -m unittest discover -s 13_automation/tests -v
```

`ask` 回傳原文摘錄、文件狀態、版本、路徑、具體行號與來源雜湊。引用可回到 Git 核對。證據不足時回傳 `insufficient`，要求代為核准時回覆 `read_only`。支援 kind、status、tag、decision、document 篩選。查詢歷史用語會保留來源脈絡；對 APP 後端託管的已知衝突，回傳 11-20 與 11-25 兩份依據，現行回答採較新的適用決議；展示環境的 Railway 舊方向另依 11-25 補充決議追溯。其他議題若涉及矛盾，仍需人工比對決議適用範圍。

## 索引與維護

- M5 沿用 [M4 雜湊清單](../knowledge/sources.json)，另納入[商業模式與 AI Assistant 專案](sources.json)。十二份來源都依既有 metadata、狀態、路徑及版本內容驗證。查詢不跟隨指向客戶或歷史快照的連結。
- [設定](config.json)控制 chunk_size、overlap、batch_size 與模型。切片按標題階層與區塊組合，完整表格、清單、程式碼圍欄及段落可以超過目標長度。重疊以完整區塊為單位，不跨標題。
- 預設模型 xk-bilingual-concepts 1.0 使用本地中英概念詞群和雜湊詞向量；xk-token-hash 可用於純詞彙對照。兩者支援批次、正規化與模型簽章。語意涵蓋程度取決於詞群，陌生業務領域需另做評測。
- SQLite 保存模型名稱、版本、切片鍵及衍生向量。搜尋先套用 metadata 條件，再以精確餘弦相似度與 FTS5 排名融合。沿用 M4 的中英文斷詞，M5 的 FTS5 表按新切片重建。
- 更新正式文件後，先審查可讀性，再更新來源清單的 SHA-256 並執行 build。未審內容會阻止開啟過期索引。相同模型與文字重用向量，更換模型、維度或詞群會產生新向量。建置以暫存檔完成後替換資料庫，撤回的切片和向量不會進入新檔。
- 要強制全量重建，可先將 `.xk-knowledge/rag.sqlite` 移至備份位置後再執行 build。撤回來源時，須同步處理既有下載與備份。CI 產物 xk-knowledge 包含資料庫和評估 JSON；下載後放回相同 Git 版本的 `.xk-knowledge/` 使用。

## PostgreSQL 與 pgvector 評估

目前 48 個切片可本機逐筆比對，採 SQLite 能沿用 M4 與單人離線流程。本次完成本機後端的功能驗收。pgvector 支援精確搜尋、HNSW、IVFFlat 及 SQL 篩選；本次未部署 PostgreSQL 或量測其效能。若改為多人共用服務，可先將 chunk ID、文件版本、模型簽章及向量映射至資料表，驗證權限過濾與撤回，再用相同題庫比較召回率與延遲。[pgvector 專案文件](https://github.com/pgvector/pgvector#querying)

## MCP 工具介面

[五個工具規格](tools.json)提供名稱、輸入 JSON Schema 與唯讀註記。CLI 和未來 MCP adapter 可共用 invoke。查詢每次重新核對資料範圍，以唯讀模式開啟索引；build 是獨立維護指令。lookup_service 回傳目錄資料列及引用，其餘查詢回傳切片、來源與狀態。未命中回傳空清單，未定義工具與額外參數會被拒絕。本次交付本地介面；遠端身份驗證及多租戶授權須於服務化時另行設計。

[固定題庫與驗收結果](acceptance.md)
