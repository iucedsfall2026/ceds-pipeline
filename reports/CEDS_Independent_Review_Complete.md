> Final integration notice: Final_Integration_Assessment_v1.0.0.md and Final_Acceptance_Matrix.md govern current acceptance. Earlier completion labels are historical. Construction-only concordance and scale evidence are in canonical/release_evidence.json.

# Sponsor alignment and economic decision-support cases

Indiana University DSIP Fall 2026 • Cherokee & White Earth Nations CEDS

## Assessment

The official project description supports the direction of the existing work: an initial reusable framework joining economic development, infrastructure planning, energy analysis, dashboards and transparent decision models. The delivered revision demonstrates two independently reproducible research cases with quantitative decision thresholds. It does not establish a site-specific investment recommendation, adopted tribal priorities or sponsor acceptance.

The important improvement is economic rather than cosmetic. Cherokee's aggregate industry finding is now decomposed by county, and the energy model identifies the extra annual benefit needed to justify a hypothesized configuration premium. White Earth's vacancy diagnosis now distinguishes nonseasonal stock and links a housing service question to an explicit capital switching value. Both cases state what decision the calculation can support and what evidence it cannot supply.

## 1. What the official document establishes

Primary source: `references/DSIP_Fall_2026_Project_Descriptions.pdf`, physical page 6, “Cherokee & White Earth Nations CEDS.” The source names IU Innovates as client, Kyle Stirling as sponsor and the project as continuing. The exact extracted page is retained in `DSIP_Official_Page_6.txt`.

The body explicitly emphasizes a Cherokee economic-development and infrastructure framework integrating CEDS-style planning, energy infrastructure and battery storage analysis. It calls for responsible data use, tribal priorities, transparent costs/benefits/risks and reusable initial dashboards, models and recommendations. It presents examination of assets, infrastructure gaps, development opportunities and centralized/distributed BESS as exploratory possibilities. It does not require every infrastructure category to be fully modeled, guarantee a profitable BESS project or prescribe a specific software platform.

White Earth appears in the title and useful links. The detailed body focuses on Cherokee and potential adaptation to other Tribal communities. A White Earth housing/workforce case is therefore a defensible user-directed adaptation, not a housing requirement stated in this PDF. The official page also does not establish a course grading rubric, later sponsor instructions, approved priorities, actual project costs or community participation by this project.

This source corrects the earlier report's “original description unavailable” finding. It does not retroactively confirm every feature previously attributed to the sponsor. The initial description may have evolved; Kyle should confirm any subsequent scope changes.

## 2. Requirements matrix and implementation sequence

`Sponsor_Requirements_and_Project_Gap_Matrix_BEFORE.md` and its CSV were written before changes to the analysis or workbooks. They record 15 scope and acceptance items, distinguish explicit requirements from exploratory options and user interpretations, and identify existing evidence and remaining gaps. The AFTER matrix retains each pre-change assessment and adds revision evidence and unresolved conditions. The current root `reports/sponsor_acceptance_matrix.csv` is synchronized with the AFTER matrix.

The validated pipeline and ten existing worksheet positions were retained. One Decision case worksheet was appended to each workbook because the evidence-to-decision workflow was not previously visible as one coherent case. No new Streamlit work, upstream agency refresh or replay of the original 21-stage pipeline was needed. The preserved source archive and earlier canonical outputs remain unchanged.

## 3. Cherokee: regional capability and energy appraisal

### Original data and quantitative finding

The new script reads `data_model/03_CBP_Business/CBP_SECTORS.csv` directly, selects Cherokee's 14 reference counties, NAICS 23 and years 2018/2023, verifies one row per county/year, and sums establishments. Counts increase from 2,520 to 2,747: net +227, +9.01%, approximately 1.74% compounded annually.

Tulsa rises from 1,458 to 1,593, contributing +135, or **59.47% of the net regional increase**. The other 13 counties contribute a net +92. Ten counties increase and four decline. The decomposition reconciles exactly to the regional total in `cherokee_construction_county_decomposition.csv`.

This is a meaningful qualification of the aggregate finding: the same regional growth rate should not be treated as uniform local opportunity. It supports a geographically targeted supplier/capability investigation. Establishments are business locations, not tribally owned firms, jobs, output, unmet demand or net business births. NAICS continuity remains a gate before stronger historical inference. No causal relationship between construction growth and electricity constraints is established.

### Economic-development connection

There are two evidence streams within the case. CBP informs where a business-capability question may be investigated. The official brief and the public Cherokee energy plan justify considering a separate critical-service resilience question. Neither stream proves that BESS solves a construction-industry constraint. The candidate decision is to scope and evaluate a service need before allocating resources to an asset or program.

