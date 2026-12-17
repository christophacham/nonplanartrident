import sys
sys.path.insert(0,'snap')
from inspect43 import *
p0=Path('snap')
d={}
for k in keys:
 g=cq.Shape.importBrep(str(p0/(k+'.brep')))
 m=mesh(g,.025)
 print(k,len(m.faces),m.volume,m.is_volume,flush=True)
 d[k]=(m.vertices,m.faces)
pickle.dump(d,open(p0/'mr.pkl','wb'))
hobs=pickle.load(open('../.working-dd15/hw/printstudy/feed/line.pkl','rb'))
for k in ['clip1','clip2','ptfe']:
 manager=tm.collision.CollisionManager();manager.add_object(k,tm.Trimesh(*d[k]))
 for i,n,c,b,m in hobs:
  if i in [0,1,6,7,8]:
   gd=manager.min_distance_single(m)
   print(k,i,gd,flush=True)
 if k!='ptfe':
  for other in ['ptfe','material']:print(k,other,manager.min_distance_single(tm.Trimesh(*d[other])),flush=True)
print('tube/filament',manager.min_distance_single(tm.Trimesh(*d['material'])),flush=True)
