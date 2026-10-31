#!/usr/bin/env python3
"""Export the public-safe subset of the CEDS pipeline for the project website.

Run from the root of the ceds-pipeline repository:

    python3 scripts/export_site_data.py --out ../iucedsfall2026.github.io/data

Writes two files into --out:
    ceds-data.json    tabular data used by every dashboard page
    boundaries.json   simplified Census boundaries for the maps

Rules this script enforces:
  * Only canonical tables and staged public federal sources are read.
  * Federal funding totals and recipient lists are NOT exported. They are
    unverified name matches and stay in the private repository.
  * Nation names are normalized to "Cherokee" and "White Earth".
  * Nothing is rounded here; the website rounds for display only.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "canonical"
REFS = ROOT / "references"
SNAP_ZIP = ROOT / "source_snapshot" / "CEDS_Independent_Review_2026-10-21.zip"
SNAP_DIR = ROOT / "source_snapshot" / "extracted"
MODEL_REL = Path("CEDS_Independent_Review/Main_Model_CEDS/data_model")

NATIONS = ("Cherokee", "White Earth")


def nation_name(value):
    v = (value or "").replace("_", " ").strip()
    return v if v in NATIONS or v in ("Both", "All") else v


def num(value):
    if value is None:
        return None
    s = str(value).strip()
    if s == "" or s.lower() in ("nan", "none", "null"):
        return None
    try:
        f = float(s)
    except ValueError:
        return None
    return int(f) if f.is_integer() and abs(f) < 1e15 else f


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def data_model_dir(tmp):
    """Use the extracted snapshot if present, otherwise extract the zip."""
    if (SNAP_DIR / MODEL_REL).exists():
        return SNAP_DIR / MODEL_REL
    with zipfile.ZipFile(SNAP_ZIP) as z:
        z.extractall(tmp)
    return Path(tmp) / MODEL_REL


# ---------------------------------------------------------------- canonical

def export_acs():
    out = []
    for r in rows(CANON / "acs_indicators.csv"):
        out.append({
            "nation": nation_name(r["nation"]),
            "year": int(r["year"]),
            "period": r["period"],
            "id": r["indicator_id"],
            "label": r["label"],
            "value": num(r["value"]),
            "moe": num(r["moe90"]),
            "lo": num(r["ci90_low"]),
            "hi": num(r["ci90_high"]),
            "numerator": num(r["numerator"]),
            "denominator": num(r["denominator"]),
            "unit": r["unit"],
            "geography": r["geography"],
            "variables": r["source_variables"],
        })
    return out


def export_indicator_dictionary():
    keep = ("indicator_id", "definition", "unit", "formula", "interpretation", "universe")
    return [{k: r[k] for k in keep} for r in rows(CANON / "indicator_dictionary.csv")]


def export_vacancy():
    return [{
        "nation": nation_name(r["nation"]), "year": int(r["year"]), "period": r["period"],
        "category": r["category"], "units": num(r["units"]), "moe": num(r["moe90_units"]),
        "variable": r["variable"],
    } for r in rows(CANON / "vacancy_composition.csv")]


def export_housing_age():
    return [{
        "nation": nation_name(r["nation"]), "year": int(r["year"]), "label": r["label"],
        "units": num(r["units"]), "moe": num(r["moe90"]), "variable": r["variable"],
    } for r in rows(CANON / "housing_age.csv")]


def export_regional():
    return [{
        "nation": nation_name(r["nation_context"]), "year": int(r["year"]),
        "counties": num(r["reference_counties"]),
        "qcew_jobs": num(r["qcew_all_ownership_jobs"]),
        "cbp_establishments": num(r["cbp_establishments"]),
    } for r in rows(CANON / "regional_trends.csv")]


def export_labor():
    return [{
        "nation": nation_name(r["nation_context"]), "year": int(r["year"]),
        "labor_force": num(r["laus_labor_force_persons_monthly_mean"]),
        "unemployed": num(r["laus_unemployed_persons_monthly_mean"]),
        "unemployment_rate": num(r["laus_unemployment_rate_pct_derived"]),
        "resident_jobs": num(r["lodes_resident_jobs_rac"]),
        "workplace_jobs": num(r["lodes_workplace_jobs_wac"]),
        "same_county_jobs": num(r["lodes_same_county_jobs_od"]),
        "outbound_jobs": num(r["lodes_outbound_in_state_jobs_od"]),
        "inbound_jobs": num(r["lodes_inbound_in_state_jobs_od"]),
    } for r in rows(CANON / "labor_mobility.csv")]


def export_industry():
    return [{
        "source": r["source_family"], "nation": nation_name(r["nation_context"]),
        "naics": r["naics_code"], "industry": r["industry"],
        "start_year": int(r["start_year"]), "end_year": int(r["end_year"]),
        "start": num(r["start_value"]), "end": num(r["end_value"]),
        "change": num(r["absolute_change"]), "pct": num(r["percentage_change"]),
        "unit": r["value_unit"],
    } for r in rows(CANON / "industry_endpoint_changes.csv")]


def export_construction():
    counties = [{
        "fips": r["county_fips"], "county": r["county"], "start": num(r["start"]),
        "end": num(r["end"]), "change": num(r["change"]),
        "share_of_net": num(r["share_of_net_regional_change"]),
    } for r in rows(CANON / "cherokee_construction_county_decomposition.csv")]
    scale = [{
        "area": r["area"], "start": num(r["start"]), "end": num(r["end"]),
        "change": num(r["change"]), "growth": num(r["growth"]),
        "start_share": num(r["start_share"]), "net_change_share": num(r["net_change_share"]),
    } for r in rows(CANON / "construction_scale_benchmark.csv")]
    return {"counties": counties, "scale": scale}


def export_crosswalk():
    return [{
        "nation": nation_name(r["nation"]), "id": r["geography_id"], "name": r["name"],
        "type": r["type"], "relationship": r["relationship"],
    } for r in rows(CANON / "geography_crosswalk.csv")]


def export_framework():
    swot = [{k: r[k] for k in ("category", "statement", "evidence", "limit", "next")}
            | {"nation": nation_name(r["nation"])} for r in rows(CANON / "swot_register.csv")]
    actions = [{k: r[k] for k in ("id", "objective", "evidence", "action", "kpi", "validation",
                                  "potential_benefit", "cost_status", "risks", "approval", "target")}
               | {"nation": nation_name(r["nation"])} for r in rows(CANON / "action_register.csv")]
    kpis = [{k: r[k] for k in ("action_id", "kpi", "unit", "method", "frequency",
                               "interpretation", "target", "approval")}
            | {"nation": nation_name(r["nation"]), "baseline": num(r["baseline"])}
            for r in rows(CANON / "decision_case_kpis.csv")]
    chain = [{k: r[k] for k in ("case_id", "stage", "statement", "status")}
             | {"nation": nation_name(r["nation"])} for r in rows(CANON / "decision_case_chain.csv")]
    validation = [{k: r[k] for k in ("action_id", "question", "consultation_status", "approval_status")}
                  | {"nation": nation_name(r["nation"])}
                  for r in rows(CANON / "community_validation_register.csv")]
    return {"swot": swot, "actions": actions, "kpis": kpis, "chain": chain, "validation": validation}


def export_scenarios():
    params = json.loads((REFS / "reference_parameters.json").read_text())
    assumptions = json.loads((REFS / "decision_case_assumptions.json").read_text())
    cases = json.loads((CANON / "decision_cases.json").read_text())["cases"]
    return {
        "parameters": [{k: p.get(k) for k in ("id", "label", "nation", "value", "unit", "class",
                                                 "status", "limitation", "url")}
                       | {"nation": nation_name(p.get("nation"))} for p in params],
        "assumptions": assumptions,
        "cases": {nation_name(k): v for k, v in cases.items()},
    }


# ---------------------------------------------------------------- snapshot

def export_energy(dm):
    cap = [{
        "year": int(r["year"]), "state": r["state"], "county": r["county"],
        "fuel": r["energy_source_1"], "generators": num(r["operable_generators"]),
        "plants": num(r["plants_with_source"]), "mw": num(r["nameplate_mw"]),
    } for r in rows(dm / "Energy/EIA860_COUNTY_FUEL_CAPACITY_YEAR.csv")]
    prop_all = rows(dm / "Energy/Proposed/EIA860_REGIONAL_PROPOSED_GENERATORS_YEAR.csv")
    latest = max(int(r["year"]) for r in prop_all)
    proposed = [{
        "year": int(r["year"]), "plant": r["plant_name"], "plant_id": r["plant_id"],
        "generator": r["generator_id"], "state": r["state"], "county": r["county"],
        "tribal_geography": r["tribal_geographies"], "mw": num(r["proposed_nameplate_mw"]),
        "fuel": r["energy_source_1"], "status": r["status"],
    } for r in prop_all if int(r["year"]) == latest]
    return {"capacity": cap, "proposed": proposed, "proposed_year": latest}


def export_hazard(dm):
    return [{
        "fips": r["STCOFIPS"], "county": r["COUNTY"], "state": r["STATEABBRV"],
        "nation": "White Earth" if r["STATEABBRV"] == "MN" else "Cherokee",
        "version": r["NRI_VER"], "risk_score": num(r["RISK_SCORE"]), "risk_rating": r["RISK_RATNG"],
        "eal_usd": num(r["EAL_VALT"]), "eal_rating": r["EAL_RATNG"],
        "sovi_rating": r["SOVI_RATNG"], "resilience_rating": r["RESL_RATNG"],
    } for r in rows(dm / "09_GIS_Infrastructure/Environmental_Risks/FEMA_NRI_COUNTY_RISK.csv")]


def export_broadband(dm):
    def conv(r):
        return {
            "nation": nation_name(r["nation_context"]), "type": r["geography_type"],
            "name": r["geography_name"] or r["county_name"], "id": r["geography_id"],
            "county_fips": r["county_fips"], "state": r["state"], "as_of": r["fcc_as_of"],
            "service": r["service"], "technology": r["technology"],
            "down": num(r["minimum_download_mbps"]), "up": num(r["minimum_upload_mbps"]),
            "units": num(r["geography_total_units"]), "coverage": num(r["coverage_fraction"]),
        }
    base = dm / "06_FCC_Broadband"
    return {"tribal": [conv(r) for r in rows(base / "FCC_TRIBAL_BROADBAND.csv")],
            "county": [conv(r) for r in rows(base / "FCC_COUNTY_BROADBAND.csv")]}


def export_landcover(dm):
    groups = ("water", "developed", "forest", "agriculture", "wetlands", "other_land")
    out = []
    for r in rows(dm / "09_GIS_Infrastructure/CEDS_NLCD_Validated_Analysis/CEDS_LAND_COVER_GROUPS_YEAR.csv"):
        rec = {"geoid": r["GEOID"], "geography": r["geography"], "year": int(r["year"]),
               "nation": "Cherokee" if r["GEOID"].startswith("5550") else "White Earth",
               "area_km2": num(r["valid_area_km2"])}
        for g in groups:
            rec[g] = num(r[f"{g}_km2"])
        out.append(rec)
    return out


def export_roads(dm):
    return [{
        "geoid": r["tribal_geoid"], "area": r["tribal_area"], "nation": nation_name(r["nation"]),
        "area_km2": num(r["area_km2"]), "road_km": num(r["road_length_km"]),
        "road_density": num(r["road_km_per_km2"]), "year": num(r["source_year"]),
    } for r in rows(dm / "09_GIS_Infrastructure/Tribal_Transportation_Analysis/TRIBAL_ROAD_INDICATORS.csv")]


def simplify(geom, digits=3):
    """Round coordinates and drop repeated points. ~100 m precision at 3 digits."""
    def ring(coords):
        out = []
        for x, y in coords:
            p = [round(x, digits), round(y, digits)]
            if not out or out[-1] != p:
                out.append(p)
        if out[0] != out[-1]:
            out.append(out[0])
        return out if len(out) >= 4 else None

    def poly(p):
        rings = [ring(r) for r in p]
        rings = [r for r in rings if r]
        return rings or None

    if geom["type"] == "Polygon":
        return {"type": "Polygon", "coordinates": poly(geom["coordinates"])}
    polys = [poly(p) for p in geom["coordinates"]]
    return {"type": "MultiPolygon", "coordinates": [p for p in polys if p]}


def export_boundaries(dm):
    base = dm / "09_GIS_Infrastructure/Boundaries"
    tribal = json.loads((base / "CEDS_TRIBAL_CENSUS_BOUNDARIES_2025.geojson").read_text())
    counties = json.loads((base / "CEDS_COUNTY_BOUNDARIES_2025.geojson").read_text())

    def fc(src, props):
        return {"type": "FeatureCollection", "features": [
            {"type": "Feature", "properties": props(f["properties"]), "geometry": simplify(f["geometry"])}
            for f in src["features"]]}

    return {
        "tribal": fc(tribal, lambda p: {"geoid": p["GEOID"], "name": p["NAMELSAD"],
                                        "nation": nation_name(p["ceds_reference_nation"]),
                                        "land_km2": round(p["ALAND"] / 1e6, 1)}),
        "counties": fc(counties, lambda p: {"geoid": p["GEOID"], "name": p["NAME"],
                                            "state": "MN" if p["STATEFP"] == "27" else "OK",
                                            "nation": nation_name(p["ceds_reference_nation"])}),
    }


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="Folder to write ceds-data.json and boundaries.json")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        dm = data_model_dir(tmp)
        data = {
            "meta": {
                "generated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
                "pipeline_release": "CEDS v1.0.0",
                "acs_latest_period": "2020-2024",
                "excluded": ["Federal funding totals and recipient lists (unverified name matches)"],
            },
            "acs": export_acs(),
            "indicators": export_indicator_dictionary(),
            "vacancy": export_vacancy(),
            "housing_age": export_housing_age(),
            "regional": export_regional(),
            "labor": export_labor(),
            "industry": export_industry(),
            "construction": export_construction(),
            "crosswalk": export_crosswalk(),
            "framework": export_framework(),
            "scenarios": export_scenarios(),
            "energy": export_energy(dm),
            "hazard": export_hazard(dm),
            "broadband": export_broadband(dm),
            "landcover": export_landcover(dm),
            "roads": export_roads(dm),
        }
        boundaries = export_boundaries(dm)

    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    data["meta"]["sha256"] = hashlib.sha256(payload.encode()).hexdigest()[:16]
    (out / "ceds-data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    (out / "boundaries.json").write_text(json.dumps(boundaries, separators=(",", ":")))
    for name in ("ceds-data.json", "boundaries.json"):
        print(f"wrote {out / name} ({(out / name).stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
