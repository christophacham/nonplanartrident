from fit import *
import cadquery as cq,pickle,trimesh as tm
from scipy.spatial import cKDTree
from trimesh.collision import CollisionManager
from itertools import combinations
m=cq.Assembly.load(str(out/'80 Daylight installed.step'))
a=CollisionManager();sc=CollisionManager()
v,f=pickle.load(open('../.feed43/motion/corner/render.pkl','rb'))['fixed']
for k,b,t,c in pickle.load(open('../.vision/imx.pkl','rb')):sc.add_object(k,tm.Trimesh(b,t,process=False))
# exclude intentional rail mounting contacts only at underside of rail
q=v[f,2].min(1)<-40.01
sc.add_object('frame',tm.Trimesh(v[:,:3],f[q],process=False))
for g,name,loc,col in m:
 s=g.moved(loc);p,t=s.tessellate(.02,.2);p=np.array([x.toTuple() for x in p]);k=name.split('/')[-1];part=tm.Trimesh(p,t,process=False)
 if 'D1' not in k:print(k,sc.min_distance_single(part,return_name=True))
 a.add_object(k,part)
print('parts',len(a._objs))
def rnd(p):
 r=[0]
 for j in range(1,len(p)-1):
  u=p[j-1]-p[j];v=p[j+1]-p[j];lu=np.linalg.norm(u);lv=np.linalg.norm(v);u/=lu;v/=lv;h=np.arccos(np.clip(u@v,-1,1))/2
  r.append(round(min(8.,min(lu,lv)*.43*np.tan(h)),3))
 return r+[0]
def curve(p):
 q=[p[0]]
 for j,r in enumerate(rnd(p)[1:-1],1):
  u=p[j-1]-p[j];v=p[j+1]-p[j];u/=np.linalg.norm(u);v/=np.linalg.norm(v);h=np.arccos(u@v)/2
  c=p[j]+(u+v)/np.linalg.norm(u+v)*r/np.sin(h)
  start=p[j]+u*r/np.tan(h);end=p[j]+v*r/np.tan(h)
  for t in np.linspace(0,1,32):
   b=(start-c)*(1-t)+(end-c)*t;q.append(c+r*b/np.linalg.norm(b))
 q.append(p[-1]);return np.vstack([np.linspace(x,y,max(2,int(np.linalg.norm(x-y)*5)))for x,y in zip(q,q[1:])])
