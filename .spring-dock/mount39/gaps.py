import numpy as np,pickle,trimesh as tm,cadquery as cq,zipfile,io
from pathlib import Path
here=Path(__file__).resolve().parent
q=cq.importers.importStep(str(next(here.glob('*.step')))).val()
a,b=q.tessellate(.02,.1)
d=tm.Trimesh(np.array([v.toTuple()for v in a]),np.asarray(b))
cm=tm.collision.CollisionManager()
cm.add_object('Dock',d)
def compare(obs,title):
 ds=[]
 for i,(n,(v,f)) in enumerate(obs.items()):
  lo,hi=v.min(0),v.max(0)
  est=np.linalg.norm(np.maximum(0,np.maximum(lo-d.bounds[1],d.bounds[0]-hi)))
  ds.append((est,n,v,f))
 result=(1e7,'')
 for est,n,v,f in sorted(ds,key=lambda v:v[0]):
  if est>result[0]:break
  m=tm.Trimesh(v,f,process=False)
  result=min(result,(cm.min_distance_single(m),n))
 print(title,len(ds),result,flush=True)
 print('nearest bounding pair',[(round(i[0],1),i[1][:36])for i in sorted(ds,key=lambda v:v[0])[:2]])
with open(here.parent.parent/'.working-wire-motion/newhead.pkl','rb')as h:items=pickle.load(h)
compare({n:(v+[-195.004,153.251,-204.809],f)for n,(v,f) in items.items()},'Centered head')
with open(here.parent.parent/'.working-wire-motion/actual.pkl','rb') as h:items=pickle.load(h)
print('parts',list(items.keys())[:6],len(items))
route={k:m for k,m in items.items() if k.startswith('cpap')}
if route:compare(route,'CPAP')
path=Path.home()/'Downloads'/'Trident R2 - Routed harness 62.zip'
if path.exists():
 with zipfile.ZipFile(path) as z:
  wires={k:tm.load(io.BytesIO(z.read(k)),file_type='stl',process=False)for k in z.namelist()if k.lower().endswith('.stl')}
 compare({n:(m.vertices,m.faces) for n,m in wires.items()},'Harness 62')
