---
id: XK-DOC-0047
kind: document
title: 測試、交付與發布
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:11（Asia/Taipei）逐份核准裁示，登記於總部庫文件狀態核准 PR（doc/status-ratify-20261216）"
version: "1.6"
source: "CMD-2026-ENG-FASTTRACK-V3; XK-DEC-0007 INFRA-002 V9; XK-DEC-0006; XK-DEC-0005; doc/99_archive/04_engineering/testing-and-release.md"
decision:
  - XK-DEC-0002
  - XK-DEC-0003
  - XK-DEC-0005
  - XK-DEC-0006
  - XK-DEC-0007
related:
  - XK-DOC-0033
  - XK-DOC-0041
  - XK-DOC-0044
  - XK-DOC-0046
  - XK-DOC-0068
visibility: internal
indexable: true
topic_authority: true
authority_for: ["交付與驗收", "品牌／頁尾／產品命名（頁尾）"]
---

# 測試、交付與發布

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:11（Asia/Taipei）逐份核准裁示，登記於總部庫文件狀態核准 PR（doc/status-ratify-20261216）

> V9 已依 [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43) 於 2026-12-08 14:42:39（Asia/Taipei）正式合併生效。 精確取代範圍見 [XK-DEC-0007](../10_decisions/2026-12-08-infra-002-v9.md)。

[原始文件](../doc/99_archive/04_engineering/testing-and-release.md) · [遷移時版本](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/testing-and-release.md) · 原文待核事項見[遷移報告](../99_archive/migration-report.md)

> **AI 測試、署名與發布最高紅線**：
>
> 1. **測試狀態誠實原則**：執行目標庫提供的 lint、型別檢查、測試及正式建置後，**必須分別記載「通過、失敗、未配置或未執行」及具體原因**，嚴禁將未執行或受環境限制的項目標記為通過。
> 2. **展示版與正式版標籤嚴格隔離**：作品集專用的「`XK SYSTEM 作品集展示`」、「`自主展示專案`」、「`R01／W01`」及「`返回 Showcase`」入口**僅允許出現在展示版（Showcase／Demo）**；客戶正式版（Production）上線前必須核對實際建置產物，嚴禁殘留任何展示標記。
> 3. **頁尾品牌署名（董事長 2026-12-13 定案，2026-12-16 確認連結）**：XK SYSTEM 交付的每一套系統，頁尾都必須顯示「`Website design by XK SYSTEM`」，並一律連至 `https://www.xplorekaleidoscope.com/`；列為品保與資安部 GATE 2 必查項。詳見第 2 節。

---

## 1. 四大交付類型之實測與證據留存標準

下表實測義務完整適用；證據依 [XK-DOC-0068 v1.3](engineering-persistence.md) 保存足以支持結論的必要結果、失敗與重測、版本及驗收摘要。原始輸出、測試報告與操作畫面依驗收、診斷或額外保全需要留存，不要求永久保存全部歷史 CI Artifact，也不強制日常 Mirror、Bundle、ZIP 或 Google Drive 雙重備份；必要摘要不得僅依賴即將到期的 Artifact URL。原失敗、未執行與不可證實項目須如實記錄，不以保存簡化補認通過。

| 交付類型      | 必須執行的實測動作                                                                                                                                                               | 強制留存證據（Evidence）                                        |
| :------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------- |
| **網站展示**  | 以約定的手機與桌面寬度檢查導覽、鍵盤焦點與主要按鈕；完整操作一次合法輸入、錯誤輸入與返回修改。若約定僅產生摘要（無後端收件），須核對無異常網路請求及重新整理後的記憶體清空狀態。 | 實測視窗尺寸、操作步驟、實際結果、對應 `commit SHA`。           |
| **業務 API**  | 核對成功與失敗的 HTTP 狀態碼、業務 `code` 與欄位錯誤明細；聯合啟動前後端，檢查 `/actuator/health`、瀏覽器呼叫 `/api/v1/status`、CORS 跨來源設定與前端失敗提示畫面。              | API 契約測試紀錄、前後端整合測試結果。                          |
| **資料與 AI** | 在獨立測試資料庫執行 Flyway 遷移；使用向量儲存的產品須實際載入 Spring Context 並查詢 `pgvector`；先用測試替身與合成文件跑自動測試，再記錄真實模型試用結果。                      | Flyway Migration 版本號、測試報告、真實問答題目與來源引文紀錄。 |
| **純文件** | 公司及純文件庫依 XK-DEC-0005、XK-DEC-0006 及生效後的 V9 XK-DEC-0007 驗收規範衝突、獨立覆核及 GitHub 保存／讀回；其他格式、連結與索引問題使用時修正，不要求全庫自動化或遠端 CI。其他文件任務依實際授權範圍檢查必要項目。 | 固定受驗版本、實際檢查範圍及結果、遠端 SHA／Tree 讀回；不得將未執行項目填為通過。 |

