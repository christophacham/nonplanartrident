from test import *
from clearance import exportmesh
F=wrap(merge([exportmesh('parts',i).apply_translation([-195,-155.8,362.45]) for i in range(67,73)]))
A,H=sweep(2,1)
for x,r in [(94,103),(89,105),(85,105),(84,105),(80,105)]:
 P,D=geo(x,85,r,0);R,O,Z,S=solve(P,D,A,H)
 print('pivot',x,'slot',S.min(0).round(1),S.max(0).round(1))
 for end in sorted(set([150,x+56,x+55,x+53,140,136]),reverse=True):
  ob=wrap(asmesh(box(-end,end,-95,-75,36,56)))
  m=[1e6]
  for j in np.where((A>=20)&(H>=90)&(H<=180))[0]:
   setat(ob,R[j],O[j]+[0,0,LEVEL])
   m=min(m,[gap(ob,F),int(A[j]),H[j]])
   if m[0]<=0:break
  print('len',end*2,'outer limit',m,flush=True)
