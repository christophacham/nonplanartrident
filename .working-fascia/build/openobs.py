from openrear import *
b=loadb('openrear')
for x in [-78,-77,-73,-116,-109.5,-47]:profile(b,x)
for i in [-147,-86,86,147]:
 print('driver',i,[len(b.intersect(drill(i,0,-591,z,r)).Solids()) for z,r in [(-523,2.95),(-518,1.55)]])
