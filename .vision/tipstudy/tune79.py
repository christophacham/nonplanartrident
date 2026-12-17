from access79 import *
g=kit['Cover'];cm=CollisionManager();cm.add_object('Cover',g)
for name,m in [('strip',kit['Bridge - 1 mm stainless']),('pad',mesh(optic(b([0,deck-.325,2.54],[3.18,2.18,.65],.15,x=X,n=Y))))]:
 for step in ['lower','slide','seat']:
  bad=[]
  for a,p in motions():
   if a!=step:continue
   hit,cl=cm.in_collision_single(m,transform=p,return_data=True)
   if hit:
    z=(np.array([u.point for u in cl])-P)@np.array([X,U,D]).T
    bad.append((p[:3,3]@X,p[:3,3]@U,z.min(0),z.max(0)))
  print(name,step,len(bad),bad[:1],bad[-1:],flush=True)
