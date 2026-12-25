"""簡單衍生工具公允價值／損益示範計算。

注意：這是教學模型，不取代正式估值。正式估值應使用市場曲線、
折現、波幅、信用風險調整及經核實的定價模型。
"""


def fx_forward_value(notional_foreign: float, contract_rate: float,
                     market_forward_rate: float, discount_factor: float = 1.0) -> float:
    """買入外幣遠期合約的簡化公允價值（以本幣計）。

    contract_rate / market_forward_rate 均以「每 1 單位外幣兌本幣」表示。
    正數代表衍生工具資產，負數代表衍生工具負債。
    """
    return notional_foreign * (market_forward_rate - contract_rate) * discount_factor


def option_intrinsic_value(spot: float, strike: float, quantity: float,
                           option_type: str = "call") -> float:
    """期權內在價值（不包括時間價值）。"""
    if option_type == "call":
        return max(spot - strike, 0.0) * quantity
    if option_type == "put":
        return max(strike - spot, 0.0) * quantity
    raise ValueError("option_type must be 'call' or 'put'")


def pnl_from_fair_value_change(opening_fv: float, closing_fv: float) -> float:
    """非對沖會計下，FVTPL 衍生工具期間損益。"""
    return closing_fv - opening_fv


if __name__ == "__main__":
    fv = fx_forward_value(
        notional_foreign=100_000,
        contract_rate=7.80,
        market_forward_rate=7.88,
        discount_factor=0.99,
    )
    print(f"FX forward fair value: HK${fv:,.2f}")
    print(f"P&L if opening FV was HK$0: HK${pnl_from_fair_value_change(0, fv):,.2f}")
    print(f"Call intrinsic value: HK${option_intrinsic_value(110, 100, 1_000):,.2f}")
