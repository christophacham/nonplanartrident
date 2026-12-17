from pmodel import *
from bounds import load
import imx,trimesh as tm
from trimesh.collision import CollisionManager
cm=CollisionManager()
for i,n,c,b,m in load('.working-dd15/hw/10'):
 if i in [100,668,273,47,489]:
  cm.add_object({100:'Motor',668:'Rear panel',273:'Crossrail',47:'Drive support',489:'Z rail'}[i],m)
H=pickle.load(open('phead-select.pkl','rb'))
for i,n,v,f,c in H:
 if i in (0,1):
  q=tm.Trimesh(v,f[v[f,2].min(1)<-155],process=False);q.remove_unreferenced_vertices();cm.add_object('CPAP' if i==0 else 'Wire',q)
comps=[(name,tm.Trimesh(*tess(g))) for name,g,c in imx.camera() if 'stub'not in name]
comps.append(('Pigtail',tm.Trimesh(*tess(cylinder(2.1,95.1,25)))))
for x,y,z,a,b in [(-107,351,-200,24,1.6),(-123,312,-200,24,1.6),(-148,318,-201,40,2),(-141,319,-200,37,2)]:
 Q=orient(a,b)
 T=np.eye(4);T[:3,:3]=Q;T[:3,3]=[x,y,z]
 print([x,y,z,a,b],flush=True)
 res={}
 for k,m in comps:
  ok,ns=cm.in_collision_single(m,T,return_names=True)
  for n in ns:res.setdefault(n,[]).append(k)
 print(res,flush=True)
