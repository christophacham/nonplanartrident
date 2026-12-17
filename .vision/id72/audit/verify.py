from pathlib import Path
import cadquery as cq
p=Path('../../../outputs/R2 250')
b=cq.importers.importStep(str(p/'Y-frame 120 degree concept/5M Y120 - adjustable bed.step')).solids().vals()
t=cq.importers.importStep(str(p/'Thermal and Z study/Scale locations - level.step')).solids().vals()
v=[a.BoundingBox() for a in b]
for j,x in enumerate(t):
 a=x.BoundingBox()
 for i,y in enumerate(b):
  c=v[i]
  if min(min(getattr(a,k+'max'),getattr(c,k+'max'))-max(getattr(a,k+'min'),getattr(c,k+'min'))for k in 'xyz')>1e-5:
   vs=x.intersect(y).Volume()
   if vs>.0001:print('overlap',j,i,vs)
   if i in (164,170,176):print('distance',j,i,x.distance(y))
 if j%4==3:print('nearest fork',j,x.distance(b[[164,170,176][j//4]]))
print('end',len(t),len(b))