Relevant alternatives include no new program/asset, supplier coordination, skills assessment, efficiency, generator backup, centralized BESS, distributed BESS and solar plus BESS. Supplier/training alternatives remain unevaluated financially because program costs and effects are absent. The BESS component supplies a transparent conditional evaluation, not a ranking across unlike interventions.

### Quantitative economic evaluation

Let `AF = sum(t=1..n)(1+r)^(-t)`, with `AF=n` at zero discount. For initial centralized capital C and annual FOM fraction f, the constant annual gross service benefit needed to cover the modeled costs is `C*(1/AF+f)`.

Using the retained ATB-reference life of 15 years, 4% FOM and an analyst-selected 7% discount rate, required annual benefit is **14.9795% of capital**. These are reference/assumption inputs, not local observations.

Now define `p=C_distributed/C_centralized−1`. Under equal service, life, discount rate and FOM fraction, incremental annual cost is:

`ΔEAC = p*C*(1/AF+f)`.

At an explicitly illustrative **20% capital premium**, the additional annual benefit required is **2.9959% of centralized capital per year**. At 0% discount it is 2.1333%. A zero premium yields zero incremental modeled cost; a negative premium yields a cost saving under the same restrictive conditions. The workbook accepts these valid cases, blocks a missing premium and leaves the dollar threshold blank until centralized capital is supplied.

This switching rule answers a practical question: what additional value would the more costly configuration have to demonstrate? It does not demonstrate that value. Engineering service equivalence, availability, charging/dispatch, controls, interconnection, replacements, taxes, salvage, incentives and financing differences must be accounted for in a real comparison. FOM conventions must avoid double counting degradation/augmentation. Benefits and costs need a consistent real/nominal basis.

| Configuration issue | Evidence needed for an actual comparison |
|---|---|
| Service boundary | Same critical loads, duration, operating constraints and reliability target |
| Centralized arrangement | Connection topology, shared failure exposure, site capacity and common controls |
| Distributed arrangement | Site-specific access, control/maintenance requirements and measured service advantages |
| Costs | Comparable installed quotes, interconnection, charging, maintenance and replacement schedules |
| Benefits | Validated tariff savings and avoided service losses; no duplicate monetization |
| Decision authority | Tribal priority, ownership, procurement and data permissions |

These are investigation questions, not assertions about which configuration performs better locally.

### Candidate action, KPI and validation

CH-IND and CH-ENERGY propose a scoped supplier-needs review and an authorized critical-service appraisal. The contextual baseline is 2,747 construction establishments in 2023. Implementation measurement counts facilities with an approved service definition, load and outage baseline; its current baseline is unavailable, not zero. A possible later outcome measure is avoided critical-service interruption hours per year, requiring measured service records and a defensible attribution method. Targets and owners remain unapproved.

The complete chain is original CBP rows → reconciled county change → uneven regional capability context → unverified supplier/service question → alternatives → conditional incremental cost threshold → proposed appraisal action → defined contextual/implementation/outcome KPIs → explicit local evidence and approval requirements.

## 4. White Earth: housing diagnosis and service-equivalent appraisal

### Original data and quantitative finding

The script reads the original prepared ACS 2024-release rows for White Earth. B25004 reports 1,679 vacant units, including 1,315 seasonal/recreational/occasional units. Summing the six other vacancy categories independently gives **364 nonseasonal vacant units**, with approximate 90% margin **±39.5** using root-sum-of-squared component MOEs. The sum also equals total minus seasonal. Covariances are unavailable; this is an approximation, not exact design-based uncertainty.

Neither category establishes available or habitable supply. Even 364 must not be interpreted as an acquisition/rehabilitation inventory. For renter cost burden, sum B25070 categories 007–010 gives **267 households**; the computable denominator is `921−109=812`, giving **32.88% ±4.06 percentage points**. The 109 not-computed ratios are not assumed unburdened. These are different housing universes and do not form a housing-shortage calculation.

### Economic interpretation and alternatives

The findings support separate investigations of availability/condition and affordability. They do not prove a binding housing supply constraint, program eligibility, legal ownership or that housing causes labor-market nonparticipation. Possible interventions include no intervention, an authorized condition/availability assessment, rehabilitation, construction, assistance and workforce-access coordination.

The action sequence matters: define the household service and verify rights, condition and infrastructure before comparing project costs. Water/sewer capacity, utility access, transport, tenure, location, quality and duration could change feasibility. Their absence from this dataset is missing evidence, not proof that these services are inadequate.

