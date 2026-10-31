"""Independent standard-library numerical and OOXML acceptance tests."""
from pathlib import Path
import csv,json,math,zipfile,xml.etree.ElementTree as ET,hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];results=[]
def check(name,condition,detail=''):
    results.append(dict(test=name,status='PASS' if condition else 'FAIL',detail=detail))
def rows(name):
    with (ROOT/'canonical'/name).open(newline='',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
x=rows('acs_indicators.csv');src=rows('acs_source_components.csv')
idx={(r['nation'],r['release_year'],r['variable']):r for r in src}
check('Unique indicator keys',len({(r['nation'],r['year'],r['indicator_id']) for r in x})==len(x))
check('Two nations, seven releases, twelve indicators',len(x)==168)
for nation in ['Cherokee','White Earth']:
    def v(code):return float(idx[nation,'2024',code]['estimate'])
    def got(ind):return float(next(r for r in x if r['nation']==nation and r['year']=='2024' and r['indicator_id']==ind)['value'])
    check(nation+' seasonal denominator',math.isclose(got('seasonal'),v('B25004_006E')/v('B25004_001E'),rel_tol=1e-12))
    rent=sum(v(f'B25070_{i:03}E') for i in range(7,11))/(v('B25070_001E')-v('B25070_011E'))
    check(nation+' renter burden computable universe',math.isclose(got('renter_burden'),rent,rel_tol=1e-12))
    row=next(r for r in x if r['nation']==nation and r['year']=='2024' and r['indicator_id']=='poverty')
    mn=float(idx[nation,'2024','B17001_002E']['moe_90']);md=float(idx[nation,'2024','B17001_001E']['moe_90'])
    p=v('B17001_002E')/v('B17001_001E');m=math.sqrt(mn**2-p*p*md**2)/v('B17001_001E')
    check(nation+' independent poverty MOE',math.isclose(float(row['moe90']),m,rel_tol=1e-12))
check('Finite values and nonnegative MOEs',all(math.isfinite(float(r['value'])) and float(r['moe90'])>=0 for r in x if r['value'] and r['moe90']))
for r in rows('industry_endpoint_changes.csv'):
    expected=(float(r['end_value'])/float(r['start_value']))**(1/(int(r['end_year'])-int(r['start_year'])))-1
    check('CAGR '+r['nation_context']+' '+r['naics_code']+' '+r['source_family'],math.isclose(float(r['cagr']),expected,abs_tol=1e-12))
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
for p in sorted((ROOT/'workbooks').glob('*.xlsx')):
    with zipfile.ZipFile(p) as z:
        names=z.namelist();book=ET.fromstring(z.read('xl/workbook.xml'))
        check(p.stem+' eleven sheets',len(book.findall('m:sheets/m:sheet',ns))==11)
        check(p.stem+' native charts',len([n for n in names if '/charts/chart' in n and n.endswith('.xml')])>=4)
        check(p.stem+' no macros or external links',not any('vbaProject' in n or n.startswith('xl/externalLinks/') for n in names))
        errors=[];tables=0;validations=0
        for name in names:
            if name.startswith('xl/worksheets/sheet') and name.endswith('.xml'):
                t=ET.fromstring(z.read(name));errors += [c.attrib.get('r') for c in t.findall('.//m:c',ns) if c.attrib.get('t')=='e']
                tables+=len(t.findall('.//m:f[@t="dataTable"]',ns));validations+=len(t.findall('.//m:dataValidation',ns))
        check(p.stem+' no stored formula errors',not errors,str(errors))
        check(p.stem+' native sensitivity table',tables>=1)
        check(p.stem+' interactive validation',validations>=2)
        # Scenario is sheet 5 in the exported ten-sheet contract.
        scenario=ET.fromstring(z.read('xl/worksheets/sheet5.xml'))
        ch=p.stem.startswith('Cherokee');addr='B14' if ch else 'B17'
        actual=float(scenario.find(f'.//m:c[@r="{addr}"]/m:v',ns).text)
        n=15 if ch else 20;r=.07
        af=sum((1+r)**(-t) for t in range(1,n+1))
        expected=1/af+.04 if ch else (150000+5000*af)/af
        check(p.stem+' independent Python discounted cash-flow sum',math.isclose(actual,expected,rel_tol=1e-10))
tests=json.loads((ROOT/'validation/excel_recalculation_tests.json').read_text())
check('Fourteen engine recalculation tests',len(tests)==14 and all(r['status']=='PASS' for r in tests))
before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'canonical').glob('*') if p.is_file()}
archive=ROOT/'source_snapshot/CEDS_Independent_Review_2026-10-21.zip';h=hashlib.sha256(archive.read_bytes()).hexdigest()
subprocess.run([sys.executable,str(ROOT/'scripts/build_analytics.py')],check=True,capture_output=True)
subprocess.run([sys.executable,str(ROOT/'scripts/build_governance.py')],check=True,capture_output=True)
after={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'canonical').glob('*') if p.is_file()}
check('Canonical outputs deterministic on rebuild',before==after)
check('Original archive unchanged',h==hashlib.sha256(archive.read_bytes()).hexdigest(),h)
out=dict(tests=results,passed=sum(r['status']=='PASS' for r in results),failed=sum(r['status']=='FAIL' for r in results),not_tested=['Desktop Microsoft Excel for Mac open/recalculation and rendering','Full agency re-download','Sponsor acceptance and community approval'])
(ROOT/'validation/delivery_validation.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2));sys.exit(bool(out['failed']))
