# Original Python Implementation

This folder preserves the earlier Python DCF implementation. The current project is centered on the standalone [Excel model](../../models/Amorepacific_DCF.xlsx) and [model guide](../../docs/MODEL_GUIDE.md).

The archived notebook and modules reproduce the original calculation approach. They do not maintain or regenerate the current Excel workbook or its screenshots. The October 2026 audit superseded their combined-share denominator, capital inputs, cash-flow timing and resulting valuations. See the [audit record](../../docs/AUDIT.md) before using any archived result.

## Optional reproduction

From this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
jupyter notebook notebooks/dcf_walkthrough.ipynb
```

The notebook reads the shared `data/` directory at the repository root and saves its results inside this archive's `outputs/` directory. Existing project snapshots remain in the repository's main `outputs/` folder.
