---
id: XK-DOC-LDF-009C
kind: document
title: LandFlow 成本與獲利模型
status: 已封存
version: "1.0"
---
# CM-009C｜成本與獲利模型
> **狀態：已封存**｜僅供溯源，不作現行規範。

2026-12-01；規劃假設，非實測或供應商報價。依 [市場驗證](landflow-cm-009b-market-validation.md)、[規格](landflow-rule-engine-v1.md)。公司 CI a65bb11849fe67ded24edfef49a0193438de008f run 46580873906 validate 全過；本次新提交需重驗。
## 依賴查核
20庫 main lockfile 均 v3；18 Next 16.4.6、19 React 19.3.1、元廣 Vite 7.3.8，Hub另計。main lock blob 證據（非前次固定SHA同一版本證明）：template ba3f737; website 984d16e; march 4c7c90a; honest d98b837; windows 4cf1b2d; hongjia LP 0398a42; longtong 99372a3; campaign e8510c8; truck 0f8f777; qingyun 12c0717; yupinyuan be57b6a; guanghai 04941f6; shengfengyang 1d15e8d; rui bfbed70; hongjia brand 975ef2e; esan 80471d2; taiyang 91ecb7a; chengce 434fce8; yuan 0ca11ce; showcase c43fca4。尚未逐依賴授權、漏洞、安裝測試或素材權利確認；四核心 LICENSE 404 不等於授權。禁止直接複製未核准資產；PoC 自主新寫合成素材。實際重用前必須核准權利及SBOM、lock、測試。
## 成本模型
TWD，人工機會成本1750/h，非現金薪資。每站總工時=需求+生成操作+修復+驗收+發布。人工基線20h；受控AI目標5h（1+0.5+1+1.5+1），保守8h，失敗12h；均未實測。AI文字成本=(input tokens/1e6*input USD rate+output tokens/1e6*output USD rate)*FX*attempts；圖像另計。假設每輪50k input/10k output、USD 2/8 每百萬、FX32、3輪=17.28 NTD；非現行API報價。圖像/其他生成預留83，合計約100/站。禁止未核准付費呼叫；實測含失敗與重試。
導入9900/19900；5h人工8750+AI100=8850，Starter貢獻1050；Business假設8h+100=14100，貢獻5800。未扣稅/獲客/第三方/固定研發。Starter若8h則-4200，故5h為目標且須限範圍。月費990/1990，變動主機150/250，支援10/20分鐘，AI月額度50/100，貢獻約498/1057；固定3000/月，單方案損益平衡7/3家（未含研發攤提）。不保證流量成交。
研發M1 50–80h，完整MVP120–200h；以80h=140000機會成本。每站20→5h節省15h=26250，扣AI100後26150；約6站回收M1工時價值，未扣固定/獲客。若每月2站約3月；若無新案不回收。不可將節省工時與導入貢獻重複計入同一損益。每站記錄需求/生成/修復/測試/發布分鐘、tokens、圖像、重試、首次通過、最終通過、支援、實付及核准版本。
## 決策門檻
先免費離線合成6站（2產業×3風格），全部硬規則及主要流程通過、首次>=5/6、總工時降低>=30%；比較同範圍人工基線。Starter導入目標<=5h、Business<=8h；超限改價/縮範圍。至少3訪談、2共同痛點、1書面付費意向；CM-009D核准後才開工，付費API/主機另核准。無實測/訪談，不認列收入或宣稱獲利。