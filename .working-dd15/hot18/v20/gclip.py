from repos import *
from cut import *
g=rd('G_0')
for j,f in enumerate(g.Faces()):
 b=box(f)
 if b[3]>14.2:print(j, f.geomType(),b.round(2))
