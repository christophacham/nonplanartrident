import cadquery as c, numpy as np
from pathlib import Path
p=Path("../outputs/R2 250")
def bb(s):
 b=s.BoundingBox()
 return np.round([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],4)
def show(i,s): print(i,*bb(s), 'V', round(s.Volume(),2))
def load(n):
 f=Path(f'{n}.brep')
 if not f.exists():
  c.importers.importStep(str(next(p.glob(f'{n} *.step')))).val().exportBrep(str(f))
 return c.Shape.importBrep(str(f)).Solids()
if __name__=='__main__':
 import sys
 for n in sys.argv[1:]:
  for i,s in enumerate(load(n)):
   b=bb(s)
   if n not in ('10','53') or b[2]<55 and b[4]<-300:show(str(n)+'.'+str(i),s)
