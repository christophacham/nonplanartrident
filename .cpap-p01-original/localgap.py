from examine import *
d=base()
g=read('PRight - swept riser')
m=mesh(g)
for k in ['H50','H56','duct34','H4','Nebula']:
 mg=tm.collision.CollisionManager()
 mg.add_object(k,d[k])
 w=m.copy()
 if k=='H50':w.apply_scale([-1,1,1])
 hit,pp=mg.in_collision_single(w,return_data=True)
 if hit:
  pts=np.array([i.point for i in pp])
  print(k,pts.min(0),pts.max(0))
 else:print(k,mg.min_distance_single(w))
for z in [44,49,50,55,59,60,65,69,70,73.4,75,78,82,84,87,89,91,97]:
 p=tm.intersections.mesh_plane(m,[0,0,1],[0,0,z]).reshape(-1,3)
 print(z,np.r_[p.min(0)[:2],p.max(0)[:2]].round(2))
