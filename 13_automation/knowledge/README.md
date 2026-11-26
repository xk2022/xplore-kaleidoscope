---
id: XK-DOC-0063
kind: document
title: 本地知識搜尋與引用
version: "1.0"
status: reference
---

# 本地知識搜尋與引用

從儲存庫根目錄執行以下指令。使用 Python 3.12、PyYAML 與附 FTS5 的 SQLite。建置只寫入本機 `.xk-knowledge/`；同一提交的 GitHub Actions 也提供名為 `xk-knowledge` 的下載產物，包含 JSON 索引與 SQLite 資料庫。

```bash
python -m pip install -r 13_automation/requirements.txt
ks=13_automation/knowledge/knowledge.py
python "$ks" build
python "$ks" search 'XK 的正式品牌色票在哪裡？'
python "$ks" retrieve 'Flyway' --kind document --status reference --tag 架構 --decision XK-DEC-0002
python "$ks" lookup-document XK-SVC-0001
python "$ks" lookup-decision XK-DEC-0003
python "$ks" list-services
python "$ks" retrieve '哪些技術仍在評估？' --limit 1 | python -c 'import json,sys; print(json.dumps(json.load(sys.stdin)["results"][0]["citation"]))' | python "$ks" verify-citation -
```

搜尋列出摘要，retrieve 回傳相同排序的完整原文段落，lookup 依 ID 回傳所有段落。每筆引用包含正式 ID、儲存庫路徑、版號、狀態、SHA-256、行號範圍、原始依據與相關決議。驗證時會比對當前來源及版本；無法驗證須重新查詢。沒有相符結果時回傳空清單及「查無來源，待確認」。驗證成功回傳 0，引用不符回傳 1，資料庫或來源無法使用回傳 2。

## 資料範圍

以[來源清單](sources.json)逐檔指定路徑、ID、內容雜湊及檢索標籤。這一版只開放服務、品牌、工程與決議的十份公司文件。逐段檢查新來源、確認可公開檢索後，再更新此清單與雜湊並重建。英文與數字按詞索引，繁中以單字、雙字組合檢索。搜尋不會開啟原稿連結或呼叫外部服務。

正式文件可用 `tags` 補充標籤，`indexable: false` 停止索引。明示 visibility 的文件僅接受 public；未標示者必須已按內容雜湊列入清單。新版文件、未審內容、舊稿、個案、已封存或棄用的文件，皆不會自動進入搜尋結果。撤回來源後請重建並清理過往已下載的產物。

`reference` 表示參考資料。同一份決議可同時列出 Confirmed 與 TODO Pending，引用時必須核對該列原文及後續決議。2026-11-25 的 APP 託管決議更新了 11-20 的早期方向。查正式服務分類可用 list-services 讀取公司目錄的六列，個別服務規格另依文件 ID 查詢。

[驗收結果與 M5 建議](acceptance.md)
