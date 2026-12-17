from cfg import *
a=tm.collision.CollisionManager()
for i in ['stock10','duct33','duct34','../flush','stock32','stock33','../s-1','../s1']:a.add_object(i,msh(i))
for k in 'DR':
 obs=hot[k]+(['lead'+str(i) for i in (11,12,13,15)] if k=='R' else [])
 for ang in (90,180,270):
  A=tm.transformations.rotation_matrix(np.radians(ang),[0,0,1])
  for i in obs:
   m=msh(i)
   d,n=a.min_distance_single(m,A,return_name=True)
   if d<2.5:print(k,ang,i,round(d,4),n,a.in_collision_single(m,A,return_names=True)[1],flush=True)
