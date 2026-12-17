import sys,os
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'.work-Cfinish'))
from checks import *
from prod import *
out=here.parent/'outputs/R2 250/Passive Crossbow prototype'
out.mkdir(exist_ok=True)
def follower(g,h,x,y):
 return client.min_distance_single(g,transform=T([-x,-y,0])@rotate(px,pz,rockerAngle(h)),return_name=True)
if __name__=='__main__':
 pin=mesh(arm_pair()[1][1]); rocker=mesh(rock());unit=tm.util.concatenate([pin,rocker])
 for y in [0,-3,-6]:
  print('dY',y,' pos dx= 0 .5 1 1.5 2 3 4 5 6 8 10 12 14 16 18 20')
  for h in [0,2,4,6,8,10,12,13]:
   print('%2.0f'%h,' '.join('%3.0f'%(10*max(-.1,follower(unit,h,x,y)[0]))for x in [0,.5,1,1.5,2,3,4,5,6,8,10,12,14,16,18,20]),flush=True)