### Quantitative economic evaluation

The retained synthetic case assumes rehabilitation upfront cost $150,000 and $5,000 annual recurring cost; assistance $0 upfront and $18,000 annually; 20 years, 7% discount and equal household service. These are invented teaching inputs. At these inputs, rehabilitation costs $19,158.94 per discounted household-year and assistance $18,000.

Rather than call either option preferable, the new calculation finds the rehabilitation capital that would produce cost parity:

`C_rehab* = C_assistance + (O_assistance−O_rehab)*AF`.

Here, `AF=10.59401425` and **C_rehab*=$137,722.19**. The illustrative $150,000 rehabilitation capital is **$12,277.81 above parity**, equivalent to **$1,158.94 additional annual cost** for the assumed one-household service. At zero discount, the parity capital rises to $260,000. This demonstrates that the decision is sensitive to time-value assumptions, even before service differences are considered.

A real rehabilitation proposal above the switching value would require justified additional benefits, different costs or a different service specification to be preferred on economic grounds. This is a conditional threshold, not a local budget, ceiling, willingness-to-pay estimate or recommendation. A negative switching value means no nonnegative upfront capital can match the comparator under the stated recurring costs. Different occupancy, useful lives, residual values, tenure security or household outcomes invalidate simple parity unless modeled consistently.

New construction remains in the retained Scenario selector as an explicitly synthetic alternative. HUD TDC ceilings remain separate regulatory references. The new comparison adds no claim about local construction costs and uses no provisional federal-award total as funding.

### Workforce and infrastructure integration

ACS labor participation is 56.12% ±0.88 points for the 2020–2024 statistical area. It is a contextual indicator, not a count of people who would work if housing improved. County LAUS and LODES remain separate universes; the packaged OD main files omit interstate flows, so no new causal commuting interpretation is made.

The case exposes existing infrastructure context: mapped road length of 3,947.996 km across the reservation and off-reservation trust land, and broadband subscription of 85.09%. Roads were staged geospatial derivations, not remeasured here. Neither road length nor subscription proves service adequacy, transport access, speed, affordability, ownership or readiness for a housing project. No statistical boundary is interpreted as legal title.

### Candidate action, KPI and validation

WE-HOUSING, WE-AFFORD and WE-WORK propose a locally authorized needs/condition/service review followed by comparison of actual proposals. Context KPIs include nonseasonal vacancy, computable renter burden and labor participation, with their stated universes and uncertainty. Implementation measurement counts properties with verified rights, condition and service access. A later outcome measure is actual cost per occupied, service-equivalent household-year. Project baselines, owners and targets are unavailable until authorized.

The complete chain is original ACS components → vacancy and burden findings → separate availability/affordability questions → unverified development constraints → alternatives → service-equivalent capital switching value → proposed housing appraisal action → measurable context/implementation/outcome indicators → documented rights, costs, service and approval gates.

## 5. CEDS substance and stakeholder usability

The EDA framework includes background, SWOT, strategic direction/action and evaluation, with resilience and community participation throughout. These products support the four analytical functions; they do not constitute an adopted CEDS. Context indicators must not be mistaken for intervention outcomes. The new KPI register distinguishes contextual baselines, implementation measures and prospective outcomes, while leaving targets and responsible owners unapproved.

West Central Vermont's public dashboard connects indicators to goals, explains definitions and interpretation, and identifies geographic caveats and source uncertainty. The useful design lesson is a visible connection between measure, meaning and decision. This revision adds that connection in each Decision case sheet, preserves the existing native charts and selectors, and explicitly distinguishes approved goals from proposed questions. Its public-participation basis cannot be reproduced by interface design. CEDS in Action provides implementation examples, not comparable numerical benchmarks; its lesson is to connect investigation to a concrete next action.

