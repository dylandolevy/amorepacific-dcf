# Amorepacific DCF

A transparent Python discounted cash flow model for Amorepacific Corporation
(KRX: 090430). It asks a simple question: at the latest price used here, is the
market already pricing in the K-beauty recovery story?

Using the provided FY2021-FY2025 historicals and the stated FY2026-FY2030
assumptions, the Gordon-growth case produces an implied value of **KRW 105,126
per share**. Against the KRW 138,000 share price used in the model (21 August
2026 close), that is **23.8% below** the market price. The exit-multiple cross
check produces KRW 109,140 per share. This is a valuation output, not an
investment recommendation.

## Why I built this

I built this project because the K-beauty boom in the United States kept showing
up in everyday places: more Korean skincare products on shelves at retailers
such as Costco and more brand advertising and product discovery on platforms
such as TikTok. That made me curious about whether the trend was translating
into durable business value—or whether the market had already priced in most of
the excitement.

Rather than relying on the hype alone, I used Amorepacific as a case study to
forecast how revenue, margins, and cash flow could change over time. The goal
was to understand what the company could be worth under explicit assumptions,
see which assumptions matter most, and compare that estimate with the market
price.

## Financial data

The complete source schedule is available as a GitHub-readable
[CSV](data/processed/dcf_financials.csv). A formula-driven, financially
formatted [Excel workbook](outputs/amorepacific_dcf_financials.xlsx) includes
the historical inputs, forecast drivers, WACC build, unlevered-FCF projection,
and enterprise-value-to-equity-value bridge.

| Fiscal Year | Period | Revenue | EBIT | EBIT Margin | D&A | Capex | Change in NWC | UFCF |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|
| 2021 | Actual | 4,863,128 | 343,358 | 7.1% | 361,880 | — | — | 600,225 |
| 2022 | Actual | 4,134,933 | 214,233 | 5.2% | 288,618 | — | — | 51,608 |
| 2023 | Actual | 3,673,964 | 108,171 | 2.9% | 251,833 | — | — | 213,683 |
| 2024 | Actual | 3,885,111 | 220,481 | 5.7% | 257,414 | — | — | 253,506 |
| 2025 | Actual | 4,252,820 | 335,827 | 7.9% | 268,074 | — | — | 519,222 |
| 2026 | Forecast | 4,529,253 | 371,399 | 8.2% | 294,401 | 90,585 | 4,146 | 470,791 |
| 2027 | Forecast | 4,801,008 | 412,887 | 8.6% | 312,066 | 96,020 | 4,076 | 513,376 |
| 2028 | Forecast | 5,041,059 | 453,695 | 9.0% | 327,669 | 100,821 | 3,601 | 554,444 |
| 2029 | Forecast | 5,242,701 | 487,571 | 9.3% | 340,776 | 104,854 | 3,025 | 588,824 |
| 2030 | Forecast | 5,426,196 | 515,489 | 9.5% | 352,703 | 108,524 | 2,752 | 617,733 |

*KRW millions. The CSV also includes revenue growth, tax rate, and EBITDA. Actual capex and change-in-NWC are not included because the supplied historical dataset did not provide those line items.*

## Valuation framework

All financial statement and valuation amounts are in KRW millions unless a
per-share amount is stated. The model uses FY2021-FY2025 historicals as the
base and projects FY2026-FY2030 revenue, EBIT, taxes, D&A, capex, net working
capital investment, and unlevered FCF.

### Historical base and revenue forecast

The model begins with FY2021-FY2025 revenue, operating income, EBITDA, taxes,
and free cash flow. Revenue fell in FY2022 and FY2023, then recovered in FY2024
and FY2025. That history is why the model does not simply assume that FY2025’s
9.5% growth rate continues forever.

For FY2026-FY2030, revenue growth starts at 6.5% and gradually falls to 3.5%.
Operating margin rises from 8.2% to 9.5%. This assumes that premium and derma
brands help profitability, but it stays below the margins of the strongest
global beauty peers.

### Free-cash-flow build

`UFCF = EBIT × (1 − tax rate) + D&A − capex − increase in working capital`

The result is a steady rise in projected UFCF from about KRW 471B in FY2026 to
about KRW 618B in FY2030.

![Projected unlevered free cash flow by year](outputs/charts/fcf_projection.png)

### Discount rate and terminal value

WACC is built from the Korean risk-free rate, beta, equity-risk premium,
after-tax borrowing cost, and market-value capital structure.

