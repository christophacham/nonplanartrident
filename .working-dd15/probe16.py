from common import *
import shapely as sp
g=cq.Shape.importBrep('src16.brep')
def sec(g,y):
 p=cq.Face.makePlane(150,150,(0,y,0),(0,1,0))
 for f in g.intersect(p).Faces():
  w=f.outerWire()
  pp=[np.array(p.toTuple())[::2] for p in w.sample(.006)[0]]
  if max(x[0] for x in pp)<10 or min(x[1] for x in pp)>24:continue
  coords=sp.LineString(pp).simplify(.06).coords
  print('y=',y, ' '.join('%.3f/%.3f'%(x,z) for x,z in coords if x>0 and z<24))
for y in [-29.38,-28.96,-26.,-18.8,-16.9]:
 sec(g,y)
for i,f in enumerate(g.Faces()):
 if i in [10,30,31,32,33,34,36]:
  print(i,'B',box(f).round(3))
  for e in f.Edges():
   print(e.geomType(), e.Length().round(2) if isinstance(e.Length(),np.floating) else round(e.Length(),3),np.round(e.startPoint().toTuple(),4), np.round(e.endPoint().toTuple(),4))
