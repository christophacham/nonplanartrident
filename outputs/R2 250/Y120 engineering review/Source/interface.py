from trilift import *
from v4 import eyeGroup
x=list(eyeGroup())
for j,(n,g,c,m)in enumerate(x):print(j,n,bb(g).round(2).flatten())
for a in [0,4.065,5,6,7,8,9,10]:
 g=turn(x[0][1],a)
 print(a,[(x[j][0],round(g.distance(x[j][1]),4),round(overlap(g,x[j][1]),4)) for j in [2,3,5,8]])
