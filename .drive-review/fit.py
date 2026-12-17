from comparison import *
import trimesh as tm
from scipy.spatial import KDTree
def toMesh(g):
 q,j=g.tessellate(.008,.12);return tm.Trimesh(np.array([v.toTuple() for v in q]),j)
def test():
 vv=Group()
 for j in [3,18,19]:
  comp=source('sherpa',j).translate((-4.3,0,-6)).rotate((0,0,0),(1,0,0),-90).translate((0,0,87))
  print(j,bounds(comp),flush=True);q=toMesh(comp)
  ct=tm.collision.CollisionManager()
  for i in [43,44,34,41,42,46,32,29,30,31,45,116,117,118,119,120]:
   name,solid,col=C[i];ct.add_object(name,toMesh(solid))
  print('mesh overlaps',ct.in_collision_single(q,return_names=True),flush=True)
  if j in (3,18):
   print('radial reach about strand',np.min(np.linalg.norm(q.vertices[:,:2],axis=1)),flush=True)
   prec=cq.Solid.makeCylinder(.875,22,(0,0,76),(0,0,1))
   print('strand common vol',comp.intersect(prec).Volume(),flush=True)
if __name__=='__main__':test()
