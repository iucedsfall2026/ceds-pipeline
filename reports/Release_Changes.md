# Release changes and preservation

The original submission is retained byte-for-byte as `source_snapshot/CEDS_Independent_Review_2026-10-21.zip`; its original manifest and 250 input/output checks are rerun in the pristine original snapshot. All original Stages 1–7 scripts and data_model files are unchanged. New release files are additive relative to that original snapshot. The previous release remains separately preserved.

`Release_Change_Register.csv` lists added/modified delivered files against the immediately preceding working release with old/new hashes. The register excludes its own recursive hash, generated extracted/cache files, and baseline/log copies. `OUTPUT_MANIFEST.csv` covers those included copies too. Final acceptance and package logs are new release artifacts, not observed economic data.

Workbook changes are deliberately confined to Cherokee Decision case D10/D11/A46/A47 (scale interpretation and construction concordance) and White Earth Decision case B14 (horizon/rate validity independent of unrelated alternative costs). The other ten sheets retain all cell values/formulas, charts, tables and validations. Six dedicated checks enforce this scope. Both retain eleven sheets and their existing chart counts. No source observation, previous canonical calculation or existing action/SWOT/evaluation register was overwritten.

New scripts: build_release_evidence.py, acquire_release_reference.py, validate_release_evidence.py, reproduce_release.py and verify_clean_release.py. Changed scripts: build_all.py, build_workbooks.mjs and package_release.py. The first ten-sheet preservation test is retained unchanged. New numerical outputs are separately named construction_scale_benchmark.csv, construction_naics_concordance.csv and release_evidence.json.

The original build is deterministic for 87 analytical CSVs. Original JSON build timestamps and associated metadata may vary. Excel export relationship IDs also vary; the clean reconstruction test resolves actual relationship targets before comparison. These exclusions are explicit and do not suppress cell/formula/value/style/chart/table/validation differences.
