from check78 import *
for k in ['33','34']:
 cm=CollisionManager();cm.add_object(k,fan[k]);m=fixed['31_1']
 hit,c=cm.in_collision_single(m,return_data=True);p=np.array([q.point for q in c]);print(k,hit,len(c),p.min(0),p.max(0))
 for u in [0,-.01,-.06]:
  tr=tm.transformations.translation_matrix([0,u,0])
  print(u,cm.min_distance_single(m,tr))
