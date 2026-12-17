from leads import *
bed=current()
for i,j in [(4,2),(9,3)]:
 g=bed[i].translate((0,0,DZ));w=list(electric())[j][1]
 for h in g.intersect(w).Solids():print(i,j,h.Volume(),bounds(h).round(4))
