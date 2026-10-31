#!/usr/bin/env python3
"""CEDS local decision-support web interface, stdlib-only.

Data authority: canonical/ CSV/JSON produced by scripts/build_all.py --analytics-only.
This server neither reads Excel nor fetches agency API data. Bind localhost only.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import io
import json
import mimetypes
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ASSETS = Path(__file__).resolve().parent
CANONICAL = ROOT / 'canonical'
REFERENCES = ROOT / 'references'
REBUILD_LOCK = threading.Lock()

TABLES = [
    'acs_indicators.csv','indicator_dictionary.csv','vacancy_composition.csv','housing_age.csv',
    'regional_trends.csv','labor_mobility.csv','industry_endpoint_changes.csv',
    'cherokee_construction_county_decomposition.csv','construction_scale_benchmark.csv',
    'decision_case_chain.csv','decision_case_kpis.csv','decision_case_provenance.csv',
    'decision_infrastructure_context.csv','action_register.csv','swot_register.csv',
    'evaluation_framework.csv','community_validation_register.csv','geography_crosswalk.csv',
    'data_provenance_register_sponsor_revision.csv','source_provenance_register.csv',
    'funding_exploratory.csv','recipient_review_queue.csv',
    'decision_cases.json','release_evidence.json','workbook_data.json','decisions.json'
]
BUNDLE = [
    'acs_indicators.csv','vacancy_composition.csv','housing_age.csv','regional_trends.csv',
    'labor_mobility.csv','industry_endpoint_changes.csv','cherokee_construction_county_decomposition.csv',
    'construction_scale_benchmark.csv','decision_case_chain.csv','decision_case_kpis.csv',
    'decision_infrastructure_context.csv','action_register.csv','swot_register.csv',
    'evaluation_framework.csv','geography_crosswalk.csv','funding_exploratory.csv',
    'decision_case_provenance.csv','decision_cases.json','release_evidence.json'
]
REFERENCES_ALLOWLIST = ('reference_parameters.json','decision_case_assumptions.json')


def rows(name: str):
    path = CANONICAL / name
    if name not in TABLES or not path.is_file():
        raise FileNotFoundError(name)
    if path.suffix == '.json':
        return json.loads(path.read_text(encoding='utf-8'))
    with path.open(newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def dashboard_bundle():
    result = {}
    for name in BUNDLE:
        if (CANONICAL / name).is_file():
            result[name.rsplit('.',1)[0]] = rows(name)
    for n in REFERENCES_ALLOWLIST:
        path=REFERENCES/n
        if path.is_file():result[n[:-5]]=json.loads(path.read_text(encoding='utf-8'))
    return result


def health():
    paths = [CANONICAL / 'acs_indicators.csv', CANONICAL / 'decision_cases.json', CANONICAL / 'release_evidence.json']
    mtime = max((p.stat().st_mtime for p in paths if p.exists()),default=0)
    p = CANONICAL / 'decision_cases.json'
    return {
        'mode':'LOCAL PIPELINE CONNECTED',
        'project':'CEDS_v1.0.0',
        'source':'canonical/ CSV + JSON, read from disk on every request',
        'excel_dependency':False,
        'agency_live_api':False,
        'canonical_files':sum(1 for f in CANONICAL.iterdir() if f.suffix in ('.csv','.json')),
        'latest_mtime_utc':datetime.fromtimestamp(mtime,timezone.utc).isoformat() if mtime else None,
        'decision_source_sha256':hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None,
        'rebuild_in_progress': REBUILD_LOCK.locked()
    }


def annuity(n,r):
    if n < 1 or n > 100 or r < 0 or r > 1:
        raise ValueError('Invalid horizon (1–100 years) or rate (0–100%).')
    return n if r==0 else (1-(1+r)**(-n))/r


def num(p,name,default,min_value,max_value):
    v = p.get(name,default)
    if isinstance(v,bool):raise ValueError(name+' must be numeric')
    v = float(v)
    if not (min_value <= v <= max_value):
        raise ValueError(f'{name}: allowed range {min_value} to {max_value}')
    return v


def scenario(p):
    nation=p.get('nation','Cherokee')
    if nation not in ('Cherokee','White Earth'):
        raise ValueError('Unsupported Nation')
    params={r['id']:r for r in json.loads((REFERENCES/'reference_parameters.json').read_text())}
    dr=float(params['discount']['value'])
    if nation=='Cherokee':
        years=num(p,'years',float(params['life']['value']),1,15)
        rate=num(p,'rate',dr,0,1)
        fom=num(p,'fom',float(params['fom']['value']),0,1)
        premium=num(p,'premium',json.loads((REFERENCES/'decision_case_assumptions.json').read_text())['distributed_capital_premium'],-1,5)
        base=1/annuity(years,rate)+fom
        return {'nation':nation,'years':years,'rate':rate,'fom':fom,'premium':premium,
                'annual_gross_benefit_to_capital':base,
                'incremental_benefit_to_central_capital':premium*base,
                'illustrative':True,
                'meaning':'Conditional break-even threshold, not observed tariff savings, avoided outages or project recommendation.',
                'source':'references/reference_parameters.json; references/decision_case_assumptions.json; independent calculation in ceds_web/server.py'}
    years=num(p,'years',20,1,100)
    rate=num(p,'rate',dr,0,1)
    rehab=num(p,'rehab_capex',float(params['rehab_capex']['value']),0,1e10)
    rehab_annual=num(p,'rehab_annual',float(params['rehab_annual']['value']),0,1e9)
    assist_capex=num(p,'assist_capex',float(params['assist_capex']['value']),0,1e10)
    assist_annual=num(p,'assist_annual',float(params['assist_annual']['value']),0,1e9)
    af=annuity(years,rate)
    parity=assist_capex+(assist_annual-rehab_annual)*af
    annual_gap=(rehab-assist_capex)/af + rehab_annual-assist_annual
    return {'nation':nation,'years':years,'rate':rate,'rehab_capex':rehab,'rehab_annual':rehab_annual,
            'assist_capex':assist_capex,'assist_annual':assist_annual,'household_service_assumption':'Equal ongoing household service',
            'rehab_switch_capital':parity,'rehab_capital_gap':rehab-parity,'annual_cost_gap':annual_gap,
            'illustrative':True,
            'meaning':'Synthetic equal-service cost-indifference illustration, not actual project bids or ranking.',
            'source':'references/reference_parameters.json; canonical/decision_cases.json; independently calculated in ceds_web/server.py'}


class Handler(BaseHTTPRequestHandler):
    server_version='CEDSLocalDashboard/1.0'
    def log_message(self,fmt,*args):
        sys.stderr.write('[CEDS] '+fmt%args+'\n')
    def send_data(self,body,status=200,mime='application/json; charset=utf-8'):
        if isinstance(body,(dict,list)):
            body=json.dumps(body,ensure_ascii=False,allow_nan=False).encode('utf-8')
        elif isinstance(body,str):body=body.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        u=urlsplit(self.path);path=u.path
        if path in ('/','/index.html'):
            return self.send_data((ASSETS/'index.html').read_bytes(),mime='text/html; charset=utf-8')
        if path in ('/app.js','/style.css'):
            mime='application/javascript; charset=utf-8' if path.endswith('.js') else 'text/css; charset=utf-8'
            return self.send_data((ASSETS/path[1:]).read_bytes(),mime=mime)
        try:
            if path=='/api/health':return self.send_data(health())
            if path=='/api/dashboard':return self.send_data(dashboard_bundle())
            if path=='/api/tables':
                return self.send_data([{'name':f.name,'bytes':f.stat().st_size,'modified':f.stat().st_mtime}
                                     for f in CANONICAL.iterdir() if f.name in TABLES])
            if path=='/api/table':
                q=parse_qs(u.query);name=q.get('name',[''])[0]
                if name not in TABLES:return self.send_data({'error':'Invalid table'},400)
                page=max(0,min(int(q.get('offset',['0'])[0]),100000))
                limit=max(1,min(int(q.get('limit',['100'])[0]),250))
                needle=q.get('q',[''])[0].strip().casefold()[:150]
                nation=q.get('nation',[''])[0]
                data=rows(name)
                if isinstance(data,dict):
                    data=[{'field':str(k),'value':json.dumps(v,ensure_ascii=False)[:2500]} for k,v in data.items()]
                elif isinstance(data,list) and data and not isinstance(data[0],dict):
                    data=[{'index':i,'value':str(v)} for i,v in enumerate(data)]
                if nation in ('Cherokee','White Earth'):
                    data=[r for r in data if nation in [r.get(k,'') for k in ('nation','nation_context','nation_search')] or not any(k in r for k in ('nation','nation_context','nation_search'))]
                if needle:data=[r for r in data if needle in ' '.join(str(v) for v in r.values()).casefold()]
                return self.send_data({'name':name,'count':len(data),'offset':page,'limit':limit,
                                      'columns':list(data[0]) if data else [],'rows':data[page:page+limit]})
            if path=='/api/download':
                q=parse_qs(u.query);name=q.get('name',[''])[0]
                if name not in TABLES or not (CANONICAL/name).is_file():
                    return self.send_data({'error':'Invalid dataset'},400)
                ext=Path(name).suffix
                return self.send_data((CANONICAL/name).read_bytes(),mime='text/csv; charset=utf-8' if ext=='.csv' else 'application/json')
            return self.send_data({'error':'Not found'},404)
        except Exception as exc:
            return self.send_data({'error':str(exc)},500)
    def do_POST(self):
        path=urlsplit(self.path).path
        # Origin and non-simple header help prevent cross-origin form CSRF.
        origin=self.headers.get('Origin','')
        host=self.headers.get('Host','')
        if origin and origin not in ('http://'+host,'https://'+host):
            return self.send_data({'error':'Cross-origin request rejected'},403)
        if self.headers.get('X-CEDS-Local')!='1':
            return self.send_data({'error':'Missing local application header'},403)
        if path not in ('/api/rebuild','/api/scenario'):
            return self.send_data({'error':'Unknown endpoint'},404)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if size>10000:return self.send_data({'error':'Payload too large'},413)
            payload=json.loads(self.rfile.read(size).decode('utf-8')) if size else {}
            if path=='/api/scenario':return self.send_data(scenario(payload))
            if not REBUILD_LOCK.acquire(blocking=False):
                return self.send_data({'error':'Rebuild already in progress'},409)
            try:
                cmd=[sys.executable,str(ROOT/'scripts'/'build_all.py'),'--analytics-only']
                run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=240,check=False)
                out={'ok':run.returncode==0,'exit_code':run.returncode,
                     'stdout':run.stdout[-15000:],'stderr':run.stderr[-6000:],
                     'health':health()}
                return self.send_data(out,200 if run.returncode==0 else 500)
            finally:REBUILD_LOCK.release()
        except subprocess.TimeoutExpired:
            return self.send_data({'error':'Rebuild exceeded 240-second server safety limit'},504)
        except (ValueError,TypeError,KeyError,json.JSONDecodeError) as exc:
            return self.send_data({'error':str(exc)},400)
        except Exception as exc:
            return self.send_data({'error':str(exc)},500)


def main():
    parser=argparse.ArgumentParser(description='Launch the CEDS pipeline-connected dashboard.')
    parser.add_argument('--port',type=int,default=8765)
    parser.add_argument('--no-open',action='store_true',help='Do not open browser automatically')
    p=parser.parse_args()
    if not (ROOT/'scripts/build_all.py').is_file() or not (CANONICAL/'acs_indicators.csv').is_file():
        raise SystemExit('Launch from the extracted CEDS_v1.0.0 project; its scripts/ and canonical/ must exist.')
    httpd=ThreadingHTTPServer(('127.0.0.1',p.port),Handler)
    url=f'http://127.0.0.1:{p.port}'
    print('\nCEDS LIVE DECISION DASHBOARD',flush=True)
    print('Open:',url,flush=True)
    print('Source:',CANONICAL,flush=True)
    print('Refresh: use the "Rebuild from pipeline" button (analytics-only).',flush=True)
    print('Stop: Ctrl+C\n',flush=True)
    if not p.no_open:
        import threading,webbrowser
        threading.Timer(.7,lambda:webbrowser.open(url)).start()
    try:httpd.serve_forever()
    except KeyboardInterrupt:pass
    finally:httpd.server_close()
if __name__=='__main__':main()
