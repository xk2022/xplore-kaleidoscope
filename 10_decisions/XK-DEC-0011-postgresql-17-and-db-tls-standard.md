---
id: XK-DEC-0011
kind: decision
title: 技術公版資料庫正式鎖定 PostgreSQL 17.x 與資料庫連線 TLS／憑證安全標準
status: 已生效
version: "1.0"
source: "董事長 2026-12-12 正式核准（[t508u]，回覆 [t507s2086] 總經理建議）；2026-12-11 董事長裁示 Spring Boot 4.2.x（Java 21）後端標準；Little Me／御品園 pgJDBC 42.7.15 風險接受單（SCA-EX-001）"
recorded_at: "2026-12-12T19:30:00+08:00"
related: [XK-DEC-0002, XK-DEC-0009, XK-DOC-0045, XK-DOC-0023, XK-DOC-0046]
approved_on: "2026-12-12"
approval_evidence: "董事長 2026-12-12 核准（t508u）；[PR #72](https://github.com/xk2022/xplore-kaleidoscope/pull/72) 合併 1054f2d"
---

# XK-DEC-0011｜技術公版資料庫正式鎖定 PostgreSQL 17.x 與資料庫連線 TLS／憑證安全標準

> **狀態：已生效**｜核准日：2026-12-12｜證據：董事長 2026-12-12 核准（t508u）；[PR #72](https://github.com/xk2022/xplore-kaleidoscope/pull/72) 合併 1054f2d


董事長於 **2026-12-12（Asia/Taipei）正式核准**（`[t508u]`：「同意」）XK SYSTEM 技術公版正式鎖定 **PostgreSQL 17.x**，並同步對齊 **Spring Boot 4.2.x（Java 21）** 與資料庫連線 TLS／憑證安全規範。依 `XK-DEC-0009` R10「兩邊並記」，定案經 B 級 `doc/*` PR 寫入 `10_decisions/`。**本決議於本 PR 取得董事長核准並以標準兩親 `--merge` 實際合併 `main`、完成遠端讀回前，不視為已生效。**

- **決策日期**：2026-12-12
- **核准者**：董事長（`[t508u]`）

## 一、資料庫版本正式鎖定

| 項目 | 決議 | 說明 |
| :-- | :-- | :-- |
| **標準資料庫版本** | **PostgreSQL 17.x（正式定案，Confirmed）** | 2026-12-12 最新小版為 `17.12`；官方支援至 **2029-11-08**。原 `XK-DEC-0002` 第 5 節「PostgreSQL 17：TODO Pending」自本決議生效起改為正式定案。 |
| **小版本升級原則** | 小版本隨官方安全修補**滾動更新**（17.x 內） | 屬同一大版本之修補，升級後須重跑該專案既有測試與 SCA 掃描並留存證據。 |
| **評估路線** | **PostgreSQL 18.x**（官方支援至 2030-11-14）列為 **2027 下半年新案評估選項** | 僅為評估選項，升版須另呈董事長核准；既有專案不因此自動升級。 |
| **不採用** | **PostgreSQL 19.0** | 2026-11-19 剛發布 `.0`，生態與託管支援剛起步，不採用。 |
| **實作驗證** | 已於 Little Me（`XKS-2026-0002`）與御品園便當（`XKS-2026-0003`）以內嵌 **PostgreSQL 17.12** 完成整合測試驗證 | 作為本次由 `TODO Pending` 轉為正式定案之實作依據。 |

## 二、後端基準同步

- 後端維持 **Spring Boot 4.2.x（Java 21，OSS 支援至 2027/12/31）**，對齊 2026-12-11 董事長裁示（XS-68 已於 PR #53 寫入 `06_engineering/architecture.md`）。
- 遷移前原始檔 `doc/99_archive/04_engineering/architecture.md` 殘留之舊 `Spring Boot 3.5.14`，本次一併修正為 `Spring Boot 4.2.x（Java 21）`。

## 三、資料庫連線與憑證安全強制標準

1. **TLS 強制**：生產與測試託管資料庫連線強制啟用 `sslmode=verify-full`（驗證伺服器憑證鏈與主機名稱）。
2. **通道綁定強制**：強制 `channelBinding=require`，防止 SCRAM 認證遭中間人降級。
3. **憑證演算法限制**：DB 伺服器 TLS 憑證**限用 RSA 或 ECDSA**，**禁用 Ed25519**，以防範 `CVE-2026-53712`（GHSA-p9jg-fcr6-3mhf）相關之 SCRAM-SHA-256-PLUS 通道綁定降級風險。
4. **JDBC 驅動追蹤基準**：pgJDBC 維持最新修補版並定期執行 OSV 掃描；現行 pgJDBC `42.7.15` 內嵌 SCRAM 用戶端之 `CVE-2026-53712` HIGH 風險，依兩案已核准之 `SCA-EX-001` 風險接受單，以本節第 1～3 項為補償控制，並於釋出內嵌 SCRAM 修補版（預期 `42.7.16`）後 **14 天內升版**並重跑 SCA。
   - **後續裁示（候選，待董事長核准）**：SEC-01（pgJDBC `42.7.15` 內嵌 SCRAM 3.2，`CVE-2026-53712`）依董事長 2026-12-17 09:09（Asia/Taipei）裁示改為全公司風險接受，正文見 [QUALITY_GATES.md §8 RA-2026-001](../06_engineering/QUALITY_GATES.md#8-sec-01-全公司風險接受條文ra-2026-001)。該條文生效後，本項「兩案已核准之 `SCA-EX-001`」適用範圍擴大為全部專案（只限此 CVE），「釋出後 14 天內升版」改為「官方釋出修補版（SCRAM ≥ 3.3）後列為必升級卡」；本節第 1～3 項補償控制照常強制。原文字保留不刪。
5. **憑證與連線字串**：資料庫帳密、連線字串實值與憑證一律不入庫（`XK-DOC-0023` 方案 B），以環境變數或受控存放處提供。

## 四、落點

| 項目 | 落點 |
| :-- | :-- |
| 正式決議 | 本檔（`xplore-kaleidoscope/10_decisions/XK-DEC-0011-postgresql-17-and-db-tls-standard.md`） |
| 架構規範（SSOT） | [`06_engineering/architecture.md`](../06_engineering/architecture.md)（`XK-DOC-0045`）第 3 節 |
| 遷移前原始檔 | [`doc/99_archive/04_engineering/architecture.md`](../doc/99_archive/04_engineering/architecture.md)（同步修正舊 `Spring Boot 3.5.14`） |
| 歷史決議指引 | [`10_decisions/2026-11-20.md`](2026-11-20.md)（`XK-DEC-0002`）加註指向本決議，歷史正文不改 |
| 法典庫同步 | `company-brain-docs`：`05_DELIVERY_AND_QUALITY/ENGINEERING_STANDARDS.md`（v2.0.0 已取代原根目錄 `AGENTS.md`）與 `03_SKILLS/architecture/system_and_db_arch.md`，另以 `doc/*` PR 呈核 |

## 五、生效邊界

- 配號已核對 `10_decisions/README.md` 正式索引與全庫 Git 歷史（含所有遠端分支），既有正式決議為 `XK-DEC-0001`～`0010`，`XK-DEC-0011` 無衝突（`XK-DEC-0100`／`0101` 僅為測試程式樣本）。
- 本 PR 僅開立、不合併；後續合併一律採標準兩親 `--merge`，禁 Squash／Rebase，合併後保留分支。
- 本決議不授權任何部署、採購或正式／測試資料庫設定變更；各專案實際套用時仍依既有核准流程辦理。
