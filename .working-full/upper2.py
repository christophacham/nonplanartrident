from quick import *
from routes import *
from scene import audit
from assemble import selected
import pickle
fromRun(sys.argv[1]);cm=cmq();print('crossings',cm.in_collision_internal(return_names=True)[1],flush=True)
data=pickle.load(open('../.working-wire-motion/actual.pkl','rb'))
stock={k:tr.Trimesh(v,f,process=False)for k,(v,f) in data.items()}
for k in active:
 a=tube(R[k]);lo,hi=a.bounds
 m=tr.collision.CollisionManager();m.add_object('wire',a)
 for n,t in stock.items():
  if np.any(t.bounds[0]>hi+.05)or np.any(t.bounds[1]<lo-.05)or t.bounds[1,2]<-493:continue
  tri=t.triangles
  h=tri[(tri.min(1)<hi+.15).all(1)&(tri.max(1)>lo-.15).all(1)]
  if not len(h):continue
  q=tr.Trimesh(h.reshape(-1,3),np.arange(len(h)*3).reshape(-1,3),process=False)
  if m.in_collision_single(q):print('upper',k,n[:20],flush=True)
