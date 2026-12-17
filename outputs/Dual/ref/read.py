import cadquery as cq, numpy as np
from OCP.BRepAdaptor import BRepAdaptor_Surface
def xyz(q):return np.round([q.X(),q.Y(),q.Z()],2)
def bounds(p):
 b=p.BoundingBox();return np.round([getattr(b,j) for j in ('xmin','xmax','ymin','ymax','zmin','zmax')],3)
def ref(i):return cq.Shape.importBrep('ref/%d.brep'%i).translate((415,-174.82,500))
if __name__=='__main__':
 for i in [0,1,5,6,7]:
  s=ref(i);print(i,bounds(s));seen=set()
  for f in sorted(s.Faces(),key=lambda f:-f.Area()):
   if f.geomType()=='CYLINDER':
    c=BRepAdaptor_Surface(f.wrapped).Cylinder()
    if c.Radius()<1.45:continue
    l=np.round(xyz(c.Location()),2);d=xyz(c.Axis().Direction());l[abs(d)==1]=0
    key=(round(c.Radius(),3),*l)
    if key not in seen:print('c',round(c.Radius(),3),l,d,bounds(f));seen.add(key)
   elif f.Area()>320:print(f.geomType(),round(f.Area()),bounds(f))
