from geom import *
for n in ['foot','panels']:
 for i,u in enumerate(c.Shape.importBrep(f"near{n}.brep").Solids()):
  if n=='panels' and i>3: continue
  x,X,y,Y,z,Z=bb(u)
  if z>-519 or y>10.1 or X<-370 or x>-20:continue
  print(n,i,*bb(u))
  for uv in s.intersect(u).Solids():show("old",uv)
