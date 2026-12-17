from pathlib import Path
import zipfile,shutil,csv
d=Path('../../outputs/R2 250/76 One-piece nozzle cover')
extra=d/'Study';extra.mkdir(exist_ok=True)
for code,n in [('A','A Bonded sleeve'),('B','B Open saddle')]:
 shutil.copy('v76/check/Generated/'+code+' cover.step',extra/(n+'.step'))
import trimesh as tm, numpy as np
def faces(path):
 t=tm.load(path); assert t.is_volume and t.body_count==1; return sorted(tuple(sorted(map(tuple,f)))for f in t.triangles)
assert faces(d/"76 Red cover.stl")==faces("v76/check/Generated/C cover.stl")
for f in d.glob('6[78]*.csv'):
 before=(Path.home()/'Downloads'/f.name).read_bytes().splitlines()
 after=f.read_bytes().splitlines()
 assert before==after[:len(before)]
 print(f.name,len(after)-len(before),'added')
with (d/'NC76 only.csv').open('w',newline='') as o:
 t=list(csv.reader((d/'68 R2 channels.csv').open()))
 csv.writer(o).writerows([t[0]]+[x for x in t if x[1]=='NC76'])
for f in d.glob('*.3mf'):
 with zipfile.ZipFile(f)as z:assert z.testzip()is None
shutil.copy('../../outputs/R2 250/Full Onshape wiring/Voron LICENSE',d/'Voron LICENSE')
zfile=d.parent/'R2 250 - One-piece camera 76.zip'
with zipfile.ZipFile(zfile,'w',zipfile.ZIP_DEFLATED,compresslevel=5)as z:
 for p in sorted(d.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(d.parent))
with zipfile.ZipFile(zfile)as z:print(len(z.namelist()),z.testzip(),zfile.stat().st_size)