## 2. 正式客戶網站頁尾與署名規範

XK SYSTEM 交付的**每一套系統**（含客戶網站、電商、管理後台與既有專案補齊）頁尾都必須加上品牌署名。正式客戶網站的頁尾必須**優先呈現客戶品牌與訪客需要的資訊**，最底部再放置共用署名列。依訪客在頁面底部需要完成的動作選擇下表款式（**第 ②～④ 款皆沿用第 ① 款共用底列，每頁僅顯示一次署名**）：

| 款式           | 適用情境                                          | 頁尾內容結構（由上而下）                                                     |
| :------------- | :------------------------------------------------ | :--------------------------------------------------------------------------- |
| **① 極簡署名** | 活動 Landing Page，或聯絡資訊已完整出現在上方區塊 | 客戶品牌名稱 ＋ **共用底列**。                                               |
| **② 門市聯絡** | 餐飲、零售、在地實體服務                          | 店名、營業時間、地址、「開啟地圖」與 LINE 等門市聯絡入口 ＋ **共用底列**。   |
| **③ 品牌落款** | 重視視覺識別的品牌官方網站                        | 客戶品牌 Logo、一句品牌標語、社群與品牌故事或聯絡連結 ＋ **共用底列**。      |
| **④ 企業導覽** | 製造業、工程及 B2B 企業官網                       | 公司全名、產品服務／合作案例／業務詢價導覽、業務信箱或電話 ＋ **共用底列**。 |

### 共用底列排版與連結規則

