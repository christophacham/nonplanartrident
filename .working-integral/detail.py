from body import *
from scipy.interpolate import CubicSpline
def draft(s):
 # 3 short creases on the solid shoulder. Rounded ends leave a continuous outside wall.
 y,z=s
 def center(t):return np.array([0.,y+13.7*t,z+7.8*t-2.8*sin(t*pi)])
 def pts():
  path=np.array([center(t)[1:] for t in np.linspace(0.,1.,28)])
  from shapely.geometry import LineString
  env=LineString(path).buffer(.72,resolution=6)
  return env.exterior.coords
 # smooth tangent side groove, aligned with the plane x - .085 z = c
 p0=pt((34.9,y,z));p1=pt((34.95,y+4.8,z-.45));p2=pt((35.05,y+8.8,z+1.25));p3=pt((35.35,y+15,z+7.65))
 a=cq.Edge.makeBezier([p0,p1,p2,p3])
 def f(x):
  return cq.Vector(x.y,x.z,0.)
 P=[(y,z),(y+4.8,z-.45),(y+8.8,z+1.25),(y+15,z+7.65)]
 aa=cq.Workplane('YZ',origin=(20,0,0)).moveTo(y,z-.72).bezier([(x,v-.72)for x,v in P[1:]],includeCurrent=True).threePointArc((y+15+.72,z+7.65),(y+15,z+7.65+.72)).bezier([(x,v+.72) for x,v in P[-2::-1]],includeCurrent=True).threePointArc((y-.72,z),(y,z-.72)).close().extrude(29).val()
 a=cq.Workplane('XZ',origin=(0,18,0)).polyline([(34.0,32),(37.27,69),(44,69),(44,32)]).close().extrude(48).val()
 return aa.intersect(a)
def finish(g):
 # the two plane shoulders are seating datums
 r=g
 for x,z,rx in [(16.135,19.445,2.75),(16.135,71.05748,2.53)]:
  b=cyl((x,14.43,z),Y,rx,.16983).cut(cyl((x,14.40,z),Y,1.76,.30))
  r=r.fuse(b,tol=1.e-5)
 return r.clean()
def deco(g):
 for i in range(3):
  tool=detailop(i)
  g=g.cut(tool)
  print('inlay',i,g.Volume(),g.isValid(),flush=True)
 return g
def detailop(i):return draft((-17.15+1.45*i,39.5+i*4.5))
if __name__=='__main__':
 k=sys.argv[1];g=finish(read(home/('shell'+k)));g=deco(g)
 print('face',g.Volume(),g.isValid(),len(g.Solids()),flush=True)
 save(g,home/('mark'+k));mesh(g).export(home/('mark'+k+'.stl'))
