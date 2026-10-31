"""Additive CEDS analytics. Staged original data remain immutable. Standard library only."""
from pathlib import Path
import csv,json,math,hashlib,sys,zipfile,collections
from decimal import Decimal
ROOT=Path(__file__).resolve().parents[1]
SOURCE=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'source_snapshot/extracted/CEDS_Independent_Review/Main_Model_CEDS'
if not SOURCE.exists():
    dest=ROOT/'source_snapshot/extracted';dest.mkdir(exist_ok=True)
    with zipfile.ZipFile(ROOT/'source_snapshot/CEDS_Independent_Review_2026-10-21.zip') as z:z.extractall(dest)
DATA=SOURCE/'data_model'; PROC=SOURCE/'CEDS_Economic_Intelligence_Starter/processed'; OUT=ROOT/'canonical';OUT.mkdir(exist_ok=True)
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(name,rs):
    if not rs:return
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def num(x):
    try:
        v=float(x);return v if math.isfinite(v) and v>=0 else None
    except (ValueError,TypeError):return None
def rss(xs):return math.sqrt(sum(x*x for x in xs)) if all(x is not None for x in xs) else None
def proportion(n,d,mn,md):
    if n is None or d is None or d<=0:return None,None,'MISSING_DENOMINATOR'
    p=n/d
    if mn is None or md is None:return p,None,'SOURCE_MOE_MISSING'
    rad=mn*mn-p*p*md*md
    # Census handbook chapter 8: negative radicand uses ratio (plus) formula.
    fallback=rad<0 or p==1
    m=math.sqrt(mn*mn+p*p*md*md if fallback else rad)/d
    return p,m,'APPROX_RATIO_FALLBACK' if fallback else 'APPROX_SUBSET_PROPORTION'
def annuity(n,r):
    if n<=0 or int(n)!=n or r<0:raise ValueError('Invalid horizon/rate')
    return n if r==0 else (1-(1+r)**(-n))/r
