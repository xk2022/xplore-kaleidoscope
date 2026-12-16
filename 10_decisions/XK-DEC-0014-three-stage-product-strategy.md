---
id: XK-DEC-0014
kind: decision
title: 技術資產與產業產品化三階段戰略及 Foundation 命名遷移規劃
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）"
version: "1.0"
management_decision_status: confirmed
management_decision_date: "2026-12-14"
publication_approval_status: awaiting_final_head_approval
recorded_at: "2026-12-14"
source: "董事長 2026-12-14 本次交辦；原始備案 d29780231e9a497edd69f0d1bc73e33a69ed84bc；V2 Master PR #103 固定 Head 70b580090ef21a49b9b569c19afd51f67e3cc9a0"
related: [XK-DEC-0008, XK-DEC-0009, XK-DEC-0011, XK-DEC-0012, XK-DEC-0013, XK-DOC-0078, XK-DOC-0079, XK-DOC-0080, XK-DOC-0074, XK-DOC-0069]
visibility: internal
---

# XK-DEC-0014｜三階段戰略與命名遷移規劃（ADR 候選）

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 17:38（Asia/Taipei）授權總經理全權決定待核准文件，總經理依最新文件判定生效，登記於總部庫文件狀態整理 PR（doc/status-bulk-20261216）

## 背景與問題

既有三庫底座、V2 Master、Enterprise 能力、Golden Path、產業模板與客戶交付需要一致投資與治理邊界。主庫 main 與未合併候選存在效力、命名、架構層級與首驗順序差異。原備案只做公司記憶，本次明確授權整合正式文件候選，未授權工程。本 ADR 為戰略範圍，不取代原 DEC-0013 工程 Master 或重複建單；仍依 XKS-2026-0009／Issue #99。


## 2026-12-14 董事長正式管理決策（本輪權威狀態）

| 本次決策 | 已核准內容 | 未包含授權 |
| --- | --- | --- |
| Q1：A | Foundation → Module → Product 三階段發展戰略 | 不等於任何工程、產品立項或最終 Head 合併核准 |
| Q2：A | 長期六大 Foundation；現階段維持既有三核心 Repo；全面改名另案 | 不建六庫，不改 Repository／Artifact／Java／npm 名稱 |
| Q3：A | 139項 Capability 統一由 [DOC0080 Catalog](../06_engineering/shared-capability-catalog.md) 管理，其他文件僅摘要／引用 | 不是139項立即開發工單，不擴大三振例外或工程授權 |
| Q4：A | 協調 PR #104、#103、#32，保留有效成果、不重複建設；優先沿用 #104 | 不修改其他候選分支，不關閉／刪除／合併其他PR，不改寫歷史 |

來源為董事長本輪直接指令，經同工單 Issue #99／PR #104持久記錄。這組「戰略 Q1～Q4 A／A／A／A」與原 V2 Master B／A／A／B、Enterprise Q1 C／16項評估屬不同決策集合，原決策保留。內容管理已核准，正式文件仍為 publication candidate；未取得最終完整 Head 的董事長合併核准，也未補認正式 QA／Security。

## 決策狀態分欄

