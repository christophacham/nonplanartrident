from stay import *
from forks import overlap
a=list(groups('lift'));c=list(groups('housing'))
for i in [24,119,113,116,115,118,151,184,217,242,'tie']:
 n,c0,m,l,g=updated(i,list(oldgroups('lift'))[i]) if type(i)==int else ties()[0]
 print('check',n,bb(g).ravel().round(3),round(g.Volume(),2),flush=True)
 for name,col,mo,lay,s in a+c:
  if name==n:continue
  L,H=bb(g);x,z=bb(s)
  if ((x<=H+0.005)&(L<=z+.005)).all():
   vol=overlap(g,s)
   if vol>.0001:print(' HIT',name,vol,flush=True)
   elif g.distance(s)<.001:print('   seat',name,flush=True)
