---
name: 0-09-days-or-8-47-drip-irrigation-interval-swings-92-6-across-4-extreme-cases
description: 'Data comparison report: 0.09 Days or 8.47 Days? Drip Irrigation Interval Swings 92.6× Across 4 Extreme Cases. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0.09 Days or 8.47 Days? Drip Irrigation Interval Swings 92.6× Across 4 Extreme Cases'
  - 'drip irrigation interval'
  - 'irrigation scheduling'
  - 'FAO-56'
  - 'field capacity'
  - 'wilting point'
  - 'ag-02-008--ag-1125'
  - 'stocking-density--ag-015'
---

# 0.09 Days or 8.47 Days? Drip Irrigation Interval Swings 92.6× Across 4 Extreme Cases

[![Domain](https://img.shields.io/badge/domain-Agriculture-%26-Food-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-AG-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Move only field capacity and reference evapotranspiration, and the same FAO-56 formula returns 0.091463 to 8.470588 days — yet the agronomically usable band is just 5.23 to 8.47 days.

Domain: **Agriculture & Food / 农业与食品** (`AG`), sub-category `AG-02` (Irrigation & Crop Water). Article `TRD-00041`, key `drip-irrigation-interval-extreme-stress-test-4-cases`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `AG-1125` — Drip Irrigation Interval Calculator

- Slug: `ag-02-008--ag-1125` · Site: https://www.supercalculator.top/calc/ag-02-008--ag-1125 · Standard: `AUTH-AG-FAO56`
- Source: `src/ag-02-008--ag-1125.js` / `src/ag-02-008--ag-1125.py`
- Inputs:
  - `et0` (number, default `5`, unit `mm/day`, allowed: mm/day / in/day / mm/month)
  - `kc` (number, default `1`, unit `empty`, allowed: empty)
  - `p_eff` (number, default `0`, unit `mm/day`, allowed: mm/day / in/day)
  - `root_depth` (number, default `0.6`, unit `m`, allowed: m / cm / mm / ft)
  - `fc` (number, default `30`, unit `%`, allowed: %)
  - `wp` (number, default `12`, unit `%`, allowed: %)
  - `mad` (number, default `0.5`, unit `empty`, allowed: empty)
  - `efficiency` (number, default `0.9`, unit `empty`, allowed: empty)
- Outputs:
  - `etc` (unit `mm/day`, precision 3)
  - `net_irrigation` (unit `mm/day`, precision 3)
  - `taw` (unit `mm`, precision 2)
  - `raw` (unit `mm`, precision 2)
  - `interval` (unit `day`, precision 2, PRIMARY)
  - `gross_irrigation` (unit `mm/day`, precision 3)

### `AG-015` — Stocking Density & Carrying Capacity Calculator

- Slug: `stocking-density--ag-015` · Site: https://www.supercalculator.top/calc/stocking-density--ag-015 · Standard: `REF-AG-LEGACY`
- Source: `src/stocking-density--ag-015.js` / `src/stocking-density--ag-015.py`
- Inputs:
  - `area` (number, default `1000`, unit `m2`, allowed: m2 / mu / ha / ft2)
  - `volume` (number, default `1500`, unit `m3`, allowed: m3 / L / gal)
  - `fish_count` (number, default `15000`, unit `empty`, allowed: empty)
  - `avg_weight` (number, default `250`, unit `g`, allowed: g / kg)
  - `survival_rate` (number, default `90`, unit `%`, allowed: %)
  - `system_type` (select, default `pond`, unit `empty`, allowed: empty)
  - `do_supply` (number, default `0`, unit `kg/d`, allowed: kg/d / g/d)
  - `oxygen_consumption_rate` (number, default `0`, unit `kg/kg/d`, allowed: kg/kg/d)
- Outputs:
  - `area_density` (unit `尾/m²`, precision 2, PRIMARY)
  - `biomass_density` (unit `kg/m³`, precision 3, PRIMARY)
  - `effective_count` (unit `尾`, precision 0)
  - `total_biomass_kg` (unit `kg`, precision 2)
  - `max_carrying_capacity` (unit `kg`, precision 2)
  - `area_density_ratio` (unit `-`, precision 3)
  - `biomass_density_ratio` (unit `-`, precision 3)

## When to use

- Answering quantitative questions in Agriculture & Food / Irrigation & Crop Water, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/ag-02-008--ag-1125.js"); console.log(calculate({"et0":5,"kc":1,"p_eff":0,"root_depth":0.6,"fc":30,"wp":12,"mad":0.5,"efficiency":0.9}, {"et0":"mm/day","root_depth":"m"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/ag-02-008--ag-1125.py'); print(m['calculate']({'et0': 5, 'kc': 1, 'p_eff': 0, 'root_depth': 0.6, 'fc': 30, 'wp': 12, 'mad': 0.5, 'efficiency': 0.9}, {'et0': 'mm/day', 'root_depth': 'm'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/drip-irrigation-interval-extreme-stress-test-4-cases
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
