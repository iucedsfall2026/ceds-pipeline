> Historical pre-sponsor-document assessment. The official DSIP description has now been supplied and reviewed. For current scope, completion status and added decision cases, read `sponsor_alignment/Sponsor_Alignment_and_Economic_Cases.md` and the AFTER matrix. Original numerical findings below are retained.

# Independent audit and implementation assessment

Cherokee Nation and White Earth Nation • Review date: 21 October 2026

## Decision

Preserve the prepared-data pipeline and add an independently documented analytical and Excel delivery layer. The original pipeline is reproducible from its staged inputs. The new products improve derived uncertainty, housing diagnosis, financial edge cases, visual explanations and reproducibility. They are research decision-support tools, not adopted CEDS documents, investment appraisals or certified tribal statistics.

This final assessment supersedes the implementation status in `validation/initial_audit/Independent_Audit_and_Excel_Design_EN.md`. That report remains the detailed pre-change audit, with its original evidence and limitations. The preserved ZIP is the immutable source authority; the additive package does not alter it or develop Streamlit.

## What was independently established

| Question | Finding | Evidence in this package |
|---|---|---|
| Release integrity | All 250 original manifest entries matched | `validation/initial_audit/submission_verification.log` |
| Pipeline reproducibility | 21 builders succeeded; a clean rebuild reproduced all 87 analytical CSVs byte-for-byte | `validation/initial_audit/clean_build.json`, `clean_comparison.json` |
| Metadata differences | 15 JSON differences were timestamps and dependent hashes, not analytical CSV changes | `validation/initial_audit/metadata_differences.json` |
| Independent source calculations | 32 initial checks passed, including 25 sector endpoint comparisons | `validation/initial_audit/independent_test_results.csv` |
| Original Excel delivery | Workbook-generation step was absent; original books lacked native charts; Cherokee zero-rate annuity formula divided by zero | Initial audit section 1; `excel_structure.json` |
| New Excel delivery | Two differentiated books, ten sheets each, native charts, year selectors, editable scenarios and native sensitivity tables | `scripts/build_workbooks.mjs`; `workbooks/`; worksheet render PNGs |
| Recalculation | 14 engine tests passed, including zero rates, selectors, invalid horizons, blank versus zero and sensitivity corners | `validation/excel_recalculation_tests.json` |
| Independent final checks | Source calculations, CAGR, OOXML structure, cached errors, deterministic canonical rebuild and source preservation tested | `validation/delivery_validation.json` |
| Additional agency corroboration | 24 disclosed 2024 QCEW observations for Adair and Becker matched a fresh official download | `validation/qcew_external_reconciliation.json`; `acquisition/` |
| Desktop compatibility | Native Mac Excel opening, rendering and recalculation were not available to test | Explicit unresolved acceptance gate |

Execution proves computational consistency, not upstream accuracy or a useful causal interpretation. New downloads are retained separately and are not silently spliced into historical series.

## Architecture and dependencies

The original archive contains 251 release files, including its manifest. See `validation/initial_audit/file_inventory.csv` for the inventory and `input_inventory.json` for dataset schemas. The original 21-step execution order and logs are preserved in `build_results.json` and `build_01.log` through `build_21.log`. Source files are under the archived `Main_Model_CEDS/data_model/`; original scripts and outputs are under `CEDS_Economic_Intelligence_Starter/`.

| Stage | Actual implementation and inputs | Transformation and output |
|---|---|---|
| Original regional background | `build_stage1.py`; QCEW employment, CBP establishments by county/year | County baseline; no tribal ownership inference |
| Original socioeconomic context | `build_stage2.py`; ACS estimate/MOE/variable/year | Long indicator table; original derived shares did not propagate MOE |
| Workforce | `build_stage3.py`; LAUS annual summaries and LODES RAC/WAC/OD | Separate resident labor and job-location/flow context |
| Infrastructure | `build_stage4.py`; EIA, FEMA, NLCD, transportation | Regional screening context; not facility or property appraisal |
| Funding | `build_stage5.py`, `build_stage6a_part3.py`; USAspending candidates | Recipient queue and exploratory amounts |
| Regional analysis | `build_stage6a.py`, parts 2–5; county and sector tables | Coverage-gated regional sums and endpoint comparisons |
| Decisions | Stage 6B/6C/6D builders | Original 9 candidate actions, 29 evidence links, 15 KPIs |
| Original scenarios | Stage 7 builders; manual ATB/HUD benchmarks | Conditional public-reference calculations |
| Improved indicators | `scripts/build_analytics.py`; ACS component estimates/MOEs, original processed CSVs | 168 estimates, approximate uncertainty, housing categories, industry CAGR, geography and provenance tables |
| Governance | `references/decision_framework.json` → `scripts/build_governance.py` | Six proposed actions, SWOT, evaluation and community-validation registers |
| Excel | `canonical/workbook_data.json`, `decisions.json` → `scripts/build_workbooks.mjs` | Two independently testable presentation products |

Source → validation/coverage → canonical indicators → findings → proposed actions/KPIs → Excel. CSV and JSON remain reusable independently of the spreadsheet. The builder reads some original processed outputs; their source lineage is supported by the independently executed clean original build, not by assuming the packaged outputs correct.

## Provenance and quality

`canonical/data_provenance_register.csv` provides the required fields for major displayed analytical values and financial references. `acs_source_components.csv` retains actual source rows; `indicator_dictionary.csv` specifies component variables and denominators. `references/reference_parameters.json` distinguishes official benchmarks from chosen assumptions. Decision and qualitative registers identify judgments separately.

