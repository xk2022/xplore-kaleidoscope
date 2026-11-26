---
id: XK-DOC-0061
kind: document
title: XK-KS-M2 文件遷移報告
status: reference
---

# XK-KS-M2 文件遷移報告

文件版本 1.0。來源版本 [`2f901ab8`](https://github.com/xk2022/xplore-kaleidoscope/tree/2f901ab8875d3b7993836b82d9eb967c2abc078d)。

## 盤點與去向

[M1 盤點](migration-inventory.csv)共 98 筆，本次建立 43 份新版，另外 55 份保留原址。[逐筆對照表](migration-map.csv)記錄原路徑、Git blob、新版路徑、文件 ID、版本及處理結果。

| 處理結果 | 文件數 |
| --- | ---: |
| 保留根目錄入口 | 1 |
| 已遷移 | 43 |
| 暫存資料待審 | 1 |
| 歷史快照原址保留 | 53 |

## 驗證

四項驗證各回報 0 個錯誤。43 份新版文件的 ID、來源與分類索引逐筆核對通過。

- 逐一比對 98 份來源的 Git blob，並核對新版 ID、來源、對照表及分類入口。
- 四項 M1 檢查涵蓋 YAML 欄位、Schema 與範例、ID 唯一性，以及 Markdown 庫內連結的目標路徑。舊稿沿用原始版本，歷史失效連結見 M1 盤點表。
- M1 盤點與本次來源版本之間內容有變動的文件：README.md。本次使用上述 Git 版本。
- 依本次來源的 Git blob 分組，內容完全相同的重複組數為 0。中英文及相近內容均分別保留。

## 待確認事項

`migration_pending_review` 表示保留原文、等待核對。下表列出帶有待核用語的來源行號，可回查上下文；範本與示例中的用語也列入。歷史英文 S01～S06 與現行 R01～R06 各依原始脈絡保留。

| 新版文件 | 原文行號 |
| --- | --- |
| [商業模式與營收目標](02_business/business-model.md) | [L19](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/01_company/%E5%95%86%E6%A5%AD%E6%A8%A1%E5%BC%8F%E8%88%87%E7%87%9F%E6%94%B6%E7%9B%AE%E6%A8%99.md#L19) |
| [客戶分類](02_business/customer-segmentation.md) | [L20](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/01_company/%E5%AE%A2%E6%88%B6%E5%88%86%E9%A1%9E.md#L20), [L32](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/01_company/%E5%AE%A2%E6%88%B6%E5%88%86%E9%A1%9E.md#L32) |
| [服務目錄](03_services/overview.md) | [L14](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/02_services/README.md#L14) |
| [客戶開發與需求訪談](03_services/customer-development.md) | [L12](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/02_services/%E5%AE%A2%E6%88%B6%E9%96%8B%E7%99%BC%E8%88%87%E9%9C%80%E6%B1%82%E8%A8%AA%E8%AB%87.md#L12) |
| [工程文件索引](06_engineering/overview.md) | [L12](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/README.md#L12) |
| [文件問答整合與驗收](06_engineering/ai-integration.md) | [L9](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/ai-integration.md#L9), [L16](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/ai-integration.md#L16) |
| [APP 測試與品質規範 v1.0](06_engineering/app-testing-standard.md) | [L13](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/app-testing-standard.md#L13) |
| [架構選擇與系統分工](06_engineering/architecture.md) | [L27](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/architecture.md#L27) |
| [任務、分支與合併](06_engineering/development-workflow.md) | [L5](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/development-workflow.md#L5), [L14](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/development-workflow.md#L14) |
| [測試、交付與發布](06_engineering/testing-and-release.md) | [L14](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/04_engineering/testing-and-release.md#L14) |
| [XK AI Business Assistant｜首次試用](04_products/ai-assistant.md) | [L3](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/ai-assistant.md#L3), [L8](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/ai-assistant.md#L8), [L14](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/ai-assistant.md#L14) |
| [服飾電商核心｜產品規劃](04_products/fashion-commerce.md) | [L5](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/fashion-commerce.md#L5), [L15](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/fashion-commerce.md#L15), [L16](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/05_projects/products/fashion-commerce.md#L16) |
| [接案與交付範本](11_templates/overview.md) | [L7](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/06_templates/README.md#L7) |
| [Codex 任務單](11_templates/codex-task.md) | [L30](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/06_templates/codex-task.md#L30) |
| [網站需求單](11_templates/website-brief.md) | [L18](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/06_templates/website-brief.md#L18) |
| [2026-11-19 經營與產品決議](10_decisions/2026-11-19.md) | [L21](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-19.md#L21), [L25](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-19.md#L25) |
| [2026-11-20 文件對齊決議](10_decisions/2026-11-20.md) | [L8](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L8), [L15](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L15), [L16](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L16), [L21](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L21), [L22](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L22), [L60](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L60), [L61](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L61), [L62](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L62), [L63](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L63), [L118](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L118), [L169](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-20.md#L169) |
| [2026-11-25 APP 工程規範決議](10_decisions/2026-11-25.md) | [L13](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-25.md#L13), [L19](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/2026-11-25.md#L19) |
| [公司決議](10_decisions/overview.md) | [L9](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/98_decisions/README.md#L9) |
| [公司文件工作索引](09_knowledge/work-index.md) | [L8](https://github.com/xk2022/xplore-kaleidoscope/blob/2f901ab8875d3b7993836b82d9eb967c2abc078d/doc/README.md#L8) |

客戶暫存資料保留於原址，是否收錄及可使用範圍待負責人確認。

## 舊連結校正

新版校正 31 處舊連結，無法判定的目標共 0 處。

| 來源文件 | 舊目標 | 核對後的來源 |
| --- | --- | --- |
| [XK-DOC-0025](01_company/overview.md) | `profile.md` | [profile.md](doc/01_company/profile.md) |
| [XK-DOC-0025](01_company/overview.md) | `business-model.md` | [business-model.md](doc/01_company/business-model.md) |
| [XK-DOC-0025](01_company/overview.md) | `roadmap.md` | [roadmap.md](doc/01_company/roadmap.md) |
| [XK-DOC-0026](01_company/profile.md) | `../archive/dbae396/doc/01_business-plan/week-01/00_company-profile-zh-tw.md` | [00_company-profile-zh-tw.md](doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-01/00_company-profile-zh-tw.md) |
| [XK-DOC-0027](02_business/business-model.md) | `../02_services/pricing.md` | [pricing.md](doc/02_services/pricing.md) |
| [XK-DOC-0027](02_business/business-model.md) | `../decisions/2026-11-19.md` | [2026-11-19.md](doc/98_decisions/2026-11-19.md) |
| [XK-DOC-0027](02_business/business-model.md) | `../archive/dbae396/doc/01_business-plan/week-01/04_revenue-model-zh-tw.md` | [04_revenue-model-zh-tw.md](doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-01/04_revenue-model-zh-tw.md) |
| [XK-DOC-0027](02_business/business-model.md) | `../archive/dbae396/doc/01_business-plan/week-01/04_revenue-model.md` | [04_revenue-model.md](doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-01/04_revenue-model.md) |
| [XK-DOC-0029](01_company/roadmap.md) | `../engineering/README.md` | [README.md](doc/04_engineering/README.md) |
| [XK-DOC-0029](01_company/roadmap.md) | `../projects/case-studies/README.md` | [README.md](doc/05_projects/case-studies/README.md) |
| [XK-DOC-0029](01_company/roadmap.md) | `../projects/README.md` | [README.md](doc/05_projects/README.md) |
| [XK-DOC-0029](01_company/roadmap.md) | `../archive/dbae396/doc/decisions/2026-11-20.md` | [2026-11-20.md](doc/99_archive/202611%5Bdbae396%5D/doc/decisions/2026-11-20.md) |
| [XK-DOC-0030](03_services/overview.md) | `customer-development.md` | [customer-development.md](doc/02_services/customer-development.md) |
| [XK-DOC-0030](03_services/overview.md) | `website-packages.md` | [website-packages.md](doc/02_services/website-packages.md) |
| [XK-DOC-0030](03_services/overview.md) | `pricing.md` | [pricing.md](doc/02_services/pricing.md) |
| [XK-DOC-0031](03_services/pricing.md) | `../archive/dbae396/doc/01_business-plan/week-01/03_pricing-strategy-zh-tw.md` | [03_pricing-strategy-zh-tw.md](doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-01/03_pricing-strategy-zh-tw.md) |
| [XK-DOC-0031](03_services/pricing.md) | `../archive/dbae396/doc/01_business-plan/week-01/03_pricing-strategy.md` | [03_pricing-strategy.md](doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-01/03_pricing-strategy.md) |
| [XK-DOC-0032](03_services/customer-development.md) | `pricing.md` | [pricing.md](doc/02_services/pricing.md) |
| [XK-DOC-0032](03_services/customer-development.md) | `website-packages.md` | [website-packages.md](doc/02_services/website-packages.md) |
| [XK-DOC-0032](03_services/customer-development.md) | `../archive/dbae396/doc/01_business-plan/week-01/05_customer-development-zh-tw.md` | [05_customer-development-zh-tw.md](doc/99_archive/202611%5Bdbae396%5D/doc/01_business-plan/week-01/05_customer-development-zh-tw.md) |
| [XK-DOC-0032](03_services/customer-development.md) | `../decisions/2026-11-20.md` | [2026-11-20.md](doc/98_decisions/2026-11-20.md) |
| [XK-SVC-0001](03_services/website-packages.md) | `pricing.md` | [pricing.md](doc/02_services/pricing.md) |
| [XK-SVC-0001](03_services/website-packages.md) | `../engineering/website-repository-naming.md` | [website-repository-naming.md](doc/04_engineering/website-repository-naming.md) |
| [XK-SVC-0001](03_services/website-packages.md) | `../templates/website-brief.md` | [website-brief.md](doc/06_templates/website-brief.md) |
| [XK-DOC-0033](05_brand/overview.md) | `brand-identity.md` | [brand-identity.md](doc/03_brand/brand-identity.md) |
| [XK-DOC-0033](05_brand/overview.md) | `color-palette.md` | [color-palette.md](doc/03_brand/color-palette.md) |
| [XK-DOC-0033](05_brand/overview.md) | `typography.md` | [typography.md](doc/03_brand/typography.md) |
| [XK-DOC-0033](05_brand/overview.md) | `../01_company/profile.md` | [profile.md](doc/01_company/profile.md) |
| [XK-DOC-0036](05_brand/brand-identity.md) | `../01_company/profile.md` | [profile.md](doc/01_company/profile.md) |
| [XK-DOC-0057](11_templates/proposal-and-quotation.md) | `../02_services/website-packages.md` | [website-packages.md](doc/02_services/website-packages.md) |
| [XK-DOC-0057](11_templates/proposal-and-quotation.md) | `../02_services/pricing.md` | [pricing.md](doc/02_services/pricing.md) |
