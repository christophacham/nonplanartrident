from build import *
from verify import cm
parts=list(moving()); cover=[i for i in housing if i[0]!='h232']
b={k:bb(g,True)for k,n,g,c in parts+cover}
for i,(k,n,g,c)in enumerate(parts):
 if k not in ('sad','tube0','tube1','bolt0','bolt1','s36','s37','s38'):continue
 for j,nn,h,d in parts[:i]+cover:
  if j.startswith('s') and k.startswith('s') and k!='sad':continue
  if not ((b[k][1]>b[j][0]+.0002)&(b[j][1]>b[k][0]+.0002)).all():continue
  if j in ('h37','h100','h170','h24','h140','h116','h141','h236'):continue
  v=sum(s.Volume()for s in g.intersect(h).Solids())
  if v>.0001:print('clash',k,j,round(v,4))
print('done')
