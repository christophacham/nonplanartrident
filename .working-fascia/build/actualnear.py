from revprobe import *
for j,o in enumerate(readParts()):
 if o.Volume()<80000:
  name=('L' if o.Center().x>-195 else 'R')+('pad' if o.Volume()<6000 else 'foot')
  v=rot(o)
  v.exportBrep('rem'+name+'.brep')
  export(v,'ch'+name)
  print('intersections',name,flush=True)
  for q in [get(51).Solids()[1],c.Shape.importBrep('realS'+name[0]+'.brep')]:
   print('hit',solids(q.intersect(v))[:6],flush=True)
