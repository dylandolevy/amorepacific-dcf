"""Build an explicit unlevered free cash flow forecast."""

import pandas as pd


def build_unlevered_fcf_projection(
    historicals: pd.DataFrame, assumptions: pd.DataFrame
) -> pd.DataFrame:
    """Project revenue through unlevered FCF using explicit annual assumptions.

    Amounts remain in KRW millions. Unlevered FCF is EBIT after tax plus D&A,
    less capex and the cash investment in incremental working capital.
    """
    if historicals.empty:
        raise ValueError("Historical financials cannot be empty.")
    if assumptions.empty:
        raise ValueError("Forward assumptions cannot be empty.")

    previous_revenue = float(historicals.sort_values("fiscal_year").iloc[-1]["revenue"])
    projected_rows: list[dict[str, float | int]] = []

    for period, assumption in assumptions.sort_values("fiscal_year").reset_index(drop=True).iterrows():
        revenue = previous_revenue * (1 + float(assumption["revenue_growth"]))
        ebit = revenue * float(assumption["operating_margin"])
        taxes_on_ebit = ebit * float(assumption["tax_rate"])
        nopat = ebit - taxes_on_ebit
        depreciation_amortization = revenue * float(assumption["da_pct_revenue"])
        capex = revenue * float(assumption["capex_pct_revenue"])
        change_in_nwc = (revenue - previous_revenue) * float(
            assumption["nwc_pct_revenue_increase"]
        )
        unlevered_fcf = nopat + depreciation_amortization - capex - change_in_nwc

        projected_rows.append(
            {
                "fiscal_year": int(assumption["fiscal_year"]),
                "period": period + 1,
                "revenue": revenue,
                "revenue_growth": float(assumption["revenue_growth"]),
                "ebit": ebit,
                "operating_margin": float(assumption["operating_margin"]),
                "taxes_on_ebit": taxes_on_ebit,
                "nopat": nopat,
                "depreciation_amortization": depreciation_amortization,
                "capex": capex,
                "change_in_nwc": change_in_nwc,
                "unlevered_fcf": unlevered_fcf,
                "ebitda": ebit + depreciation_amortization,
            }
        )
        previous_revenue = revenue

    return pd.DataFrame(projected_rows)
