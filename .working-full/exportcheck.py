import zipfile,io
from pathlib import Path
import json, numpy as np, trimesh as tr
from trimesh.collision import CollisionManager
z=zipfile.ZipFile(Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
def faces(k):
 b=z.read(k);return np.frombuffer(b,dtype='3f,(3,3)f,u2',offset=84)['f1']
def tri(t):
 return tr.Trimesh(t.reshape(-1,3),np.arange(len(t)*3).reshape(-1,3),process=False)
metal={};parts={};term={}
for fn in z.namelist():
 n=fn.split(' - ')[-1][:-4];a=n.split()[0]
 if 'Surface' in n:continue
 v=faces(fn)
 if a.startswith(('HX','TLF','TD','TU'))or a in ['R1','R2','R3','R4','R5','R6']:metal[a]=tri(v)
 else:term[n]=tri(v)
print('mechanical',len(metal),len(term),flush=True)
cm=CollisionManager()
for n,t in metal.items():cm.add_object(n,t)
targets=CollisionManager()
for n,t in term.items():targets.add_object(n,t)
meas={}
for k,(fn,mean,worst,n) in json.load(open('real.json')).items():
 v=faces(fn)
 lo=v.min(1).T.copy();hi=v.max(1).T.copy()
 combined=set()
 for a,t in metal.items():
  c=t.bounds;idx=np.ones(len(v),bool)
  for j in range(3):idx&=(lo[j]<c[1,j]+.1)&(hi[j]>c[0,j]-.1)
  if not idx.any():continue
  hit,wh=cm.in_collision_single(tri(v[idx]),return_names=True)
  combined.update(wh)
 if combined:print('clash',k,combined,flush=True)
 meas[k]=[round(mean,5),worst,n,sorted(list(combined))]
print('verified',len(meas),'contacts',sum(bool(v[-1])for v in meas.values()))
Path('verifyout.json').write_text(json.dumps(meas))
