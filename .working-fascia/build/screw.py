from join import *
s=loadb('carrier')
for x in (-147,-86,86,147):
 for d in [drill(x,0,-591,-518,1.55),drill(x,0,-526,-523,2.9),drill(x,0,-591,-525.9,1.5)]:
  for k in s.intersect(d).Solids():show(x,k)