Classes: A observed/publicly reported; B derived; C external official benchmark; D hypothetical assumption; E qualitative interpretation; F missing or unverified; G authorized validation. No project-specific G approval has been established. Publicly published tribal plans are authoritative documents about their own contents; they do not validate this project's actions.

The staged ACS data cover releases 2018–2024, with 21,104 records across 60 tables. Consecutive five-year estimates overlap; nominal income is not real purchasing power. ACS census areas include all residents and are not enrolled-citizen statistics. County groupings are separate regional contexts: 14 Oklahoma counties and 3 Minnesota counties. `geography_crosswalk.csv` records membership without claiming boundary equivalence.

QCEW source coverage includes 731 suppressed rows among 2,539 private-sector records. Only 63 of 307 regional sector/year groups are fully disclosed. The inspected original aggregation correctly excludes suppressed values rather than using reported zeros as actual employment. Eligible endpoints do not guarantee comparable NAICS definitions across vintages. LODES jobs, LAUS people and QCEW covered jobs are not interchangeable. Land cover does not establish ownership, availability or developability.

The original package contains secondary snapshots such as `processed/stage7.zip`; equivalence of that nested archive was not established. It is not a build authority. The immutable original ZIP plus the additive scripts and versioned canonical outputs are the delivered authorities.

## Deficiencies addressed and unresolved

| Priority | Finding | Action taken / remaining gate |
|---|---|---|
| High | Missing reproducible Excel layer | Added builder, exports, renders and tests |
| High | Zero-discount financial failure | Explicit zero-rate annuity branch; tested |
| High | Derived ACS uncertainty missing | Added documented approximate 90% MOEs and intervals |
| High | Vacancy alone poorly diagnoses housing | Added seasonal vacancy, tenure-specific computable cost burden and age-of-stock evidence |
| High | Sponsor/academic requirements unverified | Acceptance matrix marks original brief and IU scope unavailable; no inferred approval |
| Medium | Invisible benchmarks/assumptions | Versioned reference table plus visible scenario inputs; these are not local observed costs |
| Medium | Industry classification and suppression | Coverage gates retained; concordance remains pending; LQ/shift-share deferred |
| Medium | Unvalidated funding attribution | Preserved candidate queue, separate financial concepts and explicit exclusion from budgets |
| Medium | Community-defined objectives absent | Proposed actions and validation questions provided; owners, budgets and targets left unapproved |
| Medium | Mac Excel acceptance unavailable | Supply a concrete desktop acceptance checklist in README; status unresolved |

## Requirements, CEDS alignment and benchmarks

See `reports/sponsor_acceptance_matrix.csv` and `ceds_gap_matrix.csv`. The supplied master prompt is the direct user requirement. Kyle Stirling is named as sponsor by that prompt; original sponsor acceptance evidence and the Indiana University DSIP Fall 2026 brief were not supplied or verified. An independently retrieved official Cherokee energy plan provides strategic context, not a new sponsor contract.

EDA guidance organizes CEDS around background, SWOT, strategic direction/action and evaluation, with economic resilience and participation throughout. These products support all four analytical functions, but do not meet the participation/adoption requirements of an official CEDS. Targets must be authorized before showing progress-to-target.

West Central Vermont's dashboard is useful for goal-organized indicators, plain-language explanations, source definitions and uncertainty/context notes. This design adopts those communication principles without transferring Vermont priorities or thresholds. CEDS in Action is a collection of examples useful for considering implementation and engagement, not a comparable quantitative benchmark dataset. Neither establishes appropriate tribal priorities. Sources and access dates appear in `source_register.csv`.

## Funding audit disposition

The 5,688 staged candidate rows were verified, not assumed. Deduplication by nation search and generated award identifier found 5,688 distinct keys and no conflicting financial snapshots. This does not prove no overlapping related entities, transaction/amendment duplication or correct recipient attribution. The search output is an award-level snapshot, not a transaction ledger. Search-window dates do not imply fiscal-year expenditures. Negative values remain signed. Loan principal, subsidy cost and award amount remain separate concepts; none is a cash-receipt total.

Resolve every candidate with exact UEI, legal recipient name, parent hierarchy and authoritative affiliation evidence; preserve alias decisions and reviewer/date. Retrieve award details and transactions only after entity resolution; reconcile modifications, deobligations, award type, period and monetary meaning. Require a second authorized review before aggregating confirmed receipts. The unresolved review queue remains in `canonical/recipient_review_queue.csv`. No provisional funding figure supplies a scenario budget or economic-impact claim.

## Research feasibility

The available series support descriptive levels, uncertainty, complete-coverage changes and transparent conditional scenarios. Seven overlapping ACS releases are not seven independent annual observations. Small samples, changing geography/classification, selection and unavailable intervention timing prevent defensible causal regression, forecasting or program evaluation here. Correlation matrices would be misleading. LQ needs matching industry/total/reference universes; shift-share needs complete consistent sector panels and a comparator. No such result is asserted. No economic multiplier, jobs-created, investment feasibility or program-effect claim is made.

## Prioritized next steps

1. Confirm sponsor scope, local decision questions and authorized data governance; high value, low computational effort, governance dependency.
2. Desktop Mac acceptance and NAICS/coverage review; high integrity value, moderate effort, required before operational use.
3. Obtain consented housing condition/availability and facility load/tariff/outage/cost data; high decision value, substantial local coordination.
4. Resolve recipients and financial concepts before funding summaries; high integrity value, substantial review effort.
5. Add suitable same-universe state/national comparator data and inflation adjustment when questions require them; moderate value, moderate effort.
6. Only after those gates, consider project appraisal, approved targets, mapping or additional interfaces. No additional interface was implemented.
