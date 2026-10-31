"""Read-only independent checks. Usage: python independent_checks.py /path/CEDS_Independent_Review
Writes audit tables beside this script. Standard library only. Does not import pipeline logic.
"""
import csv, json, math, sys, hashlib, ast
from pathlib import Path
BASE=Path(sys.argv[1]).resolve()
ROOT=BASE/'Main_Model_CEDS'
OUT=Path(__file__).resolve().parent
DATA=ROOT/'data_model'
PROC=ROOT/'CEDS_Economic_Intelligence_Starter/processed'
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(name,rows):
    if not rows:return
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
checks=[]
def check(label,ok,detail):checks.append(dict(test=label,status='PASS' if ok else 'FAIL',detail=detail))
manifest=read(BASE/'SHA256_MANIFEST.csv')
check('Original release hashes',all(hashlib.sha256((BASE/r['path']).read_bytes()).hexdigest()==r['sha256'] for r in manifest),str(len(manifest))+' manifest entries')
q=read(DATA/'02_QCEW_Employment/QCEW_PRIVATE_SECTORS.csv')
coverage=read(PROC/'stage6/shared/QCEW_INDUSTRY_COVERAGE.csv')
check('Suppressed regional sectors remain blank',all(r['regional_sector_jobs']=='' for r in coverage if r['status']!='COMPLETE_DISCLOSED_COVERAGE'),'Partial or suppressed groups are not zero-valued observations')
check('Suppression diagnostics',sum(r['is_suppressed']=='1' for r in q)==731,'731 source rows flagged suppressed; 63 of 307 region-sector-years complete')
for row in read(PROC/'stage6/shared/STAGE6A_SECTOR_ENDPOINT_CHANGES.csv'):
    source=read(DATA/('03_CBP_Business/CBP_SECTORS.csv' if row['source_family']=='CBP' else '02_QCEW_Employment/QCEW_PRIVATE_SECTORS.csv'))
    col='establishments' if row['source_family']=='CBP' else 'employment'
    values=[]
    for year in [row['start_year'],row['end_year']]:
        selected=[s for s in source if s['nation_context']==row['nation_context'] and s['naics_code']==row['naics_code'] and s['year']==year]
        values.append(sum(float(s[col]) for s in selected))
    start,end=values
    ok=abs(start-float(row['start_value']))<1e-8 and abs(end-float(row['end_value']))<1e-8
    if start:ok=ok and abs(100*(end/start-1)-float(row['percentage_change']))<1e-5
    check('Sector endpoints '+row['nation_context']+' '+row['source_family']+' '+row['naics_code'],ok,f'{start} -> {end}; county aggregates only; concordance not independently certified')
acs=read(DATA/'01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv'); metrics=[]; provenance=[]
for nation in ['Cherokee','White Earth']:
    d={r['variable']:r for r in acs if r['nation']==nation and r['release_year']=='2024'}
    def val(v):
        assert d[v]['status']=='available'
        return float(d[v]['estimate'])
    definitions=[('seasonal_share_of_vacant','Seasonal/recreational/occasional share of vacant units',['B25004_006E'],['B25004_001E'],100),('renter_cost_burden','Gross rent at least 30% of income among computable cases',[f'B25070_{i:03}E' for i in range(7,11)],['B25070_001E','B25070_011E'],100),('poverty_rate','Population below poverty threshold',['B17001_002E'],['B17001_001E'],100),('housing_vacancy_rate','Vacant share of housing units',['B25002_003E'],['B25002_001E'],100)]
    check(nation+' vacancy component reconciliation',sum(val(f'B25004_{i:03}E') for i in range(2,9))==val('B25004_001E'),'Seven categories sum to total vacant units')
    for ident,label,num,den,mult in definitions:
        n=sum(val(v) for v in num);denom=val(den[0])-(val(den[1]) if len(den)>1 else 0); value=mult*n/denom
        formula='100*('+ '+'.join(num)+')/('+ '-'.join(den)+')'
        metrics.append(dict(nation=nation,indicator_id=ident,estimate_pct=value,numerator=n,denominator=denom,period='2020-2024',geography=d[num[0]]['geography'],formula=formula,quality_status='RECALCULATED_FROM_PACKAGED_DATA_NOT_REDOWNLOADED',moe_status='DERIVED_MOE_NOT_YET_CALCULATED',limitation='ACS period estimate; all residents in census geography, not tribal members; no significance claim'))
        provenance.append(dict(indicator_id=ident,indicator_name=label,nation=nation,source_category='B',original_dataset='data_model/01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv',original_variable=';'.join(num+den),geography=d[num[0]]['geography'],period='2020-2024',unit='percent',transformation=formula,script='independent_checks.py',output_location='checked_housing_indicators.csv',source_url=d[num[0]]['source_url'],access_date='Packaged acquisition date not established',quality_status='PACKAGED_SOURCE_RECALCULATED',limitations='Derived MOE pending; source not externally reconciled',verification_status='COMPUTATIONAL_ONLY'))
        for v in num+den:
            provenance.append(dict(indicator_id=nation+'_'+v,indicator_name=d[v]['label'],nation=nation,source_category='A',original_dataset='data_model/01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv',original_variable=v,geography=d[v]['geography'],period='2020-2024',unit='persons or housing units/households per table universe',transformation='Packaged source estimate; retain source MOE '+d[v]['moe_90'],script='upstream acquisition script not packaged',output_location='source row: nation, release_year, variable',source_url=d[v]['source_url'],access_date='Not established',quality_status=d[v]['status'],limitations='Declared official source; original API response not packaged',verification_status='NOT_EXTERNALLY_RECONCILED'))
