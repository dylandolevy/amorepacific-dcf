"""Read and validate the model's historical data and forward assumptions."""

from pathlib import Path

import pandas as pd


HISTORICAL_COLUMNS = {
    "fiscal_year",
    "revenue",
    "revenue_growth",
    "ebit",
    "operating_margin",
    "ebitda",
    "depreciation_amortization",
    "effective_tax_rate",
    "free_cash_flow",
}
ASSUMPTION_COLUMNS = {
    "fiscal_year",
    "revenue_growth",
    "operating_margin",
    "tax_rate",
    "da_pct_revenue",
    "capex_pct_revenue",
    "nwc_pct_revenue_increase",
}


def _load_csv(path: str | Path, required_columns: set[str]) -> pd.DataFrame:
    """Load a CSV and ensure it has the columns needed by the model."""
    frame = pd.read_csv(path)
    missing_columns = required_columns.difference(frame.columns)
    if missing_columns:
        raise ValueError(f"{path} is missing required columns: {sorted(missing_columns)}")
    return frame.sort_values("fiscal_year").reset_index(drop=True)


def load_historicals(path: str | Path) -> pd.DataFrame:
    """Load FY2021-FY2025 historical results in KRW millions."""
    return _load_csv(path, HISTORICAL_COLUMNS)


def load_assumptions(path: str | Path) -> pd.DataFrame:
    """Load FY2026-FY2030 forward operating assumptions."""
    return _load_csv(path, ASSUMPTION_COLUMNS)
