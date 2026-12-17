import numpy as np,pickle,trimesh as tm
from trimesh.collision import CollisionManager
v,f=pickle.load(open('../.feed43/motion/corner/render.pkl','rb'))['head']
v=v[:,:3];f=f[v[f,2].min(1)<-182];m=tm.Trimesh(v,f,process=False);m.remove_unreferenced_vertices()
rec=pickle.load(open('zem.pkl','rb'))
for k,xs in [('E',range(0,12)),('F',range(239,251))]:
 cm=CollisionManager()
 for name,v,f,c in rec:
  if name[0]==k:cm.add_object(name,tm.Trimesh(v,f,process=False))
 z=[]
 for x in xs:
  for y in range(0,22):
   T=np.eye(4);T[:2,3]=[x-125,y-122.451]
   d,n=cm.min_distance_single(m,T,return_name=True)
   z.append((d,n,x,y))
 print(k,min(z),flush=True)
