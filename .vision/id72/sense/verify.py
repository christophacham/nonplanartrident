from functools import lru_cache
@lru_cache(None)
def bbox(x):return x.BoundingBox()
import cadquery as cq
from pathlib import Path
p=Path('../../../outputs/R2 250')
b=cq.importers.importStep(str(p/'Y-frame 120 degree concept/5M Y120 - adjustable bed.step')).solids().vals()
t=cq.importers.importStep(str(p/'Sensor mockup/Proposed instrumentation - level.step')).solids().vals()
def ov(x,y):
 a=bbox(x);b=bbox(y)
 return min(min(getattr(a,k+'max'),getattr(b,k+'max'))-max(getattr(a,k+'min'),getattr(b,k+'min')) for k in 'xyz')
print('first',t[0].Center(),b[2].Center(),flush=True)
for j,x in enumerate(t):
 if j in [0,24]:print('contact',j,x.Center(),flush=True)
 for i,y in enumerate(b):
  if ov(x,y)>1e-5:
   shared=x.intersect(y).Volume()
   if shared>.00001:print('B',j,i,shared,x.Center(),flush=True)
 for i,y in enumerate(t[:j]):
  if ov(x,y)>1e-5:
   shared=x.intersect(y).Volume()
   if shared>.00001:print('S',j,i,shared,x.Center(),flush=True)
print('end',len(b),len(t))
