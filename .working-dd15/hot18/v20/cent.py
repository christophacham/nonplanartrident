from mount import *
def clip(x0,x1,y0,y1,z0,z1):
 return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,(x0,y0,z0))
for n in [0,134,136]:
 g=rd('../../flush') if not n else at(n)
 for x in [0,7,12.77,13.45,14.8]:
  a=g.intersect(clip(x,x+.03,-31,-12,18.5,76))
  print(n,x,[box(j)[2:].round(3).tolist() for j in a.Solids()],flush=True)
