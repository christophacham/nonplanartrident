from cartridge import *
from check import *
a=core()
p=[(0,4.32,30),(0,4.32,32),(.65,4.5,34.9),(2.75,4.85,37.9),(6.5,4.85,38.65),(10,4.85,39.),(12.35,4,40),(12.8,2.3,43),(12.87,1.85,47)]
g=Group();tube(g,'Heater',wine,p,.77)
for i,(n,c,m) in enumerate(a):
 d=cm(g)
 if d.in_collision_single(m):
  _,q=d.in_collision_single(m,return_data=True)
  print(n,len(q),np.round(np.vstack([x.point for x in q]).min(0),2),np.round(np.vstack([x.point for x in q]).max(0),2))
for j in [12,8,14,19]:
 m=a[j][2];print(j,a[j][0])
 for z in [30.1,32.3,33.9,34.7,35.45,36.3]:
  q=m.section(plane_origin=(0,0,z),plane_normal=(0,0,1))
  if q:
   for c in q.discrete: print(z,c.min(0).round(2),c.max(0).round(2))
