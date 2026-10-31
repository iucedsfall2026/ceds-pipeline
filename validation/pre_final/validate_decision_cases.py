"""Independent original-row, discounted-stream and workbook preservation tests.
Run after build_decision_cases.py and the existing workbook builder.
"""
from pathlib import Path
import csv,json,math,zipfile,hashlib,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];S=R/'source_snapshot/extracted/CEDS_Independent_Review/Main_Model_CEDS/data_model'
result=[]
def check(t,ok,detail=''):result.append(dict(test=t,status='PASS' if ok else 'FAIL',detail=detail))
def close(t,a,b):check(t,math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-7),f'{a} versus {b}')
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
c=json.loads((R/'canonical/decision_cases.json').read_text())['cases']
raw=rows(S/'03_CBP_Business/CBP_SECTORS.csv')
vals={y:[r for r in raw if r['nation_context']=='Cherokee' and r['naics_code']=='23' and r['year']==y] for y in ['2018','2023']}
for y,z in vals.items():check('14 unique source counties '+y,len(z)==14 and len({r['county_fips5'] for r in z})==14)
base=sum(float(r['establishments']) for r in vals['2018']);end=sum(float(r['establishments']) for r in vals['2023'])
close('Original CBP net change',c['Cherokee']['net'],end-base)
dt=sum(float(r['establishments'])*(1 if r['year']=='2023' else -1) for z in vals.values() for r in z if r['county_name']=='Tulsa')
close('Original Tulsa contribution',c['Cherokee']['tulsa_share'],dt/(end-base))
a=rows(S/'01_ACS_Tribal/CEDS_ACS_ANALYSIS_READY.csv')
idx={r['variable']:r for r in a if r['nation']=='White Earth' and r['release_year']=='2024'}
non=sum(float(idx[f'B25004_{i:03}E']['estimate']) for i in [2,3,4,5,7,8])
close('Nonseasonal independently summed categories',c['White Earth']['nonseasonal'],non)
moe=math.sqrt(sum(float(idx[f'B25004_{i:03}E']['moe_90'])**2 for i in [2,3,4,5,7,8]));close('Nonseasonal uncertainty',c['White Earth']['nonseasonal_moe'],moe)
burden=sum(float(idx[f'B25070_{i:03}E']['estimate']) for i in [7,8,9,10]);close('Original renter burden numerator',c['White Earth']['renter_burden_count'],burden)
den=float(idx['B25070_001E']['estimate'])-float(idx['B25070_011E']['estimate']);close('Original computable denominator',c['White Earth']['computable_renters'],den)
af15=sum(1/1.07**t for t in range(1,16));af20=sum(1/1.07**t for t in range(1,21))
premium=json.loads((R/'references/decision_case_assumptions.json').read_text())['distributed_capital_premium']
costs={r['id']:r['value'] for r in json.loads((R/'references/reference_parameters.json').read_text())}
# Independently sum two normalized cash-flow streams, rather than repeating the threshold formula.
central_pv=1+sum(.04/1.07**t for t in range(1,16));distributed_pv=(1+premium)+sum(.04*(1+premium)/1.07**t for t in range(1,16))
incremental=(distributed_pv-central_pv)/af15
close('Central/distributed incremental discounted streams',c['Cherokee']['incremental_threshold'],incremental)
switch=sum((18000-5000)/1.07**t for t in range(1,21))
close('Housing parity from discounted annual savings',c['White Earth']['rehab_switch_capital'],switch)
close('Housing capital gap',c['White Earth']['rehab_capital_gap'],150000-switch)
close('Housing extra annual value',c['White Earth']['annual_cost_gap'],(150000-switch)/af20)
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def cells(z,i):
    ss=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        ss=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    out={}
    for x in ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')).findall('.//m:sheetData/m:row/m:c',ns):
        f=x.find('m:f',ns);v=x.find('m:v',ns);val=v.text if v is not None else ''
        if x.get('t')=='s':val=ss[int(val)]
        elif x.get('t')=='inlineStr':val=''.join(x.find('m:is',ns).itertext())
        if f is not None or val!='':out[x.get('r')]=(f.text if f is not None else None,val)
    return out
for nation,filename in [('Cherokee','Cherokee_Economic_Intelligence.xlsx'),('White Earth','White_Earth_Development_Intelligence.xlsx')]:
    with zipfile.ZipFile(R/'workbooks'/filename) as z,zipfile.ZipFile(R/'validation/pre_sponsor_revision'/filename) as old:
        newc=cells(z,11);expected=c[nation]['incremental_threshold' if nation=='Cherokee' else 'rehab_switch_capital'];close(nation+' exported economic threshold',float(newc['B17'][1]),expected)
        check(nation+' new case formula stored',newc['B17'][0] is not None)
        changes=[]
        for i in range(1,11):
            p=cells(old,i);q=cells(z,i)
            if i==1:q.pop('A46',None)
            if p!=q:
                for k in p.keys()|q.keys():
                    if p.get(k)!=q.get(k):changes.append((i,k,p.get(k),q.get(k)))
        check(nation+' existing ten-sheet cell/formula preservation',not changes,str(changes[:8]))
        for group in ['xl/drawings/charts/','xl/tables/']:
            oldparts=[x for x in old.namelist() if x.startswith(group) and x.endswith('.xml')]
            check(nation+' preserved native '+group,all(x in z.namelist() and old.read(x)==z.read(x) for x in oldparts))
        # Existing native validation and sensitivity table definitions retain their semantics.
        for i in range(1,11):
            p=ET.fromstring(old.read(f'xl/worksheets/sheet{i}.xml'));q=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
            for tag in ['dataValidations']:
                x=p.find('m:'+tag,ns);y=q.find('m:'+tag,ns)
                check(nation+f' sheet{i} '+tag,(ET.tostring(x) if x is not None else b'')==(ET.tostring(y) if y is not None else b''))
engine=json.loads((R/'validation/decision_case_engine_tests.json').read_text());check('New engine case tests',len(engine)>=10 and all(x['status']=='PASS' for x in engine))
before=json.loads((R/'validation/pre_sponsor_revision/canonical_hashes.json').read_text())
check('Previously validated canonical outputs unchanged',all(hashlib.sha256((R/p).read_bytes()).hexdigest()==h for p,h in before.items()))
out=dict(passed=sum(x['status']=='PASS' for x in result),failed=sum(x['status']=='FAIL' for x in result),tests=result,unresolved=['Excel for Mac native open/recalculate/save/reopen','Site-specific service equivalence and actual project economics','Nation priorities and sponsor acceptance'])
(R/'validation/decision_case_independent_validation.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if out['failed']:raise SystemExit(1)
