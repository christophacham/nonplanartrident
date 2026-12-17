from check import tube,filtered
import sys,json,numpy as np,pickle,trimesh as tr
sys.path.insert(0,'../.working-loom')
from harness import R,T,add,tie,pairs
from fans import fans
fans(add,tie)
current=list(R.keys())
for n in json.load(open('../.working-loom/view.json')):
 if n['id'] not in current:R[n['id']]={**n,'points':np.array(n['points'])}
print('bends',[(k,round(R[k]['radius'],2),round(R[k]['length'],2)) for k in current])
print('pairs',[(a,b,c,d)for a,b,c,d in pairs(.20) if a in current or b in current],flush=True)
for k,p,axis,r,kw in T:
 for n,o in R.items():
  if n in current:continue
  pts=o['points']
  for a,b in zip(pts,pts[1:]):
   if np.linalg.norm(np.minimum(np.maximum(p,np.minimum(a,b)),np.maximum(a,b))-p)>r+o['diameter']/2+1:continue
   d=np.linalg.norm(p-a-max(0,min(1,(p-a)@(b-a)/(1e-10+np.sum((b-a)**2))))*(b-a))
   if d<=r+o['diameter']/2+.2:print('TIE-TOWIRE',k,n,round(d-r-o['diameter']/2,2))
if len(sys.argv)<2:quit()
from trimesh.collision import CollisionManager
pool={n:tr.Trimesh(v,f,process=False) for n,(v,f) in pickle.load(open('../.working-loom/obs.pkl','rb')).items()}
wires={k:tube(R[k]['points'],.75) for k in current}
for k,v in wires.items():
 print(k,flush=True);filtered(v,pool,1.2)
for k,p,axis,r,kw in T:
 v=tr.creation.cylinder(radius=r,segment=np.array([p,p])+np.array([-1.8,1.8])[:,None]*axis)
 print(k,flush=True);filtered(v,pool,1.2)
