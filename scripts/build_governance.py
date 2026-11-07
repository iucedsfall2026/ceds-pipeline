"""Rebuild authored governance registers from versioned decision inputs."""
from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parents[1]
def save(name,rows):
    with (ROOT/'canonical'/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n' if name=='swot_register.csv' else '\r\n');w.writeheader();w.writerows(rows)
d=json.loads((ROOT/'references/decision_framework.json').read_text())
(ROOT/'canonical/decisions.json').write_text(json.dumps(d,indent=2))
save('action_register.csv',d['actions']);save('swot_register.csv',d['swot'])
save('community_validation_register.csv',[dict(action_id=a['id'],nation=a['nation'],question=a['validation'],potential_participants='Authorized tribal planning, housing/energy, workforce staff and community representatives as designated by the Nation',evidence_required='Documented scope, consent, approved aggregate findings, service needs and decision authority',consultation_status='Not conducted by this project',approval_status='Tribal Priority Not Confirmed',information_governance='Nation determines access, reuse and release; do not collect personal or restricted data without authorization',owner='',due_date='') for a in d['actions']])
save('evaluation_framework.csv',[dict(action_id=a['id'],nation=a['nation'],definition_and_baseline=a['kpi'],source='ACS/CBP canonical outputs or authorized facility inventory as specified',frequency='Annual source release; facility review when authorized',target='Target Not Yet Established',direction='To be approved with community; do not interpret unapproved direction as success',owner='',decision_rule='Review source coverage and uncertainty before interpreting movement; no causal program attribution',approval=a['approval']) for a in d['actions']])
print('Governance registers rebuilt; no approved targets or owners invented.')
