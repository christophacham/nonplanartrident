exec(open('tune.py').read().split('for x,r')[0])
for x in [86,82,80,78,76,74,72]:
 P,D=geo(x,85,103,0);R,O,Z,S=solve(P,D,A,H)
 print('pivot',x,'slot',S.min(0).round(1),S.max(0).round(1))
 for end in sorted(set([x+54,134,130]),reverse=True):
  ob=wrap(asmesh(box(-end,end,-95,-75,36,56)))
  m=[1e6]
  for j in np.where((A>=26)&(H>=116)&(H<=180))[0]:
   setat(ob,R[j],O[j]+[0,0,LEVEL])
   m=min(m,[gap(ob,F),int(A[j]),H[j]])
   if m[0]<=0:break
  print('len',end*2,'outer limit',m,flush=True)
