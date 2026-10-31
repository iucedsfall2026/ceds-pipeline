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
