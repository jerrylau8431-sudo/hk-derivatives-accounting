"""建立衍生工具會計 Excel 計算模板。

用法：
    pip install openpyxl
    python3 templates/build_excel_template.py

輸出：
    templates/derivatives_accounting_template.xlsx

黃色格是輸入，藍色格是公式結果。教學用途，不取代正式估值。
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
RESULT_FILL = PatternFill("solid", fgColor="DDEBF7")
TITLE_FONT = Font(bold=True, size=14)
HEADER_FONT = Font(bold=True)
MONEY = '#,##0.00'
PERCENT = '0.0000%'


def setup_sheet(ws, title: str) -> None:
    ws["A1"] = title
    ws["A1"].font = TITLE_FONT
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 24
    ws.column_dimensions["C"].width = 52
    ws["A2"] = "項目"
    ws["B2"] = "金額／輸入"
    ws["C2"] = "說明"
    for cell in ("A2", "B2", "C2"):
        ws[cell].font = HEADER_FONT


def add_row(ws, row: int, label: str, value, note: str = "",
            *, is_input: bool = False, is_result: bool = False,
            number_format: str = MONEY) -> None:
    ws.cell(row=row, column=1, value=label)
    cell = ws.cell(row=row, column=2, value=value)
    cell.number_format = number_format
    if is_input:
        cell.fill = INPUT_FILL
    if is_result:
        cell.fill = RESULT_FILL
        cell.font = HEADER_FONT
    ws.cell(row=row, column=3, value=note)
    ws.cell(row=row, column=3).alignment = Alignment(wrap_text=True)


def build(output: Path) -> None:
    wb = Workbook()

    # 說明
    ws = wb.active
    ws.title = "使用說明"
    ws["A1"] = "香港衍生工具會計 — Excel 計算模板"
    ws["A1"].font = TITLE_FONT
    ws.column_dimensions["A"].width = 100
    notes = [
        "黃色格：輸入，可按實際合約條款修改。",
        "藍色格：公式結果，請勿直接覆寫。",
        "本模板配合 docs/06-numeric-examples.md 及 docs/07-more-derivative-products.md 使用。",
        "簡化教學模型：忽略或簡化折現曲線、波幅、信用風險調整（CVA/DVA）、稅務及交易成本。",
        "正式財務報告必須使用經核實的估值模型、市場輸入值及 HKFRS 原文。",
        "工作表：FX遠期、利率掉期、期權、TRS、FCN投資者、FCN發行人、CDS及Cap。",
    ]
    for i, text in enumerate(notes, start=3):
        ws.cell(row=i, column=1, value=text)

    # FX 遠期
    ws = wb.create_sheet("FX遠期")
    setup_sheet(ws, "外匯遠期（買入外幣，非對沖會計 FVTPL）")
    add_row(ws, 3, "外幣名義金額", 200_000, "例：USD 200,000", is_input=True)
    add_row(ws, 4, "合約匯率（每單位外幣兌港幣）", 7.80, "", is_input=True, number_format='0.0000')
    add_row(ws, 5, "市場遠期匯率", 7.86, "期末市場遠期匯率", is_input=True, number_format='0.0000')
    add_row(ws, 6, "折現因子", 1.00, "簡化例子用 1；正式估值應折現", is_input=True, number_format='0.0000')
    add_row(ws, 7, "期初公允價值", 0, "正數為資產，負數為負債", is_input=True)
    add_row(ws, 8, "期末公允價值", "=B3*(B5-B4)*B6", "正數確認衍生工具資產；負數確認負債", is_result=True)
    add_row(ws, 9, "本期損益（FVTPL）", "=B8-B7", "收益為正，損失為負", is_result=True)

    # 利率掉期
    ws = wb.create_sheet("利率掉期")
    setup_sheet(ws, "利率掉期簡化估值（支付固定、收取浮動）")
    add_row(ws, 3, "名義金額 (HK$)", 10_000_000, "", is_input=True)
    add_row(ws, 4, "合約固定利率", 0.03, "", is_input=True, number_format=PERCENT)
    add_row(ws, 5, "市場固定利率", 0.025, "同時用作簡化折現率", is_input=True, number_format=PERCENT)
    add_row(ws, 6, "尚餘年期（年，每年結算一次）", 2, "", is_input=True, number_format='0')
    add_row(ws, 7, "每年多付金額", "=B3*(B4-B5)", "正數代表支付高於市場的固定利率", is_result=True)
    add_row(ws, 8, "公允價值負債金額", "=-PV(B5,B6,B7)", "簡化折現；正式估值用完整利率曲線", is_result=True)
    add_row(ws, 9, "公允價值（資產正／負債負）", "=-B8", "現金流量對沖有效部分入 OCI，否則入損益", is_result=True)

    # 期權
    ws = wb.create_sheet("期權")
    setup_sheet(ws, "買入認沽期權")
    add_row(ws, 3, "期權金 (HK$)", 15_000, "", is_input=True)
    add_row(ws, 4, "行使價", 50, "", is_input=True)
    add_row(ws, 5, "標的現價", 44, "", is_input=True)
    add_row(ws, 6, "數量", 10_000, "", is_input=True, number_format='#,##0')
    add_row(ws, 7, "內在價值", "=MAX(B4-B5,0)*B6", "認沽期權：max(行使價-現價,0)×數量", is_result=True)
    add_row(ws, 8, "期末公允價值（估值輸入）", 63_000, "內在價值 + 時間價值", is_input=True)
    add_row(ws, 9, "時間價值", "=B8-B7", "", is_result=True)
    add_row(ws, 10, "期末重估收益／（損失）", "=B8-B3", "非對沖會計下計入損益", is_result=True)
    add_row(ws, 11, "現金行使累計損益", "=B7-B3", "收取內在價值減期權金", is_result=True)

    # TRS
    ws = wb.create_sheet("TRS")
    setup_sheet(ws, "TRS 總回報掉期（收取總回報）")
    add_row(ws, 3, "參考股票數量", 50_000, "", is_input=True, number_format='#,##0')
    add_row(ws, 4, "起始價格", 100, "", is_input=True)
    add_row(ws, 5, "期末價格", 108, "", is_input=True)
    add_row(ws, 6, "每股股息", 2, "", is_input=True)
    add_row(ws, 7, "融資年利率", 0.045, "例如 HIBOR/SOFR + 利差", is_input=True, number_format=PERCENT)
    add_row(ws, 8, "期間（月）", 3, "", is_input=True, number_format='0')
    add_row(ws, 9, "名義金額", "=B3*B4", "", is_result=True)
    add_row(ws, 10, "價格回報", "=B3*(B5-B4)", "", is_result=True)
    add_row(ws, 11, "股息回報", "=B3*B6", "", is_result=True)
    add_row(ws, 12, "融資成本", "=B9*B7*B8/12", "", is_result=True)
    add_row(ws, 13, "淨應收／（應付）結算金額", "=B10+B11-B12", "正數為衍生工具資產，負數為負債", is_result=True)

    # FCN 投資者
    ws = wb.create_sheet("FCN投資者")
    setup_sheet(ws, "FCN 固定票息票據（投資者，整體 FVTPL）")
    add_row(ws, 3, "本金 (HK$)", 1_000_000, "", is_input=True)
    add_row(ws, 4, "年票息率", 0.08, "", is_input=True, number_format=PERCENT)
    add_row(ws, 5, "年期（月）", 3, "", is_input=True, number_format='0')
    add_row(ws, 6, "每月票息", "=B3*B4/12", "", is_result=True)
    add_row(ws, 7, "票息總額", "=B6*B5", "", is_result=True)
    add_row(ws, 8, "期末公允價值（除息後，估值輸入）", 985_000, "", is_input=True)
    add_row(ws, 9, "公允價值變動", "=B8-B3", "與票息收益分開呈列，避免重複", is_result=True)
    add_row(ws, 10, "knock-in 後股票交收價值（情境輸入）", 720_000, "最壞情境分析", is_input=True)
    add_row(ws, 11, "股票交收相對本金損失", "=B10-B3", "未計已收票息", is_result=True)
    add_row(ws, 12, "股票交收連票息淨結果", "=B11+B7", "", is_result=True)

    # FCN 發行人
    ws = wb.create_sheet("FCN發行人")
    setup_sheet(ws, "FCN 發行人（主合約債務 + 嵌入式衍生工具分拆，1 年期）")
    add_row(ws, 3, "發行所得款項 (HK$)", 1_000_000, "", is_input=True)
    add_row(ws, 4, "嵌入式認沽期權初始公允價值", 35_000, "衍生工具負債", is_input=True)
    add_row(ws, 5, "主合約債務初始金額", "=B3-B4", "", is_result=True)
    add_row(ws, 6, "年票息率", 0.08, "", is_input=True, number_format=PERCENT)
    add_row(ws, 7, "到期支付（本金+票息）", "=B3*(1+B6)", "假設 1 年期、到期一次支付", is_result=True)
    add_row(ws, 8, "主合約實際利率", "=B7/B5-1", "", is_result=True, number_format=PERCENT)
    add_row(ws, 9, "利息支出", "=B5*B8", "", is_result=True)
    add_row(ws, 10, "現金票息", "=B3*B6", "", is_result=True)
    add_row(ws, 11, "主合約債務攤銷增加", "=B9-B10", "", is_result=True)
    add_row(ws, 12, "到期前主合約債務帳面金額", "=B5+B11", "應等於本金（未計票息應付）", is_result=True)

    # CDS 及 Cap
    ws = wb.create_sheet("CDS及Cap")
    setup_sheet(ws, "CDS 信用違約掉期及利率 Cap")
    add_row(ws, 3, "CDS 名義金額 (HK$)", 10_000_000, "", is_input=True)
    add_row(ws, 4, "CDS 年保費率", 0.02, "", is_input=True, number_format=PERCENT)
    add_row(ws, 5, "CDS 每季保費", "=B3*B4/4", "", is_result=True)
    add_row(ws, 6, "信用事件回收率", 0.40, "", is_input=True, number_format=PERCENT)
    add_row(ws, 7, "CDS 信用事件賠償", "=B3*(1-B6)", "", is_result=True)
    add_row(ws, 8, "Cap 名義金額 (HK$)", 10_000_000, "", is_input=True)
    add_row(ws, 9, "Cap 行使利率", 0.035, "", is_input=True, number_format=PERCENT)
    add_row(ws, 10, "市場利率", 0.045, "", is_input=True, number_format=PERCENT)
    add_row(ws, 11, "期間（年）", 0.25, "3 個月 = 0.25", is_input=True, number_format='0.00')
    add_row(ws, 12, "Cap 收取金額", "=B8*MAX(B10-B9,0)*B11", "", is_result=True)

    for sheet in wb.worksheets:
        sheet.sheet_properties.pageSetUpPr.fitToPage = True
        sheet.page_setup.fitToWidth = 1
        sheet.page_setup.fitToHeight = 0
        sheet.print_title_rows = '1:2'

    output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output)
    print(f"已建立 {output}")


if __name__ == "__main__":
    build(Path(__file__).with_name("derivatives_accounting_template.xlsx"))
