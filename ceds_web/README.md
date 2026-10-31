# CEDS Pipeline-Connected Dashboard

**Purpose:** A browser-based interactive view of the actual canonical outputs of `CEDS_v1.0.0`, without copying indicators from Excel or embedding stale data in an HTML file. The original validated Stage 1–7 pipeline, source snapshots, canonical values, workbooks, and tests are unchanged. This is an additive local presentation layer.

## Quick start on macOS

Open Terminal, change to your extracted `CEDS_v1.0.0` directory, then run:

```bash
python3 ceds_web/server.py
```

Your browser opens at **http://127.0.0.1:8765**. If it does not open automatically, enter the address yourself. Leave Terminal running during your demonstration. Stop the server with `Control+C`.

No `pip install`, `npm install`, external JavaScript CDN, Streamlit, Excel installation, database server, agency API key, or internet connection is required for viewing the packaged results.

**Do not double-click `index.html`.** The application makes local HTTP requests for the current canonical files and scenario calculations; therefore the Python server must be running.

If port 8765 is occupied:

```bash
python3 ceds_web/server.py --port 8766
```

## What the application actually reads

```text
CEDS_v1.0.0/
├── source_snapshot/
│   └── extracted/.../data_model/           Original prepared datasets
├── scripts/
│   └── build_all.py                        Existing analytical orchestration
│   └── build_analytics.py etc.             Original validated transformations
├── canonical/
│   ├── acs_indicators.csv
│   ├── industry_endpoint_changes.csv
│   ├── cherokee_construction_county_decomposition.csv
│   ├── vacancy_composition.csv
│   ├── labor_mobility.csv
│   ├── decision_cases.json
│   ├── action_register.csv
│   ├── swot_register.csv
│   └── ...                                  Source of every dashboard observation
├── references/
│   ├── reference_parameters.json          Official benchmarks and synthetic inputs
│   └── decision_case_assumptions.json
└── ceds_web/
    ├── server.py                           Local Python HTTP API and scenarios
    ├── index.html                          Browser UI
    ├── style.css                           UI style
    ├── app.js                              Charts, tables, filters, interaction
    └── test_live_connection.py             Independent integration tests
```

**The dashboard is dynamically connected to `canonical/`, not to Excel.** Every page load and the “Reload results” button obtain fresh CSV/JSON from disk. All source downloads in Data & Provenance serve bytes directly from the canonical files in the project directory.

The browser-side charts use source arrays returned by Python. The scenario controls call `/api/scenario`, which calculates the economic thresholds **in Python**, using values from the versioned `references/` files and the same documented formulas as the existing case models. The scenario calculations do not overwrite actual observations.

## Rebuild the analytical pipeline

Choose **Rebuild from pipeline** in the top-right of the dashboard. This executes exactly:

```bash
python3 scripts/build_all.py --analytics-only
```

in the same `CEDS_v1.0.0` folder. It then reloads the newly generated canonical CSV and JSON. The operation does **not**:

- Extract fresh Census/BLS/EIA agency data from the internet;
- Rerun the original 21-stage prepared-data pipeline;
- Generate or use Excel workbooks;
- Change `data_model/` or the original source ZIP;
- Turn hypothetical financial assumptions into verified investment costs.

To explicitly replay the original Stages 1–7, see the **project's own** `README.md` and `scripts/reproduce_release.py` (which requires a compatible Excel authoring runtime for the full end-to-end release test). After independently updating your prepared data through an approved source refresh, rebuild the analytics and then reload this dashboard.

## Features

- Cherokee Nation / White Earth Nation switch.
- ACS five-year release selection; population, income, poverty, labor indicators.
- Interactive SVG plots from `acs_indicators.csv`, `regional_trends.csv`, `industry_endpoint_changes.csv`, and housing/workforce source tables.
- Cherokee 14-county NAICS 23 decomposition and Tulsa scale benchmark.
- White Earth seasonality, nonseasonal vacancy, renter cost burden and housing age context.
- Python-calculated editable BESS/housing threshold scenarios, with provenance and qualification.
- Evidence-to-decision research chain and context, process and outcome KPIs.
- Evidence-linked SWOT, candidate actions and evaluation framework.
- Read-only browser of canonical data files, filtering, pagination, and direct CSV/JSON download.
- Rebuild and reload controls.

## Technical verification

Run the add-on integration suite (Python standard library only):

```bash
python3 ceds_web/test_live_connection.py
```

Also run the original existing validation suites, if desired:

```bash
python3 scripts/validate_delivery.py
python3 scripts/validate_decision_cases.py
python3 scripts/validate_release_evidence.py
```

The add-on's regression checks verify that current browser API observations match source rows, and that both scenario defaults reproduce the pipeline's canonical results: Cherokee incremental threshold `0.0299589249402013` and White Earth housing capital switch `$137,722.18519171016`.

## Data governance, accuracy and limitations

- **Prepared source snapshots, not a live agency/API connection:** dashboard refreshes refer to canonical results computed from the archived staged inputs.
- **Statistical geography != Tribal ownership or enrolled citizens:** regional county counts and ACS Tribal statistical geographies use different universes.
- **Illustrative investment scenarios, not local bids:** none of the financial inputs establishes actual site feasibility or a recommended intervention.
- **Unverified USAspending candidates:** candidate records and amounts cannot be treated as confirmed Tribal funding or a project budget.
- **CEDS actions, SWOT entries and KPIs are proposed, not adopted:** pending Kyle Stirling's and authorized Nation reviewers' validation.
- **Current version is a research prototype:** no write-back from the dashboard to the analytical sources; no background jobs or external API sync.
- **Local server only:** binds `127.0.0.1`, not to a public network; not suitable for deployment on the internet without a proper application security and governance review.

This dashboard is an additional interface and does not replace or modify either validated Excel workbook.
