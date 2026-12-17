from cfg import *
from functools import lru_cache
M=lru_cache(None)(msh)
def minimum(group,k,r=.75):
 x=(-.035602 if k=='D' else 0); z=(-.6397993 if k=='B' else 0)
 def one(t):
  v=M(t).vertices.copy();v-=np.array([x,0,z]);rad=np.hypot(v[:,0],v[:,1])-r
  a=np.rad2deg(np.arctan2(np.maximum(v[:,2],0),np.maximum(1e-7,rad)));a[(rad<.0004)|(v[:,2]<.0004)]=90
  i=int(np.argmin(a));return [round(float(a[i]),3),t,v[i].round(3).tolist()]
 return min(one(t) for t in group)
def dist(group,obs):
 a=tm.collision.CollisionManager()
 for t in group:a.add_object(t,M(t))
 b=tm.collision.CollisionManager()
 for t in obs:b.add_object(t,M(t))
 d,n=a.min_distance_other(b,return_names=True)
 return round(d,4),n,sorted(a.in_collision_other(b,return_names=True)[1])
def run(k):
 allp=hot[k]+fixed+[mount[k]]+fast[k]
 n=minimum(allp,k);no=minimum([i for i in allp if i!=soc[k]],k)
 rim=[.6914,.5001,.3151,.4637][codes.index(k)]
 print(k,n,no,'true',minimum(allp,k,rim),minimum([i for i in allp if i!=soc[k]],k,rim),'hot',minimum([i for i in hot[k] if i!=soc[k]],k),'sock',minimum([soc[k]],k),'cover',minimum(['../flush'],k),'duct',minimum(['duct33','duct34'],k),flush=True)
 for obs in [['stock10'],['duct33','duct34'],['stock32','stock33'],['../flush'],['../s-1','../s1'],[mount[k]]]:
  print(k,*dist(hot[k],obs),flush=True)
 if k=='R':
  for i in (11,12,13,15):mm(tr(rd('R'+str(i)),z=21,r=-75)).export('lead'+str(i)+'.stl')
  print('R wires',dist(['lead'+str(i) for i in [11,12,13,15]],['stock10','../flush','duct33','duct34','stock32','stock33']))
 print('mount',k,dist([mount[k]],['stock10','stock32','../flush','duct33','duct34','../upper0','../upper1','../upper3','../upper4','stock45','stock19']))
 if k!='B':print('screws',k,dist(fast[k],[mount[k],'stock19','stock45']))
 return [n,no]
res={k:run(k) for k in codes}
Path('res.json').write_text(json.dumps(res))
