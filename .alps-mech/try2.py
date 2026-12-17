from cartridge import *
from check import *
a=core()
for n,p,r in [('Heater',[(0,5,30),(0,5,31.5),(0,5.1,35),(.65,5,37.85),(3,4.85,38.68),(7.0,4.65,38.62),(10,4.85,39.),(12.35,4,40),(12.8,2.3,43),(12.87,1.85,47)],.69),('PT1000',[(5,-1,33.6),(5,-1,36.5),(5.9,-2.3,38.38),(8.5,-3.5,38.6),(11,-3.5,39),(12.35,-3.5,40),(12.8,-2.3,43),(12.87,-1.85,47)],.58)]:
 g=Group();tube(g,n,wine,p,r)
 print(n)
 d=cm(g)
 for i,(n,c,m) in enumerate(a):
  if d.in_collision_single(m):
   _,q=d.in_collision_single(m,return_data=True)
   print(n,len(q),np.round(np.vstack([x.point for x in q]).min(0),2),np.round(np.vstack([x.point for x in q]).max(0),2))
