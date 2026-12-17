import cadquery as c,numpy as np
from pathlib import Path
def bb(sh):
 b=sh.BoundingBox()
 return np.round([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],3)
def get(k):
 name=Path(f'side{k}.brep')
 if name.exists():return c.Shape.importBrep(str(name))
 s=c.importers.importStep(str(next(Path('../../outputs/R2 250').glob(f'{k} *.step')))).val()
 s.exportBrep(str(name));return s
if __name__=='__main__':
 for k in (51,53,50):
  t=get(k);print(k,len(t.Solids()),bb(t))
  for j,o in enumerate(t.Solids()):
   a,A,b,B,z,Z=bb(o)
   if (a<-347 or A>-43) or k==51:
    print(k,j,bb(o),round(o.Volume(),2))
