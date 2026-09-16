"""WACC and terminal-growth sensitivity analysis."""

from collections.abc import Sequence

import pandas as pd

from src.dcf import run_dcf
from src.terminal_value import gordon_growth_terminal_value


def build_wacc_growth_sensitivity(
    projection: pd.DataFrame,
    wacc_values: Sequence[float],
    terminal_growth_values: Sequence[float],
    net_debt: float,
    shares_outstanding: float,
) -> pd.DataFrame:
    """Return a matrix of Gordon-growth implied prices by WACC and growth rate."""
    terminal_fcf = float(projection.iloc[-1]["unlevered_fcf"])
    table: dict[float, list[float]] = {}
    for growth_rate in terminal_growth_values:
        implied_prices: list[float] = []
        for wacc in wacc_values:
            terminal_value = gordon_growth_terminal_value(terminal_fcf, wacc, growth_rate)
            valuation = run_dcf(
                projection=projection,
                wacc=wacc,
                terminal_value=terminal_value,
                net_debt=net_debt,
                shares_outstanding=shares_outstanding,
            )
            implied_prices.append(valuation.implied_share_price)
        table[growth_rate] = implied_prices

    sensitivity = pd.DataFrame(table, index=wacc_values)
    sensitivity.index.name = "wacc"
    sensitivity.columns.name = "terminal_growth"
    return sensitivity
