from geom import *
for i,f in enumerate(s.Faces()):
 b=bb(f)
 if b[3]>=-10.1 and b[1]>-160 and (b[0]>-105 or f.geomType()=='CYLINDER' or abs(b[4]+520)<0.001):
  print(i,f.geomType(),*b)
for f in [l.Faces()[142], l.Faces()[143],r.Faces()[0]]:
 for w in f.Wires()[:18]: print(*bb(w))
