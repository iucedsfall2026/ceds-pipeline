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
