"""Known-input tests for the WACC functions."""

import pytest

from src.wacc import (
    after_tax_cost_of_debt,
    calculate_wacc,
    capital_structure_weights,
    cost_of_equity,
    market_value_of_equity,
)


def test_wacc_from_known_inputs() -> None:
    """CAPM and WACC should match their hand-calculated values."""
    equity_cost = cost_of_equity(0.03, 1.2, 0.05)
    debt_cost = after_tax_cost_of_debt(0.06, 0.25)
    equity_weight, debt_weight = capital_structure_weights(80.0, 20.0)

    assert equity_cost == pytest.approx(0.09)
    assert debt_cost == pytest.approx(0.045)
    assert calculate_wacc(equity_cost, debt_cost, equity_weight, debt_weight) == pytest.approx(0.081)
    assert market_value_of_equity(100.0, 1_000_000) == pytest.approx(100.0)
