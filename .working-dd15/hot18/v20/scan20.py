import sys
sys.path.insert(0,'..')
from survey import *
for k in sys.argv[1:]:
 g=cq.importers.importStep(k+'.step').val()
 used=set()
 def reg(a,n):
  a.exportBrep(f'{k}{n}.brep')
  print(k,n,*(round(float(v),3) for v in box(a)),round(a.Volume(),2),len(a.Faces()),flush=True)
 print(k,'solids',len(g.Solids()),len(g.Shells()),box(g).round(3),flush=True)
 for i,a in enumerate(g.Solids()):
  used.update(a.Shells());reg(a,i)
 for j,a in enumerate([v for v in g.Shells() if v not in used]):reg(a,'s'+str(j))
