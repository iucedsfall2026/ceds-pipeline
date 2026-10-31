"""Targeted evidence additions; immutable source observations remain unchanged."""
from pathlib import Path
import csv,json,hashlib,xml.etree.ElementTree as ET,zipfile
R=Path(__file__).resolve().parents[1]
def save(name,rows):
    with (R/'canonical'/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
src=R/'source_snapshot/extracted/CEDS_Independent_Review/Main_Model_CEDS/data_model/03_CBP_Business/CBP_SECTORS.csv'
raw=list(csv.DictReader(src.open(encoding='utf-8-sig')))
out=[]
for label,predicate in [('Tulsa',lambda x:x=='Tulsa'),('Other 13 counties',lambda x:x!='Tulsa'),('All 14 counties',lambda x:True)]:
    v={y:sum(float(x['establishments']) for x in raw if x['nation_context']=='Cherokee' and x['naics_code']=='23' and x['year']==str(y) and predicate(x['county_name'])) for y in (2018,2023)}
    out.append(dict(area=label,start=v[2018],end=v[2023],change=v[2023]-v[2018],growth=v[2023]/v[2018]-1,start_share=v[2018]/2520,net_change_share=(v[2023]-v[2018])/227,evidence_class='Derived from data_model CBP observations',limitation='Establishments, not jobs, tribal ownership or BESS demand'))
save('construction_scale_benchmark.csv',out)
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
p=R/'references/final_sources/2022_to_2017_NAICS.xlsx'
with zipfile.ZipFile(p) as z:
    ss=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    mappings=[]
    for row in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//m:row',ns):
        d={}
        for c in row:
            v=c.find('m:v',ns)
            if v is not None:d[''.join(a for a in c.get('r') if a.isalpha())]=ss[int(v.text)] if c.get('t')=='s' else v.text
        a,b=d.get('A',''),d.get('C','')
        if a.startswith('23') or b.startswith('23'):
            mappings.append(dict(naics_2022=a,naics_2017=b,boundary_preserved=a.startswith('23') and b.startswith('23')))
assert len(mappings)>20 and all(x['boundary_preserved'] for x in mappings)
save('construction_naics_concordance.csv',mappings)
result=dict(tulsa=out[0],rest=out[1],construction_concordance_rows=len(mappings),construction_boundary_preserved=True,scope='Sector 23 boundary only. Does not validate other sectors, county boundaries, firm reclassification or ownership.',source_url='https://www.census.gov/naics/concordances/2022_to_2017_NAICS.xlsx',source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),source_class='External official bulk XLSX, not REST API or data_model',retrieved='2026-10-21')
(R/'canonical/release_evidence.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
