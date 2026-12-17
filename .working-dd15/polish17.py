from d17 import *
from sys import argv
def flush(v):
 # cut both inner web corners flush with the tangent to the arch
 arc=border(-27.5)[1:3]
 p=arc[0].startPoint();q=arc[-1].endPoint()
 b,c=cq.Vector(q.x,q.y,10.),cq.Vector(p.x,p.y,10.)
 wire=cq.Wire.assembleEdges(arc+[cq.Edge.makeLine(g,h) for g,h in [(q,b),(b,c),(c,p)]])
 cutter=cq.Solid.extrudeLinear(wire,[],(0,10.55,0))
 return v.cut(cutter,tol=.00001).clean()
if __name__=='__main__':
 w=cq.Shape.importBrep('b17v6.brep')
 v=flush(w) if argv[1]=='flush' else w
 print('arch',v.isValid(),v.Volume())
 g=v.cut(cub(-40,40,-33,yf+.0008,10,85),tol=.000001).clean()
 print('face',g.isValid(),len(g.Solids()),g.Volume())
 for f in g.Faces():
  a=box(f)
  if f.Area()>150 and a[2]<-29.40:print(f.geomType(),a.round(3),f.Area())
 if g.isValid() and 12800<g.Volume()<12812:
  g.exportBrep(argv[1]+'.brep')
  g.exportStl(argv[1]+'.stl',tolerance=.0025,angularTolerance=.083,relative=False)
  g.exportStep(argv[1]+'.step')
  b=cq.importers.importStep(argv[1]+'.step').val()
  print('step',b.isValid(),len(b.Solids()),b.Volume(),len(b.Faces()))
  assert b.isValid()
