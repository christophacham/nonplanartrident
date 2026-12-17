from deck import *
from scene import *
def query(x,y,z=-509):
 return nearest([x,y,z])
for y in [30,38,55,100,108,130,157,174,200,230,253,281,298,318,335,345,354]:
 A=[]
 for x in range(-365,-19):
  valid=all(query(x,y,z)[0]>1.2 for z in (-510.2,-512.5,-515))
  if not valid:continue
  if not A or x!=A[-1][-1]+1:A.append([x,x])
  else:A[-1][-1]=x
 print(y,[(int(p),int(q)) for p,q in A if q-p>2])
