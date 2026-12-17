from revise42 import *
eco=cq.Shape.importBrep('eco.brep').Solids()[15]
from shapely.geometry import Polygon
from shapely.ops import unary_union
planes=[]
for f in eco.Faces():
 bb=bbox(f)
 if abs(bb[1]-380)<.001 and abs(bb[4]-380)<.001:
  def wpts(w):
   W=[]
   for e in w.Edges():
    pts=[(p.x,p.z) for p in (e.positionAt(j)for j in np.linspace(0,1,25))]
    if W and np.linalg.norm(np.subtract(W[-1],pts[-1]))<np.linalg.norm(np.subtract(W[-1],pts[0])):pts.reverse()
    W+=pts
   return W
  planes.append(Polygon(wpts(f.outerWire()),[wpts(w)for w in f.innerWires()]).buffer(0))
  print(bb,f.Area(),planes[-1].area)
from shapely.geometry import box
u=unary_union(planes)
for z in range(-412,-491,-3):
 a=[]
 for x in range(-176,-154):
  p=box(x-5.8,z-5.8,x+5.8,z+5.8)
  if u.intersection(p).area>134.5:a.append(x)
 if a:print('covered',z,min(a),max(a),len(a))
