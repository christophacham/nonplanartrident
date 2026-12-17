from model import *
import csv
rows=[0]+[float(k[2])for k in list(csv.reader(open(here/'press.csv')))[1:]]
s=shoe()
print('Y bounds at z101',bounds(s.intersect(box((20.5,0,100.999),(22,70,101.001)))))
g=mesh(s,.008)
cp=S.cm({k:head[k]for k in ('sideL','bridge')})
for lift in [.1,.25]:
 collisions=[cp.in_collision_single(g,transform=T([lift,-y,lift]))for y in rows];print(lift,len(rows),sum(collisions))
for y in [0,rows[-1]]:
 print('overlap',min(51.8,42.76+y)-(34.09+y))
 for v in [0,.1]:
  object1=s.translate((v,-y,v))
  print(y,v,'volume in duct',object1.intersect(cq.Shape.importBrep(str(here/'sideR.brep'))).Volume())
