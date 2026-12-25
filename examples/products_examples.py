"""重算 docs/07-more-derivative-products.md 的數字。"""


def check(name: str, actual: float, expected: float) -> None:
    assert abs(actual - expected) < 0.01, f"{name}: {actual} != {expected}"
    print(f"{name}: HK${actual:,.2f}")


# TRS
check("TRS 價格回報", 50_000 * (108 - 100), 400_000)
check("TRS 股息回報", 50_000 * 2, 100_000)
check("TRS 融資成本", 5_000_000 * 0.045 * 3 / 12, 56_250)
check("TRS 淨應收", 400_000 + 100_000 - 56_250, 443_750)
check("TRS 股價跌至92淨支付", -(50_000 * (92 - 100) + 100_000 - 56_250), 356_250)

# FCN 投資者
check("FCN 每月票息", 1_000_000 * 0.08 / 12, 6_666.67)
check("FCN 三期票息", 1_000_000 * 0.08 / 4, 20_000)

# FCN 發行人
check("FCN 主合約初始金額", 1_000_000 - 35_000, 965_000)
eir = 1_080_000 / 965_000 - 1
print(f"FCN 主合約實際利率: {eir:.4%}")
check("FCN 發行人利息支出", 965_000 * eir, 115_000)

# CDS
check("CDS 每季保費", 10_000_000 * 0.02 / 4, 50_000)
check("CDS 信用事件賠償", 10_000_000 * (1 - 0.40), 6_000_000)

# Cap
check("利率 cap 收取金額", 10_000_000 * (0.045 - 0.035) * 3 / 12, 25_000)

# Accumulator
check("Accumulator 支付金額", 2_000 * 90, 180_000)
check("Accumulator 股票市值", 2_000 * 75, 150_000)
check("Accumulator 即時損失", 180_000 - 150_000, 30_000)

# DCI
check("DCI 存款港幣金額", 100_000 * 7.80, 780_000)
check("DCI 一個月利息", 780_000 * 0.06 / 12, 3_900)

print("\n全部數字核對通過。")