ACS=rows(DATA/'01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv')
idx={(r['nation'],int(r['release_year']),r['variable']):r for r in ACS}
assert len(idx)==len(ACS),'Duplicate ACS keys'
def codes(table,ix):return [f'{table}_{i:03}E' for i in ix]
# denominator list is summed; subtract list is removed. The MOE of a difference uses RSS.
DEFS=[
('population','Population',codes('B01001',[1]),[],[],'people'),
('income','Median household income',codes('B19013',[1]),[],[],'release-year USD'),
('poverty','Poverty rate',codes('B17001',[2]),codes('B17001',[1]),[],'share'),
('bachelors','Bachelor degree or higher, age 25+',codes('B15003',range(22,26)),codes('B15003',[1]),[],'share'),
('labor_participation','Labor force participation, age 16+',codes('B23025',[2]),codes('B23025',[1]),[],'share'),
('employment_population','Employed share, age 16+',codes('B23025',[4]),codes('B23025',[1]),[],'share'),
('vacancy','Housing vacancy',codes('B25002',[3]),codes('B25002',[1]),[],'share'),
('seasonal','Seasonal share of vacant units',codes('B25004',[6]),codes('B25004',[1]),[],'share'),
('renter_burden','Rent at least 30% of income',codes('B25070',range(7,11)),codes('B25070',[1]),codes('B25070',[11]),'share'),
('renter_severe','Rent at least 50% of income',codes('B25070',[10]),codes('B25070',[1]),codes('B25070',[11]),'share'),
('owner_burden','Owner costs at least 30% of income',codes('B25091',list(range(8,12))+list(range(19,23))),codes('B25091',[1]),codes('B25091',[12,23]),'share'),
('broadband','Households with broadband subscription',codes('B28002',[4]),codes('B28002',[1]),[],'share')]
indicators=[];prov=[];used={};dictionary=[]
for ident,label,ns,ds,sub,unit in DEFS:
    formula='sum('+','.join(ns)+')'+('/(sum('+','.join(ds)+')-sum('+','.join(sub)+'))' if ds else '')
    dictionary.append(dict(indicator_id=ident,definition=label,unit=unit,numerator_fields=';'.join(ns),denominator_fields=';'.join(ds),excluded_fields=';'.join(sub),formula=formula,frequency='Annual ACS 5-year release',interpretation='Period estimate, not annual observation',quality='Approximate 90% MOE; adjacent periods overlap',universe='Computable cost ratios only' if 'burden' in ident or ident=='renter_severe' else 'ACS table-defined universe'))
    for nation in ['Cherokee','White Earth']:
        for year in range(2018,2025):
            rr={v:idx.get((nation,year,v)) for v in ns+ds+sub}
            for v,row in rr.items():
                if row:used[(nation,year,v)]=row
            def calc(vs,field):
                vs2=[num(rr[v][field]) if rr[v] and rr[v]['status']=='available' else None for v in vs]
                if any(x is None for x in vs2):return None
                return rss(vs2) if field=='moe_90' else sum(vs2)
            n=calc(ns,'estimate');mn=calc(ns,'moe_90')
            d=calc(ds,'estimate') if ds else None
            if ds and sub:
                excluded=calc(sub,'estimate');d=d-excluded if d is not None and excluded is not None else None
            md=calc(ds+sub,'moe_90') if ds else None
            value,moe,method=proportion(n,d,mn,md) if ds else (n,mn,'DIRECT_OR_SUM')
            geo=next((r['geography'] for r in rr.values() if r),'Unknown')
            rec=dict(nation=nation,year=year,period=f'{year-4}-{year}',indicator_id=ident,label=label,value=value,moe90=moe,ci90_low=max(0,value-moe) if value is not None and moe is not None else None,ci90_high=min(1,value+moe) if unit=='share' and value is not None and moe is not None else value+moe if value is not None and moe is not None else None,numerator=n,denominator=d,unit=unit,geography=geo,moe_method=method,source_class='B' if ds or len(ns)>1 else 'A',quality_status='STAGED_SOURCE_NOT_REDOWNLOADED',source_variables=';'.join(ns+ds+sub))
            indicators.append(rec)
            prov.append(dict(indicator_id=f'{nation}:{year}:{ident}',indicator_name=label,nation=nation,source_category=rec['source_class'],original_dataset='data_model/01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv',original_variable=rec['source_variables'],geography=geo,period=rec['period'],unit=unit,transformation=formula,script='scripts/build_analytics.py',output_location='canonical/acs_indicators.csv',source_url=f'https://api.census.gov/data/{year}/acs/acs5',access_date='Original acquisition date not documented',quality_status=method,limitations='Approximate MOE; census residents not enrolled citizens; source not independently redownloaded',verification_status='RECALCULATED_FROM_STAGED_INPUT'))
vacancy=[]
for nation in ['Cherokee','White Earth']:
    for year in range(2018,2025):
        for i,label in enumerate(['For rent','Rented, unoccupied','For sale','Sold, unoccupied','Seasonal / occasional','Migrant workers','Other vacant'],2):
            r=idx[nation,year,f'B25004_{i:03}E'];used[nation,year,r['variable']]=r
            vacancy.append(dict(nation=nation,year=year,category=label,units=num(r['estimate']),moe90_units=num(r['moe_90']),variable=r['variable'],geography=r['geography'],period=r['acs_period']))
age=[]
for nation in ['Cherokee','White Earth']:
    for r in ACS:
        if r['nation']==nation and r['release_year']=='2024' and r['table_id']=='B25034' and r['variable']!='B25034_001E':
            age.append(dict(nation=nation,label=r['label'].split('!!')[-1],units=num(r['estimate']),moe90=num(r['moe_90']),variable=r['variable'],year=2024,geography=r['geography']))
            used[nation,2024,r['variable']]=r
