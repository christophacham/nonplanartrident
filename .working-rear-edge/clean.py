import cadquery as q,numpy as np,os,sys
from pathlib import Path
F=Path(os.environ['F'])
def bounds(g):
 b=g.BoundingBox();return np.round([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],5)
def read(name):return q.Shape.importBrep(str(F/(name+'.brep')))
def test(g,tag):
 print(tag,g.isValid(),len(g.Solids()),g.Volume(),flush=True)
 if not g.isValid():print("bad",len([f for f in g.Faces() if not f.isValid()]))
 g.exportBrep(tag+'.brep')
 g.exportStl(tag+'.stl',.012,.10,relative=False)
def floor(g):
 return [f for f in g.Faces() if f.geomType()=='PLANE' and abs(f.Area()-239.2)<.2 and np.max(np.abs(bounds(f)[2:4]-393.94))<.01]
def carve(g,dep):
 T=[q.Solid.extrudeLinear(f.outerWire(),[],(0,-dep,0)) for f in floor(g)]
 assert len(T)==2
 return g.cut(*T,tol=1e-5)
def outline(g):
 # End wall of the grille, matching the pocket on the mirrored end.
 for f in floor(g):
  if f.Center().x<-195:continue
  for e in f.outerWire().Edges():
   print(e.geomType()[:1],' '.join(f'{pt.x:.10f},{pt.z:.10f}' for pt in [e.startPoint(),e.positionAt(.5),e.endPoint()]))
if __name__=='__main__':
 g=read('endsRev')
 outline(g)
 for dep in [6.94,9.94]:
  h=carve(g,dep)
  test(h,'v'+str(int(dep)))
