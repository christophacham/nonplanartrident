from inspection import *
from OCP.BRepAdaptor import BRepAdaptor_Surface as bs
import re
def axis(name,n):
 m=cq.Shape.importBrep(f'{name}{n}.brep')
 for f in m.Faces():
  if f.geomType()!='CYLINDER': continue
  t=bs(f.wrapped).Cylinder()
  r=t.Radius()
  if .84<r<2.31:
   d=np.array(t.Axis().Direction().Coord())
   if max(abs(d))<.99:continue
   q=np.array(t.Location().Coord())
   b=bounds(f)
   if max(b[3:]-b[:3])<3.5:continue
   print(n,round(r,3),np.round(q-d*np.dot(d,q),2),np.round(d,1),b.round(2))
if __name__=='__main__':
 for y in sys.argv[1:]:
  if y=='neb':
   axis('../.working-dd15/hot18/stock',55)
  else:
   for p in sorted(Path('.').glob(y+'direct*.brep')):axis(y+'direct',p.stem.split('direct')[-1])
