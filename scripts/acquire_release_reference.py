"""Optional official bulk acquisition. Does not overwrite the pinned snapshot.
Usage: python scripts/acquire_release_reference.py NEW_OUTPUT.xlsx
"""
from pathlib import Path
import hashlib,json,sys,urllib.request,zipfile
out=Path(sys.argv[1]);assert not out.exists(),'Choose a new output path to preserve snapshots'
url='https://www.census.gov/naics/concordances/2022_to_2017_NAICS.xlsx'
with urllib.request.urlopen(url,timeout=60) as response:
    payload=response.read();status=response.status
assert status==200
out.write_bytes(payload)
assert zipfile.is_zipfile(out),'Expected an XLSX ZIP container'
out.with_suffix('.provenance.json').write_text(json.dumps(dict(url=url,http_status=status,sha256=hashlib.sha256(payload).hexdigest(),method='Official bulk XLSX download; not REST API'),indent=2))
