from examine import *
d=base()
for k,(g,col,loc) in getParts(*sys.argv[1:]).items():
 mgr=tm.collision.CollisionManager()
 for n,m in d.items():mgr.add_object(n,m)
 m=mesh(g)
 hit,pairs,data=mgr.in_collision_single(m,return_names=True,return_data=True)
 for n in pairs:
  pts=np.array([i.point for i in data if n in i.names])
  print(k,n,pts.shape,pts.min(0).round(2),pts.max(0).round(2),flush=True)
