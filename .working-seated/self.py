from cross import *
init('run9');tt=select('crun9.json')
a=makecables()
for i,k in [(11,'P02'),(130,'Z2'),(494,'A03'),(259,'PU2'),(45,'V02')]:
 if i not in tt:continue
 q=tt[i];o=drawn(i,q['h']);s=next(b for n,b,c,g in a if n.split()[0]==k)
 print(i,q, 'center',C[i], 'dist',o.distance(s),flush=True)
 if o.distance(s)<.001:
  cut=o.intersect(s); print('volume',[(p.Volume(),p.Center().toTuple())for p in cut.Solids()])
