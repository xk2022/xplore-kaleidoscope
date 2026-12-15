# Phase 0 獨立發布事實查核（只讀）

查核者：`/root/publication_audit`（未撰寫治理候選）；查核日：2026-12-14 UTC。
固定現況：xk2022/xplore-kaleidoscope main `63c8584a6e0133a313a72ffe245a948fad693b01`，Tree `8d327b561c58bb87210d9d1f8fa956ee73987de4`；本輪遠端 PR open 清單 `[]`。此文件是查核工作紀錄，不是新正式規範、不追認歷史 Gate。

## INFRA-002 V9

- [PR #43](https://github.com/xk2022/xplore-kaleidoscope/pull/43)：API `merged=true`，`merged_at=2026-12-08T06:42:39Z`，Taipei `2026-12-08T14:42:39+08:00`。
- approved candidate Head `2f37b55a99b8e44ba7fed95023170b76a64cc59d`；actual merge `c6663118ad290793cbd19b3cb00167610b852b21`；actual Git Tree `c68bd5ee9ff93af3de581ec16d0f1a65205ccc8b`；唯一 parent `e0c6c6fadedf897463291f8dc8cf82a515de15e1`，符合當時 Squash 方式。
- PR body 的「XK-INFRA-002-V9-PROD 正式發布驗收」記錄明確本輪核准、COMPLETED、19 份逐檔完整 UTF-8／blob／SHA256 讀回、獨立覆核、固定 Tree、原永久分支保留與補償控制。Git API actual merge Tree 與此紀錄一致。PR43 issue comments、reviews、inline comments 均空；不能把 body 外的獨立核准紀錄虛構出來。
- 現行 `10_decisions/2026-12-08-infra-002-v9.md:49`、AGENTS §3、DOC0068 均明記 V9 正式生效。該 ADR `:8` 仍 `publication_status: candidate`，`:14` 仍候選標題；`10_decisions/README.md:43,60,62-64` 仍說候選未生效，與真實合併、讀回紀錄及同檔發布結果矛盾。分類：**歷史文字未同步**；不可根據一個 stale 欄位否認已查得的實際合併，也不可把歷史候選過程抹掉。

## V9 後續治理

| PR | merged_at UTC | actual merge SHA | actual Tree | 邊界 |
| --- | --- | --- | --- | --- |
| [#44](https://github.com/xk2022/xplore-kaleidoscope/pull/44) | 2026-12-08T07:33:55Z | `24e00d84372678f83a6c70a3e1c73d82dc3f4cd9` | `4cea55db5238da689d1fde4f6dc0d4e90c5ea394` | 程式整合改 Merge Commit；當時 doc/main 仍 Squash；actual commit 單親。 |
| [#50](https://github.com/xk2022/xplore-kaleidoscope/pull/50) | 2026-12-11T09:02:57Z | `14d5b9fd9eb9588f7f3ce287248eb2db4e2e0ad9` | `3764748490430014beaee3e7dd2b467406877891` | 所有分支含 doc/* 禁 Squash/Rebase；actual commit 雙親。 |
| [#52](https://github.com/xk2022/xplore-kaleidoscope/pull/52) | 2026-12-11T15:05:00Z | `80a68f60ecdb5c2a1a0ea249357c5e695458e8fb` | `3e064209ddea49fe1f86be257d145ecc5222f90f` | DEC0009／DOC0046v1.12 三級寫入、工作分支規則、單帳號覆核；actual雙親；不改 R8。 |

PR52 exact Head `e8c30bdd0c8042a0970998ffbd616f010698a9a2`，QA [comment-7623068113](https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7623068113)、Security [comment-7623069128](https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7623069128)、董事長 [comment-7624651963](https://github.com/xk2022/xplore-kaleidoscope/pull/52#issuecomment-7624651963) 均綁定此 Head。QA/Security 原文已揭露最新純文字 delta 與撰寫角色非完全隔離，應保留其限度。

DEC0009 另要求雙庫均合併讀回：[company-brain-docs PR17](https://github.com/xk2022/company-brain-docs/pull/17) `merged_at=2026-12-11T15:05:08Z`，Head `28ee09d1dcde7a3d981aab069b90cb310a5bd0a7`、merge `986cdeba5a1da4cbfff7ddeff8061928ca30cb15`；QA comment-7623070194、Security comment-7623071244、董事長 comment-7624654452 均精確此 Head。20_memory/01_COMPANY/decisions/2026-12-11-github-governance-r1-r10.md 的第五節記錄雙庫合併讀回及 EFFECTIVE。DEC0009 ADR:8、:16 與 index:45、:68 尚為 candidate，分類 **歷史文字未同步**。

## DEC-0012 actual publication

- [PR #90](https://github.com/xk2022/xplore-kaleidoscope/pull/90)：API merged=true，closed；`merged_at=2026-12-13T03:32:13Z`（Taipei `2026-12-13T11:32:13+08:00`）。
- exact Head `6df458dc69855a3db5591b641efa6ed65a26a2fe`；base `e0f29611bcf9117f83d111182ff1f7af084d2122`；actual merge `f776049faab5b33529f6376b64af7802bbe0d1d5`；Tree `d235c9d37b608fc5158e7d27b14af8ef7f476333`；actual parents 正是 base＋head，標準雙父節點 Merge Commit。
- 董事長 [comment-7665203537](https://github.com/xk2022/xplore-kaleidoscope/pull/90#issuecomment-7665203537)：`CHAIRMAN-APPROVED 6df458dc69855a3db5591b641efa6ed65a26a2fe (2026-12-13, t633s2661)`。
- PR90 issue comments 僅此董事長留言；reviews `[]`；inline comments `[]`；PR body 與 ADR:20,129 要求獨立 QA／Security，但此次可見來源無兩者結果。分類 **證據不足**，不能把合併等同全部治理 Gate PASS。
- ADR:8 `publication_status: candidate`、:16 條件式未生效文字；0074:19 candidate；index:48 candidate。與已核准已合併事實的狀態文字未同步必須揭露；**本查核不自行把 publication_status 改為 effective，不補認缺少的獨立覆核或歷史讀回時刻**。
- 本輪只讀查核已從 exact approved Head、actual merge、現況 main 逐檔取得下列三檔完整內容與 blob，三者完全相等。這是 **2026-12-14 的新讀回事實**，不是歷史讀回證據。

| 路徑 | Head＝Merge＝現況 main blob |
| --- | --- |
| 10_decisions/XK-DEC-0012-shared-modules-l1-extraction-and-productization.md | `b942c92cc48bb467827d9c37d48eae0745907089` |
| 06_engineering/shared-modules-product-plan.md | `352082337019b201539ff78bf60d456bfec7228b` |
| 10_decisions/README.md | `4317684ea8aa95d25aaeee981f8b3211b90780ea` |

## 新決議的關係與最小待核示

| 議題 | 精確舊條文 | 判定與處理 |
| --- | --- | --- |
| LeadFlow／RMP 首驗順序 | DEC0008:16 LeadFlow 首案；DOC0071:44 RC先LeadFlow；DEC0012:77明列尚待核示 | **需額外管理決策**。本次 B/A/A/B 允許三庫先工程重構與合成驗收，但未明言取消任何真實產品首驗，故保留兩者為另案 Gate，不自行選一個優先或標已完成。 |
| 三振法則 | DOC0066:28、DEC0012:83-93 | 本次 Q1/Q4 已授權三庫完整工程重整之時序修訂；L2、新業務／新增七模組外項目仍回原條件。不得將全面重構解讀為任意新增能力。 |
| 七模組上限 | DOC0066三核心＋四擴充；DEC0012:88 | **無衝突**：8 artifacts／3 artifacts／9 npm 套件位於三核心 Repo，不等於20個頂層共用模組。TOM/FMS 平級領域不納ADMIN上限（DOC0071:53）。 |
| Registry | DEC0012:50-53、:92 | **無衝突**：固定SHA整包快照；SM005＋RMP實戰＋董事長Registry/release授權全部成立才啟用。工程封裝與合成Consumer不能替代。 |
| 舊案回填 | DEC0012:64、:95-103 | **無衝突**：本次三庫重構不授權Little Me等產品改碼；舊案觸發條件、逐模組、個案核准保留。 |
| 八分支 | DOC0046:47,108共用庫依核准裁減 | **本次管理決策已授權修訂**：BASE/UPMS/ADM完整八分支；Library成熟度，不等於四套營運服務；不得建立develop。 |
| 版本 | DOC0071:44僅SemVer未定統一粒度 | **本次管理決策已授權修訂**：庫內統一、跨庫獨立；不授權遠端發布、Tag、release晉升。 |
| 早期底座API | DOC0040／0066數字錯誤碼 vs DEC0012語意碼 | 歷史條文未同步且 DEC0012整體治理缺證；可依本次Q1與明示語意碼條件提出原文修訂候選，正式合併生效前不執行工程。 |

## 本輪執行限度

未修改任何遠端、產品、外部整合或治理規範。API metadata主分支 `protected=false`、required contexts/checks `[]` 為當下讀取事實，不能當作無外部整合或無其他Required Checks的證明。保護／補償與遠端保存的有效基線由主執行另查。
