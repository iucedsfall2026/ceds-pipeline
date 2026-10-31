"""Optional official-source acquisition. Never overwrites staged source data.
Usage: python acquire_public_data.py --source qcew --year 2024 --area 40000
       CENSUS_API_KEY=... python acquire_public_data.py --source acs --year 2024 --area 4595
Logs redacted request parameters, status, retrieval time, response hash and raw bytes.
New downloads require review before incorporation. Network failure is not valid data.
"""
import argparse,os,json,hashlib,datetime,urllib.request,urllib.parse,urllib.error,csv,io
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--source',choices=['acs','qcew','hud'],required=True);p.add_argument('--year',type=int,default=2024);p.add_argument('--area',default='4595');a=p.parse_args()
root=Path(__file__).resolve().parents[1]/'acquisition';root.mkdir(exist_ok=True)
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ');dest=root/(a.source+'_'+a.area+'_'+stamp);dest.mkdir()
params={};key=None;status={'source':a.source,'retrieved_utc':stamp,'year':a.year,'area':a.area,'incorporated_in_analysis':False}
if a.source=='acs':
    url=f'https://api.census.gov/data/{a.year}/acs/acs5';key=os.environ.get('CENSUS_API_KEY')
    params={'get':'NAME,B25004_001E,B25004_001M,B25004_006E,B25004_006M,B25070_001E,B25070_011E','for':'american indian area/alaska native area/hawaiian home land:'+a.area}
    if not key:
        status.update(status='NOT_EXECUTED_KEY_REQUIRED',documentation='https://api.census.gov/data/2024/acs/acs5/examples.html',url=url,parameters=params)
        (dest/'request.json').write_text(json.dumps(status,indent=2));print(json.dumps(status));raise SystemExit(0)
    params['key']=key
elif a.source=='qcew':url=f'https://data.bls.gov/cew/data/api/{a.year}/a/area/{a.area}.csv'
else:url='https://www.hud.gov/sites/dfiles/PIH/documents/2025_Total_Development_Costs.pdf'
status.update(url=url,parameters={k:('REDACTED' if k=='key' else v) for k,v in params.items()})
request_url=url+('?' + urllib.parse.urlencode(params) if params else '')
try:
    req=urllib.request.Request(request_url,headers={'User-Agent':'CEDS academic reproducibility review','Accept':'application/json,text/csv,application/pdf'})
    with urllib.request.urlopen(req,timeout=25) as response:
        body=response.read();status['http_status']=response.status
    ext='json' if a.source=='acs' else 'csv' if a.source=='qcew' else 'pdf'
    (dest/('raw.'+ext)).write_bytes(body)
    if a.source=='acs':
        x=json.loads(body);assert isinstance(x,list) and len(x)>1,'Missing ACS data rows'
    elif a.source=='qcew':
        x=list(csv.DictReader(io.StringIO(body.decode('utf-8-sig'))));assert x and 'annual_avg_emplvl' in x[0],'Unexpected QCEW schema'
    else:assert body.startswith(b'%PDF'),'Not PDF content'
    status.update(status='DOWNLOADED_SCHEMA_CHECKED_NOT_INCORPORATED',sha256=hashlib.sha256(body).hexdigest(),bytes=len(body))
except Exception as e:
    status.update(status='FAILED_NOT_INCORPORATED',error_type=type(e).__name__,http_status=getattr(e,'code',None))
(dest/'request.json').write_text(json.dumps(status,indent=2));print(json.dumps(status))
