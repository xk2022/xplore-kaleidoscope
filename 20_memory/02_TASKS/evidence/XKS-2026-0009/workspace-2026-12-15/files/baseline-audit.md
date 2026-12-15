# Phase 0 補充獨立查核：DEC0011／治理庫遠端保存基線

查核者 `/root/publication_audit`；2026-12-14 UTC；全程只讀，未改設定、未觸發CI。GitHub plugin不能列 workflow collections，該項改用已授權 `gh api` GET；未讀取任何secret值。

## DEC0011 真實合併與缺證

| 項目 | xplore-kaleidoscope PR72 | company-brain-docs PR30 |
| --- | --- | --- |
| PR URL | https://github.com/xk2022/xplore-kaleidoscope/pull/72 | https://github.com/xk2022/company-brain-docs/pull/30 |
| merged_at UTC | `2026-12-12T14:47:20Z` | `2026-12-12T14:47:17Z` |
| Taipei | `2026-12-12T22:47:20+08:00` | `2026-12-12T22:47:17+08:00` |
| approved candidate Head | `90095b5a73c4f2162ee0ffce13ab6dfdb0fc7f91` | `38167966fa2abe327e72a27ec54cfa7c070d44f9` |
| actual merge | `1054f2d5fa9908c6970defc0a7ca467c15554f65` | `3aaa89181347a59e90df83c40074af53b1327930` |
| actual Tree | `4e0b966e0b343692b96c9b413080107304095327` | `d687fac9b3dd083fdce524ab958453b0819f9028` |
| actual first parent | `99a11f13f2a80b669ae644e4b2dd4bc8664ede99` | `9c9235aeae78e29a7982a54099149026261099c1` |
| actual second parent | exact Head above | exact Head above |

兩個 actual merge message 均明記「CHAIRMAN-APPROVED：經董事長 2026-12-12 22:47 核准，由首席私人管家代為合併。」故可證明真實標準雙親合併及合併紀錄所載管理核准；兩 PR issue comments 與 reviews 均 `[]`，未找到符合 DOC0046 §1.3 的 exact `CHAIRMAN-APPROVED <full Head SHA>` 留言或獨立 QA／Security 結果。不能把 merge message 冒稱該格式留言或完整治理 Gate PASS。

DEC0011 ADR仍 `publication_status: candidate`（:8）、:16條件式未生效、:57「本PR僅開立不合併」；index仍候選，與已合併事實不一致；分類為**歷史文字未同步＋獨立覆核與歷史讀回證據不足**。本輪固定 Head／actual Merge／current main 的 ADR 完整內容SHA256相同 `58f06f30fda6e8b7f454f9d5b783cff24055d1eca8ae5e274903dd8238f3429f`，此為本輪讀回，不回填歷史完成時間。採用此安全基準不代表套用任何既有專案的風險接受單；其他repo需個別查適用性與修補狀態。

## 當下遠端讀回

| 檢查 | xplore-kaleidoscope | company-brain-docs |
| --- | --- | --- |
| Repo ID / visibility | `1431260636` / private | `1489455680` / private |
| caller permission | admin=true / push=true | admin=true / push=true |
| main SHA | `63c8584a6e0133a313a72ffe245a948fad693b01` | `3aaa89181347a59e90df83c40074af53b1327930` |
| main Tree | `8d327b561c58bb87210d9d1f8fa956ee73987de4` | `d687fac9b3dd083fdce524ab958453b0819f9028` |
| allow_merge_commit | true | true |
| allow_squash_merge / allow_rebase_merge | false / false | false / false |
| delete_branch_on_merge / allow_auto_merge | false / false | false / false |
| branch main metadata | protected=false；required contexts/checks=[] | 同左 |
| GET branches/main/protection | 403 Resource not accessible by integration；UNKNOWN | 同左 |
| GET rulesets?includes_parents=true | 403 **Upgrade to GitHub Pro or make this repository public to enable this feature.** | 同左 |
| fixed main native check-runs | total_count=0 / [] | total_count=0 / [] |
| fixed main commit statuses | total_count=0 / []；aggregate state=pending | 同左 |
| current main .github/workflows tracked files | 0 | 0 |
| workflow registry | URL Audit ID `431213355` active，path `.github/workflows/url-audit.yml` | total_count=0 |
| workflow history latest run | `47244751329`，2026-12-04T01:35:30Z，pull_request，failure，docs/infra-001-ci-governance；非本任務 | total_count=0 |
| hooks list | 403 Resource not accessible by integration；UNKNOWN | 同左 |
| Actions permissions | 403 Resource not accessible by integration；UNKNOWN | 同左 |

上述 endpoints 為 `https://api.github.com/repos/xk2022/<repo>` 下對應唯讀路徑。Repo metadata中admin=true不代表整合token擁有administration讀取能力。rulesets原生升級訊息可支持免費私有庫方案限制，**不是保護已啟用，也不是補償已完成**。check-runs=[]、statuses=[]僅說該固定commit未產生實際檢查，不是CI_PASS，不代表未來PR沒有required check。

xplore URL Audit 的舊 workflow 在 `ab840735b4c74d367ccd1714cfbad025f8d10c22` 已刪檔，原 trigger `on: [push]`；目前main無該檔、候選若不帶回 `.github` 可確認無本樹原生workflow定義。registry `active` 必須原樣揭露，不得宣稱已停用。歷史其他工作分支仍可能帶workflow，不能推廣為全repo所有refs皆無觸發。

## 可沿用與仍未知的外部安全基線

- xplore：PR42/43 body中已有管理者人工確認本公司純文件庫沒有本次遠端保存外部副作用、明確解除INTEGRATION_NOT_VERIFIED；V9 PR43明確沿用。範圍僅此公司庫、普通doc工作分支保存、未變且有效；原403仍UNKNOWN。若主執行確認本次refs／設定未變、無異常，可沿用，不需重複全查。
- brain：完整main及Git history未找到逐repo一次性人工無副作用基線；PR搜尋「基線」「Webhooks」零結果，「外部」僅找到資料禁止條文與權限規範，不是部署／Agent／DB／計費設定確認。workflow0、run0無法證明GitHub Apps、外部Preview／Agent／Autofix／DB integrations不存在。
- 因此brain **外部整合基線證據仍不足**。最小補救是管理者提供既有有效基線連結，或只確認此private純文件庫之本次doc/* push／PR不會啟動未授權部署、Agent修改、DB分支/Migration或費用；不要求給token、不需採購或改外部設定、不擴大停止其他安全獨立工作。若有此證據，保存至既有PR／工單即可。

本查核不對任何PR預填COMPENSATING_CONTROL_PASS；本次B級PR仍待獨立QA／Security、固定Base/Head/MergeTree、董事長精確SHA核准、合併後實際遠端讀回。
