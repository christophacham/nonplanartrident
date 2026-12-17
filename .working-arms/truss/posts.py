from view import *
L=list(plate())
for k in [0,2]:
 p=loc(L[11+k*2][1],k); print('post',k,bbox(p))
 if k==2:
  for f in p.Faces():
   if f.Area()>5:print(f.geomType(),round(f.Area()),bbox(f))
