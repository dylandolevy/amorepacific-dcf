"""Known-input tests for the unlevered FCF projection."""

import pandas as pd
import pytest

from src.fcf_model import build_unlevered_fcf_projection


def test_unlevered_fcf_projection_from_known_inputs() -> None:
    """The U FCF bridge should reproduce a straightforward hand calculation."""
    historicals = pd.DataFrame({"fiscal_year": [2025], "revenue": [100.0]})
    assumptions = pd.DataFrame(
        {
            "fiscal_year": [2026],
            "revenue_growth": [0.10],
            "operating_margin": [0.20],
            "tax_rate": [0.25],
            "da_pct_revenue": [0.10],
            "capex_pct_revenue": [0.05],
            "nwc_pct_revenue_increase": [0.10],
        }
    )

    projection = build_unlevered_fcf_projection(historicals, assumptions)
    row = projection.iloc[0]

    assert row["revenue"] == pytest.approx(110.0)
    assert row["nopat"] == pytest.approx(16.5)
    assert row["unlevered_fcf"] == pytest.approx(21.0)
