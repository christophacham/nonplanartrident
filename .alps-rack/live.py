from contact import *
from scipy.spatial import cKDTree
l=stored('live');f=stored('frame');g=stored('moving')
u=bvh(combine(f))
v=bvh(combine(g))
h=bvh(combine(pickle.load(open(src/'head.pkl','rb'))))
print('T2 service line gaps, X -195 Y 153.251')
i=bvh(combine(l[4:6]))
print('Supports',dist(i,u,[0,0,0]))
print('Rack',dist(i,v,[0,-64,-198]))
print('Head',dist(i,h,[0,-153.251,0]))
print('Other tethers',dist(i,bvh(combine(l[0:4]+l[6:])),[0,0,0]))
for j,(name,c,r,q) in enumerate(routes(True,153.251)):
 if j in (4,5):
  print(name, q[0],q[-1],np.linalg.norm(np.diff(q,axis=0),axis=1).sum(),tethers._bend(q))
