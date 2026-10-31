"""Extract a release, verify all manifest entries, rebuild offline and compare products.
Usage: python scripts/verify_clean_release.py RELEASE.zip RESULT.json
Test output is outside the ZIP to avoid self-referential hashes.
"""
from pathlib import Path
import csv,hashlib,json,os,subprocess,sys,tempfile,zipfile,xml.etree.ElementTree as ET
archive=Path(sys.argv[1]).resolve();output=Path(sys.argv[2]).resolve()
sha=lambda b:hashlib.sha256(b).hexdigest()
def xlsx_semantics(p):
    ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    result={}
    def normalize(tree,name,z):
        part=Path(name); rel=str(part.parent/'_rels'/(part.name+'.rels'))
        links={}
        if rel in z.namelist():
            links={x.get('Id'):(x.get('Type')+'|'+x.get('Target')) for x in ET.fromstring(z.read(rel))}
        for elem in tree.iter():
            for key,value in list(elem.attrib.items()):
                if key.startswith('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'):
                    assert value in links,(name,value)
                    elem.set(key,links[value])
        return ET.tostring(tree).decode()
    with zipfile.ZipFile(p) as z:
        strings=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
        for name in z.namelist():
            if name.startswith('xl/worksheets/sheet') and name.endswith('.xml'):
                tree=ET.fromstring(z.read(name))
                for c in tree.findall('.//m:c',ns):
                    v=c.find('m:v',ns)
                    if c.get('t')=='s' and v is not None:v.text=strings[int(v.text)];c.set('t','resolved')
                result[name]=normalize(tree,name,z)
            elif name.endswith('.xml') and (name.startswith('xl/drawings/') or name.startswith('xl/tables/') or name in ['xl/workbook.xml','xl/styles.xml']):result[name]=normalize(ET.fromstring(z.read(name)),name,z)
    return result
report={'archive_sha256':sha(archive.read_bytes()),'status':'FAIL','runtime_scope':'Clean extraction in documented compatible runtime; no network acquisition needed.'}
try:
    with tempfile.TemporaryDirectory(prefix='ceds_clean_release_') as temp:
        with zipfile.ZipFile(archive) as z:z.extractall(temp)
        r=next(Path(temp).iterdir())
        manifest=list(csv.DictReader((r/'OUTPUT_MANIFEST.csv').open()))
        assert all(sha((r/x['path']).read_bytes())==x['sha256'] for x in manifest),'Manifest mismatch'
        expected={p.name:sha(p.read_bytes()) for p in (r/'canonical').iterdir() if p.is_file()}
        books={p.name:xlsx_semantics(p) for p in (r/'workbooks').glob('*.xlsx')}
        for p in (r/'canonical').iterdir():
            if p.is_file():p.unlink()
        for p in (r/'workbooks').glob('*.xlsx'):p.unlink()
        run=subprocess.run([sys.executable,str(r/'scripts/reproduce_release.py')],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        output.with_suffix('.log').write_text(run.stdout)
        # Preserve complete build logs even on a failure.
        import shutil
        logdir=output.with_suffix('');shutil.copytree(r/'validation/full_reproduction',logdir,dirs_exist_ok=True)
        assert run.returncode==0,'Reconstruction failed; inspect adjacent logs'
        diff=[k for k,h in expected.items() if sha((r/'canonical'/k).read_bytes())!=h]
        bdiff=[k for k,v in books.items() if xlsx_semantics(r/'workbooks'/k)!=v]
        
        if bdiff:
            import difflib
            details=[]
            for k in bdiff:
                after=xlsx_semantics(r/'workbooks'/k)
                for part,v in books[k].items():
                    if after.get(part)!=v:
                        details.append(k+' '+part+'\n'+'\n'.join(difflib.unified_diff(v.replace('><','>\n<').splitlines(),after.get(part,'').replace('><','>\n<').splitlines())))
            output.with_suffix('.diff').write_text('\n'.join(details))
        assert not diff and not bdiff,{'canonical':diff,'workbooks':bdiff}
        report.update(status='PASS',manifest_files=len(manifest),canonical_files_byte_identical=len(expected),workbooks_semantically_identical=len(books),original_pipeline=json.loads((r/'validation/full_reproduction/original_pipeline.json').read_text()),desktop_mac_test='NOT EXECUTED')
except Exception as e:
    report['error']=str(e)
finally:
    output.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
if report['status']!='PASS':raise SystemExit(1)
