from survey import *
from OCP.BRepAdaptor import BRepAdaptor_Surface
def rd(k):return cq.Shape.importBrep(k+'.brep')
def slices(k):
 g=rd(k)
 print(k,'dims',box(g).round(4))
 seen=set()
 for f in g.Faces():
  if f.geomType()!='CYLINDER': continue
  c=BRepAdaptor_Surface(f.wrapped).Cylinder()
  p=np.array(c.Location().Coord());u=np.array(c.Axis().Direction().Coord())
  if abs(u[2])<.99: continue
  z=box(f)[4:]
  if z[1]-z[0] < .9 and c.Radius()<6:continue
  t=tuple([*np.round(p[:2],3),round(c.Radius(),3),*np.round(z,2)])
  if t in seen:continue
  seen.add(t);print(' '.join('%g'%x for x in t))
if __name__=='__main__':
 for name in sys.argv[1:]:slices(name)
