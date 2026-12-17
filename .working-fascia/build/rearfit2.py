from revprobe import *
for n,idx in [('R',501),('L',491)]:
 v=c.Shape.importBrep('rev'+n+'foot.brep')
 for f in sorted(Path('.').glob('chassis*.brep')):
  j=int(f.stem[7:]);o=c.Shape.importBrep(str(f))
  if (o.Center().x<-195)!=(n=='L') or j in (501,502,491,492):continue
  if not o.BoundingBox().isInside(v.BoundingBox()) and (o.BoundingBox().ymax<350 or o.BoundingBox().zmin>-518):continue
  h=solids(v.intersect(o))
  if h: print(n,j,h[:3],flush=True)
