from openrear import *
u=loadb(sys.argv[1])
for i in [-147,-86,86,147]:
 for z,r in [(-523,2.95),(-518,1.55)]:
  print(i,z,[bb(k) for k in u.intersect(drill(i,0,-591,z,r)).Solids()])