| 類別 | 項目 | 來源與限制 |
| --- | --- | --- |
| 已確認管理方向 | V2.0 既有三庫全面重構、Golden Path；原 Q1 B／Q2 A／Q3 A／Q4 B 不變 | 原備案與 PR #103；管理確認不等於候選治理生效或本輪工程授權 |
| 已確認管理方向 | 完整能力規劃、16 項優先唯讀評估；Enterprise Q1 C 不取代原 Q1 B | 延續既有 Master，不全建獨立 Artifact／Repo |
| 已確認管理方向 | 三庫 Foundation 全面改名規劃，涵蓋 Repository／Maven／Java／npm，暫不執行 | 本次交辦及原備案；保留原庫 ID／歷史，無刪庫重建 |
| 已確認管理方向 | 八分支 Library 語意、庫內統一／跨庫獨立版本、既有客戶交付優先 | 原備案；八分支不是八套部署環境，Registry／release 各自核准 |
| 本次已授權動作 | 文件規劃、唯讀查核、安全文件保存與候選 PR | B 級、獨立覆核、董事長精確 SHA 核准後才可合併；AI 不合併 |
| 本輪已核准管理決策 Q1／Q2 | Foundation → Module → Product；長期六Foundation、現階段維持三庫，全面改名另案 | 五條產業線仍是產品規劃，不自動核准新庫、開發或銷售承諾 |
| 本次架構候選 | A0～A4 明確區分既有架構及品質 L；單向依賴、產品組裝與資料隔離 | 不將品質層級改名，不全面替換歷史文件 |
| 本次命名候選 | `xk-foundation-*`、`xk-module-*`、`xk-product-*`；保留 `com.xk`／`@xk-system` 候選 | DOC0049 既有合法網站／共用／Template／文件分類保留；不立即改正則或原庫名稱 |
| 本輪已核准管理決策 Q3／Q4 | 139項能力由DOC0080唯一管理；協調104／103／32，保留有效成果 | 已在104整合原103有效規範與實證，DOC0074／ADR0013／主庫路由同步；不更動原103／32分支或其歷史，brain引用另待有效基線 |
| 待另案工程／商務授權 | 新 Repo、實際改名／改碼、產品導入、SSO／SaaS、依賴／服務、Registry／套件／Tag／release／CI/CD／部署／採購／合約 | 不由本 ADR 概括核准、不解除任何 hold；本輪全部未執行 |

## 已核准戰略方向與候選文件配置理由

採一份公司主企劃、產業路線／技術設計／能力目錄／工程路線四類配套、正式 ADR 候選及原備案保留。既有 DOC0074、0069、0072 優先修訂；新增文件只承接原先缺少的唯一責任。brain 僅必要引用，不維護第二份正文，不改公司角色或 AI 工具授權。

選擇依成熟度與需求分階段投入，可保留三庫既有能力、控制抽象與維護成本，並將產品交付證據與商業價值納入決策。代價是短期需處理多套命名、契約與來源共存；以固定相容矩陣、單一 Catalog、逐項工程授權及回復設計控制。

未採「一次建立六底座／所有模組／五產品 Repo」：無重用與維護證據，違反本次授權。未採「全部商業能力集中 Core」：責任與依賴失控。未採「立即重構既有客戶 App」：破壞交付優先與合約風險。上述為原方案比較保留；本輪已核准Q1～Q4的內容依上表，不將比較敘述擴張為新制度。

## 保留與不取代範圍

三振法則、ADMIN 七模組、DEC0012 限縮例外、產品獨立部署／單租戶優先與 Tenant 選配、SemVer／不可變產物、Registry 條件、V9、DOC0046／0068／0070、既有 IP 與交付約束維持。DEC0011／0012 已實際合併但歷史覆核缺證仍列查核矩陣，不補認 PASS。RMP／LeadFlow 首驗、API 相容、來源／授權與安全 hold 依原決議及實際證據另解，不藉本 ADR 裁決。

未使用 `supersedes`：文件發布尚未取得最終Head核准，不將任何原決議整份標 superseded。若未來採用命名新制，須對 DOC0049 §12／網站五前綴適用範圍精確修訂，保留 corp／brand／shop 等合法分類。

## 驗收、依賴與停止點

查核矩陣在 DOC0072，驗收與固定 Hash 記錄在同工單 PR。Codex 隔離技術評閱不等於現行 QA／Security 正式 Gate；未取得適用覆核時標待覆核。PR #103／#32 未自動合併，本候選不得掩蓋既有未解問題；任何 Base／Head／Tree 改變重核受影響差異與核准。

brain 外部整合基線仍 UNKNOWN，本輪保留最小引用 patch 待有效基線後另提腦庫 B 級 PR；主庫人工安全基線不能延用到腦庫。可先安全保存主庫候選，不把外部未知寫成 PASS。

戰略、六底座、Catalog唯一責任與候選協調已依Q1～Q4核准，不重複呈請；剩餘先補適用正式獨立覆核與最終Head合併核准，命名細節／實際遷移另案。工程啟動、首驗順序／契約取捨、Registry／發布、產品化與新收費授權在需要的下一案逐項處理。精確核准格式 `CHAIRMAN-APPROVED <Head SHA>`，標準 Merge Commit，不 Squash／Rebase／Force Push／刪工作分支。

