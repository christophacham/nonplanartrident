from pathlib import Path
import zipfile,shutil,urllib.parse,re
p=Path('../outputs/R2 250/ALPS industrial')
dest=p.parent/'R2 01 - ALPS prototype and verification.zip'
archive=Path('intermediate');archive.mkdir(exist_ok=True)
for name in ['01 - ALPS view.glb','70 ALPS - front lift and toolchanger.step','70 ALPS - front lift system.step','71 Receiver - motor and latches.step','71A CPAP - split cone I.step','77 R2 chassis harness.step','C2 - separated.glb','01 ALPS - complete retrofit.step']:
 q=p/name
 if q.exists():shutil.move(q,archive/name)
for name in re.findall(r'\]\(([^)]+)\)',(p/'Read me.md').read_text()):
 if not name.startswith('https:'):assert (p/urllib.parse.unquote(name)).exists(),name
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=2)as z:
 for f in p.rglob('*'):
  if f.is_file() and f.suffix!='.zip':z.write(f,f.relative_to(p))
 for name in ['ALPS cooling','ALPS mechanics','ALPS rack']:
  for f in (p.parent/name).rglob('*'):
   if not f.is_file() or 'OpenFOAM' in f.parts or '__pycache__' in f.parts: continue
   if name=='ALPS mechanics' and f.name.startswith('60R2 - Chainless'):continue
   if name=='ALPS rack' and f.suffix in ['.glb','.step'] and f.name.startswith('Working'):continue
   z.write(f,f.relative_to(p.parent))
 for f in [Path('../.alps-mech/local-trim/verify77.log'),Path('hits3.log'),Path('latest.log'),Path('clutch.log')]:
  z.write(f,Path('Checks')/f.name)
with zipfile.ZipFile(dest)as z:
 assert not z.testzip()
 print(dest.resolve(),dest.stat().st_size,len(z.namelist()))
