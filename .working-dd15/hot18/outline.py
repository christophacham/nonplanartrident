import trimesh as tm, numpy as np
for k in ['Rmount','Dmount','Cmount']:
 m=tm.load(k+'.stl')
 for z in [1.9,m.bounds[1,2]-2]:
  import shapely as sp
  lines=tm.intersections.mesh_plane(m,[0,0,1],[0,0,z])[:,:,:2]
  l=sp.line_merge(sp.set_precision(sp.MultiLineString(lines.tolist()),.0001))
  print(k,z)
  for g in sp.get_parts(l):
   x,y,X,Y=g.bounds
   if abs(x)<15 and abs(y)<16 and X-x>1.0:print(np.round([(x+X)/2,(y+Y)/2,X-x,Y-y],3))