## FINAL-REVIEW追加管理決策（2026-12-14：AB／A／A）

本節依董事長本輪直接指令落文，與前A/A/A/A及原V2／Enterprise決策分組保留；不是最終Head合併核准，不寫入董事長核准留言，不自行合併任何main。

| 本輪決策 | 已核准內容及條件 | 實際適用界線 |
| --- | --- | --- |
| FR-Q1：AB | 優先由GM派遣符合現行規範的隔離QA／Security；確實無法執行時，允本工單Codex限縮工具例外 | 僅XKS-2026-0009、PR104固定Head及必要重測、文件QA與文件／架構Security；仍須與起草者真正隔離的執行環境及角色，不能靠原代理改名或共享工作區子代理模擬 |
| FR-Q2：A | 103有效成果整入104，待104正式發布及遠端成果完整性確認後，再處理103關閉 | 本輪只備妥來源對照；若已完整保留，報告用SUPERSEDED_CANDIDATE_PENDING_PUBLICATION描述，不新增狀態機、不關閉／合併103、不刪原分支或歷史 |
| FR-Q3：A | 確認brain32非主庫正式發布必要相依後獨立追蹤 | 純引用／指引更新獨立待辦，外部UNKNOWN保留；若辨識實際必要依賴仍阻擋，不推送或合併腦庫、不改設定／權限 |

FR-Q1例外不修改永久角色工具政策，不能用於其他工單／產品、執行期資安驗收、工程、CI/CD、套件發布或部署。正式覆核結束或撤銷時失效，不自動續期。實際啟用須記現行合規載體不可執行之具體證據、獨立執行環境／代理識別／唯讀範圍／固定Head與正常異常驗收。無法證明隔離能力時，例外保持未啟用、正式QA／Security保持BLOCKED，不產偽冒Reviewer PASS／Approved／原生Checks。

本輪可用載體與隔離實證、Finding及派工結果見DOC0072 FINAL-REVIEW報告；其最終完整Head／Tree及必要重測由PR104固定留言綁定。本節管理核准不代替精確SHA合併核准，也不解除任何產品／工程／安全／法律／Registry／發布hold。


## BC 追加：長期治理與 PR104 限期覆核載體分立（2026-12-14）

董事長本輪直接核准 B 長期文件覆核治理優化與 C PR104 限期補償；[管理指令登記](https://github.com/xk2022/xplore-kaleidoscope/pull/104#issuecomment-7706240387)是執行者轉錄，非最終 Head 合併核准。完整規範原文對照、期限、責任人、撤銷與派工條件以 [DOC0072 本輪紀錄](../06_engineering/shared-module-inventory.md#bc-document-review-2026-12-14) 單一保存，這裡不複製另一套控制。

C 僅限 XKS-2026-0009／PR104 最新固定 Head 與必要重測的純文件 QA／文件架構 Security；有效 `2026-12-14T16:30:15Z` 至 `2026-12-21T16:30:15Z`，正式覆核完成／撤銷／到期或失去隔離條件即停止，不自動續期。直接管理授權與原 AB 工具例外支持使用未參與起草之獨立 AI 任務／對話，並不以 pending B 修訂為依據。不一律要求 Docker／namespace／獨立 OS，但須無起草對話繼承、固定 GitHub Base／Head／Tree、來源唯讀、不共用可變受測工作區、獨立 Finding／判定與可追溯紀錄；角色改名或獨立對話名稱本身不成立隔離。兩位 Reviewer 必須各自提交正式 COMMENT，起草者不得冒名。

B 另提治理文件 PR，依生效正式規範或另有明確適用例外覆核、董事長精確 Head 核准、標準 Merge 及遠端讀回後才生效；C 不適用 B 自身，104不透過修改自身驗收規則取得PASS。DOC0046 §1.1十三項、V9 L3／L4、平台實際強制檢查、原安全／法律／合約／發布hold及精確SHA核准不變；不填 COMPENSATING_CONTROL_PASS。凍結本節時正式QA／Security尚未執行，最新Head之實際結果與Finding另由獨立角色PR留言保存。前輪NOT_RUN／環境探測失敗與當時條件保留，不改為PASS或公司永久OS要求。
