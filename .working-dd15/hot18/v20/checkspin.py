from assets20 import *
for k in ['X','G']:
 p=mesh20(ids20[k][0])
 for a in [0,180,90,-90]:
  c=tm.collision.CollisionManager()
  c.add_object(k,p,tm.transformations.rotation_matrix(np.deg2rad(a),[0,0,1]))
  print(k,a,flush=True)
  for i in ['stock10','duct33','duct34','stock32_20','stock33_20','v20/front20','../s-1','../s1']:
   d=c.min_distance_single(mesh20(i))
   if d<1.9:
    print(i,round(d,3),flush=True)
    if d<.0005:
     b,n=c.in_collision_single(mesh20(i),return_data=True)
     if n:
      v=np.array([q.point for q in n]);print(v.min(0).round(2),v.max(0).round(2),flush=True)
