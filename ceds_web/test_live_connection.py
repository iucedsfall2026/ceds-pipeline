#!/usr/bin/env python3
"""Standard-library smoke tests for the pipeline-connected browser interface."""
import hashlib
import json
import math
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
import server

class DashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd=ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
        cls.url=f'http://127.0.0.1:{cls.httpd.server_port}'
        cls.thread=threading.Thread(target=cls.httpd.serve_forever,daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown();cls.httpd.server_close();cls.thread.join(timeout=3)
    def get(self,path):
        with urllib.request.urlopen(self.url+path,timeout=10) as r:return json.loads(r.read())
    def scenario(self,payload):
        req=urllib.request.Request(self.url+'/api/scenario',data=json.dumps(payload).encode(),method='POST',headers={'Content-Type':'application/json','X-CEDS-Local':'1'})
        with urllib.request.urlopen(req,timeout=10) as r:return json.loads(r.read())
    def test_canonical_source_not_excel(self):
        health=self.get('/api/health')
        self.assertTrue(health['canonical_files']>=20)
        self.assertFalse(health['excel_dependency'])
        self.assertEqual(health['decision_source_sha256'],hashlib.sha256((server.CANONICAL/'decision_cases.json').read_bytes()).hexdigest())
    def test_dashboard_matches_pipeline_data(self):
        d=self.get('/api/dashboard')
        self.assertEqual(len(d['acs_indicators']),len(server.rows('acs_indicators.csv')))
        self.assertEqual(d['decision_cases']['cases']['Cherokee']['end'],2747.0)
        self.assertEqual(d['decision_cases']['cases']['White Earth']['nonseasonal'],364)
        self.assertIn('reference_parameters',d)
        self.assertIn('decision_case_assumptions',d)
    def test_table_reads_real_canonical_file(self):
        d=self.get('/api/table?name=acs_indicators.csv&limit=1')
        self.assertEqual(d['count'],168)
        self.assertEqual(d['rows'][0]['indicator_id'],server.rows('acs_indicators.csv')[0]['indicator_id'])
        j=self.get('/api/table?name=decision_cases.json&limit=5')
        self.assertTrue(j['rows'])
    def test_cherokee_python_scenario_matches_rebuilt_case(self):
        d=self.scenario(dict(nation='Cherokee',years=15,rate=.07,fom=.04,premium=.2))
        case=server.rows('decision_cases.json')['cases']['Cherokee']
        self.assertTrue(math.isclose(d['incremental_benefit_to_central_capital'],case['incremental_threshold'],rel_tol=1e-12))
        self.assertTrue(math.isclose(d['annual_gross_benefit_to_capital'],case['threshold'],rel_tol=1e-12))
        zero=self.scenario(dict(nation='Cherokee',years=15,rate=0,fom=.04,premium=.2))
        self.assertTrue(math.isclose(zero['annual_gross_benefit_to_capital'],1/15+.04,rel_tol=1e-12))
    def test_white_earth_python_scenario_matches_rebuilt_case(self):
        p=dict(nation='White Earth',years=20,rate=.07,rehab_capex=150000,rehab_annual=5000,assist_capex=0,assist_annual=18000)
        d=self.scenario(p)
        case=server.rows('decision_cases.json')['cases']['White Earth']
        self.assertTrue(math.isclose(d['rehab_switch_capital'],case['rehab_switch_capital'],rel_tol=1e-12))
        p['rate']=0
        zero=self.scenario(p)
        self.assertEqual(zero['rehab_switch_capital'],260000)
    def test_rebuild_is_fixed_codepath(self):
        self.assertTrue((server.ROOT/'scripts/build_all.py').exists())
        self.assertTrue('build_all.py' in (server.ROOT/'ceds_web/server.py').read_text())
        self.assertFalse((server.ROOT/'ceds_web/server.py').read_text().find('shell=True')>=0)

if __name__=='__main__':unittest.main(verbosity=2)
