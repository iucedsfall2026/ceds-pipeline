# CEDS economic intelligence — version 1.0.0

Start with `reports/Final_Integration_Assessment_v1.0.0.md` and `reports/Final_Acceptance_Matrix.md`. These supersede earlier completion labels. Open the two eleven-sheet workbooks under `workbooks/`, then use **Decision case**. The detailed cases remain in `reports/sponsor_alignment/Sponsor_Alignment_and_Economic_Cases.md` and `canonical/decision_case_chain.csv`. No action is presented as adopted.

## Exact offline reconstruction

Extract into a clean directory and enter `CEDS_v1.0.0`. Use Python 3.12.14 and the compatible runtime in `DEPENDENCIES.md`. Set `CODEX_PRIMARY_RUNTIME_NODE` to its Node executable and `CODEX_PRIMARY_RUNTIME_NODE_MODULES` to its dependency directory. No previous conversation files, network request or API key is needed.

```bash
python3 scripts/reproduce_release.py
```

This executes original integrity/independent tests, rebuilds all 21 original stages from prepared snapshots after removing generated processed outputs, compares 87 original CSVs, checks immutable data_model inputs, rebuilds final CSV/JSON and both Excel books, and runs the delivery, decision-case and release-evidence tests. Extracted processed outputs are disposable; the original ZIP stays immutable.

Analytical products only, without the separate Excel authoring runtime:

```bash
python3 scripts/build_all.py --analytics-only
```

Final Excel build from packaged processed snapshots without replaying original stages:

```bash
python3 scripts/build_all.py
```

Package and test a clean extraction:

```bash
python3 scripts/package_release.py
python3 scripts/verify_clean_release.py ../CEDS_v1.0.0.zip ../CEDS_v1.0.0_validation.json
```

The clean test removes canonical files and books within a temporary extraction before rebuilding. It compares canonical bytes and workbook semantics, resolving randomized relationship IDs to actual targets. Original JSON timestamps and XLSX ZIP metadata/IDs are not deterministic. An archive cannot include its own hash; the final archive test report and SHA-256 are sidecars.

## Contents and boundaries

`source_snapshot/` contains the immutable original ZIP with data_model, original scripts and original tests, automatically extracted. `scripts/` contains all additive code and tests; `canonical/` contains analytical and governance CSV/JSON; `workbooks/` contains final Excel. `references/` includes the official sponsor PDF and source snapshots. `reports/` includes final assessment, matrices, API/qualitative gaps, Mac checklist and change register. `validation/` includes audit history, before-edit snapshots, tests and rendered views. `OUTPUT_MANIFEST.csv` hashes every included file except itself.

Excel authoring software is pinned but not redistributed. The successful reconstruction is conditional on that runtime; an arbitrary Python-only system cannot rebuild Excel. Desktop Mac, stakeholder usability and third-Nation adaptation remain unverified. Raw GIS acquisition/preprocessing and live API refresh are outside the supported prepared-snapshot reconstruction. No new Streamlit work was performed.

## Prior release documentation (historical context)

# CEDS Excel Decision Support

Cherokee Nation & White Earth Nation • Independent research delivery

Start with `workbooks/Cherokee_Economic_Intelligence.xlsx` or `workbooks/White_Earth_Development_Intelligence.xlsx`. Both are usable offline. This package preserves the original source archive and supplies additive analytics, two distinct Excel products, English reports and reproducible validation. It does not modify Streamlit or assert community approval.

## Official sponsor-description revision

The official IU DSIP Fall 2026 description, page 6, is now verified. Begin with `reports/sponsor_alignment/Sponsor_Alignment_and_Economic_Cases.md` and the BEFORE/AFTER requirements matrices. Each existing workbook now has eleven sheets, with **Decision case** appended. Earlier scope-unavailable statements are historical and superseded by this revision.

New economics: Cherokee construction county decomposition and central/distributed BESS incremental benefit threshold; White Earth nonseasonal vacancy and housing capital switching value. These are complete **conditional research cases**, not locally approved investment appraisals. Original ten-sheet cells/formulas and native charts/tables/validation rules remain intact, except an Overview navigation note.

The new case evidence is fixed to labeled source vintages; changing Context year does not relabel its 2018/2023 or 2020–2024 observations. Scenario horizon/rate feed the case calculations. Cherokee Decision case B16 is an illustrative editable capital premium. White Earth compares rehabilitation and assistance using Scenario G7/H7/G9/H9 regardless of the active Scenario alternative. The comparison requires equal service; its annual gap is per common household-service bundle (one household in the delivered example).

Run `python3 scripts/build_decision_cases.py` for the added canonical outputs, and `python3 scripts/validate_decision_cases.py` after the workbook build. `build_all.py` includes both. The original staged-data pipeline does not need to be rerun unless its inputs change. `data_provenance_register_sponsor_revision.csv` is the combined register; the previous register is preserved unchanged. The case KPI register supplements, rather than overwrites, the original action/evaluation registers.

