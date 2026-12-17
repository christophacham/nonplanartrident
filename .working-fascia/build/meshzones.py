from restore import *
for a in [1,-1]:
 pts=[(a*v-195,378.8,-581.65) for v in [21.75,21.45]]
 q=box(*sorted([-195+a*21.65,-195+a*84.2]),378.9,380,-581.65,-520.85)
 for path in [*Path('.').glob('chassis*.brep'),*Path('.').glob('rearhw*.brep'),Path('side50.brep')]:
  o=c.Shape.importBrep(str(path))
  if not q.BoundingBox().isInside(o.BoundingBox()):
   x,X,y,Y,z,Z=bb(o)
   if Y<378.9 or y>380 or x>q.BoundingBox().xmax or X<q.BoundingBox().xmin:continue
  h=solids(o.intersect(q))
  if h:print(a,path,h[:2],flush=True)
