from d16 import *
def trace(g):
 for f in g.Faces():
  if f.geomType() not in ('CYLINDER','CONE'):continue
  t=BRepAdaptor_Surface(f.wrapped)
  s=t.Cylinder() if f.geomType()=='CYLINDER' else t.Cone();n=np.array(s.Axis().Direction().Coord());b=box(f);p=np.round(s.Location().Coord(),3)
  if abs(n[1])>.95 and 10<abs(p[0])<22 and 66<p[2]<75:print(f.geomType()[:3],round(s.Radius() if f.geomType()=='CYLINDER' else s.RefRadius(),4),'x,z,y',*p[::2],b[2:4].round(4), 'span',round(f.Area(),3))
if __name__=='__main__':
 for name,ob in [('dd16',cq.Shape.importBrep('curve16.brep')),('orig cover',ref(37)),('orig duct',ref(39)),('orig carriage',ref(10)),('carriage',current(26)),('mount',current(4)),('upperL',current(5)),('upperR',current(8))]:
  print(name);trace(ob)
