"""Additive decision cases grounded directly in preserved prepared source rows.
No source refresh, observed data overwrite, or causal/investment claim.
"""
from pathlib import Path
import csv,json,math,hashlib
R=Path(__file__).resolve().parents[1]
S=R/'source_snapshot/extracted/CEDS_Independent_Review/Main_Model_CEDS/data_model'
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(name,x):
    with (R/'canonical'/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(x[0]));w.writeheader();w.writerows(x)
a=rows(S/'01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv')
def ac(n,v):
    z=[r for r in a if r['nation']==n and r['release_year']=='2024' and r['variable']==v]
    assert len(z)==1
    return float(z[0]['estimate'])
cbp=rows(S/'03_CBP_Business/CBP_SECTORS.csv')
sector=[r for r in cbp if r['nation_context']=='Cherokee' and r['naics_code']=='23' and r['year'] in ['2018','2023']]
decomp=[]
for fips in sorted({r['county_fips5'] for r in sector}):
    rr=[r for r in sector if r['county_fips5']==fips];assert len(rr)==2
    vals={r['year']:float(r['establishments']) for r in rr};assert min(vals.values())>=0
    decomp.append(dict(county_fips=fips,county=rr[0]['county_name'],start=vals['2018'],end=vals['2023'],change=vals['2023']-vals['2018'],source='data_model/03_CBP_Business/CBP_SECTORS.csv',naics='23',status='Complete establishment endpoints; NAICS concordance pending'))
assert len(decomp)==14
start=sum(r['start'] for r in decomp);end=sum(r['end'] for r in decomp);net=end-start
tulsa=next(r['change'] for r in decomp if r['county']=='Tulsa')
for r in decomp:r['share_of_net_regional_change']=r['change']/net
save('cherokee_construction_county_decomposition.csv',decomp)
ref={r['id']:r for r in json.loads((R/'references/reference_parameters.json').read_text())}
p=json.loads((R/'references/decision_case_assumptions.json').read_text())
af=lambda n,r:n if r==0 else (1-(1+r)**(-n))/r
threshold=1/af(15,.07)+float(ref['fom']['value'])
vac=ac('White Earth','B25004_001E');seasonal=ac('White Earth','B25004_006E')
burden=sum(ac('White Earth',f'B25070_{i:03}E') for i in range(7,11));unknown=ac('White Earth','B25070_011E');denom=ac('White Earth','B25070_001E')-unknown
nonseasonal=sum(ac('White Earth',f'B25004_{i:03}E') for i in [2,3,4,5,7,8])
assert nonseasonal==vac-seasonal
afs=af(20,.07);switch=(18000-5000)*afs
road=rows(S.parent/'CEDS_Economic_Intelligence_Starter/processed/stage4/TRIBAL_ROAD_CONTEXT_2025.csv')
case={
 'Cherokee':dict(id='CH-DECISION-01',start=start,end=end,net=net,tulsa_change=tulsa,tulsa_share=tulsa/net,non_tulsa_change=net-tulsa,growing_counties=sum(r['change']>0 for r in decomp),declining_counties=sum(r['change']<0 for r in decomp),threshold=threshold,premium=p['distributed_capital_premium'],incremental_threshold=p['distributed_capital_premium']*threshold,
 question='Which regional capability and critical-service questions justify a scoped appraisal?',
 interpretation='Construction added 227 establishments; Tulsa accounts for 59.47% of net growth. Regional growth is uneven and does not prove tribal ownership, unmet demand or an energy bottleneck.',
 constraint='Supplier needs and outage exposure require separate validation. No causal link from establishment growth to BESS demand is asserted.',
 alternatives='No new program or asset; supplier/skills review; efficiency; generator; centralized BESS; distributed BESS; solar plus BESS.',
 evaluation='For equivalent service, the extra annual benefit of distributed BESS must cover incremental annualized cost. A 20% capital premium with equal life/rate/FOM implies 3.00% of centralized CAPEX per year, before omitted costs.',
 action='CH-IND and CH-ENERGY: scope regional supplier needs and an authorized critical-service appraisal; do not select an investment.',
 validation='Confirm community priority, NAICS continuity, business affiliation, service equivalence, interval loads, tariff/dispatch, outages, costs, charging, replacement and ownership.'),
 'White Earth':dict(id='WE-DECISION-01',vacant=vac,seasonal=seasonal,nonseasonal=nonseasonal,nonseasonal_moe=math.sqrt(sum(float(next(r for r in a if r['nation']=='White Earth' and r['release_year']=='2024' and r['variable']==f'B25004_{i:03}E')['moe_90'])**2 for i in [2,3,4,5,7,8])),renter_burden_count=burden,not_computed=unknown,computable_renters=denom,rehab_switch_capital=switch,rehab_capital_gap=150000-switch,annual_cost_gap=150000/afs+5000-18000,
 question='What housing diagnosis and cost threshold are needed before selecting an intervention?',
 interpretation='Only 364 estimated vacant units are nonseasonal; neither those units nor the 1315 seasonal units are established available supply. Cost burden affects 267 of 812 computable renter ratios.',
 constraint='Availability, condition, tenure, water/sewer, road access, utility capacity and household need remain unverified. Labor participation does not identify the cause of access barriers.',
 alternatives='No intervention; consented condition/availability assessment; rehabilitation; construction; assistance; workforce-access coordination.',
 evaluation='With equal service and the synthetic 20-year/7% costs, rehabilitation matches $18000/year assistance at upfront cost about $137722, given $5000/year recurring cost. Service and costs must be validated before using the threshold.',
 action='WE-HOUSING, WE-AFFORD and WE-WORK: verify housing service needs and infrastructure dependencies, then compare actual proposals against a common service standard.',
 validation='Confirm beneficiaries, property rights, occupancy, condition, tenure/location/quality, useful life, actual quotes, water/sewer and energy capacity, transport access and Nation approval.')}
