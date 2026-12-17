import sys
sys.path.append('../.working-pi-ties')
from make import *
from export import models
import trimesh as tr
ref=Path('../.working-fascia/build')
exec(Path('../.working-pi-ties/morecheck.py').read_text().split('from export import models')[1].replace('cq.Shape','q.Shape').replace('cq.Solid','q.Solid').replace("'new.brep'","'through.brep'").replace("'live.stl'","'through.stl'"))
for j in range(2):
 t=tr.load('../.working-pi-ties/demo%d.stl'%j);print('tie',j,cm.min_distance_single(t));assert not cm.in_collision_single(t)
for x in [-147,-86,86,147]:
 for z,r in [(-523,2.95),(-518,1.55)]:
  d=tr.creation.cylinder(radius=r,segment=[[x,0,-591],[x,0,z]],sections=80)
  print(x,z,'driver',int(cm.in_collision_single(d)),o.intersection(d).volume);assert abs(o.intersection(d).volume)<0.00001
print("frame drivers clear")
def rays(m):
 h=hlist();a=np.array([(sg*x,-90,z) for sg in [1,-1] for poly in h for x,z in [poly.mean(0)]])
 r,i,t=m.ray.intersects_location(a,np.tile([0,1,0],(len(a),1)))
 print(len(a),len(r),np.unique(i).size,len(a)-np.unique(i).size)
 if len(r)>0: print('depths',np.percentile([max(r[i==j,1])-min(r[i==j,1]) for j in np.unique(i)],[0,50,100]))
 return len(r)
assert rays(o)==0
m=tm.load('../.working-pi-ties/live.stl'); rays(m);print('euler',o.euler_number,m.euler_number)
