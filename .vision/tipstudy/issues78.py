from check78 import *
parts=models()
for k,q in [('33',fan['33']),('34',fan['34']),('NC76',lead['NC76'])]:
 for n,m in parts.items():
  c=CollisionManager();c.add_object(k,q);hit,dat=c.in_collision_single(m,return_data=True)
  if not hit:continue
  p=np.array([d.point for d in dat]);print(k,n,len(dat),p.min(0),p.max(0))
  for i in range(8,83,5):
   a=p[(p[:,2]>=i)&(p[:,2]<i+5)]
   if len(a):print(i,np.round(a.min(0),3),np.round(a.max(0),3))
