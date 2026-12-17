from shell import *
from scipy.spatial import cKDTree
import random
np.random.seed(42)
for k in sys.argv[1:]:
 g=read(home/('rough'+k));mm=mesh(g)
 a=mesh(read(home/('pass'+k)))
 q=a.sample(35000);q=q[(q[:,2]>22)&(q[:,2]<99)]
 D=cKDTree(mm.sample(350000)).query(q)[0]
 for h in [22,31,40,50,60,70,75,80,85,90,95]:
  sub=(q[:,2]>=h)&(q[:,2]<h+(5 if h>=70 else 10))
  i=np.argmin(np.where(sub,D,1.e3))
  print(h,D[i].round(3),q[i].round(2))
 for k in ['H2','H5','H8','H56','H26','C0','H4','H35','H34','H50']:
  ob=d[k]
  a1=tm.collision.CollisionManager();a1.add_object(k,ob)
  ms=mm.copy()
  if k in ['H5','H50']:ms.apply_scale([-1,1,1])
  val,data=a1.min_distance_single(ms,return_data=True)
  print(k,val,data.point(k).round(3))