for name in ['CHEROKEE_BESS_PUBLIC_THRESHOLD.json','WHITE_EARTH_HUD_CEILING_ANNUALIZATION.json']:
    obj=json.loads((ROOT/'CEDS_audit/CEDS_Final_Handoff'/name).read_text()); s=obj['analyst_scenario']; n=s['analysis_years'];r=s['discount_rate_pct']/100
    pv=sum(1/(1+r)**t for t in range(1,n+1))
    if name.startswith('CHEROKEE'):expected=(1/pv+s['public_modeled_fixed_om_fraction'])*100; actual=s['annual_gross_benefit_as_pct_of_capex']
    else:expected=s['ceiling_usd_2025']/pv;actual=s['annualized_ceiling_usd']
    check(name,abs(expected-actual)<0.02,f'independent discounted-period sum: {expected}; exported: {actual}')
for cls,ident,nation,variable,formula,script,source in [
('C','ATB_FOM','Cherokee','BENCHMARK.fom_capex_share=0.04','Manual official benchmark transcription','build_stage7_cherokee_bess_calibration.py','https://atb.nlr.gov/electricity/2025/commercial_battery_storage'),
('C','HUD_TDC','White Earth','HUD_2025_TDC={1:438741,2:487045,3:549358,4:595784,5:644506}','Manual official benchmark transcription','build_stage7_white_earth_housing_calibration.py','https://www.hud.gov/sites/dfiles/PIH/documents/2025_Total_Development_Costs.pdf'),
('D','SCENARIO_HORIZONS_RATES','Both','Scenario input years and discount_rate_pct','Analyst-defined financial sensitivities','build_stage7_public_scenarios.py',''),
('E','INDUSTRY_CANDIDATES','Cherokee','CANDIDATES:23;31-33;48-49;62;54','Preselected research themes, not statistical ranking','build_stage6b_cherokee_part1.py',''),
('F','FACILITY_COSTS','Cherokee','installed_capex_usd;annual_monetized_benefit_usd','Unavailable project inputs','build_stage7_cherokee_bess_calibration.py',''),
('F','SPONSOR_APPROVAL','Both','tribal_approval','No original authorized acceptance document located','stage7_ceds_app.py','')]:
    provenance.append(dict(indicator_id=ident,indicator_name=ident,nation=nation,source_category=cls,original_dataset='Python embedded parameters or case-input templates',original_variable=variable,geography='Not an observed geographic statistic',period='2025 reference or analyst scenario',unit='See original parameter',transformation=formula,script=script,output_location='processed/stage7 or stage6/cherokee',source_url=source,access_date='2026-10-21' if source else '',quality_status='REFERENCE_CHECKED' if source else 'EXPLICIT_NONOBSERVATION',limitations='No local feasibility or community endorsement',verification_status='External benchmark checked' if source else 'Not empirically validated'))
write('data_provenance_register.csv',provenance);write('checked_housing_indicators.csv',metrics);write('independent_test_results.csv',checks)
inventory=[]; refs=[]
for rel in sorted([r['path'] for r in manifest]+['SHA256_MANIFEST.csv']):
    p=BASE/rel
    inventory.append(dict(path=rel,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
for p in sorted((ROOT/'CEDS_Economic_Intelligence_Starter/scripts').glob('*.py')):
    tree=ast.parse(p.read_text(encoding='utf-8-sig'))
    for node in ast.walk(tree):
        if isinstance(node,ast.Constant) and isinstance(node.value,str) and any(node.value.endswith(e) for e in ['.csv','.json','.xlsx','.md']):refs.append(dict(script=p.name,line=node.lineno,literal=node.value,classification='STATIC_REFERENCE_NOT_RESOLVED_READ_WRITE_EDGE'))
write('file_inventory.csv',inventory);write('script_file_references.csv',refs)
print(json.dumps({'tests':len(checks),'failed':sum(c['status']=='FAIL' for c in checks),'provenance_rows':len(provenance),'files':len(inventory)},indent=2))
