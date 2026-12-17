import sys
sys.path.insert(1,'../.alps-lift')
from prototype import *
a=core()
for i,hlist in [(13,[64,62.4]),(19,[29.5,32,36]),(5,[61.7]),(8,[30])]:
 m=a[i][2]
 print(i,m.bounds)
 for z in hlist:
  q=m.section(plane_origin=(0,0,z),plane_normal=(0,0,1))
  if q:
   for c in q.discrete:
    print(z, ((c.min(0)+c.max(0))*.5).round(4),np.ptp(c,axis=0).round(3))
