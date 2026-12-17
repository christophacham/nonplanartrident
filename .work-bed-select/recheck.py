from build import *
from verify import *
m=list(moving()); B={k:bb(g,True)for k,n,g,c in m}
for a,n,g,c in m:
 if a not in ['h133','h234']:continue
 for b,j,h,e in m:
  if b in ('h24','h37','h100','h116','h140','h141','h170','h236') or b==a:continue
  if not ((B[a][1]>B[b][0]-.0002)&(B[b][1]>B[a][0]-.0002)).all():continue
  v=sum(o.Volume() for o in g.intersect(h).Solids())
  if v>.0001:print('CLASH',a,b,round(v,4))
print('done')
