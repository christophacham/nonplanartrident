from concepts import *
for n in 'ABC':
 v=man(tm.load('concept'+n+'.stl'))
 print(n,v.status())
 for i in [2,6]:
  b=man(tm.load(f'g{i}.stl'))
  print('screw',i,round((v^b).volume(),6))
 for i in [1,-1]:
  path=md.Manifold.cylinder(11.311,2.750,2.75,160).rotate((-90,0,0)).translate((16.135*i,-32,19.445))
  print('axis gap',i,v.min_gap(path,1.),(path^v).volume())
 m=tm.load('concept'+n+'.stl')
 sect=tm.intersections.mesh_plane(m,[0,1,0],[0,-29.391,0])[:,:,[0,2]]
 gm=sp.polygonize(sp.get_parts(sp.set_precision(sp.MultiLineString(sect.tolist()),.00001)))
 for g in gm.geoms:
  if g.area<350:continue
  for hole in g.interiors:
   x,z=Polygon(hole).centroid.coords[0]
   if 12<abs(x)<22 and 16<z<22:print('visible border',round(x,3),round(hole.distance(g.exterior),3))
