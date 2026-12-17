from readbay import *
from shapely import LineString
import trimesh as tr
for idx in [2,3]:
 o=get(51).Solids()[idx];o.exportStl('srcSide'+str(idx)+'.stl',tolerance=.018,angularTolerance=.115,relative=False)
 m=tr.load(f'srcSide{idx}.stl')
 print(idx,m.bounds,m.is_volume)
 if idx==2:continue
 for y in [132.875,138.25,145,157.875,169,173,180]:
  q=m.section(plane_origin=[0,y,0],plane_normal=[0,1,0])
  for p in q.discrete:
   print(y,' '.join(f'{x+10:.2f},{z+520:.1f}' for x,z in LineString(p[:,[0,2]]).simplify(.16).coords))
