from mo75 import *
import json,ctypes as ct
from scipy.ndimage import distance_transform_edt
from scipy.spatial import cKDTree
from fit import cmap,CollisionManager
import nozzle74 as n
import sys
base=Path('../../.working-wire-motion')
gh=n.cq.Shape.importBrep
live=json.load(open('../../.working-full/paths.json'))
def existing():
 m=pickle.load(open('v76/C.pkl','rb'))[0]
 ob=fixed|air|fan|{'cover':m}
 for k in ('31_3','31_7'):
  g=gh('../../.working-cpap/'+k+'.brep');ob[k]=tm.Trimesh(*n.tess(g))
 for k,(v,f) in ref.items():
  if k.startswith('rail'):ob[k]=tm.Trimesh(v,f,process=False)
 return ob
def grid():
 obs=existing()
 mm=tm.util.concatenate([v for k,v in obs.items() if np.min(v.bounds[1]-[-13,-30,10])>=0 and np.min([46,78,164]-v.bounds[0])>=0])
 lo=np.array([-16,-32,9]);s=.53;size=np.ceil(([45,78,158]-lo)/s).astype(int)
 a=np.zeros(size,bool)
 for ax in range(3):
  ii=[k for k in range(3)if k!=ax]
  pts=np.indices(size[ii]).reshape(2,-1).T
  ps=np.zeros([len(pts),3]);ps[:,ii]=pts*s+lo[ii];ps[:,ax]=lo[ax]-150
  dirs=np.zeros_like(ps);dirs[:,ax]=1
  v=mm.ray.intersects_location(ps,dirs,multiple_hits=True)[0]
  c=np.rint((v-lo)/s).astype(int);c=c[((c>=0)&(c<size)).all(axis=1)]
  a[tuple(c.T)]=True;print('grid',ax,a.sum(),flush=True)
 d=distance_transform_edt(~a)*s
 for r in live:
  if not r['id'].startswith('H'):continue
  v=np.array(r['points'])-n.datum
  for p in v:
   c=np.rint((p-lo)/s).astype(int)
   if (c<0).any()or(c>=size).any():continue
   sub=tuple(slice(max(0,u-5),u+6)for u in c)
   ind=np.indices(d[sub].shape).reshape(3,-1).T+np.maximum(c-5,0)
   d[sub]=np.minimum(d[sub],(np.linalg.norm(ind*s+lo-p,axis=1)-r['diameter']*.5).reshape(d[sub].shape))
 np.savez('v76/space',lo=lo,s=s,d=d.astype('f4'))
def plan():
 a=np.load('v76/space.npz');lo=a['lo'];s=a['s'];d=a['d'];size=np.array(d.shape,np.int32);path=np.zeros(4096,np.int32)
 func=ct.CDLL(str(base/'libsearch.so')).astar
 def point(x):return np.rint((np.array(x)-lo)/s).astype(np.int32)
 def search(p0,p1,wall):
  start=point(p0);goal=point(p1)
  for v in start,goal:
   if d[tuple(v)]<wall:
    offsets=np.indices([13]*3).reshape(3,-1).T-6
    dd=d[tuple((offsets+v).T)]
    valid=np.where(dd>=wall)[0]
    if not len(valid):print('buried',v*s+lo);return
    v[:]+=offsets[valid[np.argmin(np.linalg.norm(offsets[valid],axis=1))]]
  nn=func(*[ct.c_void_p(t.ctypes.data)for t in [d,size,start,goal,path]],ct.c_float(wall))
  if not nn:print('unreachable',p0,p1);return
  p=np.array(np.unravel_index(path[:nn],d.shape)).T[::-1]*s+lo
  def rdp(q):
   if len(q)<4:return [q[0],q[-1]]
   err=np.linalg.norm(np.cross(q-q[0],q[-1]-q[0]),axis=1)/np.linalg.norm(q[-1]-q[0]);i=err.argmax()
   if err[i]<.9:return [q[0],q[-1]]
   return rdp(q[:i+1])[:-1]+rdp(q[i:])
  print(wall,np.array(rdp(p)).round(2));np.save('v76/path'+str(wall),p)
 for a in [1.36,1.15,.97,.8]:
  search([8.9,-24.32,20],[4.6,59.45,141.5],a)
if __name__=='__main__':
 if 'grid'in sys.argv:grid()
 plan()
