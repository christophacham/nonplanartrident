from check import *
from itertools import combinations
p=get('groups')
car=get('alps')
h=get('head')
d=h[:2]
def drawlabel(tag,n,m):
 r=cm(n);w=cm(m)
 ok,wh=r.in_collision_other(w,return_names=True)
 if ok:print(tag,'HIT',wh,flush=True)
 else:print(tag,w.min_distance_other(r,return_names=True),flush=True)
if __name__=='__main__':
 print('ANGLES',metric(combine(car)),metric(combine(h+car)),flush=True)
 for (i,g),(j,k) in combinations(p.items(),2):
  drawlabel(i+'/'+j,g,k)
 drawlabel('docks without silicone blade',dock().filtered(lambda x:'wiper' not in x),car)
 drawlabel('vs whole receiver',h,car)
 drawlabel('vs ducts alone',d,car)
 drawlabel('vs cassette at adjacent bay',h,[(n,c,m.copy().apply_translation([-60,0,0])) for n,c,m in car])
