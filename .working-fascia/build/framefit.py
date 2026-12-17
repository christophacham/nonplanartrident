from join import *
s=loadb('full')
print('shells',len(s.Shells()))
for k in s.Shells():print(*bb(k))
a=[o.translate((195,0,0)) for o in loadb('../nearr2').Solids()]
for j in [16,24,27,30,31]:
 x=s.intersect(a[j]); print(j,len(x.Solids()))
 for k in x.Solids():show(j,k)
