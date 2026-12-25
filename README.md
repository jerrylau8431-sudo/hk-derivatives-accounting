# 香港衍生工具產品的會計處理

> Hong Kong Accounting Treatment for Derivative Instruments
>
> 以 HKFRS 9《金融工具》為核心，配合 HKFRS 13《公允價值計量》、HKFRS 7《金融工具：披露》及 HKAS 32《金融工具：呈列》，用中文整理衍生工具的確認、計量、對沖會計、例子分錄及披露要點。

## 這個專案解決什麼問題？

衍生工具處理最容易混淆的地方，通常不是公式，而是判斷次序：

1. 它是否符合衍生工具的定義？
2. 是否屬於嵌入式衍生工具，需要分拆？
3. 初始及後續應如何計量？
4. 有沒有指定為對沖工具，並符合對沖會計條件？
5. 公允價值變動應入損益（P&L）還是其他全面收益（OCI）？
6. 財務報表要披露什麼？

本專案把上述判斷整理成可快速查閱的筆記、決策流程、數字例子及簡單 Python 計算工具。

## 內容

- [01 — 基本概念及適用準則](docs/01-concepts.md)
- [02 — 確認及計量](docs/02-recognition-measurement.md)
- [03 — 對沖會計](docs/03-hedge-accounting.md)
- [04 — 例子及分錄](docs/04-examples-journal-entries.md)
- [05 — 呈列及披露清單](docs/05-presentation-disclosure.md)
- [06 — 更多數字例子](docs/06-numeric-examples.md)
- [07 — 更多衍生工具產品：TRS、FCN 等](docs/07-more-derivative-products.md)
- [快速決策流程](docs/decision-flow.md)
- [Python 計算例子](examples/derivatives_calculator.py)
- [數字例子重算腳本](examples/numeric_examples.py)
- [TRS / FCN 等產品數字重算腳本](examples/products_examples.py)
- [Excel 計算模板](templates/README.md)

## 一句話總結

> 衍生工具一般按公允價值計量，公允價值變動計入損益（FVTPL）；
> 只有在正式指定並符合 HKFRS 9 對沖會計條件時，才可按現金流量對沖、公允價值對沖或海外業務淨投資對沖的規則處理。

## 適用範圍

常見產品包括：

- 外匯遠期合約（FX forward）
- 利率掉期（interest rate swap）
- 貨幣掉期（cross-currency swap）
- 期權（option）
- 期貨（futures）
- 嵌入式衍生工具（embedded derivative）
- 總回報掉期（TRS）、固定票息票據（FCN）、股票掛鈎票據（ELN）
- 信用違約掉期（CDS）、利率 cap / floor、swaption
- 商品掉期、accumulator、雙幣投資（DCI）

## 重要聲明

本專案只作學習及工作參考，不構成會計、審計、稅務或投資意見。實際處理必須查閱 HKICPA 發布的最新 HKFRS 原文、合約條款及公司的會計政策；重大或複雜交易應諮詢合資格專業人士。

## 快速開始

```bash
python3 examples/derivatives_calculator.py
```

