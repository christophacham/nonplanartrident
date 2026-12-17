from flushside import *
from pathlib import Path
for n,side in [(2,'left'),(3,'right')]:
 m=tr.load(Path.home()/('Downloads/R2 flush '+side+' side.stl'))
 print(n, m.bounds,m.is_volume,m.volume, len(m.faces))
 print('defects',sum(~m.nondegenerate_faces()),sum(~m.unique_faces()))
 m=cleanmesh(m)
 print(n,'after',m.is_volume,m.volume, len(m.faces),len(m.split(only_watertight=False)))
 name='sideLive'+str(n)
 m.export(name+'.stl')
 s=tr.load(name+'.stl')
 print('readback',s.is_volume,s.volume)
 x=m.bounds[int(n==2),0]; sx=1 if n==2 else -1
 l=m.vertices[abs(m.vertices[:,0]-x)<.0001]
 print('limit',x,'n',len(l),'surface area',m.area_faces[np.max(np.abs(m.triangles[:,:,0]-x),axis=1)<.0002].sum())
 from shapely import polygons,union_all,Point
 surface=union_all(polygons(m.triangles[np.max(abs(m.triangles[:,:,0]-x),axis=1)<.0002,:,1:]))
 print('plane',surface.geom_type,round(surface.area,3))
 for y in np.array([132.5,182.5,207.5,257.5])+(.375 if n==3 else 0):
  for z in [-526.9218,-576.9218]:
   f=Point(y,z)
   print('pad',y,z,round(surface.intersection(f.buffer(4.92,quad_segs=50)).area,2),round(surface.distance(f),3))
