from survey import *
from math import sqrt
import re
src=Path('../.working-fascia/build')
front=[(-86,87),(-125,87),(-166,87)];rear=[(-251,319.5),(-290,319.5),(-328,319.5)]
middle=[(-190.54,y) for y in [53,105,155,205,255,303]]
def region(cx,cy,R=6.45,z0=-509.5,z1=-499):
 return cq.Solid.makeBox(2*R,2*R,z1-z0,(cx-R,cy-R,z0))
def read(f):return cq.Shape.importBrep(str(src/f))
def tri(check):
 for tag,file in [('Bay','R2 direct 6020 hardware.zip'),('Base','R2 direct integral skirts.zip')]:
  z=zipfile.ZipFile(Path.home()/'Downloads'/file)
  for name in z.namelist():
   m=tr.load(io.BytesIO(z.read(name)),file_type='stl')
   for x,y in check:
    if np.all(m.bounds[0]<[x+8,y+8,-499.5]) and np.all(m.bounds[1]>[x-8,y-8,-531.5]):
     print('near electronics',name,x,y,m.bounds.round(2).flatten(),flush=True)
     if m.bounds[1,2]>-510 and m.bounds[0,2]<-500:m.export('near_'+name.split(' - ')[1][:17]+str(x)+'.stl')
if __name__=='__main__':
 tri(front+rear)
 for k,m in enumerate(deck()):
  for a,b in front+rear+middle:
   x,X,y,Y,f,F=bb(m)
   if a<x or a>X or b<y or b>Y:continue
   q=m.intersect(region(a,b,6.01))
   if not q.Solids():continue
   print(k+1,a,b,bb(q).round(3),round(q.Volume(),2),flush=True)
 for name in ['56.brep','52.brep']:
  for i,p in enumerate(read(name).Solids()):
   if bb(p)[5]<-510:continue
   cyl,hexagons=scan(p)
   if len(hexagons):print('other hex',name,i,hexagons.round(3))
