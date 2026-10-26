# Model audit on 26 October 2026

The audit covered the Excel workbook, repository data, README, investment memo, supporting CSVs, workbook images, and archived implementation. It identified material capital-structure and timing errors in the original valuation. The corrected workbook is an illustrative scenario with explicit remaining economic-modeling limitations.

## Results that supersede the original model

| Metric | Original | Corrected scenario |
|:---|---:|---:|
| WACC | 10.6292% | 10.5989% |
| Gordon common-price allocation | KRW 105,126 | KRW 113,655 |
| Exit common-price allocation | KRW 109,140 | KRW 118,030 |
| Gordon downside versus KRW 138,000 | 23.8% | 17.6% |
| Exit downside versus KRW 138,000 | 20.9% | 14.5% |
| Cash less borrowing and lease debt | KRW 533,000 million | KRW 174,477 million |
| NCI deduction | Omitted | KRW 54,186 million book proxy |

The changes are not an updated investment recommendation. They correct the calculations and data basis of a dated scenario. Earlier resume bullets and study materials containing the old per-share values require revision if used to describe the current workbook.

## Corrections

1. **Share classes.** The original roughly 69 million shares included common and preferred shares. Multiplying that total by the common quote overstated equity capitalization, and dividing total parent equity by that total did not produce a common-share value. The workbook now prices both classes separately and allocates equity using the observed preferred/common price ratio. FY2025 treasury shares are excluded. This ratio-based allocation remains a stated approximation.
2. **Capital provenance.** Cash of 872,500 and debt of 339,500 lacked a verified reporting date. The replacement uses the FY2025 consolidated filing: cash 524,558; borrowings 256,254; current leases 48,395; noncurrent leases 45,432. Debt is the sum of rounded components, so it may differ by one million from a provider aggregate. Financial investments are not all treated as cash.
3. **Non-controlling interests.** Consolidated EBIT includes businesses not wholly owned by parent shareholders. The bridge now deducts 54,186 of NCI at book value. A fair-value appraisal remains outstanding.
4. **Timing.** The 21 August 2026 comparison used full-year discount periods from an implicit prior year-end. The workbook now discounts to 21 August on Actual/365 and includes only the remaining 132/365 of FY2026 cash flow. Uniform cash generation is an assumption; this does not replace an interim cash-flow forecast.
5. **Terminal working capital.** FY2031 working-capital investment now uses terminal revenue growth and the NWC driver. It no longer assumes that FY2030's revenue increase simply continues growing at terminal growth.
6. **Historical ratios and FCF.** Revenue growth for FY2022–FY2025 and EBIT margins are calculated from the underlying amounts. Historical FCF was matched to the provider's CFO-minus-narrow-capex series. Its capex reference is included, and the definition is distinguished from forecast UFCF. FY2021 growth and historical effective tax rates retain their documented source rounding.
7. **Narrative and snapshots.** Current CSVs, workbook images and written conclusions are synchronized. Superseded outputs moved to `archive/legacy_outputs/`. The archived notebook's historical-revenue axis was mislabeled trillions despite dividing KRW millions by 1,000; it now reads billions. The archive is explicitly superseded.
8. **Unsupported market claims.** Beta, ERP, borrowing cost and terminal assumptions are labeled assumptions. The previous specific provider-beta comparisons are not presented as independently verified dated facts. The source table distinguishes Corporation financials from Holdings financials.

## Verification

- Recomputed both terminal methods, CAPM, capital weights, enterprise value, parent-equity deductions, share-class allocation and upside/downside independently.
- Checked every cell in the two sensitivity grids against independent arithmetic and reconciled both center cells with the main model.
- Changed a later-year growth assumption, NCI, preferred quote and terminal capex; confirmed dependent results changed and historical revenue stayed fixed; restored the saved scenario.
- Checked formula references, forecast-year mapping, unit conversions, signs, terminal growth validity, saved-file reimport, chart bindings, and internal documentation links.
- Recalculated an exported copy in the bundled LibreOffice engine and compared saved numerical formula results. This verifies that engine; no separate desktop Excel application test is claimed.
- Reviewed rendered views across all four tabs, including the added input controls and source register.

## Material remaining limitations

**Capital dates and missing adjustments.** FY2025 audited capital and share counts are older than the August price date. Q2 2026 information was available, so this is not a fully refreshed point-in-time valuation. Market values of NCI, restricted/operating cash, liquid investments, investment property, pension assets/liabilities and acquisition-related claims have not been fully assessed. The zero other-adjustment cell means unestimated, not verified absent. Any additional asset value must be checked against income already in EBIT to avoid double counting. Any acquisition liability must be reconciled to both NCI and purchase commitments before adding a deduction.

**Leases and reinvestment.** Debt includes existing lease liabilities, but future lease additions are not separately forecast. D&A includes right-of-use depreciation and acquired-intangible amortization. Low cash capex cannot be justified solely by calling the business asset-light: the company reports owned manufacturing facilities. A complete reinvestment schedule should cover property, intangibles and new leases consistently. Do not simply subtract lease principal while also subtracting the same lease liability in the bridge.

**Terminal sustainability.** The base retains 2.0% capex/revenue and 6.5% D&A/revenue. It is not a validated perpetual reinvestment policy. A diagnostic setting terminal capex to 6.5%, with the explicit forecast unchanged, gives approximately KRW 81,465 per common share. That diagnostic is not a calibrated return-on-invested-capital model and should not be mistaken for a completed alternative investment case.

**Forecast calibration and WACC.** Operating assumptions remain the original scenario, not company guidance or a refresh using every interim release. The risk-free observation predates the valuation date by 11 days. Beta, ERP and borrowing cost require stronger empirical calibration; 27% is a normalization assumption rather than an assertion about a statutory tax rate. The two equity classes share one CAPM cost in this simplified model.

**Terminal multiple.** The 9.5x assumption has not been validated with a completed trading-comps analysis. Agreement with the Gordon-implied multiple is internal consistency only.

Sources, values and locations are in the [README](../README.md#sources) and [cell-level source register](../data/raw/source_register.csv).
