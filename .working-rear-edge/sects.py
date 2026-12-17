import trimesh as t,numpy as np,glob
from shapely import LineString
for file in ['directCAD4.stl','directCAD3.stl','liveV_Right rear corner - half hex.stl']:
 m=t.load(file)
 print(file)
 for h in [-526,-532,-545,-556,-566,-577]:
  p=m.section(plane_origin=[0,0,h],plane_normal=[0,0,1]);print(h,end=' ')
  for l in p.discrete:
   if file.startswith('directCAD3'):
    x,y=l[:,1]-388.875,l[:,0]+390
   else:x,y=l[:,0],l[:,1]
   pts=[(round(u,1),round(v,1))for u,v in LineString(np.c_[x,y]).simplify(.26).coords if -55<u<1 and v>366]
   if pts:print(pts[:17],end=' ')
  print()
