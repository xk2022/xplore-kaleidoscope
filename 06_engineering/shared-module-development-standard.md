---
id: "XK-DOC-0067"
kind: "document"
title: "共用模組開發規範"
status: "confirmed"
source: "2026-11-30 專案負責人核准共用模組規範；2026-12-01 查核"
version: "1.0"
---

# 共用模組開發規範

本規範補充 [APP 開發](app-development-standard.md)、[架構](architecture.md)、[API 與資料](api-and-data.md)、[測試與發布](testing-and-release.md)，不取代既有決議。

## 責任與依賴
XK-BASE 提供通用型別、錯誤、工具；UPMS 提供身份與權限；ADM 提供參數及字典；TOM、FMS 依領域需求評估。產品保有業務角色、資料範圍及流程。禁止共用模組反向依賴產品、循環依賴及複製已發布套件。
領域 common 僅在跨子模組有實際需求時建立，限純 Java 型別、常數、例外及值物件；不得含 Spring Bean、JPA 或業務流程。不另設 XK-COMMON。

## 工程結構
沿用公司首層結構 frontend、backend、infrastructure、docs。後端採 Maven Multi-Module，按需求建立 common、contract、core、persistence、spring-boot-starter、test-support、bom、server。Contract 為公開介面；Core 不依賴 Persistence；Starter 組裝實作。Server 與 SSO 暫緩。禁止空模組。技術版本沿用架構規範，實際版本須驗證；認證不預設 JWT。

## 發布與整合
採 SemVer、不可變正式套件、固定版本及必要 BOM。GitHub Packages 為候選，須先驗證權限、額度與成本；不得購買付費資源。正式環境禁止 SNAPSHOT 或動態版本。PR 必須通過單元、整合、架構、相容性、安全與遷移測試；RC 先由 LeadFlow 驗證，再發布正式版。維護 CHANGELOG、整合指南、配置及相容矩陣。前端共用套件依需求建立，品牌與 API URL 不硬編碼。

## 資料與安全
產品獨立部署、資料隔離、單租戶優先。Migration 由模組提供設計、產品統籌唯一執行來源及版本順序；驗證升級與備份復原。後端強制授權、最小權限、預設拒絕；密碼安全雜湊、憑證不得入庫，稽核不得洩漏敏感資料。若採 Token，驗證簽章、期限、issuer、audience。前端權限不取代後端。展示只用合成資料。既有正式交付不因本規範強制重構。

參見 [盤點](shared-module-inventory.md) 與 [任務卡](shared-module-roadmap.md)。
