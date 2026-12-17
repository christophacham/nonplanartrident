from cartridge import *
from check import *
prev=pickle.load(open('groups.pkl','rb'))
prev['Loom']=loom()
for n,c,m in prev['Loom']:
 print(n,m.bounds.round(3).flatten(),m.volume,m.is_volume,len(m.faces),flush=True)
 m1=cm([(n,c,m)])
 for block,l in prev.items():
  for tag,_,h in l:
   if n==tag or np.any(np.minimum(m.bounds[1],h.bounds[1])-np.maximum(m.bounds[0],h.bounds[0])<-.01): continue
   r,d=m1.in_collision_single(h,return_data=True)
   if r: 
    t=np.array([v.point for v in d]);print('HIT',n,tag,len(d),t.min(0).round(3),t.max(0).round(3),flush=True)
