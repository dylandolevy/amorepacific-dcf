"""Known-input tests for enterprise-value and share-price bridging."""

import pandas as pd
import pytest

from src.dcf import run_dcf


def test_dcf_from_known_inputs() -> None:
    """A two-year DCF should agree with a hand-calculated present value."""
    projection = pd.DataFrame(
        {
            "period": [1, 2],
            "unlevered_fcf": [100.0, 100.0],
        }
    )

    result = run_dcf(
        projection=projection,
        wacc=0.10,
        terminal_value=1_000.0,
        net_debt=100.0,
        shares_outstanding=1_000_000,
    )

    assert result.enterprise_value == pytest.approx(1_000.0)
    assert result.equity_value == pytest.approx(900.0)
    assert result.implied_share_price == pytest.approx(900.0)
