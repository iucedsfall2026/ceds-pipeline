# Optional public acquisition

Run from the package root. Each request creates a timestamped directory; raw bytes are never merged automatically.

```bash
python3 scripts/acquire_public_data.py --source qcew --year 2024 --area 40001
python3 scripts/acquire_public_data.py --source qcew --year 2024 --area 27005
python3 scripts/acquire_public_data.py --source acs --year 2024 --area 4595
python3 scripts/acquire_public_data.py --source hud
```

ACS needs `CENSUS_API_KEY` in the environment; do not put secrets into source files or logs. No supplied key means an explicit not-executed record. QCEW accepts public area FIPS codes and recent slice years. HUD downloads the specifically reviewed 2025 publication regardless of `--year`; selecting a newer HUD notice requires a code/reference update and verification.

`request.json`: source, requested year/area, retrieved UTC time, public URL, redacted parameters, HTTP status, completion status, SHA-256 and bytes where successful. Failure records are not data. `raw.csv` QCEW fields include area_fips, own_code, industry_code, agglvl_code, disclosure_code and annual_avg_emplvl. Always respect disclosure_code and the BLS data dictionary; empty/suppressed employment must not be interpreted as observed zero. ACS raw JSON starts with the returned header and includes estimate/MOE fields in the request. HUD raw PDF requires supervised row verification.

The included QCEW downloads were schema checked; 24 disclosed Adair/Becker observations were reconciled. Other agency methods in the research register were not executed. Request timestamps describe actual execution; the report review date identifies the analytical review baseline.
