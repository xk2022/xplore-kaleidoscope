---
id: XK-DOC-0021
kind: document
title: 文件欄位
status: reference
---

# 文件欄位

新版 Markdown 檔首使用 YAML front matter。id 是固定識別碼，title 是繁中標題，kind 對應 document、decision、service 或 project。status 可填 reference（參考資料）、pending（待確認）或 confirmed（有依據的確認事項）。confirmed 需附 source。特定類型另填決議依據、服務代碼或實作來源，欄位見[結構與範例](../12_data/README.md)。

## M3 驗證欄位

新正式文件與 YAML 登錄須有字串版本，例如 `version: "1.0"`。沿用 `kind` 表示類型，如提供 `type`，兩者須一致。M1、M2 既有文件的版本例外以[路徑與 ID 清單](../13_automation/legacy-versions.json)核對。

`related` 引用其他文件，`decision` 引用決議，`supersedes` 僅用於決議。三者可填單一正式 ID 或 ID 清單。被取代的決議須經人工確認後標為 `superseded`，驗證工具只檢查狀態。

M4 新增選用的 tags、visibility、indexable；檢索範圍與既有文件的處理方式見[本地知識搜尋](../13_automation/knowledge/README.md)。deprecated、archived 與 superseded 文件均排除於現行知識搜尋。
