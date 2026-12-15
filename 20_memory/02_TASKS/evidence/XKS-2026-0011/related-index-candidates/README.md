# PCS／CB必要索引候選交接

狀態：pending；兩庫均未推送、未建立本輪PR、未套用或生效。這裡只保存可審閱的通用零上下文差異，不保存完整PCS私人原文或CB副本，不是公司規範平行SSOT。

- [CB通用補丁](cb-scope.patch)：3份入口／範圍索引，固定Base `3aaa89181347a59e90df83c40074af53b1327930`。
- [PCS通用補丁](pcs-scope.patch)：4份入口／路由及活Rebase流程最小修訂，固定Base `468d40a3ee0b2b70659d31317d23c3c42edf2fc5`。
- [來源及Hash manifest](manifest.json)：保留各原／候選Blob、補丁SHA-256、適用來源、未遠端保存狀態。兩補丁已在各固定Base實跑 `git apply --check --unidiff-zero`，exit 0；這不是正式覆核或平台安全基線PASS。

變動行人工審閱及有限敏感模式未見私人家庭、帳號、行程實值或受控Google Drive來源；hunk只有行號，不含未改正文。刪除行中的舊Rebase指令只作差異證據，不能當現行可執行操作。

外部整合安全基線各為UNKNOWN，未借用HQ基線，也不重探已知不可讀端點。取得各庫有效最小保存依據後，先重新核對目標Base、差異、審閱及授權再提各自PR；來源改變須重產補丁並更新manifest，不盲套舊Patch。公司權威修訂及生效程序依[DEC0016](../../../../../10_decisions/2026-12-15-ai-governance-modes-and-authorization.md)，相關索引待保存不自行阻止HQ已符合條件的正式生效。
