from concept5 import *
from basic import *
from trimesh.collision import CollisionManager
def box(a,b):
 return tr.creation.box(b-a).apply_translation(.5*(a+b))
def meshes():
 for k,(v,f) in data.items():
  if v[:,2].min()>-496 or v[:,2].max()<-567:continue
  yield k,tr.Trimesh(v,f,process=False)
 for n,g,c,v,f in hardware:
  if g in ('ties','dc','mock','fanctl'): yield n,tr.Trimesh(v,f,process=False)
def manager(m):
 cm=CollisionManager()
 for n,o in m:cm.add_object(n,o)
 return cm
def sweep():
 for k in ['2780','2782','2783','dc_a','dc_b']:
  a,b=(obj(k)if k.isnumeric() else tr.load(k+'.stl')).bounds
  e=.7 if k.isnumeric() else 1.4
  yield k,box(a+np.array([e,e,-17]),np.array([b[0]-e,b[1]-e,a[2]-.01]))
s=manager(sweep());h=manager(meshes())
w=manager([])
for n,c,r,p in paths:
 m=tr.Trimesh(*rr.tube(p,r*.5),process=False);w.add_object(n,m)
 if n in edits:
  ok,parts,tt=h.in_collision_single(m,return_names=True,return_data=True)
  hits={}
  for t in tt:
   q=[a for a in t.names if a!='__external'][0]
   if q not in hits or hits[q].depth<t.depth:hits[q]=t
  if hits:print(n, ' '.join(f"{k}({','.join(str(int(round(v))) for v in t.point)})" for k,t in hits.items()))
  d,x=s.min_distance_single(m,return_name=True)
  if d<1. or n in ['LP','LN']:print('access',n,round(d,3),x)
ok,ij,dd=w.in_collision_internal(return_names=True,return_data=True)
rec={}
for q in dd:
 i,j=sorted(q.names)
 if i in edits or j in edits:
  if (i,j) not in rec or rec[(i,j)].depth<q.depth:rec[i,j]=q
for k,t in sorted(rec.items()):print(*k,','.join(str(int(round(v))) for v in t.point),round(t.depth,1))
