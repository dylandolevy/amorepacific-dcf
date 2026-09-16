"""Terminal-value methods for the DCF."""


def gordon_growth_terminal_value(
    terminal_year_fcf: float, wacc: float, terminal_growth_rate: float
) -> float:
    """Return terminal enterprise value using the perpetuity-growth method."""
    if wacc <= terminal_growth_rate:
        raise ValueError("WACC must exceed the terminal growth rate.")
    return terminal_year_fcf * (1 + terminal_growth_rate) / (wacc - terminal_growth_rate)


def exit_multiple_terminal_value(terminal_year_ebitda: float, exit_multiple: float) -> float:
    """Return terminal enterprise value from EBITDA times an exit multiple."""
    if exit_multiple <= 0:
        raise ValueError("Exit multiple must be positive.")
    return terminal_year_ebitda * exit_multiple


def implied_exit_multiple(terminal_value: float, terminal_year_ebitda: float) -> float:
    """Return the EV/EBITDA multiple implied by a terminal value."""
    if terminal_year_ebitda <= 0:
        raise ValueError("Terminal EBITDA must be positive.")
    return terminal_value / terminal_year_ebitda


def reconcile_terminal_values(
    gordon_value: float, exit_multiple_value: float, terminal_year_ebitda: float
) -> dict[str, float]:
    """Summarize the difference between the two terminal-value approaches."""
    if exit_multiple_value == 0:
        raise ValueError("Exit multiple terminal value cannot be zero.")
    difference_pct = (gordon_value - exit_multiple_value) / exit_multiple_value
    return {
        "gordon_terminal_value": gordon_value,
        "exit_multiple_terminal_value": exit_multiple_value,
        "gordon_implied_ev_ebitda": implied_exit_multiple(gordon_value, terminal_year_ebitda),
        "terminal_value_difference_pct": difference_pct,
    }