case['White Earth']['evaluation']=f'With equal service and synthetic 20-year/7% costs, rehabilitation matches $18,000/year assistance at upfront cost ${switch:,.2f}, given $5,000/year recurring cost. Service and actual costs remain unverified.'
infra=[]
for nation in case:
    rr=[r for r in road if ('Cherokee' in r['geography'])== (nation=='Cherokee')]
    infra.append(dict(nation=nation,indicator='Mapped road length',value=sum(float(r['road_length_km']) for r in rr),unit='km',period='2025',geography='Cherokee OTSA' if nation=='Cherokee' else 'White Earth reservation plus off-reservation trust land',source='processed/stage4/TRIBAL_ROAD_CONTEXT_2025.csv',class_='B staged geospatial derivation',meaning='Mapped network context only; does not measure road condition, travel time, access, ownership or project readiness'))
    infra.append(dict(nation=nation,indicator='Households with broadband subscription',value=ac(nation,'B28002_004E')/ac(nation,'B28002_001E'),unit='share',period='2020-2024',geography='ACS statistical area',source='ACS B28002_004E/001E',class_='B derived from A',meaning='Subscription is not speed, availability, affordability or reliability'))
save('decision_infrastructure_context.csv',infra)
chain=[]
for nation,c in case.items():
    for stage in ['question','interpretation','constraint','alternatives','evaluation','action','validation']:
        chain.append(dict(case_id=c['id'],nation=nation,stage=stage,statement=c[stage],classification='E judgment' if stage!='evaluation' else 'B conditional calculation from C/D inputs',status='Proposed for Community Review',source='DSIP Fall 2026 description p6; canonical data; references; see case report'))
