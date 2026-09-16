"""CAPM and weighted-average cost of capital calculations."""


def cost_of_equity(risk_free_rate: float, beta: float, equity_risk_premium: float) -> float:
    """Return the CAPM cost of equity as a decimal rate."""
    return risk_free_rate + beta * equity_risk_premium


def after_tax_cost_of_debt(pre_tax_cost_of_debt: float, tax_rate: float) -> float:
    """Return the tax-adjusted borrowing cost as a decimal rate."""
    return pre_tax_cost_of_debt * (1 - tax_rate)


def market_value_of_equity(
    share_price_krw: float, shares_outstanding: float
) -> float:
    """Return market capitalization in KRW millions.

    Share price is in KRW and shares outstanding is a count of shares.
    """
    return share_price_krw * shares_outstanding / 1_000_000


def capital_structure_weights(
    market_value_equity: float, market_value_debt: float
) -> tuple[float, float]:
    """Return market-value equity and debt weights, respectively."""
    total_capital = market_value_equity + market_value_debt
    if total_capital <= 0:
        raise ValueError("Total capital must be positive.")
    return market_value_equity / total_capital, market_value_debt / total_capital


def calculate_wacc(
    cost_of_equity_rate: float,
    after_tax_cost_of_debt_rate: float,
    equity_weight: float,
    debt_weight: float,
) -> float:
    """Return WACC from its two costs of capital and market-value weights."""
    if abs((equity_weight + debt_weight) - 1.0) > 1e-9:
        raise ValueError("Capital structure weights must sum to one.")
    return cost_of_equity_rate * equity_weight + after_tax_cost_of_debt_rate * debt_weight