save('acs_indicators.csv',indicators);save('acs_source_components.csv',list(used.values()));save('indicator_dictionary.csv',dictionary);save('vacancy_composition.csv',vacancy);save('housing_age.csv',age)
trends=rows(PROC/'stage6/shared/REGIONAL_ECONOMIC_TRENDS.csv'); labor=rows(PROC/'stage6/shared/REGIONAL_LABOR_MOBILITY_CONTEXT.csv');sector=rows(PROC/'stage6/shared/STAGE6A_SECTOR_ENDPOINT_CHANGES.csv')
names={'11':'Agriculture','21':'Mining','22':'Utilities','23':'Construction','31-33':'Manufacturing','42':'Wholesale','44-45':'Retail','48-49':'Transport and warehousing','51':'Information','52':'Finance and insurance','53':'Real estate','54':'Professional services','55':'Company management','56':'Administrative services','61':'Education','62':'Health and social assistance','71':'Arts and recreation','72':'Accommodation and food','81':'Other services','99':'Unclassified'}
for r in sector:
    r['industry']=names.get(r['naics_code'],r['naics_code']); n=int(r['end_year'])-int(r['start_year']); a=float(r['start_value']);b=float(r['end_value'])
    r['cagr']=(b/a)**(1/n)-1 if a>0 and n>0 else None
    r['naics_status']='HISTORICAL_CONCORDANCE_PENDING'
save('industry_endpoint_changes.csv',sector);save('regional_trends.csv',trends);save('labor_mobility.csv',labor)
cross=[]
for r in rows(DATA/'02_QCEW_Employment/QCEW_COUNTY_YEAR_TOTALS.csv'):
    key=r['county_fips5']
    if key not in {x['geography_id'] for x in cross}:cross.append(dict(nation=r['nation_context'],geography_id=key,name=r['county_name'],type='Reference county',relationship='Regional context; not tribal ownership/citizenship',verification='Packaged FIPS/name crosswalk; no legal boundary equivalence'))
for n,gid,name in [('Cherokee','5550','Cherokee OTSA, OK'),('White Earth','4595','White Earth Reservation and Off-Reservation Trust Land, MN')]:cross.append(dict(nation=n,geography_id=gid,name=name,type='ACS census geography',relationship='All census residents; not enrolled citizens',verification='Matched packaged ACS keys and official API geography class'))
save('geography_crosswalk.csv',cross)
# Funding is explicitly exploratory. No total across loan/award/subsidy monetary concepts.
awards=rows(DATA/'08_Federal_Funding/USASPENDING_AWARD_CANDIDATES.csv');bykey=collections.defaultdict(list)
for r in awards:bykey[(r['nation_search'],r['generated_internal_id'] or r['internal_id'])].append(r)
groups=collections.defaultdict(lambda:dict(amount=Decimal(0),count=0,missing=0,negative=0));conflicts=[]
for (nation,key),rs in bykey.items():
    financials={(r['award_group'],r['Award Amount'],r['Loan Value'],r['Subsidy Cost']) for r in rs}
    if len(financials)>1:
        conflicts.append(dict(nation=nation,award_key=key,rows=len(rs),reason='Conflicting financial snapshots; excluded pending review'));continue
    r=rs[0]
    for field in (['Loan Value','Subsidy Cost'] if r['award_group']=='loans' else ['Award Amount']):
        g=groups[nation,r['award_group'],field];g['count']+=1
        try:v=Decimal(r[field]);g['amount']+=v;g['negative']+=v<0
        except Exception:g['missing']+=1
