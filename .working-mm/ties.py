from lay import *
exec('def drawn('+Path('../.working-seated/loops.py').read_text().split('def drawn(')[1].split('def natural')[0])
from scipy.spatial import cKDTree
import trimesh as tm
def readback():
 for k,a in json.load(open('bay.json')).items():
  a=np.array(a);R[k].update(path=a,points=rounded(a,6)[1])
def near(i):
 x,y=C[i]
 for k,r in R.items():
  pts=sample(r['points'],.24)
  q=pts[abs(pts[:,0]-x)+abs(pts[:,1]-y)<11]
  if not len(q):continue
  print(i,k,q[::max(1,len(q)//3)].round(2))
def cmwires():
 cm=tm.collision.CollisionManager()
 g={}
 for k,w in R.items():
  a=sample(w['points'],.3)
  for i in [471,492]:
   if np.linalg.norm(a[:,:2]-C[i],axis=1).min()>15:continue
   r=w['diameter']/2
   v,f=mk(w['points'],r);t=tm.Trimesh(v,f,process=False)
   cm.add_object(k,t);g[k]=t
 return cm
def checks():
 cm=cmwires()
 for i in [471,492]:
  for h in [10.75,11.25,11.8,12.1,12.7,13.5,14.57,15.4,16.45,17.65,18.6]:
   g=drawn(i,h)
   v,f=g.tessellate(.03,.2);m=tm.Trimesh([a.toTuple() for a in v],f,process=False)
   ok,nm=cm.in_collision_single(m,return_names=True)
   print(i,h,sorted(nm)if ok else round(cm.min_distance_single(m),3))
def mk(p,r):
 n={'np':np}
 exec('def tube('+Path('../.working-bay-review/render.py').read_text().split('def tube(')[1].split('for k,c,r,p in paths:')[0],n)
 return n['tube'](p,r)
if __name__=='__main__':
 readback();near(492);near(471);checks()
