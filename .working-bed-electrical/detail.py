from pathlib import Path
import re, zipfile,sys
import numpy as np,trimesh as tr
from trimesh.collision import CollisionManager
from scipy.spatial import cKDTree
D=Path.home()/'Downloads'
source=list(D.glob('*nine paths*.zip'))
if not source:sys.exit('No zip')
z=zipfile.ZipFile(max(source,key=lambda f:f.stat().st_mtime))
parts={};wires={}
for path in z.namelist():
 if not path.endswith('.stl'):continue
 name=Path(path).stem.split(' - ',1)[-1]
 a=np.frombuffer(z.read(path), dtype='3f,(3,3)f,u2',offset=84)['f1'].copy()
 v=a.reshape(-1,3);f=np.arange(len(v),dtype='int32').reshape(-1,3)
 m=tr.Trimesh(v,f,process=False)
 key=re.search(r'Bed wire - (B[CHS]\d\d)',name)
 if key:wires[key[1]]=m
 else:parts[name]=m
print(len(parts),len(wires),flush=True)
w=CollisionManager()
for n,m in wires.items():
 w.add_object(n,m)
 print(n,round(m.volume,3),len(m.faces),m.bounds.round(2).tolist(),flush=True)
print('wire pair hits',w.in_collision_internal(return_names=True)[1],flush=True)
for k,m in parts.items():
 if len(m.vertices)<3:continue
 if 'Surface' in k:continue
 hit,names=w.in_collision_single(m,return_names=True)
 if hit:print('contact',k,names,flush=True)
