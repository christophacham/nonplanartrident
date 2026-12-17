from build import *
import trimesh as tm
from OCP.BRepMesh import BRepMesh_IncrementalMesh
def mesh(g):
 BRepMesh_IncrementalMesh(g.wrapped,.05,False,.18,True)
 v,t=g.tessellate(.35,.21)
 return tm.Trimesh(np.array([list(p.toTuple())for p in v]),np.array(t),process=False)
def cm(group):
 c=tm.collision.CollisionManager()
 for k,n,g,_ in group:
  c.add_object(k,mesh(g))
 return c
def test():
 m=list(moving())
 # Cad clearance: sample level travel of new bracket and R2 carriages relative to fixed cover
 x=cm(housing); moving_kit=[t for t in m if t[0] in ('sad','bolt0','tube0','bolt1','tube1','h183','h28','s37','s38','s36')]
 y=cm(moving_kit)
 gaps=[]
 for z in np.arange(-175,10.1,.5):
  T=np.eye(4);T[2,3]=z
  for k,*_ in moving_kit:y.set_transform(k,T)
  gap,pair=x.min_distance_other(y,return_names=True)
  gaps.append((gap,z,pair))
 print('Housing gap',min(gaps),max(gaps))
 a=tm.load('revised/R2 chainless saddle.stl')
 print('STL',a.is_volume,a.body_count,a.extents,a.volume)
 for g in ['20A Stock R2 bed','20F Shared cable housing']:
  o=cq.importers.importStep('revised/'+g+'.step').val()
  print(g,len(o.Solids()),[i for i,u in enumerate(o.Solids())if not u.isValid()])
if __name__=='__main__':test()
