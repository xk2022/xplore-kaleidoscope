---
id: XK-DOC-0023
kind: document
title: 資料保護
status: confirmed
version: "1.0"
source: "XK-DOC-0002 文件治理規範"
related:
  - XK-DOC-0017
---

# 資料保護

本規範定義知識庫內容之資訊安全邊界、提交前檢查標準與憑證外洩應變程序。所有維護者與 AI Agent 必須嚴格遵守。

## 1. 提交前 Diff 強制檢查清單（Commit Gate）

每次執行 `git commit` 或提交 PR 前，必須檢查 `git diff` 內容，**嚴禁包含以下四類敏感資訊**：

1. **憑證與金鑰**：API Keys、Access Tokens、Private Keys（`.pem` / `.key`）、Webhook URLs、OAuth Secrets。
2. **帳號與密碼**：資料庫連線字串、測試環境或後台管理帳號與明文密碼。
3. **真實客戶資料**：未經正式對外公開授權（非 `confirmed` 公開案例）的客戶公司名稱、聯絡人姓名、電話、Email、報價單底價、專屬合約條款及個案庫專案細節。
4. **未授權附件與檔案**：無版權授權之商業圖庫原檔、第三方付費字型安裝檔、內部私有二進位執行檔。

## 2. 範例與合成資料規範（Synthetic Data）

撰寫技術文件、報價範本、測試腳本或 AI Prompt 範例時，**一律使用標準合成資料**，嚴禁使用真實人員或客戶資訊：

- **範例網域**：統一使用 RFC 保留網域（如 `example.com`、`example.org`、`client-demo.test`）。
- **範例聯絡資訊**：使用無效虛擬格式（如 `contact@example.com`、`02-0000-0000`、`王小明`）。
- **範例金鑰與 Token**：使用明確佔位符（如 `YOUR_API_KEY_HERE`、`sk-mock-xxxxxxxxxxxx`）。

## 3. 憑證外洩緊急應變程序（Incident Response）

一旦在歷史紀錄、暫存區或文件內容中發現疑似已外洩的真實憑證或機密資料，**必須嚴格依序執行以下步驟，嚴禁僅直接刪除文字了事**：

1. **立即停止並通報**：停止後續提交，第一時間通知系統管理者（Owner）。
2. **優先撤銷與輪替**：由管理者在對應服務平台**撤銷（Revoke）舊憑證並重新生成（Rotate）新憑證**，確保安全缺口已關閉。
3. **清理與更新文件**：確認舊憑證完全失效後，再清理知識庫檔案（必要時進行 Git 歷史紀錄清除），並以佔位符替換。
