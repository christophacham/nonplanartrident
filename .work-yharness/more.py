from route import *
from check import tri,cm,close
a=list(groups('lift'))
print(len(a))
test=cm(a)
for n,g,c,m in active():
 if m!='bed':continue
 b,ss=test.in_collision_single(tri(g),return_names=True)
 print(n,'touch',ss,flush=True)
 for name,_,mo,layer,s in a:
  if name not in ss:continue
  vol=sum(t.Volume()for t in g.intersect(s).Solids())
  if vol>.0001:print('overlap',n,name,vol,flush=True)
