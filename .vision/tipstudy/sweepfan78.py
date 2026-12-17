from head import *
c=tm.collision.CollisionManager()
for k,q in fan.items():c.add_object(k,q)
m=fixed['31_1']
for dy in [-.15,-.32,-.4,-.42,-.5,-.65,-.85,-1.,-1.25,-1.6,-2]:
 print(dy,c.min_distance_single(m,tm.transformations.translation_matrix([0,dy,0])))
