from revprobe import *
from shapely import LineString
for name,o in [('rear',get(51).Solids()[1]),('match',rot(c.Shape.importBrep('rim2.brep').translate((-195,0,0))))]:
 o.exportStl('port'+name+'.stl',tolerance=.03,angularTolerance=.17,relative=False);m=tr.load('port'+name+'.stl')
 for zz in [-522.4,-529,-545,-565,-580,-583]:
  q=m.section(plane_normal=(0,0,1),plane_origin=(0,0,zz));print(name,zz)
  for l in q.discrete:
   if l[:,0].max()<-62:continue
   print(' '.join(f'{x:.2f},{y:.2f}' for x,y in LineString(l[:,:2]).simplify(.24).coords if x>-55)[:280])
