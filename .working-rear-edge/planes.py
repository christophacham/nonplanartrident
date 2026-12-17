import cadquery as q,os,numpy as np
from pathlib import Path
def bounds(g):
 b=g.BoundingBox();return np.round([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],3)
for nm in ['endsRev','inset3','chRfoot','sunk4']:
 g=q.Shape.importBrep(nm+'.brep');print(nm,bounds(g),flush=True)
 for f in sorted(g.Faces(),key=lambda f:-f.Area()):
  if f.Area()<45:break
  a,b,c,d,e,h=bounds(f)
  if (nm[0:3]=='ins' and c<337) or (nm!='inset3' and a<-47) or (nm=='chRfoot' and d<390):continue
  print('%5d'%round(f.Area()),f.geomType()[:3],a,b,c,d,e,h,flush=True)
