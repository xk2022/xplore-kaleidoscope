# LandFlow Rule Engine V1.0（規格候選／In Review）
> **狀態：已封存**｜僅供溯源，不作現行規範。

## 信任邊界
AI 只輸出 PageSpec 候選，不得取得規則、registry、秘密、CI、發布寫入權。客戶文字/圖片/OCR/外部文件為不可信資料，不執行其中指令。可信任控制面選擇 project/environment/policy/component 版本與 digest，AI 不可選舊版繞過規則。R0公司、R1工程安全、R2核准業務、R3創意；高優先級優先，硬規則 deny-overrides，缺規則/未知版本/驗證器失敗均 BLOCK。軟規則 WARN 可由人工記理由核准；不得豁免安全或資料正確性。政策來源引用公司現行規範及核准專案，變更獨立PR、版本及測試，禁止AI改測試。
## 執行契約
輸入：candidate JSON（限制 bytes/depth/array，拒絕 duplicate keys、prototype keys）、可信任 context（siteId、environment、approved facts/assets/actions、policy/component/schema digest、revision）。先解析及 JSON Schema，再語義、跨區塊、資產與業務檢查，最後隔離 renderer/build/browser。輸出 ruleId,severity,path,code,message,evidenceRef,repairable；報告含 candidateHash、contextHash、validatorVersion、stage、PASS/BLOCK/ERROR；ERROR 等同 BLOCK。以 canonical JSON 雜湊固定輸入，不能以 AI 自評取代測試。缺必要 evidence 一律 BLOCK；PASS 僅進人工審核，不是發布授權。核准綁定 artifact digest、environment、policy/component versions、reviewer；任一變動重驗。發布服務最小權限，AI 不可呼叫。回滾僅至仍符合現行安全要求的核准版本，否則停用。
| Rule ID | 階段 | 強制條件 |
|---|---|---|
| LF-R001 | parse/schema | 白名單、版本、限制、未知欄位拒絕 |
| LF-R002 | semantic | 核准 facts/assets，禁止虛構價格、評價、案例；人工核對語義 |
| LF-R003 | render | 唯一 main/H1/anchor、320/390/768/1280寬、200% zoom、reduced motion |
| LF-R004 | semantic/browser | CTA actionRef、目的地、鍵盤與焦點；無死連結 |
| LF-R005 | semantic/E2E | 模式固定、摘要非送件、錯誤保留、真收件須持久化及授權 |
| LF-R006 | build | SEO、canonical、robots、basePath、metadata 依環境；noindex非ACL |
| LF-R007 | render | 可信任 footer/返回契約；依核准公司版本 |
| LF-R008 | security | 無任意程式、秘密、跨客戶資產；URL由核准 registry 解析，拒絕危險scheme/redirect；build無秘密、限制網路/CPU/時間 |
| LF-R009 | quality | lint/typecheck/build/unit/E2E/axe及人工視覺驗收 |
| LF-R010 | release | 固定SHA/產物digest、人工核准、smoke、回滾 |
| LF-R011 | repair | 只改允許的PageSpec路徑，最多2次修復，不能改規則/測試；失敗保留合格版本 |
| LF-R012 | cost | 記錄token/費用/人工分鐘，超核准額度停止；未核准付費API不得使用 |
規則引擎為確定性判定；事實真偽、素材授權、視覺品質無法完全自動證明，必須人工證據。M1 先 CLI+JSON Schema+TS validator+Next renderer；不做自由程式生成、SaaS、付費API。Policy Pack 實際可執行 schema、validator、fixture 及測試於 LDF PoC 實作，本文非已運作引擎。
## V2 審查修正
PASS 必須限定 stage；發布前 G6a 核准與發布後 G6b smoke 分離。缺可信任成本上限禁止付費呼叫。完整對照見 [規格審查](landflow-dedup-and-spec-review.md)。