save('decision_case_chain.csv',chain)
kpis=[
('Cherokee','CH-IND','Construction establishments',end,'establishments','CBP NAICS23 complete 14-county sum','Annual CBP','Context; not program impact'),
('Cherokee','CH-ENERGY','Facilities with verified service and load baseline','','facilities','Count approved facility records with service, load and outage fields','After authorized reviews','Implementation baseline missing'),
('Cherokee','CH-ENERGY','Avoided critical-service interruption hours','','hours/year','Matched measured outage/service hours against documented baseline','Annual if implemented','Outcome; requires attribution and no double counting'),
('White Earth','WE-HOUSING','Nonseasonal vacant units',nonseasonal,'estimated units','Sum B25004 categories 002,003,004,005,007,008','Annual ACS release','Context; not available units'),
('White Earth','WE-AFFORD','Computable renter cost burden',burden/denom,'share','Sum B25070_007:010 / (001-011)','Annual ACS release','Context with approximate MOE; not program impact'),
('White Earth','WE-HOUSING','Properties with verified rights, condition and service access','','properties','Count consented records meeting all documented criteria','Each authorized assessment','Implementation; missing baseline'),
('White Earth','WE-AFFORD','Cost per occupied service-equivalent household-year','','USD/household-year','Verified discounted lifecycle costs / discounted occupied household-years','Annual after implementation','Outcome; no actual project data'),
('White Earth','WE-WORK','ACS labor force participation',ac('White Earth','B23025_002E')/ac('White Earth','B23025_001E'),'share','B23025_002E / 001E; no inferred barrier','Annual ACS release','Context; no housing-to-employment causality')]
save('decision_case_kpis.csv',[dict(zip(['nation','action_id','kpi','baseline','unit','method','frequency','interpretation'],r),target='Not approved',owner='Not assigned',approval='Pending Nation and sponsor review') for r in kpis])
prov=[]
for n,c in case.items():
    for k,v in c.items():
        if isinstance(v,(int,float)):
            scenario=k in ['threshold','premium','incremental_threshold','rehab_switch_capital','rehab_capital_gap','annual_cost_gap']
            prov.append(dict(nation=n,indicator=k,value=v,source_class='D' if k=='premium' else 'B',source='references/decision_case_assumptions.json; ATB reference; Scenario synthetic inputs' if scenario else 'data_model/03_CBP_Business/CBP_SECTORS.csv' if n=='Cherokee' else 'data_model/01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv',script='scripts/build_decision_cases.py',output='canonical/decision_cases.json; Decision case worksheet',limitation='Conditional threshold, not observed project economics' if scenario else 'Regional/statistical population; no causal or ownership inference'))
save('decision_case_provenance.csv',prov)
full=rows(R/'canonical/data_provenance_register.csv')
for v in prov:
    full.append(dict(indicator_id=v['nation']+':case:'+v['indicator'],indicator_name=v['indicator'],nation=v['nation'],source_category=v['source_class'],original_dataset=v['source'],original_variable='See build_decision_cases.py exact component selection',geography='14-county reference region' if v['nation']=='Cherokee' else 'White Earth ACS statistical area',period='2018–2023 CBP / 2020–2024 ACS / stated scenario horizon',unit='See Decision case worksheet and canonical field',transformation='Original-row aggregation or explicit conditional discounted-cost calculation',script=v['script'],output_location=v['output'],source_url='See reports/source_register.csv; official DSIP PDF p6',access_date='Preserved snapshot; original source date retained where available',quality_status='Conditional assumptions' if 'Conditional' in v['limitation'] else 'Prepared-source derivation',limitations=v['limitation'],verification_status='Independently tested in validate_decision_cases.py'))
for v in infra:
    full.append(dict(indicator_id=v['nation']+':infrastructure:'+v['indicator'],indicator_name=v['indicator'],nation=v['nation'],source_category='B',original_dataset=v['source'],original_variable='road_length_km or B28002_004E/001E',geography=v['geography'],period=v['period'],unit=v['unit'],transformation='Sum separate mapped geographies; subscription ratio as specified',script='scripts/build_decision_cases.py',output_location='canonical/decision_infrastructure_context.csv; Decision case',source_url='Original staged source register',access_date='Original acquisition date not independently verified',quality_status='Context only',limitations=v['meaning'],verification_status='Prepared values preserved; no geospatial reprocessing'))
save('data_provenance_register_sponsor_revision.csv',full)
(R/'canonical/decision_cases.json').write_text(json.dumps(dict(cases=case,infrastructure=infra,kpis=rows(R/'canonical/decision_case_kpis.csv')),indent=2))
print(json.dumps({n:{k:v for k,v in c.items() if isinstance(v,(float,int))} for n,c in case.items()},indent=2))
