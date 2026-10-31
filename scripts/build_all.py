"""Rebuild canonical data and workbooks, then execute acceptance tests.
Python 3.10+ standard library; Node 22+ and @oai/artifact-tool 2.8.58+.
Use --analytics-only when the workbook rendering dependency is unavailable.
"""
from pathlib import Path
import os,sys,subprocess,tempfile,shutil,argparse
p=argparse.ArgumentParser();p.add_argument('--analytics-only',action='store_true');a=p.parse_args()
root=Path(__file__).resolve().parents[1]
for name in ['build_analytics.py','build_governance.py','build_research_registers.py','build_decision_cases.py','build_release_evidence.py']:
    subprocess.run([sys.executable,str(root/'scripts'/name)],check=True)
if not a.analytics_only:
    node=os.environ.get('CODEX_PRIMARY_RUNTIME_NODE') or shutil.which('node')
    modules=os.environ.get('CODEX_PRIMARY_RUNTIME_NODE_MODULES')
    if not node:raise SystemExit('Node is required to rebuild Excel; existing books work offline.')
    if modules:
        with tempfile.TemporaryDirectory(prefix='ceds_build_') as temp:
            t=Path(temp);(t/'node_modules').symlink_to(modules,target_is_directory=True)
            shutil.copy2(root/'scripts/build_workbooks.mjs',t/'build_workbooks.mjs')
            subprocess.run([node,str(t/'build_workbooks.mjs'),str(root)],check=True)
    else:
        subprocess.run([node,str(root/'scripts/build_workbooks.mjs'),str(root)],check=True)
    subprocess.run([sys.executable,str(root/'scripts/validate_delivery.py')],check=True)
    subprocess.run([sys.executable,str(root/'scripts/validate_decision_cases.py')],check=True)

    subprocess.run([sys.executable,str(root/'scripts/validate_release_evidence.py')],check=True)
