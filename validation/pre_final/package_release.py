"""Create release manifest and ZIP; exclude extracted duplicates and temporary inspection output."""
from pathlib import Path
import hashlib,csv,zipfile
ROOT=Path(__file__).resolve().parents[1]
def included(p):
    r=p.relative_to(ROOT)
    return p.is_file() and 'extracted' not in r.parts and '__pycache__' not in r.parts and not p.name.endswith('.inspect.ndjson') and p.name!='OUTPUT_MANIFEST.csv'
files=sorted(p for p in ROOT.rglob('*') if included(p))
with (ROOT/'OUTPUT_MANIFEST.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['path','bytes','sha256'])
    for p in files:w.writerow([str(p.relative_to(ROOT)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()])
out=ROOT.parent/'CEDS_Excel_Decision_Support_Complete.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files+[ROOT/'OUTPUT_MANIFEST.csv']:z.write(p,str(Path(ROOT.name)/p.relative_to(ROOT)))
with zipfile.ZipFile(out) as z:assert z.testzip() is None
print(out, out.stat().st_size, 'bytes;',len(files)+1,'files')
