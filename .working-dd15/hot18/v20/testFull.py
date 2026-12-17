from repos import *
from cut import *
for n in list(range(21,34))+['H','B']:
 a=rd('base'+str(n))
 h=0 if n in [24,25,29,30,'B'] else 20 if n in [22,23,28,31,33] else 6
 b=rd(f'front{h}') if h else rd('../../flush')
 for m,g in [('face',b),('fan',tr(rd('../stock32'),z=h)),('rear',rd('../stock10'))]:
  q=a.intersect(g,tol=.000003)
  if abs(q.Volume())>.002:print('intersection',n,m,q.Volume(),[box(v).round(3) for v in q.Solids()][:2],flush=True)
 print('done',n,flush=True)
