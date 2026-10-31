"""Independent checks for the added scale benchmark, concordance and edit scope."""
from pathlib import Path
import csv,json,math,zipfile,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];results=[]
def check(name,ok):
    results.append(dict(test=name,status='PASS' if ok else 'FAIL'))
v=json.loads((R/'canonical/release_evidence.json').read_text())
check('Tulsa growth independently calculated',math.isclose(v['tulsa']['growth'],135/1458))
check('Other counties growth independently calculated',math.isclose(v['rest']['growth'],92/1062))
check('Contribution scale comparison',v['tulsa']['net_change_share']-v['tulsa']['start_share']<.02)
mapping=list(csv.DictReader((R/'canonical/construction_naics_concordance.csv').open()))
check('31 construction mappings; unchanged six-digit codes',len(mapping)==31 and all(x['naics_2022']==x['naics_2017'] for x in mapping))
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def cells(z,i):
    ss=[''.join(e.itertext()) for e in E.fromstring(z.read('xl/sharedStrings.xml'))]
    out={}
    for c in E.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')).findall('.//m:sheetData/m:row/m:c',ns):
        f=c.find('m:f',ns);v=c.find('m:v',ns);value=v.text if v is not None else ''
        if c.get('t')=='s':value=ss[int(value)]
        if value or f is not None:out[c.get('r')]=(f.text if f is not None else None,value)
    return out
for p in (R/'workbooks').glob('*.xlsx'):
    with zipfile.ZipFile(p) as new,zipfile.ZipFile(R/'validation/pre_final'/p.name) as old:
        changes=[]
        for i in range(1,12):
            a,b=cells(old,i),cells(new,i)
            changes.extend((i,k) for k in a.keys()|b.keys() if a.get(k)!=b.get(k))
        allowed={(11,'D10'),(11,'D11'),(11,'A46'),(11,'A47')} if p.name.startswith('Cherokee') else {(11,'B14')}
        check(p.name+' changes confined to documented cells',set(changes)==allowed)
out=dict(passed=sum(x['status']=='PASS' for x in results),failed=sum(x['status']=='FAIL' for x in results),tests=results)
(R/'validation/release_evidence_validation.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
assert not out['failed']
