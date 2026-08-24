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

## What is in the model

- Revenue grows from 6.5% in FY2026 to 3.5% in FY2030.
- Operating margin rises from 8.2% to 9.5%, still well below L'Oreal-like
  global-peer levels.
- Unlevered FCF is calculated as EBIT after tax + D&A - capex - change in NWC.
- WACC is built from CAPM, the market value of equity, and market debt rather
  than being typed in as one opaque percentage.
- The terminal value is calculated using a 2.5% Gordon-growth method and a
  9.5x EBITDA exit-multiple method. The Gordon case implies 9.0x EBITDA,
  which is close to the selected 9.5x cross-check.

All financial statement and valuation amounts are in KRW millions unless a
per-share amount is stated. The notebook is deliberately written as a guided
walkthrough, so each formula is paired with the reasoning behind it.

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