funding=[dict(nation=k[0],award_group=k[1],amount_field=k[2],candidate_count=v['count'],reported_candidate_usd=float(v['amount']),missing_amounts=v['missing'],negative_records=v['negative'],status='PROVISIONAL_UNVERIFIED_RECIPIENTS',period='Multiyear search-window stock; not fiscal-year spending',restriction='Not confirmed receipts, available budget or economic impact') for k,v in sorted(groups.items())]
save('funding_exploratory.csv',funding)
save('funding_conflicts.csv',conflicts or [dict(nation='All',award_key='',rows=0,reason='No conflicting duplicate financial snapshots detected')])
save('recipient_review_queue.csv',rows(DATA/'08_Federal_Funding/USASPENDING_RECIPIENT_ENTITY_REVIEW.csv'))
for output,rs,src,fields,unit in [('regional_trends.csv',trends,'02_QCEW_Employment/QCEW_COUNTY_YEAR_TOTALS.csv;03_CBP_Business/CBP_COUNTY_YEAR_TOTALS.csv','employment;establishments','jobs;establishments'),('labor_mobility.csv',labor,'04_LAUS_Labor_Market/;05_LEHD_Workforce_Mobility/','monthly averages;RAC;WAC;OD counts','people and jobs kept separate'),('industry_endpoint_changes.csv',sector,'02_QCEW_Employment/QCEW_PRIVATE_SECTORS.csv;03_CBP_Business/CBP_SECTORS.csv','employment;establishments;is_suppressed','percent change;counts'),('funding_exploratory.csv',funding,'08_Federal_Funding/USASPENDING_AWARD_CANDIDATES.csv','generated_internal_id;Award Amount;Loan Value;Subsidy Cost','USD by separate financial concept')]:
    for i,r in enumerate(rs):prov.append(dict(indicator_id=output+':'+str(i+1),indicator_name=output,nation=r.get('nation_context',r.get('nation','')),source_category='B',original_dataset='data_model/'+src,original_variable=fields,geography=r.get('geography_scope',r.get('regional_geography_scope','Recipient search universe')),period=str(r.get('year',r.get('period',str(r.get('start_year',''))+'-'+str(r.get('end_year',''))))),unit=unit,transformation='See canonical row and original stage builder; endpoint=(end/start-1); CAGR=(end/start)^(1/years)-1; funding deduplicate by nation/award key',script='scripts/build_analytics.py and original pipeline',output_location='canonical/'+output,source_url='See original dataset source_url/source_reference',access_date='Packaged snapshot 2026-10-21',quality_status=r.get('status','DESCRIPTIVE'),limitations=r.get('limitation',r.get('method_warning','Regional/candidate context, not tribal receipt or ownership')),verification_status='PACKAGED_PIPELINE_REPRODUCED'))
for r in vacancy+age:
    prov.append(dict(indicator_id=r['nation']+':'+str(r['year'])+':'+r['variable'],indicator_name=r.get('category',r.get('label')),nation=r['nation'],source_category='A',original_dataset='data_model/01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv',original_variable=r['variable'],geography=r['geography'],period=str(r['year']-4)+'-'+str(r['year']),unit='housing units',transformation='Direct estimate with source MOE',script='scripts/build_analytics.py',output_location='canonical/vacancy_composition.csv or housing_age.csv',source_url=f'https://api.census.gov/data/{r["year"]}/acs/acs5',access_date='Original acquisition date unknown',quality_status='SOURCE_MOE_PRESERVED',limitations='Period estimate; not condition/availability',verification_status='PACKAGED_ROW_MATCH'))
refs=json.loads((ROOT/'references/reference_parameters.json').read_text())
for r in refs:prov.append(dict(indicator_id=r['id'],indicator_name=r['label'],nation=r['nation'],source_category=r['class'],original_dataset='references/reference_parameters.json',original_variable=r['id'],geography='Public benchmark or hypothetical case',period=r['vintage'],unit=r['unit'],transformation='Versioned explicit parameter',script='scripts/build_analytics.py; scripts/build_workbooks.mjs',output_location='Scenario worksheet',source_url=r['url'],access_date='2026-10-21',quality_status=r['status'],limitations=r['limitation'],verification_status=r['status']))
save('data_provenance_register.csv',prov)
payload=dict(indicators=indicators,dictionary=dictionary,vacancy=vacancy,age=age,trends=trends,labor=labor,sectors=sector,funding=funding,geography=cross,references=refs,provenance=prov,actions=rows(PROC/'stage6/ceds/CEDS_ACTION_CANDIDATES.csv'),legacy_kpis=rows(PROC/'stage6/ceds/CEDS_EVALUATION_FRAMEWORK_PART2.csv'))
(OUT/'workbook_data.json').write_text(json.dumps(payload,indent=2))
print(json.dumps({'acs_indicators':len(indicators),'provenance_rows':len(prov),'candidate_awards':len(awards),'distinct_nation_awards':len(bykey),'funding_conflicts':len(conflicts)},indent=2))
