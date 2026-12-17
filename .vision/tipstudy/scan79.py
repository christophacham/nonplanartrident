from check78 import *
for i,t in enumerate(['CPAP','Dual']):
 ob=head(t)|lead
 c=CollisionManager()
 for k,g in ob.items():
  if g.bounds[0,2]<28:c.add_object(k,g)
 for side in [1,-1]:
  for y1,y2 in [(3.10,5.98),(3.10,5.70),(3.10,5.95)]:
   m=mesh(optic(b([side*7.6,(y1+y2)*.5,depth],[3.2,6.65,y2-y1],.44,x=X,n=Y)))
   print(t,side,y2,c.min_distance_single(m,return_name=True))
