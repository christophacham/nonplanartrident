from cartridge import *
from check import *
p=pickle.load(open('groups.pkl','rb'));l=p['Loom']
for n,c,m in [l[-1]]:
 m1=cm([(n,c,m)])
 for tag,_,h in p['Heatsink cooling']:
  r,d=m1.in_collision_single(h,return_data=True)
  if r:
    t=np.array([v.point for v in d]);print('HIT',n,tag,len(d),t.min(0).round(3),t.max(0).round(3),flush=True)
