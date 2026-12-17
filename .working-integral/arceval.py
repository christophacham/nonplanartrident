from info import *
from straight import *
s=read(home/'crown')
t=read(home/'passupper9')
g=s.fuse(trunk(10.05,154.1,35).intersect(cyl((-35,18,166),X,12,1.45).rotate((0,18,0),(0,18,1),-44)) if False else cyl((-35,18,166),X,10.6,1.52).rotate((0,18,0),(0,18,1),-44),*[octs([(i*32.1,7.25,z,11.1,11.1,2.36,0) for z in [96.8,97.64]]) for i in [-1,1]],tol=.00001)
print('cap',g.isValid(),len(g.Solids()),len(g.Shells()),[round(cq.Solid.makeSolid(h).Volume()) for h in g.Shells()],flush=True)
