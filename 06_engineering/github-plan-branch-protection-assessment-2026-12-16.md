---
status: 已生效
approved_on: "2026-12-16"
approval_evidence: "董事長 2026-12-16 15:43 裁示維持免費方案；[PR #115 CHAIRMAN-APPROVED 3aadf0b](https://github.com/xk2022/xplore-kaleidoscope/pull/115#issuecomment-7763628349)"
---
# GitHub 方案與分支保護評估報告（2026-12-16）

> **狀態：已生效**｜核准日：2026-12-16｜證據：董事長 2026-12-16 15:43 裁示維持免費方案；[PR #115 CHAIRMAN-APPROVED 3aadf0b](https://github.com/xk2022/xplore-kaleidoscope/pull/115#issuecomment-7763628349)

- 撰寫：XK 系統架構部（ARCHITECT_AGENT）｜派工：XK SYSTEM 總經理 Marcus（董事長 2026-12-16 15:35 裁示）
- 狀態：已生效（結論依董事長 2026-12-16 15:43 裁示，PR #115 核准合併）；**不構成升級、遷移或任何支出授權**。

> **結論（董事長 2026-12-16 15:43 裁示，經 XK SYSTEM 總經理轉達）：維持 GitHub 免費方案，不升級 Pro、不轉組織，繼續採合併前人工替代紀錄。** 升級 Pro 與轉 Organization＋Team 均為「暫不採用」。以下原分析保留，供日後參考。
- 查詢日期：2026-12-16（Asia/Taipei）。匯率：1 USD = 33.165 TWD；所有金額**稅另計**。
- 方法：全部唯讀（`gh api` GET、`gh repo list`、官方網頁讀取）；未升級方案、未變更任何設定。
- 關聯規範：[分支保護替代紀錄規範](branch-protection-substitute-record.md)

## 1. 現況盤點（唯讀）

| 項目 | 結果 | 依據 |
| --- | --- | --- |
| 帳號 | `xk2022`，個人帳號（`type: User`） | `gh api user` |
| 所屬組織 | 0 個（`gh api user/orgs` 回空陣列） | `gh api user/orgs` |
| 目前方案 | API 未回傳 `plan` 欄位（權杖無對應讀取範圍）；分支保護 API 回「Upgrade to GitHub Pro or make this repository public to enable this feature.」，**推定為 GitHub Free**（未由帳號設定頁直接確認） | `gh api user`；分支保護 API |
| 私有倉庫 | **52** 個（其中 1 個已封存） | `gh repo list xk2022 --visibility private` |
| 公開倉庫 | 11 個 | `gh repo list xk2022` |
| 分支保護／rulesets | `xplore-kaleidoscope` 的 main、uat、release/uat、release/prod、dev 保護查詢及 rulesets 查詢皆 HTTP 403 | `repos/.../branches/<branch>/protection`、`repos/.../rulesets` |
| 外部協作者 | 3 個私有倉庫有外部協作者（共 5 個不重複帳號） | `repos/xk2022/<repo>/collaborators?affiliation=outside` |

## 2. 官方價格與功能

| 方案 | 適用帳號 | 價格 | 私有倉庫原生保護 | 來源 |
| --- | --- | --- | --- | --- |
| GitHub Free | 個人／組織 | USD 0 | 不提供：分支保護與 rulesets 在 Free 只適用公開倉庫 | [github.com/pricing](https://github.com/pricing)；[About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)；[About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) |
| GitHub Pro | 個人帳號 | 官方 FAQ 載「GitHub Pro now has a reduced monthly price of $4」（4 月 14 日方案調整公告）；**github.com/pricing 目前未列出 Pro 價格**，現行價格待於帳號升級頁確認 | 提供：私有倉庫可用 protected branches、rulesets、required pull request reviewers、code owners | [FAQ about changes to GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/faq-about-changes-to-githubs-plans)；[GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans)；protected branches／rulesets 文件同上 |
| GitHub Team | 組織帳號 | USD 4 per user / month | 提供：私有倉庫可用 protected branches、rulesets、required reviewers、code owners；另有團隊審查者、排程提醒 | [github.com/pricing](https://github.com/pricing)；[GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans) |
| GitHub Enterprise | 企業帳號 | USD 21 per user / month（僅列參考） | 提供 | [github.com/pricing](https://github.com/pricing) |

年繳：官方 FAQ 提及 Pro／Team 有年繳方案，但年繳金額**未確認**。以下年費以「月費 × 12」估算，未含可能的年繳折扣。

## 3. 費用估算

| 方案 | 假設 | 月費 USD | 月費 TWD | 年費 USD（×12 估算） | 年費 TWD |
| --- | --- | --- | --- | --- | --- |
| Free＋人工替代紀錄 | 現況 | 0 | 0 | 0 | 0 |
| GitHub Pro（個人帳號 xk2022） | 個人帳號單一方案，不按倉庫或人數計費 | 4（依 FAQ，現行價格待確認） | 132.66 | 48 | 1,591.92 |
| Organization＋Team | 假設 1 個席次（僅董事長帳號為組織成員） | 4 | 132.66 | 48 | 1,591.92 |
| Organization＋Team | 若 5 個外部協作者都成為付費席次（是否計費**未確認**） | 24 | 795.96 | 288 | 9,551.52 |

- Pro 是否涵蓋帳號下全部私有倉庫：保護功能以倉庫為單位設定，Pro 為個人帳號方案；是否所有 52 個私有倉庫皆適用，依官方說明「public and private repositories with GitHub Pro」推定為是，實際仍以升級後逐倉設定結果為準。
- 稅：以上皆未含稅。

## 4. 能力比較

| 維度 | Free＋替代紀錄 | Pro（個人） | Org＋Team |
| --- | --- | --- | --- |
| 禁止 Force Push／刪除分支 | 僅靠流程與紀錄 | 平台強制（預設禁止） | 平台強制 |
| 要求經 PR 合併 | 流程要求 | 可設定（rulesets／保護規則） | 可設定 |
| Required reviews | 以 PR COMMENT 覆核替代 | 可設定；但**PR 作者不能核准自己的 PR**，單一帳號 `xk2022` 下若所有 PR 皆由同一帳號開立，將無法取得他人核准而卡住合併 | 可用團隊審查者，但仍需另一個具寫入權的帳號審查 |
| Required status checks | 無平台強制 | 可設定；需有實際 CI 檢查，公司文件庫 main 禁止 CI | 同左 |
| Code owners | 無 | 可用 | 可用 |
| 管理員繞過 | 不適用 | 預設管理員可繞過，需勾選「Do not allow bypassing」才套用到管理員；個人帳號的繞過清單限制見官方文件 | 可設定繞過角色／團隊 |
| 組織層級 rulesets | 無 | 無（rulesets 跨倉組織層級限 Team／Enterprise） | 可跨倉套用（組織層級限 Enterprise 的部分未確認細節） |
| 稽核性 | 依人工留言完整性 | 平台設定可查、強制執行 | 平台設定＋組織權限分級 |

來源：[About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)、[About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)、[Approving a pull request with required reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews)（查詢日期 2026-12-16）。

## 5. 人工替代紀錄的風險

1. **無技術強制**：替代紀錄是事後留痕，平台不會阻擋直接 Push、Force Push 或刪除分支；所有助理共用 `xk2022` 帳號，技術上都能寫入。
2. **人為疏失**：漏留、欄位缺漏、Head 變動後未重留、SHA 抄錯或沿用舊紀錄。
3. **稽核性**：需逐張 PR 人工比對留言時間、SHA 與合併時間；留言可被編輯，完整性不如平台設定與稽核紀錄。
4. **單帳號限制**：所有角色使用同一 GitHub 帳號，「誰留、誰合併」只能靠留言內容辨識。
5. **補償期限**：XK-DOC-0046 §1.1 要求補償例外有期限並定期複核，持續產生人工成本。

## 6. 遷移成本（個人帳號轉組織）

依 [Transferring a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository)（查詢日期 2026-12-16）：

| 項目 | 官方說明 | 對 XK 的影響 |
| --- | --- | --- |
| 倉庫 URL | 舊位置連結會自動轉址；但若在舊位置新建同名倉庫或 fork，轉址會永久失效 | 52 個私有＋可能的公開倉庫 URL 變更；文件、PR 連結、各助理設定需盤點 |
| Webhooks、secrets、deploy keys | 轉移後仍保留關聯 | 影響較小 |
| Issues／PR 指派 | 轉到組織時，非組織成員的指派會被清除 | 影響待盤點 |
| 協作者 | 原擁有者轉為協作者，其他協作者保留；轉入後套用組織預設權限 | 3 個私有倉庫的外部協作者權限需重核 |
| GitHub Pages | Pages 連結不轉址 | 使用 Pages 的倉庫**未確認** |
| Packages | 可能隨轉或失去連結，視 registry 而定 | **未確認** |
| GitHub Actions | 官方僅提及 Marketplace action 名稱保留條件；轉移對 workflow、OIDC、環境密鑰的影響 | **未確認** |
| 外部整合 | Render、Cloudflare、Neon 等以倉庫 URL／GitHub App 安裝連結的整合是否需重新授權 | **未確認** |
| 權限模型 | 組織有 base permissions、團隊、outside collaborators 等設定 | 需重新設計，屬新增管理負擔 |
| 費用 | 依席次計費 | 席次定義與外部協作者是否計費**未確認** |

轉組織需逐倉轉移並全面盤點整合，成本明顯高於在個人帳號升級 Pro。

## 7. 架構部建議

0. **董事長裁示（2026-12-16 15:43）**：維持 GitHub 免費方案，不升級 Pro、不轉組織，繼續採合併前人工替代紀錄。
1. **升級 GitHub Pro（個人帳號）：暫不採用（董事長 12/16 15:43 裁示維持免費方案）**。原架構部建議（保留供日後參考）：升級 Pro，在各私有倉庫的 `main`、`release/*`（及董事長指定的 `uat`）啟用原生保護：禁止 Force Push、禁止刪除分支、要求經 PR 合併，並勾選套用到管理員。費用約 USD 4／月（約 TWD 132.66，稅另計；現行價格待確認），不必搬移倉庫。
2. **Required reviews 暫不啟用**：單一帳號下 PR 作者不能核准自己的 PR，啟用會卡住合併；維持現行 PR COMMENT 覆核與 `CHAIRMAN-APPROVED <SHA>`。
3. **人工替代紀錄為現行做法**：依上述裁示繼續採合併前人工替代紀錄。原建議（保留供日後參考）：升級前及升級後尚未逐倉完成設定前續用替代紀錄；原生保護啟用並驗收後，依 XK-DOC-0046 §1.1 停止沿用補償。
4. **轉 Organization＋Team：暫不採用（董事長 12/16 15:43 裁示維持免費方案）**。原架構部分析（保留供日後參考）：不建議現階段轉組織，保護能力與 Pro 相近，但需搬移倉庫、重設權限與整合，成本與風險較高；待需要多人帳號分權、團隊審查或組織層級管理時再評估。
5. 原生保護**不能取代**董事長逐次核准與合併權限規定；平台保護與公司流程並行。

## 8. 需董事長拍板

1. 是否升級 GitHub Pro：**已裁示：暫不採用**（董事長 2026-12-16 15:43 裁示維持免費方案）。
2. 啟用原生保護的倉庫範圍（全部 52 個私有倉庫，或先套用主要公司庫與進行中專案倉）與分支範圍（`main`、`release/*`，是否含 `uat`）。
3. 是否勾選「套用到管理員」（建議勾選，否則管理員仍可繞過）。
4. 是否考慮 Organization＋Team：**已裁示：暫不採用**（董事長 2026-12-16 15:43 裁示維持免費方案、不轉組織）。
5. ~~過渡期間替代紀錄的適用分支範圍~~：**已依 12/16 15:51 新規範定案**（dev、sit、uat、release/*、main 合併前皆留；填寫人依分支區分，見[分支保護替代紀錄規範](branch-protection-substitute-record.md) §2、§3、§9，合併權限正文引用 PR #116）。

## 9. 未確認項目

- 帳號目前方案未由設定頁直接確認（推定 Free）。
- GitHub Pro 現行價格：僅見官方 FAQ 的 USD 4／月，pricing 頁未列。
- Pro／Team 年繳金額。
- Team 席次計算是否包含外部協作者。
- 轉組織對 GitHub Actions、Pages、Packages 及外部部署整合的影響。
