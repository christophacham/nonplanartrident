import cadquery as cq,numpy as np
from pathlib import Path
g=cq.Shape.importBrep('endsRev.brep')
def bb(x):
 b=x.BoundingBox();return np.round([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],4)
def show(g,xlo,xhi,ylo,yhi,zlo,zhi):
 for f in g.Faces():
  a,b,c,d,e,h=bb(f)
  if a<xlo or b>xhi or c<ylo or d>yhi or e<zlo or h>zhi or f.Area()<.5:continue
  print(round(f.Area(),1),f.geomType()[:3],*bb(f))
  if (d==c and (a==-46.5 or b==-24.86) and f.Area()>120):
   for k in f.outerWire().Edges():
    print(' ',k.geomType()[:1],*(np.round(k.startPoint().toTuple(),3)[::2]),'to',*np.round(k.endPoint().toTuple(),3)[::2])
show(g,-46.7,-24.7,379,400.1,-562,-528)
show(g,-373,-338,379,401,-585,-519)
