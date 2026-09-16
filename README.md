# Amorepacific DCF Valuation Model

An Excel-based valuation of **Amorepacific Corporation (KRX: 090430)**, examining whether the growth of K-beauty supports the valuation implied by its share price. The project combines five years of historical financials with a five-year operating forecast, a CAPM/WACC build, two terminal-value methods, and valuation sensitivity analysis.

**[Download the Excel model](https://github.com/dylandolevy/amorepacific-dcf/raw/refs/heads/main/models/Amorepacific_DCF.xlsx)** · [Model guide](docs/MODEL_GUIDE.md) · [Financial schedule](data/processed/dcf_financials.csv) · [Investment memo](memo.md)

The workbook is the main deliverable. Its formulas, sensitivity grids, and chart update in the spreadsheet when assumptions change. No programming setup is required.

## Valuation results

| Metric | Base case |
|:---|---:|
| Market-price snapshot — 21 August 2026 | KRW 138,000/share |
| WACC | 10.63% |
| Gordon-growth value — 2.5% terminal growth | KRW 105,126/share |
| Gordon upside / (downside) | (23.8%) |
| Exit-multiple value — 9.5x FY2030 EBITDA | KRW 109,140/share |
| Exit-multiple upside / (downside) | (20.9%) |
| Gordon implied terminal EV/EBITDA | 9.0x |

![Excel valuation summary and historical and forecast financials](docs/images/model-summary.png)

## Why I built this

I became interested in the growing visibility of Korean beauty products in the United States, from skincare on Costco shelves to product discovery and advertising on TikTok. I wanted to explore whether that consumer interest could translate into sustained revenue growth, stronger margins, and greater business value.

Amorepacific provided a way to test that question through a financial model. I projected how its operating performance and cash generation could develop, estimated the value supported by those assumptions, and compared it with the market-price snapshot. The focus is on the relationship between growth expectations and valuation.

## Workbook structure

| Tab | What it contains |
|:---|:---|
| **Summary** | Implied share values, upside/downside, historical and forecast financials, and an editable UFCF chart linked to the forecast |
| **Inputs** | Supplied historical financials, editable operating assumptions, capital inputs, WACC calculation, and source notes |
| **Forecast** | Revenue-to-UFCF build, discount factors, Gordon and exit terminal values, enterprise-to-equity bridge, and per-share valuation |
| **Sensitivity** | Two formula-based sensitivity grids: WACC/terminal growth and WACC/exit multiple, with supporting discounted cash flows and base-case reconciliation |

All operating and valuation amounts are in **KRW millions**, except share prices in KRW and shares outstanding as an absolute count. Blue text identifies numeric inputs, green text identifies cross-sheet formulas, and yellow fill marks editable assumptions. Summary results use dark text for readability.

## Model walkthrough

### 1. Review and adjust assumptions

Open the workbook in Excel and review the yellow cells on **Inputs**. The operating forecast assumes revenue growth moderates from **6.5% to 3.5%**, while EBIT margin improves from **8.2% to 9.5%** over FY2026–FY2030.

![Editable operating assumptions in Excel](docs/images/model-assumptions.png)

| Assumption | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 |
|:---|---:|---:|---:|---:|---:|
| Revenue growth | 6.5% | 6.0% | 5.0% | 4.0% | 3.5% |
| EBIT margin | 8.2% | 8.6% | 9.0% | 9.3% | 9.5% |
| Tax rate | 27.0% | 27.0% | 27.0% | 27.0% | 27.0% |
| D&A / revenue | 6.5% | 6.5% | 6.5% | 6.5% | 6.5% |
| Capex / revenue | 2.0% | 2.0% | 2.0% | 2.0% | 2.0% |
| Change in NWC / incremental revenue | 1.5% | 1.5% | 1.5% | 1.5% | 1.5% |

### 2. Follow the cash-flow and valuation build

**Forecast** translates those assumptions into EBIT, operating taxes, reinvestment, and unlevered free cash flow:

`UFCF = EBIT × (1 − tax rate) + D&A − capex − change in NWC`

Projected UFCF rises from **KRW 471 billion in FY2026 to KRW 618 billion in FY2030**. The model discounts annual cash flows at WACC and adds discounted terminal value. It then adds net cash of **KRW 533 billion** and divides by **69 million shares**.

![Excel forecast and valuation calculations](docs/images/model-forecast.png)

WACC uses a **4.239% risk-free rate**, **1.1 beta**, **6.0% equity risk premium**, and **6.5% pre-tax debt cost**. Market capitalization determines the equity weight; the supplied debt balance is used as a debt-value proxy. Both terminal methods use the same operating forecast and capital structure.

### 3. Test the valuation range

**Sensitivity** recalculates both the explicit cash flows and terminal value at each WACC. The first grid varies terminal growth; the second varies terminal EV/EBITDA. Each center cell reconciles to the corresponding base valuation.

![Excel WACC growth and exit multiple sensitivity grids](docs/images/model-sensitivity.png)

A **100-basis-point increase in WACC**, from approximately 10.63% to 11.63%, reduces the Gordon value to **KRW 94,235/share**, a **10.4% decline** from the base case. The grids contain live Excel formulas rather than native What-If Data Tables.

For cell addresses, formulas, and a worked assumption change, see the [model guide](docs/MODEL_GUIDE.md). The images and CSV files are saved base-case snapshots; they do not update on GitHub when a downloaded workbook is edited.

## Financial schedule

The [complete CSV schedule](data/processed/dcf_financials.csv) includes all ten fiscal years. The forecast portion is shown below; amounts are KRW millions.

| Fiscal year | Revenue | EBIT | EBIT margin | D&A | Capex | Change in NWC | UFCF |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 | 4,529,253 | 371,399 | 8.2% | 294,401 | 90,585 | 4,146 | 470,791 |
| 2027 | 4,801,008 | 412,887 | 8.6% | 312,066 | 96,020 | 4,076 | 513,376 |
| 2028 | 5,041,059 | 453,695 | 9.0% | 327,669 | 100,821 | 3,601 | 554,444 |
| 2029 | 5,242,701 | 487,571 | 9.3% | 340,776 | 104,854 | 3,025 | 588,824 |
| 2030 | 5,426,196 | 515,489 | 9.5% | 352,703 | 108,524 | 2,752 | 617,733 |

Historical FCF is retained as a separate supplied series. Historical capex and change in working capital were not supplied, so historical UFCF has not been reconstructed or assumed to equal reported FCF.

## Conclusion

**The base case values Amorepacific at KRW 105,126–109,140 per share, implying 20.9%–23.8% downside to the KRW 138,000 price snapshot.** At that price, the shares appear overvalued relative to the assumptions used here. Supporting the market price would require stronger growth, higher profitability, a lower discount rate, or a combination of these changes.

The Gordon case implies approximately **9.0x terminal EV/EBITDA**, close to the **9.5x** exit assumption. That is an internal cross-check, not independent market validation. Approximately **70% of Gordon enterprise value comes from discounted terminal value**, making long-run cash generation and required returns central to the conclusion.

The reinvestment assumptions also warrant scrutiny: D&A remains above capex throughout the forecast, and the Gordon method extends final-year cash flow into perpetuity. Normalizing reinvestment could materially change the valuation.

## Comparable-company context

A trading-comps analysis would supplement the DCF by comparing valuation multiples with growth, margins, brand exposure, geography, and balance-sheet leverage. This project discusses that framework but does not include a completed comps valuation.

| Illustrative peers | Analytical use | Comparability considerations |
|:---|:---|:---|
| LG H&H | Korean branded-beauty context | Business mix and category exposure differ |
| Cosmax and Kolmar Korea | Korean beauty supply-chain context | Manufacturing economics differ from brand ownership |
| e.l.f. Beauty, Estée Lauder, and Coty | U.S.-listed beauty valuation context | Growth, distribution, price points, and geographic mix differ |

Comparing **EV/revenue, EV/EBITDA, and P/E** on consistent periods would help assess the 9.5x exit assumption. The peer set would inform a range, with adjustments for differences in business models.

## Data basis and model conventions

- FY2021–FY2025 data are the [historicals supplied with the project](data/raw/historicals.csv). They have not been newly reconciled to company filings for this spreadsheet transition.
- The [forecast assumptions](data/processed/assumptions.csv), beta, equity risk premium, borrowing cost, and terminal assumptions are modeling judgments. Beta was selected, not estimated through a return regression.
- The original project records a **KRW 138,000 price snapshot dated 21 August 2026**, referencing [Investing.com](https://www.investing.com/equities/amorepacific), and a **4.239% Korean 10-year yield dated 10 August 2026**, referencing [Yonhap](https://en.yna.co.kr/view/AEN20260810007800320). These are retained historical inputs, not live feeds or newly verified quotes.
- Discounting uses full year-end periods **1 through 5**. The market-price date is a comparison snapshot; no stub-year adjustment aligns cash-flow timing to 21 August 2026.

## Repository contents

```text
models/Amorepacific_DCF.xlsx   Main Excel valuation model
docs/MODEL_GUIDE.md           Workbook navigation and formula guide
docs/images/                 Workbook previews used above
data/raw/                    Supplied historical financials
data/processed/              Forecast assumptions and financial schedule
memo.md                      Investment thesis and valuation interpretation
outputs/                     Original base-case summary and chart snapshots
archive/python/              Earlier Python implementation for reference
```

The earlier implementation is retained in the [archive](archive/python/README.md). The Excel model can be reviewed and modified independently.
