from mount import *
from OCP.BRepAdaptor import BRepAdaptor_Surface
def clip(x0,x1,y0,y1,z0,z1):
 return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,(x0,y0,z0))
old=rd('../../flush')
x0=-.02970607
def sect(g):
 for z in [19,21,22,23.15,23.8,25,27,35,47.75,48.5,49.7,51.5,55,58,59,60,61,66,70,70.7,71]:
  a=g.intersect(clip(-.05,.07,-31,-12,z,z+.035))
  print(z,[box(j)[2:4].round(3).tolist() for j in a.Solids()],flush=True)
if __name__=='__main__':
 sect(old)
 for f in old.Faces():
  b=box(f)
  if b[0]>-10 and b[1]<10 and b[4]>55 and b[5]<71 and b[2]<-29 and b[5]-b[4]>.03:print(f.geomType(),b.round(2))
