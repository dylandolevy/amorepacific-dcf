"""Discount projected cash flows and bridge enterprise value to share value."""

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class DCFResult:
    """The valuation outputs from one selected terminal-value method."""

    projected_cash_flows: pd.DataFrame
    enterprise_value: float
    equity_value: float
    implied_share_price: float
    present_value_of_explicit_fcf: float
    present_value_of_terminal_value: float


def run_dcf(
    projection: pd.DataFrame,
    wacc: float,
    terminal_value: float,
    net_debt: float,
    shares_outstanding: float,
) -> DCFResult:
    """Value a company from unlevered FCF and a terminal enterprise value.

    All valuation amounts are in KRW millions. Net debt is debt less cash, so a
    company with net cash has a negative net-debt input and receives an addition
    in the enterprise-value-to-equity-value bridge.
    """
    if projection.empty:
        raise ValueError("Projection cannot be empty.")
    if shares_outstanding <= 0:
        raise ValueError("Shares outstanding must be positive.")

    valuation_frame = projection.copy()
    valuation_frame["discount_factor"] = 1 / (1 + wacc) ** valuation_frame["period"]
    valuation_frame["present_value_fcf"] = (
        valuation_frame["unlevered_fcf"] * valuation_frame["discount_factor"]
    )
    present_value_of_explicit_fcf = float(valuation_frame["present_value_fcf"].sum())
    terminal_discount_factor = float(valuation_frame.iloc[-1]["discount_factor"])
    present_value_of_terminal_value = terminal_value * terminal_discount_factor
    enterprise_value = present_value_of_explicit_fcf + present_value_of_terminal_value
    equity_value = enterprise_value - net_debt
    implied_share_price = equity_value * 1_000_000 / shares_outstanding

    return DCFResult(
        projected_cash_flows=valuation_frame,
        enterprise_value=enterprise_value,
        equity_value=equity_value,
        implied_share_price=implied_share_price,
        present_value_of_explicit_fcf=present_value_of_explicit_fcf,
        present_value_of_terminal_value=present_value_of_terminal_value,
    )
