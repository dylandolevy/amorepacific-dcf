# Amorepacific DCF Valuation Model

An Excel-based valuation of **Amorepacific Corporation (KRX: 090430)**, examining whether the growth of K-beauty supports the valuation implied by its share price. The project combines five years of historical financials with a five-year operating forecast, a CAPM/WACC build, two terminal-value methods, and valuation sensitivity analysis.

**[Download the Excel model](https://github.com/dylandolevy/amorepacific-dcf/raw/refs/heads/main/models/Amorepacific_DCF.xlsx)** · [Model guide](docs/MODEL_GUIDE.md) · [Financial schedule](data/processed/dcf_financials.csv) · [Investment memo](memo.md)

The workbook is the main deliverable. Its formulas, sensitivity grids, and chart update in the spreadsheet when assumptions change. No programming setup is required.

## Valuation results

**Audit updated 26 October 2026.** This is an illustrative valuation as of **21 August 2026**, using the **31 December 2025 audited capital snapshot**. The results below supersede the earlier outputs. Material reinvestment and capital-adjustment limitations remain, as described under [Audit findings](#audit-findings).

| Metric | Base case |
|:---|---:|
| Market-price snapshot — 21 August 2026 | KRW 138,000/share |
| WACC | 10.60% |
| Gordon-growth value — 2.5% terminal growth | KRW 113,655/share |
| Gordon upside / (downside) | (17.6%) |
| Exit-multiple value — 9.5x FY2030 EBITDA | KRW 118,030/share |
| Exit-multiple upside / (downside) | (14.5%) |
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

Projected UFCF rises from **KRW 471 billion in FY2026 to KRW 618 billion in FY2030**. The model discounts annual cash flows at WACC and adds discounted terminal value. The dated capital bridge adds **KRW 174.5 billion of cash less borrowings and lease debt**, deducts **KRW 54.2 billion of non-controlling interests** at book value, and allocates parent equity between common and preferred shares using their observed price ratio. This produces approximately **61.85 million common-equivalent shares**, rather than treating all shares as common shares. FY2026 cash flow is prorated for the **132 days after 21 August**; discount periods run from that date to each year-end.

![Excel forecast and valuation calculations](docs/images/model-forecast.png)

WACC uses a **4.239% risk-free rate**, **1.1 beta**, **6.0% equity risk premium**, and **6.5% pre-tax debt cost**. Market capitalization includes common and preferred shares at their respective prices. FY2025 borrowings and lease liabilities are used as debt-value proxies. Both terminal methods use the same operating forecast and capital structure.

### 3. Test the valuation range

**Sensitivity** recalculates both the explicit cash flows and terminal value at each WACC. The first grid varies terminal growth; the second varies terminal EV/EBITDA. Each center cell reconciles to the corresponding base valuation.

![Excel WACC growth and exit multiple sensitivity grids](docs/images/model-sensitivity.png)

A **100-basis-point increase in WACC**, from approximately 10.60% to 11.60%, reduces the Gordon value to **KRW 101,202/share**, an approximately **11.0% decline** from the base case. The grids contain live Excel formulas rather than native What-If Data Tables.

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

Historical FCF has been traced to the provider’s operating-cash-flow-minus-capex series. The historical capex reference is now included in the workbook. That provider capex series excludes most intangible purchases and is not a complete reinvestment measure; historical FCF is not treated as UFCF.

## Conclusion

**The corrected scenario allocates KRW 113,655–118,030 per common share, implying 14.5%–17.6% downside to the dated KRW 138,000 close.** That supports a below-market valuation under the stated assumptions. The result remains conditional on terminal reinvestment, capital adjustments, and share-class allocation; it is not a fully reconciled point-in-time price target.

The Gordon case implies approximately **9.0x terminal EV/EBITDA**, close to the **9.5x** exit assumption. That is an internal cross-check, not independent market validation. Approximately **73% of Gordon enterprise value comes from discounted terminal value**, making long-run cash generation and required returns central to the conclusion.

The reinvestment assumptions also warrant scrutiny: D&A remains above capex throughout the forecast, and the Gordon method extends final-year cash flow into perpetuity. As a diagnostic, setting terminal capex equal to the 6.5% D&A/revenue assumption reduces the Gordon allocation to approximately **KRW 81,465/share**, holding the explicit forecast and all other inputs fixed. This is an illustrative reinvestment test, not a fully calibrated sustainable-growth model.

## Comparable-company context

A trading-comps analysis would supplement the DCF by comparing valuation multiples with growth, margins, brand exposure, geography, and balance-sheet leverage. This project discusses that framework but does not include a completed comps valuation.

| Illustrative peers | Analytical use | Comparability considerations |
|:---|:---|:---|
| LG H&H | Korean branded-beauty context | Business mix and category exposure differ |
| Cosmax and Kolmar Korea | Korean beauty supply-chain context | Manufacturing economics differ from brand ownership |
| e.l.f. Beauty, Estée Lauder, and Coty | U.S.-listed beauty valuation context | Growth, distribution, price points, and geographic mix differ |

Comparing **EV/revenue, EV/EBITDA, and P/E** on consistent periods would help assess the 9.5x exit assumption. The peer set would inform a range, with adjustments for differences in business models.



## Sources

Sources were checked on **26 October 2026**. Dates in the table distinguish the observation period from the verification date. The [cell-level source register](data/raw/source_register.csv) maps numerical inputs to workbook cells, values, sources, and classification. Financial amounts are KRW millions unless stated otherwise.

### Historical financials

| Input | Workbook location | Source and definition |
|:---|:---|:---|
| FY2021–FY2025 revenue and EBIT | `Inputs!B6:B10`, `D6:D10` | [S&P data displayed by Stock Analysis](https://stockanalysis.com/quote/krx/090430/financials/income-statement/), annual FY columns. The [company FY2025 release](https://www.apgroup.com/int/en/news/2026-02-06-1.html) corroborates FY2025 revenue and EBIT at rounded precision; use the **Amorepacific Corporation** section, not Holdings totals. |
| Historical revenue growth | `Inputs!C6:C10` | FY2022–FY2025 calculated from the retained revenue amounts. FY2021’s rounded 9.7% is retained from the supplied dataset and corroborated by the provider’s 9.72%. |
| Historical EBIT margin | `Inputs!E6:E10` | Calculated as EBIT / revenue, avoiding hardcoded rounded ratios. |
| Historical D&A and EBITDA | `Inputs!G6:G10`, `F6:F10` | [Cash-flow D&A](https://stockanalysis.com/quote/krx/090430/financials/cash-flow-statement/) and [EBITDA](https://stockanalysis.com/quote/krx/090430/financials/income-statement/). EBITDA reconciles to EBIT + D&A. |
| Historical effective tax rate | `Inputs!H6:H10` | Rounded rates from the [provider’s effective-tax-rate row](https://stockanalysis.com/quote/krx/090430/financials/income-statement/); 39.3%, 42.4%, 38.0%, 3.1%, and 28.1%, respectively. These are reported effective rates, not statutory rates. |
| Historical CFO, narrow capex, and FCF | `Inputs!B91:F93`, `I6:I10` | [Provider cash-flow statement](https://stockanalysis.com/quote/krx/090430/financials/cash-flow-statement/). FCF is CFO less provider-defined capex, with up to KRW 1 million of displayed rounding. It excludes some intangible investment and lease principal and is not reconstructed UFCF. |

### Market data and capital inputs

The primary filing is the [FY2025 DART annual report, filed 18 March 2026](https://opendart.fss.or.kr/xbrl/viewer/main.do?lang=en&rcpNo=20260318000785); a [readable copy of the issuer’s filing](https://financialfilings.com/filings/amorepacific-corp/annual-report/2026/32970615/) provides the tables cited below.

| Input | Value used | Observation date | Source or calculation |
|:---|---:|:---|:---|
| Common-share closing price, 090430 | KRW 138,000 | 21 Aug 2026 | [Dated price-history row](https://stockanalysis.com/quote/krx/090430/history/), `Inputs!B26`. |
| Preferred-share closing price, 090435 | KRW 44,650 | 21 Aug 2026 | [Dated preferred-price row](https://stockanalysis.com/quote/krx/090435/history/), `Inputs!B62`. |
| Risk-free rate | 4.239% | 10 Aug 2026 | [Yonhap bond-yield table, 10-year TB row](https://en.yna.co.kr/view/AEN20260810007800320), `Inputs!B30`. It predates the price observation by 11 days. |
| Common issued / treasury shares | 58,492,759 / 56,764 | 31 Dec 2025 | FY2025 annual report, section I.4, `Inputs!B57:B58`. |
| Common shares excluding treasury | 58,435,995 | 31 Dec 2025 | Issued less treasury; `Inputs!B27`. |
| Preferred issued / treasury shares | 10,557,830 / 6,218 | 31 Dec 2025 | Same filing, section I.4, `Inputs!B59:B60`. |
| Preferred shares excluding treasury | 10,551,612 | 31 Dec 2025 | Issued less treasury; `Inputs!B61`. |
| Cash and cash equivalents | 524,558 | 31 Dec 2025 | Consolidated note 6; `Inputs!B28`. Investments are not automatically treated as excess cash. |
| Borrowings | 256,254 | 31 Dec 2025 | Consolidated balance sheet and note 15; `Inputs!B66`. |
| Current / noncurrent lease liabilities | 48,395 / 45,432 | 31 Dec 2025 | Consolidated balance sheet and note 13; `Inputs!B67:B68`. |
| Lease-inclusive debt | 350,081 | 31 Dec 2025 | Sum of the three debt components above; `Inputs!B29`. Component rounding can differ from provider totals by KRW 1 million. |
| Non-controlling interests | 54,186 | 31 Dec 2025 | Consolidated equity section; `Inputs!B65`. Book value is an explicit proxy for the deduction, not an estimated fair value. |

The audited FY2025 capital snapshot is **not the latest available balance sheet**. The [Q2 2026 company release, published 30 July 2026](https://www.apgroup.com/int/en/investors/amorepacific-corporation/ir-reports/quarterly-results/__icsFiles/afieldfile/2026/07/29/AP_2Q26_EN.pdf), contains June balances and 17.0% Q2 revenue growth for Corporation. The scenario retains the fully traced FY2025 capital inputs and labels the date mismatch; it does not claim to incorporate all information available on 21 August.

### Modeling assumptions and derived outputs

| Input or result | Value or method | Basis |
|:---|:---|:---|
| FY2026–FY2030 growth / EBIT margins | 6.5%→3.5% / 8.2%→9.5% | Original [forecast assumptions](data/processed/assumptions.csv), `Inputs!B15:F16`; analyst scenarios, not company guidance. |
| Forecast tax rate | 27.0% | Original normalization assumption, `Inputs!B17:F17` and `B34`; not asserted to be the statutory rate. |
| D&A / revenue | 6.5% | Original assumption, `Inputs!B18:F18`; historical D&A provides context. |
| Capex / revenue | 2.0% | Original assumption, `Inputs!B19:F19`; no claim that this is a complete sustainable reinvestment rate. |
| NWC / incremental revenue | 1.5% | Original placeholder, `Inputs!B20:F20`; not a receivables/inventory/payables build. |
| Beta | 1.1 | Original working assumption, `Inputs!B31`; no regression performed. Earlier claims of specific provider betas have not been independently dated and verified. |
| Equity risk premium | 6.0% | Original assumption, `Inputs!B32`; not a sourced Damodaran observation. |
| Pre-tax borrowing cost | 6.5% | Original rounded assumption, `Inputs!B33`; not a current borrowing yield. |
| Terminal growth / exit multiple | 2.5% / 9.5x | Original assumptions, `Inputs!B41:B42`; formal trading comps remain outstanding. |
| Preferred/common allocation ratio | 44,650 / 138,000 = 0.32355x | Market-ratio allocation assumption, `Inputs!B63:B64`; the ratio is held constant in the valuation. |
| Other net non-operating adjustment | 0, **unestimated** | `Inputs!B69`; does not establish that additional assets or claims are zero. |
| Discount timing | Actual/365; 132/365 of FY2026 UFCF | `Inputs!B55`, `B71:B73`; assumes uniform cash generation and year-end receipt. |
| Sensitivity steps | 50 bps WACC, 50 bps growth, 0.5x multiple | Grid conventions in `Sensitivity!B4,D4,F4`. |
| WACC, UFCF, EV, equity and per-share results | Linked formulas | Derived outputs, traced in the [model guide](docs/MODEL_GUIDE.md), not separately sourced market facts. |

## Audit findings

| Finding | Treatment |
|:---|:---|
| Common and preferred shares were combined at the common price | Corrected class market capitalizations and common-equivalent allocation. |
| Cash/debt had no traceable reporting period | Replaced with explicit FY2025 filing values; latest-date refresh remains a separate limitation. |
| Consolidated enterprise value omitted NCI | Added a dated book-value deduction; fair-value appraisal remains outstanding. |
| August price was paired with full-year discount periods | Added dated discounting and prorated first-year UFCF. |
| Terminal NWC simply grew FY2030 investment | Rebuilt terminal NWC from terminal revenue growth and the NWC assumption. |
| Historical FCF definition and missing capex were unclear | Traced the provider definition and added its historical capex reference. |
| Old CSVs and charts could conflict with the workbook | Refreshed current snapshots and moved superseded outputs to the archive. |
| Terminal reinvestment and new leases are incompletely modeled | Kept original assumptions visible and added a terminal-capex diagnostic; unresolved economic modeling limitation. |
| Financial investments, investment property, pension balances and acquisition-related claims are not fully bridged | Explicitly unestimated; these require classification, valuation and double-counting checks before a final target. |

See the [audit record](docs/AUDIT.md) for verification coverage, changes from the old results, and outstanding work.

## Repository contents

```text
models/Amorepacific_DCF.xlsx   Main Excel valuation model
docs/MODEL_GUIDE.md           Workbook navigation and formula guide
docs/images/                 Workbook previews used above
data/raw/                    Supplied historical financials
data/processed/              Forecast assumptions and financial schedule
memo.md                      Investment thesis and valuation interpretation
outputs/                     Current model and sensitivity CSV snapshots
archive/python/              Superseded Python implementation
archive/legacy_outputs/      Superseded outputs retained for traceability
```

The earlier implementation is retained in the [archive](archive/python/README.md). The Excel model can be reviewed and modified independently.
