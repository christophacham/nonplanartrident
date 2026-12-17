from scene39 import *
from itertools import combinations
import csv, time
ff,mm,_=bodies()
print('start',flush=True)
shuttle=carriage()
def nearby(g,h):
 a=bounds(g);b=bounds(h)
 return min(a[3:]-b[:3])>.0001 and min(b[3:]-a[:3])>.0001
for h in [-.25,0.,.25,1,3,5.5,9,11]:
 sh=shuttle.translate(tuple(slide(h)))
 print('carriage gap',h,sh.distance(post()),sh.intersect(post()).Volume(),flush=True)
for n,g,c in ff+mm:
 if n in ['station','shuttle']:continue
 if n in ['guide 1','guide 2','spring stud','moving stud']:
  a=bounds(g)
  front='guide ' in n or 'pin clamp' in n
  # straight tool envelope for the appropriate hex bit
  tip=cyl(((a[0]+a[3])/2,a[1]-.05 if front else a[4]+.05,(a[2]+a[5])/2),(0,-1 if front else 1,0),.55 if 'pin' in n else 1.46,54)
  print('tool',n,[(j,round(tip.intersect(b).Volume(),5)) for j,b,_ in ff+mm if j!=n and nearby(tip,b) and tip.intersect(b).Volume()>.00001])
for h in [0.,11.]:
 adj=ff+[(n,v.translate(tuple(slide(h))),co)for n,v,co in mm]
 tip=cyl((nx+h,cy,top+h+3.01),Z,1.47,64)
 print('axial drive',h,[n for n,v,c in adj if nearby(v,tip) and v.intersect(tip).Volume()>1.e-4])
for h in [0.,5.5,11.]:
 s=springpieces(h)[2][2]
 others={**meshgroup(ff),**{n:mesh(v).apply_translation(slide(h))for n,v,c in mm}}
 env=S.cm(others)
 print('coil',h,env.min_distance_single(mesh(s,.025),return_name=True),env.in_collision_single(mesh(s,.025),return_names=True),flush=True)
