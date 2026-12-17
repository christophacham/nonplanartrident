from quick import *
from full import *
from assemble import selected
import pickle
from scene import audit
create();cm=cmq()
print('crossings',cm.in_collision_internal(return_names=True)[1],flush=True)
for (k,s,c,g),o in selected():
 if k[:5] in ['HX429','HX280','HX236','HX224','HX135']:continue
 h=cm.in_collision_single(fast(s),return_names=True)[1]
 if h:print('tie',k,h,flush=True)
audit(str(d/'realcrit'))
p=pickle.load(open('../.working-wire-motion/actual.pkl','rb'))
stock={k:tr.Trimesh(v,f,process=False)for k,(v,f) in p.items()}
for k in ['K02','K03','K04','K05','M0A1','M0A2','M0B1','M0B2','M1A1','M1A2','M1B1','M1B2']:
 a=tube(R[k]);lo,hi=a.bounds
 m=tr.collision.CollisionManager();m.add_object('wire',a)
 for n,t in stock.items():
  if np.any(t.bounds[0]>hi+.05)or np.any(t.bounds[1]<lo-.05)or t.bounds[1,2]<-493:continue
  tri=t.triangles
  h=tri[(tri.min(1)<hi+.15).all(1)&(tri.max(1)>lo-.15).all(1)]
  if not len(h):continue
  q=tr.Trimesh(h.reshape(-1,3),np.arange(len(h)*3).reshape(-1,3),process=False)
  if m.in_collision_single(q):print('upper',k,n[:20],flush=True)
print("done")
