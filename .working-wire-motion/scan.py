import trimesh as tr,numpy as np,pickle,os
from pathlib import Path
p=Path(__file__).parent
source='actual' if (p/'actual.pkl').exists() else 'basic'
print('using',source)
obs={k:tr.Trimesh(v,f,process=False) for k,(v,f) in pickle.load(open(p/(source+'.pkl'),'rb')).items()}
items=list(obs); allbox=np.array([o.bounds for o in obs.values()])
def near(p,tol):
 a=np.min(p,axis=0)-tol;b=np.max(p,axis=0)+tol
 return [items[i] for i in np.where((allbox[:,0,:]<b).all(axis=1)&(allbox[:,1,:]>a).all(axis=1))[0]]
def polyline(points,bend=6):
 p=np.asarray(points,float)
 out=[p[0]]
 for a,b,c in zip(p,p[1:],p[2:]):
  u=a-b;v=c-b;du=np.linalg.norm(u);dv=np.linalg.norm(v)
  u=u/du;v=v/dv
  if (u@v)<-.99999:out.append(b);continue
  t=np.arccos(np.clip(u@v,-1,1));m=np.tan(t/2)
  dist=min(du*.43,dv*.43,bend/m)
  r=dist*m;center=b+(u+v)/np.linalg.norm(u+v)*r/np.sin(t/2)
  h=(b+u*dist-center)/r;g=-u
  for angle in np.linspace(0,np.pi-t,max(4,int((np.pi-t)/.1))):
   out.append(center+r*(np.cos(angle)*h+np.sin(angle)*g))
 out.append(p[-1])
 return np.asarray(out)
def cable(points,diameter,bend=6):
 p=polyline(points,bend)
 ts=[]
 for u,v in zip(p,p[1:]):
  if np.linalg.norm(v-u)>.01:ts.append(tr.creation.cylinder(radius=diameter/2,segment=[u,v],sections=16))
 return tr.util.concatenate(ts)
def distances(points,d=6,bend=6,tol=.45,ex=(),display=True,extras={}):
 m=cable(points,d,bend)
 mgr=tr.collision.CollisionManager();mgr.add_object('cable',m)
 results=[]
 for k in near(points,d/2+tol)+list(extras):
  if k in ex:continue
  n=extras.get(k) if k in extras else obs[k]
  if len(n.faces)>1000:
   crop=np.any([((n.triangles.min(axis=1)<np.maximum(a,b)+d/2+tol).all(axis=1)&(n.triangles.max(axis=1)>np.minimum(a,b)-d/2-tol).all(axis=1))for a,b in zip(points,points[1:])],axis=0)
   if not crop.any():continue
   v=n.triangles[crop].reshape(-1,3)
   n=tr.Trimesh(v,np.arange(len(v)).reshape(-1,3),process=False)
  hit,data=mgr.in_collision_single(n,return_data=True)
  if hit:
   center=np.array([t.point for t in data])
   results.append((0,k,center.min(0).round(2),center.max(0).round(2)))
  else:
   gap,info=mgr.min_distance_single(n,return_data=True)
   if gap<tol:results.append((round(gap,3),k,info.point('cable').round(2)))
 if display:
  for x in results:print(*x)
 return results
if __name__=='__main__':
 for x,y,d in [(-369.5,374,4.2),(-375.2,373,3.2),(-13.5,376.5,4.2),(-17,372,6),(-21,376.5,3.2)]:
  print(x,y);distances([[x,y,-483],[x,y,-536]],d,tol=1.2)
