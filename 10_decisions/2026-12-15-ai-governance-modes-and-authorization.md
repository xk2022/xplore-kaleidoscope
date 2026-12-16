---
id: XK-DEC-0016
kind: decision
title: AI運作模式、分級歸檔與直接授權治理
status: confirmed
publication_status: effective
version: "1.0"
source: "董事長2026-12-15 AI治理適用範圍與分級合併制度改善正式裁示；XKS-2026-0011／Issue110"
decision: [XK-DEC-0009, XK-DEC-0015]
related: [XK-DOC-0017, XK-DOC-0019, XK-DOC-0046, XK-DOC-0068, XK-DOC-0070]
effective_when: "固定修訂版本完成實質獨立覆核，董事長核准精確Head、替代條文及過渡執行授權，符合平台實際控制後標準雙親Merge Commit合併公司main並逐檔遠端讀回；記錄實際時間及取代範圍"
---

# AI運作模式、分級歸檔與直接授權治理

> **生效狀態：已生效**｜生效時間 2026-12-15 17:36（台北）。依據：董事長核准 [PR #111](https://github.com/xk2022/xplore-kaleidoscope/pull/111)（[`CHAIRMAN-APPROVED 26bbf42`](https://github.com/xk2022/xplore-kaleidoscope/pull/111#issuecomment-7730185772)），合併 commit `2ccc677`，[正式生效證據](https://github.com/xk2022/xplore-kaleidoscope/blob/4358857f2dc478a91133df38011662f675c39c15/20_memory/02_TASKS/evidence/XKS-2026-0011/publication-2026-12-15.json)，[Issue #110](https://github.com/xk2022/xplore-kaleidoscope/issues/110) 記錄總部治理 EFFECTIVE。原「候選／pending」字樣為起草時狀態，屬歷史文字。董事長 2026-12-16 裁示：已核定文件一律標示已生效並註明核定日。

文件責任：公司治理文件維護者；本輪由DIRECT_AI執行起草，不冒充策衡 Marcus｜XK SYSTEM 總經理或律師。權威正文為[DOC0046 §1.3](../06_engineering/development-workflow.md#13-單帳號-pr-覆核格式xk-dec-0009-r3)，本決議保存核准來源、衝突、替代範圍及生效交接；PCS／CB只維護索引，不另建公司SSOT。

## 1. 管理來源與適用模式

董事長2026-12-15正式裁示：PCS及Company Brain是Grok Bot運作時的角色協作、任務路由及管理規範；董事長直接使用ChatGPT、Codex或其他AI時，不強制PCS／CB專屬角色、工具、派工及GATE協作。公司正式安全、工程、法律、客戶契約與資料管理仍適用。

| 模式 | 路由及工具範圍 | 持續適用 |
| --- | --- | --- |
| MODE A｜GROK_BOT | 經Grok Bot執行，適用PCS／CB完整角色協作、任務路由、工具限制及專屬GATE | 公司正式規範及任務授權 |
| MODE B｜DIRECT_AI | 董事長直接使用AI；不強制PCS角色分工、CB派工／專屬工具禁令、Grok限定Reviewer、CB專屬GATE或無關交接 | 公司正式規範、必要獨立性、真實驗收、法定／契約及資料義務 |

本輪模式範圍明確指示可作當前任務與工具中立覆核的來源，不等於下列尚未核准的簡化合併規則已生效。不得偽造驗收、冒充律師或已任用角色、隱藏風險、跳過必要安全檢查或自行接受剩餘風險。

## 2. 現行規範效力與衝突矩陣

查核日2026-12-15；HQ main為7753f87504edbc6d2144185f21f23e4fb83d10b5，CB main為3aaa89181347a59e90df83c40074af53b1327930，PCS main為468d40a3ee0b2b70659d31317d23c3c42edf2fc5。生效依實際核准、覆核、合併及讀回證據，不能僅看main或metadata。

| 來源／現況 | 衝突或判讀 | 本次精確處理 |
| --- | --- | --- |
| AGENTS v1.8、DOC0046 v1.14已在main但長期B新增仍pending；保留正式v1.7／v1.12 | 若直接AI仍套Bot專屬限制，與本輪裁示衝突 | AGENTS最小scope路由；DOC0046 §1.2 B條件、§1.3以兩模式及行為授權取代適用部分；新候選未完成程序前不當已生效 |
| DEC0009已由HQ PR52及CB PR17合併讀回，正式效力保留 | 既有B級一律固定ROLE PASS、AI不得自行合併，不分歸檔與生效 | 僅替代這些衝突範圍；固定版本、真獨立、可追溯核准、標準Merge Commit、永久分支及安全控制保留；原決議不回寫成未生效 |
| DEC0015／PR105已合併但仍pending | 純文件載體候選仍保留角色工具限制，不能自解鎖 | 保留沿革；本次整合工具中立與兩模式範圍，不自動追認0015或其他候選已生效 |
| DOC0068 v1.3已生效；DOC0070 v1.0已生效 | 保存與發布、公司SSOT及AI派工分工需補明模式及行為邊界 | 各補最小引用與範圍，不另建保存制度、不借用其他庫基線、不擴大資料授權 |
| DOC0019 §4已生效，純文件Conflict-Only | 純文件不需全庫專業Gate，但仍需真實適用檢查與遠端保存 | 按差異、權限、安全、生效、保存及發布衝突檢查，不能以副檔名省略實質風險 |
| DOC0046 §1.1有效有限補償第7控制 | 合併前獨立覆核及管理授權為強制控制 | 逐字保留；新風險判定不得豁免平台保護、Required Checks或有效補償本身要求 |
| CB／PCS入口及專屬角色／工具／GATE | 原廣泛措辭可能跨模式外溢 | 最小入口索引限定MODE A；DIRECT_AI回指公司規範與董事長授權，安全及法定義務保留 |
| PCS現行權限／通訊流程有rebase重試 | 與公司禁止Rebase及本輪明令衝突 | 僅改活流程為fetch核對、衝突停止保存及呈報；不改歷史紀錄 |

實證來源：[正式DOC0046 v1.12](https://github.com/xk2022/xplore-kaleidoscope/blob/d29780231e9a497edd69f0d1bc73e33a69ed84bc/06_engineering/development-workflow.md)、[HQ PR52](https://github.com/xk2022/xplore-kaleidoscope/pull/52)、[CB PR17](https://github.com/xk2022/company-brain-docs/pull/17)、[PR105](https://github.com/xk2022/xplore-kaleidoscope/pull/105)。PR104／105實際合併與其正文仍pending須分開；本輪不修改PR104／105／106及既有事件結果。

## 3. 五類行為及授權邊界

仍沿DOC0046 A／B／C寫入矩陣；以下是行為，不是另一套寫入分級。

| 行為 | 授權及驗收 | 結果不代表 |
| --- | --- | --- |
| 工作分支保存 | 已有安全保存持續授權、逐庫有效基線、差異及資料檢查、SHA／Tree讀回 | main歸檔、制度生效、工程發布或對外簽署 |
| Main候選文件歸檔 | 董事長明確核准、固定Base／Head／Merge Tree、完整性差異、敏感檢查、無衝突、實際平台控制／有效補償、風險所需獨立覆核、Merge Commit及讀回 | pending／candidate自動生效、法律審閱完成、可對外使用 |
| 正式公司制度生效 | 按風險必要工具中立獨立覆核、精確條文管理核准、發布驗收及實際生效紀錄 | 產品發布、部署或對外簽約 |
| 工程正式發布 | 既有L0～L4、測試、安全、環境晉升、CI/CD、產物、備份、部署／回滾及該次授權 | 文件歸檔可替代工程驗收 |
| 法律文件對外使用 | 台灣執業律師審閱、合法主體／權利鏈與個案正式核准；對外簽署另獲授權 | 內部商務核准即具法律效力或已獲客戶同意 |

## 4. 候選歸檔與覆核的精確修訂

DOC0046 §1.3為唯一操作正文。純文件候選不得含程式、部署設定、Workflow、憑證、客戶敏感實值或即時正式生效變更，不能在metadata、索引或執行指示中偷帶生效。適用條件、排除項與風險理由須逐次記錄。

不把CB正式ROLE PASS設為所有候選歸檔固定條件；按實際風險決定所需獨立覆核。平台保護、Required Checks、有效有限補償、法令或契約本身要求獨立覆核時，仍必須實際執行；本公司若沿用DOC0046 §1.1第7控制，即不能以低風險豁免覆核。

DIRECT_AI需要獨立覆核時，可用未參與起草／修訂的人員或獨立AI；記錄真實身份、授權、固定來源、唯讀隔離、範圍、實際命令／結果／Finding。不得作者換名自審、代發結果或把未跑項目填PASS。法律或其他法定資格不被工具中立原則取消。

「AI不得自行合併」擬改為：未取得該行為的明確執行授權，不得自行合併；董事長可就精確版本、行為及限制明確委託DIRECT_AI代理執行標準Merge Commit。此為須呈核的公司條文變更，並非本輪排除CB角色禁令即可自然取得。保存、歸檔、生效、發布及簽署授權不能混用。

## 5. 本次修訂的生效及過渡清單

本次治理修訂不採自身候選簡化路徑；仍完成當時有效的實質獨立覆核及其他控制。董事長已核准模式範圍，不再重問可否用Codex起草／獨立覆核；Reviewer據實標示DIRECT_AI文件覆核職責，不假冒CB角色。精確版本及權限變更依序處理：

1. 安全保存本候選、固定完整文件清單及Base／Head／實際候選Merge Tree；獨立覆核候選來源唯讀，作者不得代發。
2. 完成必要文件／治理及安全獨立覆核，沿現行格式記錄完整Head、實際結果與硬證據；不得以候選豁免自己。
3. **呈核T01：精確替代條文及正式生效。** 對最終Head內DOC0046 §1.2 B行／§1.3、AGENTS及DOC0068／0070等列明範圍，核准按行為／風險判定、工具中立及生效程序；未核准前維持pending。
4. **呈核T02：過渡合併執行授權。** 明確委託有權人或DIRECT_AI代理，記錄Repository／PR／完整Head、行為為「本治理修訂正式生效」、期限或失效條件及保留控制；只限該精確版本，來源／範圍改變或控制失效即停止。不得將起草授權當公司AI合併禁令已被取消。
5. **呈核T03：固定版本發布驗收。** 有效平台保護或已核有限補償、實際Required Checks及其餘門檻均符合，才解除Draft並以雙親Merge Commit合併，讀回各檔全文／Blob、Commit／Tree、雙親及原Head可達性；記錄實際生效時刻及被取代範圍。
6. PCS／CB索引依各庫獨立安全條件保存；未知基線不推送，也不把相關庫索引未保存新造為HQ正式生效循環。未同步者保持待辦、附固定基線與候選補丁，不宣稱已同步。
7. 新制度真正生效後才重評PR108；本候選、main位置、PR標題或管理方向核准均不代替上述生效證據。

T01～T03可在同一則對精確版本的核准一併記錄，不重複請示已核內容；本文件的候選句式不是核准證據。若不能符合控制，保留具體阻擋，不擅自修Settings、購買方案或啟用外部服務。

## 6. 逐庫安全保存與索引交接

| 庫 | 本輪來源／基線 | 處置 |
| --- | --- | --- |
| 公司權威庫 | 沿PR42／43已確認、未變且有效的同庫純文件保存依據；main有限補償仍逐PR前後驗收 | 可保存候選工作分支及PR；不能把保存基線當此次main已通過 |
| Company Brain | 外部整合基線UNKNOWN，DOC0070 §5及CB PR32已有缺證／403沿革 | 本地最小索引候選待安全保存；不借用HQ基線、不重探已知不可用端點 |
| PCS | 現可讀PR25／26單次歸檔說明未證全庫持續外部安全基線，UNKNOWN | 本地最小範圍候選待安全保存；不推送、不把單次授權變長期基線 |

公司main有限補償來源為[DEC0005](2026-12-06.md)、[PR42](https://github.com/xk2022/xplore-kaleidoscope/pull/42)及[PR43](https://github.com/xk2022/xplore-kaleidoscope/pull/43)：管理者xk2022、公司main文件PR範圍、最遲2027-01-05T23:59:59+08:00，變更／失效／異常即重新核對。舊PR的COMPENSATING_CONTROL_PASS不自動套本次。必要平台證據UNKNOWN不得補成PASS；不解除實際Required Checks，不重試已知403來假裝補驗。

通用零上下文索引補丁、固定Base及Hash交接見[待保存索引證據](../20_memory/02_TASKS/evidence/XKS-2026-0011/related-index-candidates/README.md)；只保存變動，不複製兩庫完整正文。

## 7. PR108候選歸檔前驗收及停止點

PR108原Head固定d3041935eeae91b39fc5fc0752e8568474bede48，Master blob固定9c45793b240404d608236dbbcf4873f445aaa520。前輪八檔完整性／差異／Blob技術讀回已保存PR108；未執行正式覆核及法律審閱不補PASS。董事長既有候選歸檔授權保留。

新治理生效後，重核最新main Base及實際Merge Tree、八檔清單／正文／Blob、敏感資料、衝突、適用獨立覆核與平台控制；Main Base改變不得沿用舊Merge Tree。本輪不改PR108 Head、不重新起草Master或升版、不先合併108。若門檻齊備，按既有歸檔授權執行標準Merge Commit與八檔main讀回，永久留存工作分支；未齊則精確保存阻擋。

維持Master V1.1、pending／candidate、不可對外使用、法律審閱NOT_RUN；SEC104-001獨立處置、既有停止補簽及客戶受控文件留Google Drive，不因新模式或歸檔解除。未修改產品、部署、採購、分享或Settings，新增現金支出NT$0。

## 8. 變更紀錄

- 2026-12-15 v1.0候選：依董事長長期裁示建立兩模式、整合五類行為授權、替代及過渡清單、現行衝突與逐庫安全交接；只記錄實際證據，尚未正式生效。
