from clips import *
base=folder
import sys,pickle
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
sys.path.insert(0,str(base.parent/'.working-dock'))
import screen as S
def loops(n):
 a=np.load(n+'.npz')['ctrl'];m=a.shape[1]
 return BSpline(np.r_[np.zeros(3),np.arange(m-2),np.full(3,m-3)],a,3,axis=1)(np.linspace(0,m-3,590))
def tools():
 for n,r in [('motion496',9.5),('bundled',3.)]:
  p=loops(n)
  yield n,r,cKDTree(p.reshape(-1,3))
def gen():
 q=complete()
 ms=[]
 for i,(n,g,c) in enumerate(q):
  m=mesh(g)
  if len(m.faces)>46000:print(i,n,len(m.faces),flush=True)
  ms.append(m)
 pickle.dump(ms,open(base/'ms.pkl','wb'))
 return ms
if __name__=='__main__':
 obs={}
 for k in [10,20,40,41,50,51,52,56]:
  for i,n,c,b,m in S.hw(k):
   if b[0]>-320 or b[4]<-15 or b[2]>-19:continue
   if k==10 and (157<=i<=271 or 287<=i<=292 or 334<=i<=346 or i==668):continue
   obs[str(k)+'/'+str(i)]=m
 fix=S.cm(obs);ms=gen();q=complete()
 ref=list(tools())
 for j,(m,(label,g,c)) in enumerate(zip(ms,q)):
  if j not in (0,1,17,18) and j<19:continue
  d,key=fix.min_distance_single(m,return_name=True)
  print(j,label,'frame',round(d,3),key,(fix.in_collision_single(m,return_names=True)[1] if d<.001 else ''),flush=True)
  for nm,r,tree in ref:
   # Closest points of the previously computed CPAP and cable centerlines to the dock and cable
   b=m.bounds[0]-16;t=m.bounds[1]+16
   p=tree.data[((tree.data>b)&(tree.data<t)).all(axis=1)]
   if not len(p):continue
   if len(p)>3000:p=p[::3]
   # use the nearest sampled path points w.r.t the part surfaces
   from trimesh.proximity import closest_point
   data=[]
   for i in range(0,len(p),80):
    pp=p[i:i+80]
    u,dd,idx=closest_point(m,pp);z=dd.argmin();data.append((dd[z]-r,*pp[z]))
   print('  ',nm, np.array(min(data)).round(3),flush=True)
