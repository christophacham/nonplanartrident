from build import *
from itertools import combinations
import pickle,trimesh as tm,os
def bounds(g):
 b=g.BoundingBox()
 return np.array([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
def gap(a,b):
 return norm(np.maximum(0,np.maximum(a[:3]-b[3:],b[:3]-a[3:])))
def mesh(g,tol=.02):
 v,f=g.tessellate(tol,.1);return tm.Trimesh(np.array([v0.toTuple()for v0 in v]),np.array(f))
def load():
 return {key:cq.Shape.importBrep(str(root/(key+'.brep'))) for key in keys}
if __name__=='__main__':
 Gs=load()
 for k,g in Gs.items():
  print(k,bounds(g).round(2),flush=True)
 ref={}
 for k,g in Gs.items():
  m=mesh(g);ref[k]=(m.vertices,m.faces)
 pickle.dump(ref,open('mr.pkl','wb'))
 obs={}
 for key in ['10','41','printstudy/feed/line']:
  for i,n,c,b,m in pickle.load(open('../.working-dd15/hw/'+key+'.pkl','rb')):
   if b[5]>-160:obs[key+'_'+str(i)]=m
 for n,(v,f) in pickle.load(open('../.working-wire-motion/newhead.pkl','rb')).items():
  if v[:,2].max()>70:obs[n]=tm.Trimesh(v+O,f,process=False)
 for k,(v,f) in ref.items():
  manager=tm.collision.CollisionManager();manager.add_object(k,tm.Trimesh(v,f,process=False))
  for n,m in obs.items():
   if gap(np.r_[v.min(0),v.max(0)],m.bounds.ravel())>6:continue
   gd=manager.min_distance_single(m)
   if gd<5:print('ext',k,n,round(gd,4),flush=True)
 a=tm.collision.CollisionManager();a.add_object('filament',tm.Trimesh(*ref['material']))
 print('internal tube gap',a.min_distance_single(tm.Trimesh(*ref['ptfe'])),flush=True)
