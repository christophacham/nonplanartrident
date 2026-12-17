from inspectbase import *
a=near()
for i in range(len(a)):print(i,*bb(a[i]))
for foot,ix in [(14,[11,12,16]),(9,[6,7,16])]:
 for i in ix:
  t=a[foot].intersect(a[i])
  print(foot,i,round(t.Volume(),4),bb(t) if t.Solids() else '')
