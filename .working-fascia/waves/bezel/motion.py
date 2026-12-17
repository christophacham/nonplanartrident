from pathlib import Path
import sys
sys.path.insert(0,str(Path('../../../outputs/R2 250/Source').resolve()))
from study import *
if __name__=='__main__':
 # Exact clearances use an envelope around the entire cover, with the tallest screw heads added.
 c=cq.Solid.makeBox(4.1,128,119.6,(-360.2,117,-428.8))
 other=c.rotate((0,0,0),(0,0,1),180).translate((-390,362,0))
 env=wrap([c,other])
 L=parts()
 B=sub(L[0]);arms=[sub(l)for l in L[1:]]
 low=(1.e4,);count=0
 for tilt in range(31):
  for heading in range(0,360 if tilt else 1,5):
   r,o,dz=config(tilt,heading)
   stepat(B,-340+o[2],r,o[:2])
   assert not hit(env,B)
   value=gap(env,B)
   low=min(low,(value,tilt,heading));count+=1
   if tilt==15 and heading==330:print('installed',value,flush=True)
 print('plate',count,low,flush=True)
 for k,arm in enumerate(arms):
  low=(1.e4,)
  for z in range(-465,-209,2):
   stepat(arm,z)
   assert not hit(env,arm)
   low=min(low,(gap(env,arm),z))
  print('arm',k,low,flush=True)
