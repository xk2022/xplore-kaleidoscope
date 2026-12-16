---
id: XK-AI-0001
kind: policy
title: AI 執行與協作最高準則
status: 已封存
version: "1.1"
source: "XK-DEC-0005"
points_to: "AGENTS.md"
---

# AI 協作與合規紅線（所有 Agent 必讀）

> **狀態：已封存**｜僅供溯源，不作現行規範。 本檔與 [AGENTS.md](AGENTS.md) 重疊，已由 AGENTS.md 取代（2026-12-16 公司文件整理，待董事長核准本 PR）。

## 1. 事實查核與狀態邊界（參考 xk-website 規範）

- **授權不等於完成**：看到「已授權合併/部署」或 `status: draft` 的文件，嚴禁對外宣稱「已上線」或「已正式發布」。
- **報價與承諾邊界**：引用 `doc/99_archive/02_services/pricing.md` 時，必須明確標註「參考/待審價格」，嚴禁替代業務人員給予最終報價或交期承諾。
- **空白資料處理**：若 `case-studies` 或服務案例清單為空，直接隱藏或跳過該區塊，**嚴禁虛構**客戶名稱、專案 slug 或網址。

## 2. 跨庫引用原則

- 撰寫官網文案或功能規格時，必須同步核對 `xk-website` 的 `README.md` 與 `AGENTS.md`，確保技術棧（Next.js 16 / Tailwind 4）與路由規範一致。
- 收到開發任務時，必須先檢查 `11_templates/codex-task.md` 的格式要求，缺漏驗收標準（Acceptance Criteria）時應主動要求補齊，不可自行腦補實作。

## 3. 工程持久化與發布

以 [現行工程規範](06_engineering/development-workflow.md) 為準；main 純文件，僅 release 分支可執行 CI/CD。安全檢查後受控保存 GitHub 並讀回，暫時工作區不得作唯一交付。既有安全及發布阻擋不解除。

既有 XK-AI-0001 為歷史識別碼；現行權威入口為 [AGENTS](AGENTS.md) 與 [AI 使用](00_governance/ai-usage-policy.md)，不重新配號。
