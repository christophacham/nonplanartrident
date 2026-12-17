from readbay import *
for i in [2,3]:
 o=get(51).Solids()[i]
 f=sorted(o.Faces(),key=lambda k:-k.Area())[0]
 print('slab',i,f.Center().x)
 for q in [s for s in o.Faces() if s.geomType()=='PLANE' and abs(s.normalAt().x)>.999 and s.Area()>15]:
  a,A,b,B,z,Z=bb(q)
  if b<=183 and B>=132 and (a>-381 if i==2 else a<-9):print(round(q.Area(),1),bb(q))
