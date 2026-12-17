from yframe import *
for i in [56,80,90,72]:
 s=sv(i)
 print(i,bounds(s))
 if i==56:
  print(sorted(set(round(v.Z,9)for v in s.Vertices())))
 if i==72:
  print([(f.geomType(),bounds(f).ravel().round(6)) for f in s.Faces() if bounds(f)[1][0]<-308 and bounds(f)[0][1]>65 and bounds(f)[1][1]<76][:8])
h=central(hub().translate((0,0,47)))
print('WAGO',bounds(h.intersect(sv(147))))
print('geoms under hub',[(i,round(h.distance(sv(i)),3))for i in (147,93,107,231)])
