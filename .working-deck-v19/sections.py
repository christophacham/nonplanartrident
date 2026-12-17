from survey import *
from hardwarecheck import *
from shapely import LineString
for i in range(1,5):
 m=tr.load('baseline%d.stl'%i)
 for a,b in front+rear+[middle[1]]:
  if not (m.bounds[0,0]<a<m.bounds[1,0] and m.bounds[0,1]<b<m.bounds[1,1]):continue
  for axis in [0,1]:
   v=m.section([1-axis,axis,0],[a,b,-505])
   for p in v.discrete:
    u=p[:,1-axis]-[b,a][axis]
    if u.min()>7 or u.max()<-7:continue
    r=LineString(np.stack([u,-500-p[:,2]],axis=1)).simplify(.025)
    print(i,a,b,axis,' '.join(f'{x:.2f}/{y:.2f}' for x,y in r.coords if abs(x)<9)[:185])
