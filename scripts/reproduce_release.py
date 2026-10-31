"""Rebuild original Stages 1–7 from scratch, compare CSVs, then rebuild final products.
Run from any working directory: python scripts/reproduce_release.py
Offline: all analytical input snapshots are packaged. Excel requires documented runtime.
"""
from pathlib import Path
import csv,hashlib,json,shlex,shutil,subprocess,sys,zipfile,tempfile
R=Path(__file__).resolve().parents[1]
V=R/'validation/full_reproduction';V.mkdir(exist_ok=True)
# Run archival integrity and independent checks against a pristine original snapshot.
with tempfile.TemporaryDirectory(prefix='ceds_original_verify_') as tmp:
    with zipfile.ZipFile(R/'source_snapshot/CEDS_Independent_Review_2026-10-21.zip') as z:z.extractall(tmp)
    original_root=Path(tmp)/'CEDS_Independent_Review'
    shutil.copy2(R/'validation/initial_audit/independent_checks.py',V/'independent_checks.py')
    for name,args in [('submission',[str(original_root/'VERIFY_SUBMISSION.py')]),('independent',[str(V/'independent_checks.py'),str(original_root)])]:
        with (V/(name+'.log')).open('w') as log:subprocess.run([sys.executable]+args,stdout=log,stderr=subprocess.STDOUT,check=True)
    checks=list(csv.DictReader((V/'independent_test_results.csv').open()))
    assert checks and all(x['status']=='PASS' for x in checks),'Independent original checks failed'
source=R/'source_snapshot/extracted/CEDS_Independent_Review/Main_Model_CEDS'
if not source.exists():
    with zipfile.ZipFile(R/'source_snapshot/CEDS_Independent_Review_2026-10-21.zip') as z:z.extractall(R/'source_snapshot/extracted')
processed=source/'CEDS_Economic_Intelligence_Starter/processed'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
original={str(p.relative_to(processed)):sha(p) for p in processed.rglob('*.csv')}
input_hashes={str(p.relative_to(source)):sha(p) for p in (source/'data_model').rglob('*') if p.is_file()}
shutil.rmtree(processed);processed.mkdir()
steps=json.loads((R/'validation/initial_audit/build_results.json').read_text())
logs=[]
for step in steps:
    args=shlex.split(step['command']);args[0]=sys.executable
    run=subprocess.run(args,cwd=source,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (V/f"stage_{step['step']:02}.log").write_text(run.stdout)
    logs.append(dict(step=step['step'],command=args[1:],exit_code=run.returncode))
    if run.returncode:raise SystemExit(f"Original pipeline step {step['step']} failed")
different=[k for k,v in original.items() if not (processed/k).exists() or sha(processed/k)!=v]
input_changes=[k for k,v in input_hashes.items() if sha(source/k)!=v]
report=dict(original_steps=logs,processed_csv_compared=len(original),csv_differences=different,raw_input_changes=input_changes,json_policy='Original JSON build timestamps and hash metadata may change; analytical CSVs must be byte-identical.')
(V/'original_pipeline.json').write_text(json.dumps(report,indent=2))
assert not different and not input_changes,report
with (V/'final_build.log').open('w') as log:
    subprocess.run([sys.executable,str(R/'scripts/build_all.py')],stdout=log,stderr=subprocess.STDOUT,check=True)
print('Original pipeline and final products rebuilt successfully.')
