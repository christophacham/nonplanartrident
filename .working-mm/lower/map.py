from opt import *
arm=wrap(tm.util.concatenate(pieces()['rear']))
rows=[]
for y in (254,268,278,284,289,294,299,304,307):
 for x in (-185,-181,-178,-175,-172,-169):
  g=tm.creation.box([3,3,3])
  arr=[]
  for z in range(-316,-294):
   values=sample(g,arm,np.arange(10441,10801,6),[x+1.5,y-1.5,z+1.5])
   if min(values)>3.25:break
  rows.append((x,y,z))
 print(y,' '.join(str(int(z))for x,yy,z in rows[-6:]),flush=True)
