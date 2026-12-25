# Excel 計算模板

## 內容

`derivatives_accounting_template.xlsx` 包括以下工作表：

- 使用說明
- FX遠期
- 利率掉期
- 期權
- TRS
- FCN投資者
- FCN發行人
- CDS及Cap

黃色格是輸入，藍色格是公式結果。預設數字與 `docs/06-numeric-examples.md` 及 `docs/07-more-derivative-products.md` 的例子一致。

## 重新產生模板

```bash
pip install openpyxl
python3 templates/build_excel_template.py
```

產生的檔案會放在 `templates/derivatives_accounting_template.xlsx`。

## 注意

這是簡化教學模板，忽略或簡化折現曲線、波幅、信用風險調整（CVA/DVA）、稅務及交易成本。正式財務報告必須使用經核實的估值模型、市場輸入值及 HKFRS 原文。