Mac acceptance adds: change the BESS premium to 0%, -10% and blank; restore 20%; change the housing rate to 0% and verify $260,000 parity; restore 7% and verify $137,722.19. Blank the comparator cost and verify blocked output, then restore it. Confirm charts and original selectors still work after save/reopen.

## Deliverables

| Deliverable | Location |
|---|---|
| A — Independent audit | `reports/A_Independent_Audit.md`; original detailed audit and execution logs in `validation/initial_audit/` |
| B — Data/API gaps | `reports/B_Data_and_API_Gaps.md`; API, source and missing-data CSV registers |
| C — Improved analytics | `canonical/`; `reports/C_Methodology.md` |
| D — Excel products | Two `.xlsx` files in `workbooks/` |
| E — Nation briefs | `reports/E_Cherokee_Brief.md`, `reports/E_White_Earth_Brief.md` |
| F — Reproducibility | `scripts/`, `references/`, `source_snapshot/`, `acquisition/`, `validation/`, manifest |

## Use the workbooks

1. Read Overview for the selected evidence, geography and interpretation limits. Use worksheet tabs and the navigation guide.
2. Change `Context!B5` to select an ACS release (2018–2024). Five-year estimates overlap. Tables linked to that selector update; explicitly dated regional and housing detail remain at their displayed vintages.
3. Cherokee: select a disclosed industry in Industry and investigate the regional change. White Earth: inspect Housing vacancy composition and burden before interpreting vacant stock.
4. Read Workforce as separate county context. Jobs and people have different denominators.
5. Edit amber Scenario cells. Cherokee capital/benefit begin blank; White Earth costs are visibly synthetic. Change rate/horizon and, for White Earth, the alternative or costs. Sensitivity tables recalculate. A blank required input blocks output; zero has its legitimate numeric meaning.
6. Read Actions and SWOT as proposals. Sources documents observations, references and provisional funding. Checks compares the base-case reference; changing inputs intentionally changes its difference.

Formatting identifies editable assumptions; sourced observations are not locked against manual editing. Preserve an untouched delivered copy. Do not overwrite the Data sheet to simulate a scenario. No approved targets, budgets or intervention ranking are presented.

## Build

Analytics require Python 3.10+ and its standard library. Excel generation requires Node 22+ and `@oai/artifact-tool` version 2.8.58 or later in a compatible runtime. The delivered runtime provided that package; no dependency is downloaded automatically. Ordinary Excel viewing does not need Python or Node. Rebuilding outside that runtime requires obtaining and installing the compatible artifact-tool package through an authorized source. If it is unavailable, the analytics-only build remains usable; a byte-identical Excel rebuild is not promised across library versions.

From this directory:

```bash
python3 scripts/build_all.py
```

The build uses `CODEX_PRIMARY_RUNTIME_NODE` and `CODEX_PRIMARY_RUNTIME_NODE_MODULES` when set; otherwise it uses `node` and normal package resolution. It extracts the preserved source ZIP only if needed. No network refresh is performed. It rebuilds canonical data, governance, workbooks/renders and acceptance tests.

```bash
python3 scripts/build_all.py --analytics-only
python3 scripts/build_research_registers.py
python3 scripts/validate_delivery.py
```

The last command validates delivered workbooks and reruns canonical builders, including independent discounted cash-flow sums. Research registers are authored review inputs; rebuilding them does not reverify live documentation. Reports are authored findings based on the delivered vintage and require review after a data refresh.

`references/decision_framework.json` is the authored source of proposed actions and SWOT. `reference_parameters.json` versions scenario benchmark/assumption values. Workbook initial values and financial formula structure are in the builder; independent tests keep the demonstrated defaults consistent. No statistical observations are invented in the Excel layer.

The original source pipeline's 21 scripts and inputs are preserved inside the ZIP. The initial clean-build logs document replay from `data_model/` without processed inputs. The additive build uses those verified processed CSVs for regional/labor data, and directly recalculates ACS from its source rows. This separation is deliberate.

## Refresh and release

Use `acquisition/README.md` and the API register. Save new responses separately, review metadata and coverage, and do not silently replace historical source data. Rebuild the original relevant stages after an approved source change; then rebuild this package. Review report narratives and decision registers against the new values. Re-run validation and inspect all sheet renders before distribution. The output manifest records content hashes; ZIP metadata and workbook serialization may differ between runs even when analytical values do not.

## Remaining acceptance gates

Native desktop Microsoft Excel for Mac was not available. In Excel for Mac: open both files without repair warnings; enable Automatic calculation including data tables; change Context year, scenario rates to 0% and 7%, horizon, and White Earth option 1/3; verify base values in the methodology; blank a selected cost and verify blocked output; inspect chart labels, restore defaults, save and reopen. Record Excel version, results and reviewer. Engine/OOXML validation and rendered previews do not replace this gate.

Original sponsor/academic scope, community authorization, complete upstream redownload, NAICS concordance, recipient identity and local project costs remain unresolved as detailed in the reports. These limits do not prevent use for transparent research exploration; they do prevent claims of adopted priorities, confirmed receipts or investment feasibility.
