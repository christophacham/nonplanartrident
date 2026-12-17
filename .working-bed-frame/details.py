from base import *
def part(i):return cq.Shape.importBrep('r%d.brep'%i)
for i in [6471,6472,6473,6475,6479,7435,7438]:
 g=part(i);print(i,len(g.Solids()),bounds(g).round(4).tolist())
 for f in sorted(g.Faces(),key=lambda s:-s.Area())[:30]:
  if f.geomType()=='CYLINDER' and (i in [6479,7435,7438] or f.Area()>180):print(round(f.Area(),2),bounds(f).round(2).tolist())
