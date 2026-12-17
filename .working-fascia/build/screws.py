from openrear import *
u=loadb(sys.argv[1])
for i in [-147,-86,86,147]:
 print('driver',i,[len(u.intersect(drill(i,0,-591,z,r)).Solids()) for z,r in [(-523,2.95),(-518,1.55)]])
for i in [-51.85,51.85]:
 for t in [20.23,71.23]:
  for reach,r in [(-17,2.7),(-100,2.0),(-100,2.65)]:
   d=seat(drill(i,-t,reach,-12.82,r))
   l=u.intersect(d).Solids()
   print(i,t,r,reach,len(l),[bb(q).tolist() for q in l][:1])
