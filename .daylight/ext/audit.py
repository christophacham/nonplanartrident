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
if __name__=='__main__':
 import csv
 with open(out/'80 From-to.csv','w')as ff,open(out/'80 Channels.csv','w')as fc:
  fw=csv.writer(ff);fw.writerow('Wire ID,From Ref,From Pin,To Ref,To Pin,Diameter,Color'.split(','))
  cw=csv.writer(fc);cw.writerow('Class,ID,Label,OD,Color,Index,X,Y,Z,Radius,Y2,Z2'.split(','))
  for k,p in routes().items():
   idx=int(k[2])-1;s=k[-1];col='#ED292C' if s=='P' else '#242227';fw.writerow([k,['DRB','DRA','DFL'][idx],s,['FAN3','DFR','DLF'][idx],s,1.2,col])
   for j,(pt,rad) in enumerate(zip(p,rnd(p))):cw.writerow(['Daylight',k,'D'+str(idx+1),1.2,col,j,*pt,rad,0,0])
   q=curve(p);print(k,np.linalg.norm(np.diff(q,axis=0),axis=1).sum(),min(rnd(p)[1:-1]))
   for b in [a,sc]:
    near=CollisionManager()
    for name,obj in b._objs.items():
     if 'Daylight' in name:continue
     near._manager.registerObject(obj['obj']);near._objs[name]=obj
    near._manager.setup()
    res=[(near.min_distance_single(tm.creation.icosphere(subdivisions=1,radius=.6).apply_translation(x),return_name=True),x)for x in q[::10]]
    print(min(res,key=lambda y:y[0][0]))
