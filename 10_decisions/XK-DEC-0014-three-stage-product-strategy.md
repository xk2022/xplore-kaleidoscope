---
id: XK-DEC-0014
kind: decision
title: 技術資產與產業產品化三階段戰略及 Foundation 命名遷移規劃
status: pending
version: "1.0"
publication_status: candidate
recorded_at: "2026-12-14"
effective_when: "本候選完成適用獨立覆核、董事長精確 Head 核准、標準雙父節點 Merge Commit 合併 main 與遠端 SHA／Tree 讀回；工程與發布另按原授權判定"
source: "董事長 2026-12-14 本次交辦；原始備案 d29780231e9a497edd69f0d1bc73e33a69ed84bc；V2 Master PR #103 固定 Head 70b580090ef21a49b9b569c19afd51f67e3cc9a0"
related: [XK-DEC-0008, XK-DEC-0009, XK-DEC-0011, XK-DEC-0012, XK-DEC-0013, XK-DOC-0078, XK-DOC-0079, XK-DOC-0080, XK-DOC-0074, XK-DOC-0069]
visibility: internal
---

# XK-DEC-0014｜三階段戰略與命名遷移規劃（ADR 候選）

## 背景與問題

既有三庫底座、V2 Master、Enterprise 能力、Golden Path、產業模板與客戶交付需要一致投資與治理邊界。主庫 main 與未合併候選存在效力、命名、架構層級與首驗順序差異。原備案只做公司記憶，本次明確授權整合正式文件候選，未授權工程。本 ADR 為戰略範圍，不取代原 DEC-0013 工程 Master 或重複建單；仍依 XKS-2026-0009／Issue #99。

## 決策狀態分欄

| 類別 | 項目 | 來源與限制 |
| --- | --- | --- |
| 已確認管理方向 | V2.0 既有三庫全面重構、Golden Path；原 Q1 B／Q2 A／Q3 A／Q4 B 不變 | 原備案與 PR #103；管理確認不等於候選治理生效或本輪工程授權 |
| 已確認管理方向 | 完整能力規劃、16 項優先唯讀評估；Enterprise Q1 C 不取代原 Q1 B | 延續既有 Master，不全建獨立 Artifact／Repo |
| 已確認管理方向 | 三庫 Foundation 全面改名規劃，涵蓋 Repository／Maven／Java／npm，暫不執行 | 本次交辦及原備案；保留原庫 ID／歷史，無刪庫重建 |
| 已確認管理方向 | 八分支 Library 語意、庫內統一／跨庫獨立版本、既有客戶交付優先 | 原備案；八分支不是八套部署環境，Registry／release 各自核准 |
| 本次已授權動作 | 文件規劃、唯讀查核、安全文件保存與候選 PR | B 級、獨立覆核、董事長精確 SHA 核准後才可合併；AI 不合併 |
| 本次戰略候選 | Foundation → Module → Product 三成熟階段、六大 Foundation 與五條產業線 | 正文 DOC0078／0079／0074；不自動新建庫、開發或銷售承諾 |
| 本次架構候選 | A0～A4 明確區分既有架構及品質 L；單向依賴、產品組裝與資料隔離 | 不將品質層級改名，不全面替換歷史文件 |
| 本次命名候選 | `xk-foundation-*`、`xk-module-*`、`xk-product-*`；保留 `com.xk`／`@xk-system` 候選 | DOC0049 既有合法網站／共用／Template／文件分類保留；不立即改正則或原庫名稱 |
| 本次目錄候選 | 138 原能力＋CRM，能力資料唯一責任遷至 DOC0080 | PR #103 尚未合併，須協調其 DOC0074 §8 遷出；固定原文保留歷史來源；同步調整原ADR0013及PR103／brain32的Catalog唯一權威引用，不改原Master管理決策 |
| 待另案工程／商務授權 | 新 Repo、實際改名／改碼、產品導入、SSO／SaaS、依賴／服務、Registry／套件／Tag／release／CI/CD／部署／採購／合約 | 不由本 ADR 概括核准、不解除任何 hold；本輪全部未執行 |

## 建議採用方案及理由（尚待核准）

採一份公司主企劃、產業路線／技術設計／能力目錄／工程路線四類配套、正式 ADR 候選及原備案保留。既有 DOC0074、0069、0072 優先修訂；新增文件只承接原先缺少的唯一責任。brain 僅必要引用，不維護第二份正文，不改公司角色或 AI 工具授權。

選擇依成熟度與需求分階段投入，可保留三庫既有能力、控制抽象與維護成本，並將產品交付證據與商業價值納入決策。代價是短期需處理多套命名、契約與來源共存；以固定相容矩陣、單一 Catalog、逐項工程授權及回復設計控制。

未採「一次建立六底座／所有模組／五產品 Repo」：無重用與維護證據，違反本次授權。未採「全部商業能力集中 Core」：責任與依賴失控。未採「立即重構既有客戶 App」：破壞交付優先與合約風險。上述為候選方案比較，不是另設已核准制度。

## 保留與不取代範圍

三振法則、ADMIN 七模組、DEC0012 限縮例外、產品獨立部署／單租戶優先與 Tenant 選配、SemVer／不可變產物、Registry 條件、V9、DOC0046／0068／0070、既有 IP 與交付約束維持。DEC0011／0012 已實際合併但歷史覆核缺證仍列查核矩陣，不補認 PASS。RMP／LeadFlow 首驗、API 相容、來源／授權與安全 hold 依原決議及實際證據另解，不藉本 ADR 裁決。

未使用 `supersedes`：本候選尚未核准，不將任何原決議整份標 superseded。若未來採用命名新制，須對 DOC0049 §12／網站五前綴適用範圍精確修訂，保留 corp／brand／shop 等合法分類。

## 驗收、依賴與停止點

查核矩陣在 DOC0072，驗收與固定 Hash 記錄在同工單 PR。Codex 隔離技術評閱不等於現行 QA／Security 正式 Gate；未取得適用覆核時標待覆核。PR #103／#32 未自動合併，本候選不得掩蓋既有未解問題；任何 Base／Head／Tree 改變重核受影響差異與核准。

brain 外部整合基線仍 UNKNOWN，本輪保留最小引用 patch 待有效基線後另提腦庫 B 級 PR；主庫人工安全基線不能延用到腦庫。可先安全保存主庫候選，不把外部未知寫成 PASS。

董事長只需先確認戰略與命名候選邊界、Catalog 唯一責任遷出及正式獨立覆核安排；工程啟動、首驗順序／契約取捨、Registry／發布、產品化與新收費授權在需要的下一案逐項處理。精確核准格式 `CHAIRMAN-APPROVED <Head SHA>`，標準 Merge Commit，不 Squash／Rebase／Force Push／刪工作分支。
