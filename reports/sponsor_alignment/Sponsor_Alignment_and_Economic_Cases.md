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
