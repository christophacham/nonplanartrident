from model import *
def shifted(q):return q.translate((195,0,0))
for i,q in enumerate(load(52)[:12]):
 u=q.translate((195,9,-1))
 show(i,u)
 if i%3==1:
  for f in u.Faces():
   if bb(f)[1]<=-78:print(f.geomType(),round(f.Area(),2),*[round(n,3) for n in f.Center().toTuple()],*bb(f))
for n in [53,50,56,'r2']:
 shapes=load(n) if n!='r2' else c.Shape.importBrep('nearr2.brep').Solids()
 for i,q in enumerate(shapes):
  x,X,y,Y,z,Z=bb(q)
  if x<-247 and X>-345 and y<110 and z<-519:show(str(n)+'-'+str(i),shifted(q))
