import trimesh as t,numpy as np,glob
from shapely import LineString
for file in ['directCAD4.stl','directCAD3.stl','directCAD2.stl']+glob.glob('liveV*rear corner*stl'):
 m=t.load(file);b=m.bounds; side=file.startswith(('directCAD3','directCAD2'))
 front=-1 if side and b[0,0]<-200 else 1
 if file.startswith('liveV_L'):continue
 axis=int(not side)
 for off in [.2,2.,6.,10.,15.,18.8]:
  plane=np.eye(3)[axis]
  pos=b[1 if front==1 else 0,axis]-front*off
  sect=m.section(plane_normal=plane,plane_origin=plane*pos)
  if not sect:continue
  print(file[:10],round(pos,2))
  for a in sect.discrete:
   v=a[:,1-axis]
   if side: v=v-400
   if v.max()<-63: continue
   coords=LineString(np.c_[v,a[:,2]]).simplify(.45).coords
   pts=[(round(x,2),round(z,1))for x,z in coords if x>-60.0]
   if len(pts)>0:print(pts[:23])
