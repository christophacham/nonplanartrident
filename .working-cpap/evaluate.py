from reach2 import *
from frame import fixed,base,origin,mesh,read,tm,getParts,out
from scipy.spatial.transform import Rotation
import csv
def normal(x):
 return x/np.linalg.norm(x,axis=-1,keepdims=True).clip(1e-11)
def tube(path,r=9.5):
 t=normal(np.gradient(path,axis=0));a=np.linspace(0,2*np.pi,16,endpoint=False);n=len(a)
 ref=normal(np.cross(t,np.array([1.,.173,.2])))
 # transport a perpendicular axis to avoid crossed facets
 for k in range(1,len(t)):
  v=ref[k-1];d=t[k]
  r0=v-(v@d)*d;ref[k]=r0/np.linalg.norm(r0)
 w=np.cross(t,ref)
 v=path[:,None,:]+r*(np.cos(a)[None,:,None]*ref[:,None,:]+np.sin(a)[None,:,None]*w[:,None,:])
 ind=np.arange(len(path)*n).reshape(-1,n)[:-1];adj=np.roll(ind,-1,axis=1)
 face=np.vstack((np.stack([ind,adj,ind+n],-1).reshape(-1,3),np.stack([adj,adj+n,ind+n],-1).reshape(-1,3)))
 return tm.Trimesh(v.reshape(-1,3),face,process=False)
def managers():
 a=tm.collision.CollisionManager();b=tm.collision.CollisionManager();c=tm.collision.CollisionManager()
 for k,m in fixed().items():
  if m.bounds[1,2]<-168 or k in ('41/20','10/361','10/362'):continue
  j=int(k[3:]) if k.startswith('10/') else -1
  if 261<=j<=268:continue
  (b if 157<=j<=271 or 287<=j<=292 or 334<=j<=346 else a).add_object(k,m)
 for k,m in base().items():
  if m.bounds[1,2]>48:c.add_object(k,m.copy().apply_translation(origin))
 for k,(g,col,l) in getParts('35','36','37').items():
  m=mesh(g)
  if m.bounds[1,2]>48:c.add_object(k,m.apply_translation(origin))
 return a,b,c
def hits(path,xy,mgr,r=9.5):
 a,b,c=mgr
 q=tube(path,r)
 out=[]
 for i,cm in enumerate(mgr):
  M=tm.transformations.translation_matrix([[0,0,0],[0,-xy[1],0],[-xy[0],-xy[1],0]][i])
  out.extend(cm.in_collision_single(q,M,return_names=True)[1])
 return '; '.join(sorted(out))
def test(fn):
 m=managers()
 a=np.load(fn+'.npz')
 records=[]
 for xy,ctrl,st in zip(a['xy'],a['ctrl'],a['stat']):
  p=fine@ctrl
  hit=hits(p[::3],xy,m)
  if hit:print('hit',xy,hit,flush=True)
  records.append(list((xy+[125,122.451]).round(2))+list(xy.round(4))+list(st.round(3))+[hit])
 print(fn,'poses',len(records),'conflicts',sum(1 for r in records if r[-1]),flush=True)
 with open(fn+'.csv','w') as f:
  w=csv.writer(f);w.writerow(['Nominal bed X','Nominal bed Y','Delta X','Delta Y','Loop length','Minimum bend radius','Gap to top rail','Gap to lid plane','Gap to left wall','Gap to rear wall','Contact']);w.writerows(records)
if __name__=='__main__':test(sys.argv[1])
