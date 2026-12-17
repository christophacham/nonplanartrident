from pathlib import Path
import numpy as np,trimesh as tm
from layout import *
from shapely.geometry import Polygon,Point
from shapely import make_valid
import sys
for tag in sys.argv[1:]:
 for k in [0,2]:
  m=tm.load(f'{tag}{k}.stl'); r=k==2
  print(tag,k,m.volume,m.is_volume,m.is_watertight,'shells',m.body_count)
  x,y=nut(r);phi=0 if r else -ANG
  pts=[Point(x+8.1315*cos(phi+i*pi/2),y+8.1315*sin(phi+i*pi/2)) for i in range(4)]
  for z in [-28.8,-26.2]:
   loops=m.section(plane_normal=[0,0,1],plane_origin=[0,0,z]).discrete
   faces=[make_valid(Polygon(v[:,:2])) for v in loops]
   wall=[]
   for p in pts:
    others=[f for f in faces if f.area>1 and not f.contains(p) and not f.contains(Point(x,y))]
    wall.append(round(min([f.distance(p)for f in others],default=25)-2.50,3))
   print('  insert to added cell gap minus 2.5',z,wall)