- **標準文字格式**：「`© 年份 客戶品牌或公司名稱`」及「`Website design by XK SYSTEM`」（董事長 2026-12-13 定案文字，2026-12-16 再次確認；例如：三月手工湯包採第 ② 款門市聯絡型時，地圖與 LINE 按鈕放在署名上方，方便訪客直接導航或詢問）。
- **響應式排版**：桌面版可將版權聲明與建置署名左右並排；手機版須讓「Website design by XK SYSTEM」獨立換行顯示。
- **視覺融合度**：沿用客戶頁尾配色，署名字級必須小於客戶品牌名稱，同時保持文字清晰對比與連結可辨識度。
- **連結規則（董事長 2026-12-16 定案）**：「`Website design by XK SYSTEM`」一律連往 [XK SYSTEM 官網](https://www.xplorekaleidoscope.com/)，不再以客戶同意為條件。
- **品保必查**：頁尾署名文字與連結列為品保與資安部 GATE 2 必查項；缺漏或文字、連結不符即不得通過 GATE 2。

## 3. 環境發布核對與紀錄要求

**[T1 快速通道](development-workflow.md#t1-快速通道)（`CMD-2026-ENG-FASTTRACK-V3`，已生效）**

依序核對下列項目，任一項未通過即停止晉升。

- [ ] `dev` 自動化檢查確認核心流程正常、RWD 無破版、無 API Key 外洩。
- [ ] `release/uat` 推送後已自動部署至獨立預覽測試網址（UAT URL）。客戶僅在該網址操作與驗收，嚴禁在正式環境測試。
- [ ] 客戶已完成驗收並簽署驗收單，已確認 20% 尾款付清。待發布版本與驗收版本一致。
- [ ] 總經理或董事長以 `--merge` 將 `release/uat` 合併至 `release/prod`，確認正式網域上線且運作穩定後，才將基準版本與核心文件同步至 `main`。

**各類環境的發布要求**

- **自有官網（`xk-website`）**：第一階段使用 GitHub Pages 靜態匯出，發布前確認專案路徑、深層網址重整（Reload）與靜態資產連結；Vercel 為正式上線方向，實際部署須取得環境與驗收證據；正式後端與資料庫託管目前仍為 **`TODO Pending`**。
- **APP 新案（`xk-app-*`）**：依 [APP 部署規範](app-deployment-standard.md)（`XK-DOC-0041`）及 [2026-11-25 決議](../10_decisions/2026-11-25.md) 執行（`DEMO` 採 Vercel Hobby + Render Free + Neon Free 非商業技術驗證；客戶驗收 `UAT` 另用合規商業環境；`PROD` 採 VPS + Docker Compose，實際部署待首案驗證）。
- **發布完成留存項目**：每次發布必須完整記錄**發布環境、精確 `commit SHA`、實際部署執行紀錄（採用 CI/CD 時附 Run URL）、公開或測試網址與主要流程實測結果**；容器交付須記錄映像 `digest`，涉及資料庫變更須一併記錄 Flyway `migration` 版本及相容的 Rollback 回復方式。
- **必要產物與營運備份**：不可重建交付物、合約要求、重大遷移及必要營運備份依 XK-DOC-0068 額外保全；發布所需已驗收映像必須實際可取回，正式資料庫備份與還原演練依 [APP 維運規範](../07_operations/app-operations-standard.md) 執行。僅有原始碼、Commit 或 Tag，不能代替實際映像、資料庫備份或還原／回滾實測。
- **保存與發布分別判定**：GitHub 受控保存與遠端讀回完成，只代表對應工程成果已持久保存；不等於 CI、客戶 UAT 或發布通過。可選歷史封存未完成不得單獨阻擋一般工程；必要測試、安全、隔離、來源／產物、Migration、備份還原、回滾或發布授權未滿足，仍保留實際發布阻擋，不得改列可選封存後解除。
- **DEV 整合與發布驗收分離**：依 [XK-DOC-0046 v1.11](development-workflow.md)，一般 DEV 完成適用本機 L0～L2、獨立覆核，固定 Base／Head／候選 Merge Tree 且無適用整合阻擋後，使用持續授權 PR／Merge Commit 至 dev 並讀回遠端 SHA／Tree，不再逐案請示。Base 或 Head 變更須重新確認候選合併結果及適用驗收。未通過成果安全保存於工作分支，不冒稱 DEV 整合通過；產品安全、法律、合約及發布限制獨立判定，不因 DEV 整合解除，也不一律作為所有 DEV 整合禁令。此授權不包括任何 release 晉升、CI/CD、套件發布或部署。

## 關聯文件與決議

- [APP 測試規範](app-testing-standard.md)（`XK-DOC-0044`） · [APP 部署規範](app-deployment-standard.md)（`XK-DOC-0041`） · [任務、分支與合併 v1.11](development-workflow.md)（`XK-DOC-0046`） · [工程持久化與證據保存 v1.2](engineering-persistence.md)（`XK-DOC-0068`）
- [部署決議](../10_decisions/2026-11-20.md) · [APP 決議](../10_decisions/2026-11-25.md)

## AI 交付前自檢清單（Release & Footer Checklist）

- [ ] 客戶正式版建置產物中，是否已全數移除「`XK SYSTEM 作品集展示`」、「`自主展示專案`」、「`R01／W01`」與「`返回 Showcase`」入口？
- [ ] 正式網站底部署名是否符合需求單指定款式、手機版獨立一行，且頁尾已顯示「`Website design by XK SYSTEM`」並連往 `https://www.xplorekaleidoscope.com/`？
- [ ] 是否已留存測試視窗尺寸、操作步驟、實際結果與精確 `commit SHA` 證據？

## INFRA-002 規劃補充

雲端 UAT 候選及執行前門檻見 [雲端主機與部署平台規範候選](cloud-hosting-standard.md)（`XK-DOC-0067`）；不改變既有發布與驗收要求。

## INFRA-002 V9發布門檻

依 [XK-DOC-0046 v1.11](development-workflow.md)、[V8 決議](../10_decisions/2026-12-08-infra-002-v8.md) 及 [V9決議](../10_decisions/2026-12-08-infra-002-v9.md)，main 純文件；main、dev、sit、uat 及一般工作分支的 Push／PR／Merge 均不得觸發 CI/CD。僅 release/dev、release/sit、release/uat、release/prod 具 CI/CD 資格，晉升及執行仍須取得對應環境的獨立管理授權；日常 DEV 整合或環境已核准啟用均不自動授權 release/dev 或其他 release，UAT／PROD 維持各自人工發布核准。此條取代 V7「DEV/SIT 已核准啟用即自動部署」的授權推定；原文及歷史授權由 Git 保留。

L3 改為正式發布證據驗收，完整清單與狀態契約以 [XK-DOC-0046 §4.1](development-workflow.md#41-l3-正式發布證據驗收) 及 [§4.2](development-workflow.md#42-狀態契約與發布判定) 為權威；不限定 GitHub Actions，亦可採 Codex Cloud／Desktop、本機 Docker、NAS 或其他核准隔離環境。全部適用 L0～L2、安全、來源／產物與目標環境適用性、原失敗／有效重測、獨立覆核、必要管理核准及 GitHub 固定證據仍須實際滿足。GitHub Actions 為可選執行方式；本案不恢復 Actions、不更改任何保護設定。平台實際強制 Required Checks 仍須通過，不得停用、刪除、繞過或偽造；無法滿足時保留具體阻擋，另提管理決策。

停止 AQG 作為獨立正式發布制度，取消通用 AQG Publisher、AQG_PASS 及外部 Checks／Statuses 寫入機制的強制依賴；不建立 Publisher、GitHub App、PAT 或其他憑證。歷史 AQG 決議、測試、失敗、403、核准及驗收結果完整保留，不改列 L3_PASS。正式 L3 結論保存於對應 PR 或授權 GitHub 驗收紀錄，連結固定證據；PR 文字、留言及文件均不得冒稱平台原生 Checks。

平台支援時分支強制保護必須啟用；免費私有庫受方案限制時只可依 [0046 第 1.1 節](development-workflow.md#11-免費私有庫平台保護補償本次新方案-b) 既有 13 項有限補償控制核准及驗收，不能以補償取代 L3 或實際 Required Checks。L3_PASS 只代表發布前證據驗收；RELEASE_READY 須有 L3_PASS、對應精確候選／環境的 Release 授權，以及全部可執行的發布前置條件（備份、Migration 相容與回滾等），仍不代表已發布。L4_PASS 必須有實際目標環境驗收；未實際核准發布並取得 L4_PASS，不得稱 RELEASED。CI_PASS 僅代表實際 CI 通過；BLOCKED_CI 保留原事實，其是否阻擋發布須按缺失測試、適用 L3、平台強制檢查及個別產品條件判定。正式 Tag、產物、部署與驗收綁定，成功後以 doc PR 更新 main 索引；手動發布同樣適用，既有產品安全、法律及發布阻擋維持。

補償驗收分兩階段：合併前核對平台限制、管理權限、Repository／分支／責任人／有效期限與複核條件，固定最新 Base SHA、Head SHA 及實際候選 Merge Tree，依 XK-DOC-0068 保存必要工程成果、驗收及回滾證據並完成獨立覆核及管理授權；合併後讀回遠端 SHA／Tree 比對。只有兩階段皆通過才記 `COMPENSATING_CONTROL_PASS`。沒有實測的前後驗收不得預填 PASS；例外到期、條件或來源變動、非預期結果一律停止並重新驗收。這只驗收有限範圍的流程補償，不代表平台強制保護、CI_PASS、Cloud V、客戶 UAT 或發布通過；L0～L4、實際強制檢查、安全、必要證據保存及發布門檻不變。
