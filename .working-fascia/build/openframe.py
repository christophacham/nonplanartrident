from join import *
s=loadb('openrear')
print('shells',len(s.Shells()))
for k in s.Shells():print(*bb(k))
a=[o.translate((195,0,0)) for o in loadb('../nearr2').Solids()]
for j in [16,23,24,25,26,27,28,29,30,31]:
 x=s.intersect(a[j]); print(j,len(x.Solids()))
 for k in x.Solids():show(j,k)