The base WACC is **10.63%**. It is mostly driven by the cost of equity because
Amorepacific has much more equity value than debt and also holds net cash.

Terminal value is estimated with two methods:

1. A 2.5% perpetual-growth (Gordon-growth) method.
2. A 9.5x FY2030 EBITDA exit-multiple method.

The Gordon-growth method implies about 9.0x EBITDA, close to the 9.5x
cross-check. That consistency does not make terminal value certain, but it
means the two long-term assumptions are telling a similar story.

### Enterprise-value bridge

The model discounts explicit FCF and terminal value to enterprise value, adds
net cash, and divides equity value by about 69 million shares outstanding.

![Enterprise-value bridge components](outputs/charts/ev_bridge_waterfall.png)

This produces a Gordon-growth implied value of **KRW 105,126 per share** and an
exit-multiple value of **KRW 109,140 per share**, compared with the KRW 138,000
market-price snapshot used in the model.

### Sensitivity analysis

The heatmap shows implied share price across WACC and terminal-growth cases.

![WACC and terminal-growth sensitivity heatmap](outputs/charts/sensitivity_heatmap.png)

## Conclusion

The base-case DCF supports an implied value of **KRW 105,126 per share** under
the Gordon-growth method and **KRW 109,140 per share** under the exit-multiple
method. Both values fall below the KRW 138,000 market-price snapshot used in
the model.

**Conclusion: at KRW 138,000, Amorepacific appears fully valued to overvalued
relative to this base case.** The market price is 23.8% above the Gordon-growth
value and 20.9% above the exit-multiple value. Closing that gap would require a
stronger or more durable international growth runway, margin expansion above
the forecast, and/or a lower required return than modeled here.

The conclusion remains terminal-value sensitive, but the two methods are
internally consistent: the Gordon-growth result implies a 9.0x terminal
EV/EBITDA multiple, close to the 9.5x exit-multiple cross-check.

## Comparable-company context

This repository does not present a completed trading-comps valuation, but a
comps analysis would provide an important second valuation lens alongside the
DCF. An illustrative peer set could include Korean beauty and skincare
companies such as **LG H&H**, **Cosmax**, and **Kolmar Korea**, plus U.S.-listed
beauty businesses such as **e.l.f. Beauty**, **Estée Lauder**, and **Coty**.
The Korean group provides geographic and category context, while the U.S. group
helps benchmark growth, brand strength, margin structure, and market
expectations despite different distribution models.

A full analysis would compare EV/revenue, EV/EBITDA, and P/E alongside revenue
growth, EBIT or EBITDA margin, geographic mix, balance-sheet leverage, and
brand/distribution exposure. It would help evaluate whether the 9.5x terminal
EV/EBITDA assumption is reasonable and whether Amorepacific’s market valuation
embeds a premium or discount relative to peers. Because business mix and
manufacturing exposure differ across the group, the peer set should inform a
valuation range—not mechanically set it.

## Project layout

```
data/raw/                 Provided FY2021-FY2025 financials
data/processed/           FY2026-FY2030 operating assumptions
src/                      Reusable model modules
notebooks/                Narrative DCF walkthrough
outputs/                  Generated summary and charts
tests/                    Known-input unit tests
memo.md                   One-page first-person investment memo
```

## Run it

```bash
cd amorepacific-dcf
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
jupyter notebook notebooks/dcf_walkthrough.ipynb
```

Run the notebook from the repository root; it recreates the CSV output and the
three charts in `outputs/`.

## Live inputs and sources

The model uses a KRW 138,000 share price as of 21 August 2026 and a 4.239%
Korean 10-year government yield as of 10 August 2026. They are dated snapshot
inputs, not live data feeds. The Q1 2026 recovery context comes from
[Amorepacific's Q1 2026 release](https://stories.amorepacific.com/%EC%95%84%EB%AA%A8%EB%A0%88%ED%8D%BC%EC%8B%9C%ED%94%BD-%EA%B7%B8%EB%A3%B9-2026%EB%85%84-1%EB%B6%84%EA%B8%B0-%EA%B2%BD%EC%98%81%EC%8B%A4%EC%A0%81-%EB%B0%9C%ED%91%9C/),
the price snapshot from [Investing.com](https://www.investing.com/equities/amorepacific),
and the yield snapshot from [Yonhap](https://en.yna.co.kr/view/AEN20260810007800320).
