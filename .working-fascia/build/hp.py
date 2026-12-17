from flushside import *
from shapely import LineString
a=tr.load('sideLive2.stl')
for k in [0.1,4,5,7.3,8,13,17,19.4]:
 s=a.section(plane_normal=(1,0,0),plane_origin=(-380-k,0,0))
 print('d',k)
 for l in s.discrete:
  ys=l[:,1]
  if min(ys)<141 and max(ys)>116 and min(ys)>25:
   print(' '.join(f'{y:.1f},{z+520:.1f}' for y,z in LineString(l[:,1:]).simplify(.28).coords if 102<y<153)[:230])
