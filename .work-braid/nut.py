import cadquery as cq
from parts import bb
rail=cq.Shape.importBrep('../.working-bed-frame/r6471.brep').rotate((0,0,0),(1,0,0),90).translate((0,142.65,-230.8))
print(bb(rail))
for i in [0,1,2]:
 g=cq.Shape.importBrep(f'{i}.brep')
 print(i,bb(g),[(s.Volume(),bb(s)) for s in g.intersect(rail).Solids()][:5])
