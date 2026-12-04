---
id: XK-DOC-0022
kind: document
title: AI 使用
status: confirmed
version: "1.0"
source: "XK-DOC-0002 文件治理規範"
---

# AI 使用

## 1. 引用與溯源強制規範

- **必填三要素**：Codex、RAG 與所有 Agent 在引用知識庫內容時，**必須同時附上 `id`、`來源路徑` 與 `version`**（例如：`[XK-DOC-0021](00_governance/metadata-schema.md) v1.0`）。
- **版本例外處理**：若引用 M1/M2 既有文件且無 `version` 欄位，須先核對 [路徑與 ID 清單](../13_automation/legacy-versions.json) 並標註 `legacy`。

## 2. 檢索與狀態過濾紅線

- **排除清單**：嚴禁將 `status` 為 `deprecated`、`archived` 或 `superseded` 的文件作為現行規範或對外回覆依據。
- **待確認事項（Pending）處理**：遇到 `status: pending` 或缺少 `source` 依據的內容，AI **必須明確回覆「待確認」**，嚴禁自行推論或補全。

## 3. 生成內容與權限邊界

- **草稿不可越權**：AI 產生的任何文件或修改提案（包含決議草稿），預設 `status` 僅能設為 `pending`，**絕不構成人工決議（`confirmed`）**。
- **單一正式來源（SSOT）**：修改或新增內容前，必須先檢查 `related` 與 `decision` 關聯，確保不與現行 `confirmed` 決議衝突。