Reviewed references: [EDA CEDS Content](https://www.eda.gov/resources/comprehensive-economic-development-strategy/content), [West Central Vermont Dashboard](https://www.westcentralvt.org/ceds-dashboard-1/), [CEDS in Action](https://www.cedscentral.com/ceds-in-action.html). Review date: October 21, 2026. No external region's priorities, thresholds or expected impacts were transferred.

The two books remain distinct. Cherokee retains industry selection, county business context and energy thresholds. White Earth retains vacancy composition, burden, workforce context and housing alternatives. Each new case presents quantities, units, meaning, economic conditions, action and KPI on one worksheet. Scenario edits do not alter observations. The original ten sheets' content and formulas are preserved except an Overview navigation note; native chart/table definitions and data validations are preserved.

## 6. Provenance, data gaps and reproducibility

Observed prepared agency rows remain class A; aggregation and switching values are B; ATB/HUD references C; the configuration premium and teaching costs D; proposed opportunities/actions E; missing site/household/approval evidence F. No new G project approval is claimed. `data_provenance_register_sponsor_revision.csv` combines the earlier register with the new case derivations, while preserving the original register unchanged.

The most useful remaining public-data work is compatible NAICS/comparator review, complete LODES coverage and suitable official infrastructure/affordability enrichment. The existing API register documents Census, BLS, LEHD, FCC, EIA, FEMA, HUD and USAspending access methods and restrictions. No new API call was needed to derive these improvements. Public data cannot resolve property rights, actual load/outage losses, service equivalence, contractor quotes or authorized community priorities by itself.

Recipient-resolution work should also reconcile the user's previously reported review of 41 entities against a documented adjudication record. That conversation is not silently treated as verified affiliation evidence. Candidate USAspending amounts remain available for explicitly provisional exploration, separated by financial concept and excluded from project budgets.

Reproduction uses the same architecture. `build_decision_cases.py` reads prepared original rows and writes new canonical outputs. `build_workbooks.mjs` retains the existing builder and adds the case sheets. `validate_decision_cases.py` independently sums source categories and discounted cash-flow streams, checks exported values and verifies preservation of existing workbook content and native objects. `build_all.py` incorporates these additions. The earlier original pipeline audit is reused rather than replayed unnecessarily.

## 7. Validation result and acceptance limits

The retained 51 independent delivery checks and 14 original engine tests pass. The new case validation adds 44 independent checks and 11 engine checks, including missing versus zero inputs, a negative BESS premium and zero-discount thresholds. The existing ten-sheet cells/formulas, chart/table XML and validation rules are preserved, except the documented Overview note. Both new case sheets and the affected Overview views were rendered and inspected. The pre-revision canonical hashes remain unchanged.

These checks validate a reproducible analytical demonstration. They do not establish the value of an actual investment. Native Microsoft Excel for Mac open/recalculate/save/reopen remains untested. Kyle and designated tribal stakeholders must confirm current scope, priorities, service definitions, data permissions, costs, benefit measures, action owners and targets. No approval, consultation or project outcome is fabricated.

Completion assessment: **two defensible conditional research decision-support cases are delivered; operational investment appraisal and stakeholder acceptance remain partial/unverified**. This distinction is substantive: the economic decision rules are explicit and tested, while the evidence needed to apply them locally is recorded rather than invented.


---

# Retained earlier audit and methods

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


---

> Historical pre-sponsor-document assessment. The official DSIP description has now been supplied and reviewed. For current scope, completion status and added decision cases, read `sponsor_alignment/Sponsor_Alignment_and_Economic_Cases.md` and the AFTER matrix. Original numerical findings below are retained.

# Data and API gap assessment

The highest-value gaps are local decision evidence, compatible industry classifications and verified recipient attribution. More public data alone cannot establish community priorities, facility economics, housing availability or legal rights.

`api_feasibility_register.csv` contains 16 candidate sources with economic question, missing variable, official documentation, access method, geography, period/frequency, credentials, transformation, restrictions, benefit, priority and implementation status. `missing_data_register.csv` provides a shorter operational view. Documentation was reviewed on 21 October 2026; actual acquisition logs contain their execution timestamps. A documented method is not described as a successful download.

## Completed acquisitions and checks

The independent additive module `scripts/acquire_public_data.py` supports ACS, QCEW public CSV slices and the HUD 2025 PDF. It saves raw bytes, redacted parameters, URL, retrieval time, status and SHA-256 in separate timestamped folders. It never overwrites `data_model/`. QCEW 2024 Oklahoma, Adair and Becker files were downloaded and schema-checked. Twenty-four disclosed county total/sector observations matched the staged values exactly. This limited corroboration does not validate every row, year, ownership class or suppressed observation.

ACS code is executable but requires `CENSUS_API_KEY` under the currently published examples. No credential was supplied, so its log records `NOT_EXECUTED_KEY_REQUIRED`. The requested variables are a small housing check, not a full automatic refresh of all 60 staged tables. HUD ceiling values were independently read from the official PDF; the module provides a reproducible PDF-download route. The official Cherokee energy plan was retrieved separately and preserved with its acquisition record.

The other methods are researched candidates, not implemented or executed clients. No restricted FCC Fabric, private household records, facility data or unapproved stakeholder information was acquired. New API responses require reviewed schemas, matching definitions and validation before replacing any canonical input.

## Decision-blocking gaps

| Gap | Blocked conclusion | Responsible next evidence |
|---|---|---|
| Sponsor and academic scope | Compliance with an original sponsor contract or course rubric | Original documents and named acceptance authority |
| Community priorities | Adopted CEDS objectives, targets or selected projects | Nation-led review with recorded consent and approval |
| NAICS and comparator universes | Specialization, shift-share, reliable structural rankings | Harmonized codes, complete coverage and matching state/national reference totals |
| Housing condition, rights and service | Available homes, conversion feasibility and project selection | Authorized inventory, rights review, inspections, infrastructure and actual bids |
| Facility load, outage, tariff and cost | BESS feasibility or resilience benefits | Authorized interval load, service standard, tariffs, engineering and installed costs |
| Recipient identity and transaction meaning | Confirmed tribal receipts or usable investment budgets | Verified UEIs/affiliations, transaction reconciliation and finance review |
| Interstate LODES completeness | Complete commuting flows or access constraints | Compatible main/auxiliary files across destination states and local interpretation |
| Experienced broadband quality | Service adequacy and affordability | Appropriate availability universe plus authorized quality/price evidence |

Census/TIGER boundaries can improve statistical mapping but cannot establish ownership. HUD CHAS may enrich affordability context after confirming supported geography and obtaining a token. DOE examples and ATB technology benchmarks can inform research questions but do not supply local benefits. FEMA NRI is modeled regional risk, not facility damage. EIA provides energy-system context, not a substitute for actual tariffs or loads.

## Refresh protocol

1. Fix the decision question, geography, universe, years and fields before acquisition.
2. Run a separate immutable request; preserve credentials only in environment variables and redact logs.
3. Verify content type, expected columns, keys, missing/suppression semantics and units.
4. Compare with the previous vintage; explain revisions and boundary/classification changes.
5. Rebuild original prepared stages only through an approved source refresh, then run the additive build and validation.
6. Publish a new version with a manifest, source register, unresolved gaps and reviewed workbooks. Never silently blend refreshed and older periods.

`acquisition/README.md` describes executable examples and dictionary fields. Archived sources remain the delivered baseline; live services may revise data or authentication requirements.


---

> Historical pre-sponsor-document assessment. The official DSIP description has now been supplied and reviewed. For current scope, completion status and added decision cases, read `sponsor_alignment/Sponsor_Alignment_and_Economic_Cases.md` and the AFTER matrix. Original numerical findings below are retained.

# Improved economic analytics and validation

## Observations, denominators and uncertainty

The canonical ACS table contains 12 indicators × 7 release years × 2 Nations. `indicator_dictionary.csv` contains the exact Census source fields. Population and median household income retain source units and MOEs. Income is in the release year's dollars. All percentage values are stored as proportions and formatted as percentages in Excel.

For a sum of components, the approximate margin is `sqrt(sum(MOE_i²))`. A difference uses the same root-sum-of-squares approximation. For a subset proportion `p=N/D`, the approximate 90% margin is `sqrt(M_N²-p² M_D²)/D`; if the radicand is negative, the plus-form ratio approximation is used. The implementation also takes that conservative fallback at p=1. Intervals are `p ± MOE`, bounded to [0,1]. These are approximations without covariance/replicate estimates, not exact design-based confidence intervals. Missing MOEs remain missing. Negative Census sentinel values are not valid estimates. Zero or missing denominators do not become zero rates.

Renter cost burden is `sum(B25070_007E:010E)/(B25070_001E-B25070_011E)`. The last category excludes ratios not computed. Severe burden is category 010 over the same computable universe. Owner burden combines categories 008–011 and 019–022 of B25091, dividing by total minus 012 and 023 (not computed). These indicators are not based on all households, nor do they measure household eligibility.

Vacancy is B25002_003E/B25002_001E. Seasonal/occasional vacancy is B25004_006E/B25004_001E. B25034 describes year built, not observed physical condition. Broadband B28002_004E/B28002_001E describes subscription, not network quality or availability. Labor participation is B23025_002E/001E; employed share is B23025_004E/001E. Poverty is B17001_002E/001E; bachelor's or higher is sum B15003_022E:025E/001E.

The source variables and observations are in `acs_source_components.csv`. Original source acquisition timestamps are unknown where not recorded; a file's local timestamp is not represented as an agency retrieval date. Source years are retained rather than silently treating 2024 as current 2026 conditions.

## Change measures and labor context

Endpoint percentage change is `100*(end/start-1)`; compound annual growth is `(end/start)^(1/(end_year-start_year))-1`, requiring positive start and positive elapsed years. Only complete disclosed regional endpoints are retained. Establishment counts are not employment, output, value added, ownership or firm survival. NAICS continuity is pending. LAUS is resident labor-market context; LODES is job-location/flow context and may omit out-of-state destinations depending on the packaged files. A high outbound-job share does not identify transport barriers or individual commuters.

No significance claim is made from overlapping ACS trends. A formal two-period test would need covariance and compatible universes. No causal or predictive econometric model was estimated.

## Cherokee conditional BESS demonstration

`AF(n,r)=sum(t=1..n)(1+r)^(-t)`, equivalent to `(1-(1+r)^(-n))/r`, and `AF(n,0)=n`.

With initial cost C, annual gross service benefit B and reference annual fixed O&M fC, `NPV=-C+(B-fC)*AF`. The break-even benefit fraction is `B/C=1/AF+f`. The baseline n=15, r=7%, f=4% gives 14.97946247% of initial capital per year. At zero discount it gives 10.66666667%. Capital and benefit cells begin blank; no project NPV is implied until the user enters hypothetical values.

ATB's commercial-storage benchmark supplies f=4% and the 15-year reference. Its approximately one cycle/day and 85% round-trip efficiency are context, not a dispatch simulation. The FOM convention accounts for maintaining capacity; adding a full augmentation schedule without changing that convention would double count. Energy purchases, tariff dispatch, taxes, incentives, salvage, financing, variable costs and site engineering are not modeled explicitly. Annual benefits must consistently account for omitted operational costs. User rates and benefits must use a consistent real/nominal basis. The model is not a benefit-cost appraisal of an actual facility. Horizons beyond the 15-year reference are blocked.

The native sensitivity table changes years and discount rate, holding other inputs fixed. The break-even curve illustrates the discount assumption. Service-equivalent alternatives—generator, efficiency, BESS, solar plus BESS and no new investment—require common load, duration, reliability and cost evidence before comparison. The present model does not rank them.

## White Earth conditional housing demonstration

For upfront cost C, annual operating/service cost O and H households served every year, `PV_cost=C+O*AF(n,r)`, `PV_household_years=H*AF(n,r)`, and `cost_per_discounted_household_year=PV_cost/PV_household_years`. This is cost-effectiveness under an assumed constant service stream, not a benefit-cost ratio. Discounting service years and costs at the same rate is a chosen convention. It is not an affordability limit or predicted rent.

Synthetic teaching alternatives initialize rehabilitation at $150,000 plus $5,000/year; new construction at $350,000 plus $4,000/year; assistance at $0 upfront plus $18,000/year. These are invented, visibly labeled assumptions, not regional estimates. H=1, n=20 and r=7% are assumptions. Rehabilitation returns $19,158.94 per discounted household-year; at r=0, $12,500. Assistance returns $18,000. A true zero capital value is allowed, whereas a blank capital value blocks the selected output. Valid horizons are 1–100 years, but no life-extension or replacement evidence is implied.

Rehabilitation, construction and assistance may supply different location, tenure, quality, duration, security and household outcomes. Consequently no cheapest-option recommendation is displayed. Obtain common service definitions, useful lives, replacement costs, vacancy/occupancy, delivery times and residual values before using the comparison operationally.

The 2025 HUD White Earth TDC values—$438,741, $487,045, $549,358, $595,784 and $644,506 for 1–5 bedrooms—are administrative ceilings, not local bids, actual project costs, household market values or grant commitments. The separate annualization is a reference exercise only. Source: HUD TDC PDF, White Earth row.

## Validation and known limits

`validate_delivery.py` reconstructs key rates and poverty MOEs directly from staged source components; verifies each sector CAGR, structure and native workbook objects; reruns canonical builders and compares hashes; and checks source preservation. The workbook builder tests scenario defaults, zero discount, changed years, invalid horizons, blank inputs, option selection and native sensitivity values. Original independent checks and fresh QCEW reconciliation are also retained.

During development the workbook engine interpreted a pipe in lookup keys as a regex operator; keys now use underscores. It also equated a numeric zero with an empty-string test in an indexed formula; COUNT-based selected-input guards now distinguish missing from zero. Both fixes are exercised by the final tests. An initial OOXML chart test expected a different valid chart path; the test was corrected to recognize the actual `xl/drawings/charts/` export path. This was a test-discovery issue, not absence of charts.

All ten sheets of each book were rendered and reviewed; formula scans show no errors. That is not proof of desktop Mac compatibility. Ordinary viewing needs no internet, macros or external links. Desktop Excel open/recalculate/save/reopen remains an explicit acceptance step.


---

> Historical pre-sponsor-document assessment. The official DSIP description has now been supplied and reviewed. For current scope, completion status and added decision cases, read `sponsor_alignment/Sponsor_Alignment_and_Economic_Cases.md` and the AFTER matrix. Original numerical findings below are retained.

# Cherokee Nation: economic evidence and candidate CEDS investigations

**Research brief — proposed for community review.** Census and county statistics describe different populations. None establishes tribal business ownership, enrolled-citizen outcomes or an approved investment.

## What the evidence supports

The 2020–2024 ACS estimate for the Cherokee OTSA is 521,336 residents (90% margin ±2,150), median household income $60,360 (±$616 in 2024 dollars), poverty 16.67% (±0.41 percentage points) and labor-force participation 58.57% (±0.35 points). These figures support needs-oriented discussion; they do not identify the causes of poverty or nonparticipation. All residents in the statistical area are included.

In the separate 14-county reference region, complete-coverage CBP construction establishments increased from 2,520 in 2018 to 2,747 in 2023: `(2747/2520-1)*100 = 9.01%`, or about 1.74% per year compounded. Manufacturing establishments fell from 1,315 to 1,226, a 6.77% decrease. These are business-location counts, not employment or tribal ownership. NAICS continuity still requires verification. The differences suggest questions about capability and business composition, not an industry ranking or a demonstrated market failure.

The official 2025 Cherokee Strategic Energy Plan describes an energy vision linking environmental stewardship, resilience, sovereignty and equitable participation. Its executive summary identifies organizational coordination and utilities/infrastructure data capacity as early steps. That supports the relevance of careful energy investigation. It does not establish a particular BESS site's economics or approve this project's proposed action.

## Evidence-to-decision demonstration

| Link | Research finding or proposed step |
|---|---|
| Observed evidence | Complete-coverage CBP construction endpoints; ACS participation and poverty with uncertainty |
| Calculation | Construction +9.01%; CAGR approximately 1.74%; participation 58.57% |
| Interpretation | Regional business activity and resident labor conditions can inform a capability review |
| Constraint or opportunity | Supplier or skills needs are hypotheses; unmet demand and tribal participation are unobserved |
| Alternatives | No new program; supplier coordination; targeted skills assessment/training, conditional on verified need |
| Quantitative evaluation | Descriptive endpoint evidence is available; program costs, beneficiaries and effects are absent. No intervention return or winner is calculated |
| Proposed action | CH-IND: authorize a scoped supplier/workforce needs review before designing a program |
| Candidate KPI | Annual complete-coverage construction establishments, baseline 2,747 in 2023; contextual indicator, not program impact |
| Validation | Confirm classifications, relevant businesses, actual demand, community priority, cost, authority and success definition |

Industry structure is the stronger observed empirical case. The energy scenario is retained as a complementary transparent financial demonstration because there is a public strategic context and a verified technology reference. It is not a substitute for the missing intervention evidence above.

## What the energy tool can answer

The BESS tool asks how much constant annual service benefit would be required to cover an assumed initial cost under a reference life and O&M convention. With 15 years, 7% discount and 4% annual fixed O&M, break-even gross benefit equals **14.98% of capital per year**. The threshold falls to 10.67% at 0% discount. These are normalized calculations, not observed savings or a project payback forecast. Capital and annual benefit start blank.

Compare no new investment, efficiency, generator, BESS and solar plus BESS only after defining equivalent critical load, duration and reliability. Acquire authorized load, outage, tariff, installed-cost and operating evidence; account for charging losses and costs without double counting. The workbook sensitivity table shows how assumptions change the threshold. It cannot quantify avoided outage losses or select a technology.

CH-ENERGY therefore proposes a critical-service definition and data baseline. Its candidate KPI is the number of facilities with an authorized load/outage baseline; that baseline is presently unavailable. CH-ACCESS proposes reviewing participation barriers without presuming transportation, childcare or skills are the cause.

## How this informs CEDS

Use the evidence for background, proposed SWOT and a prioritized research agenda. Use `action_register.csv`, `evaluation_framework.csv` and `community_validation_register.csv` to document alternatives, information needs and approval. No budget, owner, deadline or target has been invented. The next decision is whether these investigations address community-defined needs, followed by a service-equivalent appraisal if authorized.

Sources: `canonical/acs_indicators.csv`, `industry_endpoint_changes.csv`, `references/reference_parameters.json`; official Cherokee plan pp.3–4, preserved in `references/`. Statistical methods and financial omissions are in `C_Methodology.md`.


---

> Historical pre-sponsor-document assessment. The official DSIP description has now been supplied and reviewed. For current scope, completion status and added decision cases, read `sponsor_alignment/Sponsor_Alignment_and_Economic_Cases.md` and the AFTER matrix. Original numerical findings below are retained.

# White Earth Nation: housing, workforce and candidate CEDS investigations

**Research brief — tribal priority not confirmed by this project.** The census geography covers the White Earth Reservation and Off-Reservation Trust Land and all its residents. The separate three-county reference region is not an interchangeable population.

## A more useful housing diagnosis

The 2020–2024 ACS estimates 9,456 residents (90% margin ±255), median household income $56,681 (±$2,617 in 2024 dollars), poverty 21.59% (±1.87 percentage points) and labor-force participation 56.12% (±0.88 points). These contextual statistics do not establish individual barriers or citizen-specific outcomes.

Housing vacancy is 1,679 of 5,194 units, or **32.33% ±1.13 percentage points**. Of the vacant units, 1,315 are seasonal, recreational or occasional use: **78.32% ±2.92 points**. A high vacancy rate therefore cannot be read as an inventory of homes available to local households. The other vacant categories also do not prove availability, habitability, rights or willingness to rent or sell.

Among renters whose cost-to-income ratios are computable, 267 of 812 households face costs of at least 30% of income: **32.88% ±4.06 points**. The denominator excludes 109 not-computed ratios from 921 renter units in the source table. Severe burden is 13.05% ±2.84 points. Owner burden is 19.25% ±1.78 points using the separately defined computable owner universe. These are different populations and are not direct intervention eligibility counts.

Public White Earth housing materials describe affordable housing and repair/rehabilitation activity; economic-development materials describe business and community development objectives. Some housing-page content is dated, and the publicly hosted 2013 CEDS is historical. Neither proves current capacity, current adopted targets or approval of these proposals.

## Complete demonstration with explicit hypothetical appraisal

| Link | Evidence, interpretation and proposed decision |
|---|---|
| Observations | B25004 vacancy categories; B25070 renter cost ratios; source MOEs |
| Calculation | Seasonal 1,315/1,679=78.32%; burden 267/(921−109)=32.88% |
| Finding | Seasonal vacancy dominates the vacant-stock category while a distinct renter universe experiences cost burden |
| Interpretation | Housing access and affordability merit separate diagnosis; no causal link is established |
| Possible constraint | Condition, tenure, price, location or services may matter; none has been identified as the binding local constraint |
| Alternatives | No intervention, rehabilitation, new construction and assistance, with common beneficiaries and service specifications still required |
| Quantitative demonstration | Synthetic rehabilitation $150,000 upfront +$5,000/year, 20 years, 7%, one household yields $19,158.94 per discounted household-year |
| Sensitivity | At 0% the same example gives $12,500; synthetic assistance gives $18,000/year. These are examples, not comparable project bids or a ranking |
| Proposed CEDS actions | WE-HOUSING: validate availability/condition; WE-AFFORD: compare interventions after common service definitions |
| Candidate KPIs | Seasonal vacancy share and computable renter burden, annually refreshed with MOEs; approved targets absent |
| Validation | Community needs, property rights, condition, infrastructure, location, beneficiaries, useful life, occupancy, actual costs and authorization |

Housing is retained because the prepared dataset contains several direct and interpretable housing measures beyond vacancy. The evidence is stronger for diagnosing conditions than for selecting a housing project. The scenario is educational cost-effectiveness, not a monetary benefit estimate or benefit-cost ratio. It does not value tenure security, quality, location or household outcomes.

The HUD 2025 three-bedroom White Earth TDC ceiling is $549,358. It is a regulatory reference, not a local bid, available grant or unit market value. Its annualization remains separate from the synthetic intervention costs. No proposal is funded with the unverified federal-award candidates.

## Workforce and implementation

LAUS and LODES add separate county labor/job context. They cannot establish that housing causes nonparticipation or that a specific commuter needs transport assistance. WE-WORK proposes a locally authorized access review, including whether the packaged interstate flows are complete. Housing and workforce may interact, but that relationship is an untested hypothesis.

A Nation-led review should determine which households and outcomes matter, the appropriate service standard, and whether the proposed questions match current priorities. Use authorized aggregate findings and minimum necessary information. Leave ownership, budgets, deadlines and targets blank until approved. Monitor contextual ACS measures alongside future project-specific service and outcome measures; do not attribute ACS movements to an intervention without a valid evaluation design.

Sources: `canonical/acs_indicators.csv`, `vacancy_composition.csv`, `acs_source_components.csv`, `references/reference_parameters.json`; public tribal references in `reports/source_register.csv`. Methods and comparison limits are in `C_Methodology.md`.


---

