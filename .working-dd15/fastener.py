from upperinfo import *
def show(g):
 for f in g.Faces():
  if f.geomType()!='CYLINDER':continue
  s=BRepAdaptor_Surface(f.wrapped).Cylinder()
  if not 1.08<=s.Radius()<=4.3:continue
  n=np.array(s.Axis().Direction().Coord());b=box(f);p=np.round(s.Location().Coord(),3)
  if abs(n[1])>.99 and 10<abs(p[0])<22 and 66<p[2]<75:continue
  print(round(s.Radius(),3),n.round(2),b.round(2))
if __name__=='__main__':
 for name,ob in [('dd16',cq.Shape.importBrep('curve16.brep')),('orig cover',ref(37))]:
  print(name);show(ob)
