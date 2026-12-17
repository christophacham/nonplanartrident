from openrear import *
for n in ['50','53','56','../nearr2']:
 a=loadb(n)
 if n.startswith('..'):a=a.translate((195,0,0))
 for j,q in enumerate(a.Solids()):
  x,X,y,Y,z,Z=bb(q)
  if x<157 and X>-157 and y<13 and Y>=-83 and Z>-593 and z<-516:
   print(n,j,x,X,y,Y,z,Z)
for j in [22,40,47,12]:
 b=loadb('52').Solids()[j]
 print('display',j)
 for f in b.Faces():
  if f.Area()>65: print(round(f.Area()),bb(f))
