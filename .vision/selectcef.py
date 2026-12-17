from pathlib import Path
import csv, shutil
import numpy as np
import cadquery as cq, trimesh as tm, pickle
base=Path('../outputs/R2 250')
old=base/'70 Rear C - Radxa'
plan=base/'Camera and light shortlist'
out=base/'70 CEF'
out.mkdir(exist_ok=True)
for dir in ['Print','Klipper','Streaming']:(out/dir).mkdir(exist_ok=True)
for path in (old/'Print').glob('*.stl'):
 if path.name[0] in 'CEFL':
  assert tm.load(path).is_volume
  shutil.copyfile(path,out/'Print'/path.name)
assert len(list((out/'Print').glob('*.stl')))==9
for path in (plan/'Klipper').glob('*'):shutil.copyfile(path,out/'Klipper'/path.name)
for name in ['LED cuts.csv','Object coverage.csv','Coverage.csv']:shutil.copyfile(plan/name,out/name)
shutil.copyfile(old/'Streaming/commission.py',out/'Streaming/commission.py')
shutil.copyfile(old/'Rear mount.jpg',out/'Rear mount.jpg')
with (out/'Streaming/ports.example.txt').open('w')as z:
 for l in (old/'Streaming/ports.example.txt').read_text().splitlines():
  if l.startswith(('C ','E ','F ','# Example')):z.write(l+'\n')
with (out/'Stations.csv').open('w')as z:
 for l in (old/'Stations.csv').read_text().splitlines():
  if l.startswith(('ID,','C,','E,','F,')):z.write(l+'\n')
with open(plan/'AliExpress.csv') as f:rows=list(csv.reader(f))
rows[1][-1]='C rear crossrail, E front left and F front right. Test one sensor for focus, usable field, cable and socket fit.'
with open(out/'AliExpress.csv','w') as f:csv.writer(f).writerows(rows)
src=old/'70 Internal vision - rear C.step'
dst=out/'70 CEF - cameras and lights.step'
geom=cq.importers.importStep(str(src)).solids().vals()
ref=pickle.load(open('inner.pkl','rb'));cc=pickle.load(open('newC.pkl','rb'))
ref[20:30]=cc
assert len(geom)==len(ref)==108
def box(g):
 b=g.BoundingBox();return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
ass=cq.Assembly(name='70 CEF - cameras and lights')
solids=[]
for (name,v,f,c),s in zip(ref,geom):
 if name[0] in 'ABD':continue
 assert name[0] in 'CEFL'
 assert np.max(abs(box(s)-[np.min(v,axis=0),np.max(v,axis=0)]))<.05,name
 solids.append(s)
 ass.add(s,name=name,color=cq.Color(*[q/255 for q in bytes.fromhex(c)]))
ass.export(str(dst))
readback=cq.importers.importStep(str(dst)).solids().vals()
assert len(readback)==len(solids)==78
for a,b in zip(solids,readback):
 assert b.isValid() and np.max(abs(box(b)-box(a)))<1e-4 and abs(a.Volume()-b.Volume())<.01
print('verified',len(readback),dst,flush=True)
