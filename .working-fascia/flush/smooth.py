from inspectbase import *
a=near()
right=a[9]
src=right.mirror((1,1,0)).translate((197.16,195,0))
# Replace outer 3.4 mm of original front wall as a unit
patch=src.intersect(block(155,196,-11,-6.6,-590,-512))
for n in [9,14]:
 t=a[n]
 face=patch if n==9 else patch.mirror('YZ')
 cutter=block(155,196,-11,-6.6,-590,-512)
 if n==14:cutter=cutter.mirror('YZ')
 body=t.cut(cutter)
 join=body.fuse(face,tol=.0005).clean()
 print('foot',n,body.isValid(),join.isValid(),len(join.Solids()),join.Volume()-t.Volume())
 if join.isValid() and len(join.Solids())==1:
  join.exportBrep(f'foot{n}.brep')
  mesh(join,'foot'+str(n))
