# Excel Model Guide

Start with [Amorepacific_DCF.xlsx](../models/Amorepacific_DCF.xlsx). Download it and open it in Excel. The file contains its own inputs and formulas; it does not require external CSV connections, macros, or a programming environment. Use automatic calculation when changing assumptions.

## Workbook navigation

| Task | Location |
|:---|:---|
| Review base valuation | `Summary!A5:B11` |
| Compare history and forecast | `Summary!A14:K26` |
| Review the supplied historical data | `Inputs!A5:I10` |
| Change operating assumptions | `Inputs!B15:F20` |
| Change market and capital inputs | `Inputs!B26:B34` |
| Review calculated WACC | `Inputs!B35:B40` |
| Change terminal growth or exit multiple | `Inputs!B41:B42` |
| Trace projected UFCF | `Forecast!B5:F19` |
| Trace discounting and the valuation bridge | `Forecast!B23:F43` |
| Review Gordon sensitivity | `Sensitivity!A8:F15` |
| Review exit-multiple sensitivity | `Sensitivity!A18:F25` |
| Check grid reconciliation | `Sensitivity!B28:B29` |

Blue numeric text marks inputs. Yellow fill marks editable assumptions. Black formulas calculate within a working sheet and green formulas link between sheets; Summary uses dark text for outputs. Blank historical capex and working-capital cells mean data are unavailable, not zero.

## Operating forecast

The five forecast columns correspond to FY2026–FY2030. Growth and margin assumptions are independent by year. All financial amounts below are KRW millions.

| Build | First forecast year | Logic |
|:---|:---|:---|
| Revenue | `Forecast!B6` | FY2025 revenue × (1 + FY2026 revenue growth) |
| EBIT | `Forecast!B8` | Revenue × EBIT margin |
| Operating taxes | `Forecast!B10` | EBIT × assumed tax rate |
| NOPAT | `Forecast!B11` | EBIT less operating taxes |
| D&A | `Forecast!B13` | Revenue × D&A/revenue assumption |
| Capex | `Forecast!B15` | Revenue × capex/revenue assumption |
| Change in NWC | `Forecast!B17` | Increase in revenue × working-capital investment assumption |
| UFCF | `Forecast!B18` | NOPAT + D&A − capex − change in NWC |
| EBITDA | `Forecast!B19` | EBIT + D&A |

For later years, revenue grows from the immediately preceding forecast year. Taxes, capex, and change in NWC are shown as positive amounts and subtracted in the UFCF formula.

Historical FCF appears separately at `Summary!B26:F26`. It is not used to produce the forecast or valuation, and its definition has not been reconciled to projected UFCF.

## WACC and financing assumptions

`Inputs!B35` calculates cost of equity as risk-free rate + beta × equity risk premium. `B36` applies the tax shield to the borrowing cost. `B37` converts market price × shares outstanding into KRW millions. `B38:B39` calculate equity and debt weights, and `B40` combines their required returns.

The current inputs produce a 10.839% cost of equity, a 4.745% after-tax cost of debt, and a 10.6292% WACC. Debt is a supplied balance used as a market-value proxy. The 1.1 beta is a selected assumption, not a regression estimate.

Changing `Inputs!B26` changes both the comparison price and equity market capitalization used in WACC. It therefore changes the discount rate as well as the displayed upside/downside.

## Terminal value and equity bridge

`Forecast!B23:F25` discounts UFCF using periods 1–5 at the calculated WACC. This retains the original full year-end convention; it does not apply a partial-year adjustment for the August market-price snapshot.

The Gordon build grows FY2030 UFCF by terminal growth to calculate FY2031 UFCF at `F38`. `F27` divides that amount by WACC less growth. `F28` discounts the terminal value back five periods. WACC must exceed perpetual growth; an invalid assumption produces a visible error.

The exit build multiplies FY2030 EBITDA by the selected multiple at `F33` and discounts that result at `F34`. Both methods add the present value of explicit UFCF to arrive at enterprise value, then subtract net debt. Here net debt is negative because cash exceeds debt, so the bridge adds KRW 533,000 million to enterprise value.

Equity value is multiplied by 1,000,000 and divided by 69,000,000 shares to convert KRW millions into KRW per share. The final results are `F32` and `F37`. Upside/downside uses **implied price / market price − 1**, so 23.8% downside does not mean the market price is 23.8% above intrinsic value; those statements use different denominators.

## Sensitivity mechanics

The two grids use ordinary formulas and a single operating forecast. They do not require Excel's native What-If Data Table feature.

`Sensitivity!B4`, `D4`, and `F4` control the WACC, growth, and multiple increments. The default grids span WACC ±150 basis points, terminal growth ±1 percentage point, and exit multiple ±1.0x around the current base assumptions. One basis point is 0.01 percentage point; 100 basis points is 1 percentage point.

Rows 36–42 re-discount each year's UFCF for each WACC and sum those amounts. Each grid then uses the corresponding terminal assumption and discount factor. This is important: changing WACC must change the present value of both the explicit forecast and terminal value.

`D12` matches the Gordon base result and `D22` matches the exit base result. The differences at `B28:B29` should be zero. At the saved assumptions, `D14` shows approximately KRW 94,235 per share with WACC 100 basis points above base.

## Try an operating assumption change

1. Save a copy of the workbook.
2. Increase `Inputs!F15`, the FY2030 growth assumption, from 3.5% to 4.5%.
3. Review the increase in FY2030 revenue at `Forecast!F6` and UFCF at `F18`.
4. Review the revised share values on Summary and the new grid values on Sensitivity. The historical results should stay unchanged, and the two sensitivity reconciliation differences should remain zero.
5. Restore `Inputs!F15` to 3.5% to return to the published base case.

Changing the downloaded workbook does not refresh the repository's CSVs or screenshots. To update the published analysis, save the model, refresh the corresponding schedules and images, and update the narrative to the same assumptions and date.

## Interpretation and next research steps

The saved base case implies KRW 105,126–109,140 per share, below the dated KRW 138,000 comparison price. That conclusion depends on the operating and reinvestment assumptions, terminal value, and required return.

The most useful refinements would be reconciling historical inputs to filings, evaluating whether 2.0% capex can support growth alongside 6.5% D&A, estimating beta from returns or peers, and building a consistent trading-comps set. Agreement between two terminal methods is an internal consistency check; it does not establish market evidence for the exit multiple.
