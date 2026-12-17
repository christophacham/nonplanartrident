"""76 | DownDraft one-piece snap cover. Dimensions in mm in the DD17 coordinate system."""
import cadquery as cq,numpy as np,math,pickle
from pathlib import Path
X,Y,Z=np.eye(3)
LIP=-29.40277112;BACK=-27.10277112
front=LIP-2.15; S=6.65; H=14.55
tip=np.array([0,0,-.6398])
P=tip+[0,-16,10.5]; D=(P-tip)/np.linalg.norm(P-tip);U=np.cross(D,X)
datum=np.array([-195.004,153.251,-204.809])
black='232c37';hardware='84919a';face='273748';red='cb3a2b';brass='c18b45';teal='149591'
def plane(p,x=X,n=Z):return cq.Plane(origin=tuple(p),xDir=tuple(x),normal=tuple(n))
loc=plane(P,X,D).location
def lens(g):return g.moved(loc)
def B(p,s,r=0,x=X,n=Z):
 w=cq.Workplane(plane(p,x,n)).box(*s)
 if r:w=w.edges(cq.selectors.ParallelDirSelector(cq.Vector(*n))).fillet(r)
 return w.val()
def cube(a,b,r=0,x=X,n=Z):return B((np.array(a)+b)/2,np.array(b)-a,r,x,n)
def cyl(p,n,r,l):return cq.Solid.makeCylinder(r,l,tuple(p),tuple(n))
def cylZ(z,r,l):return cyl([0,0,z],Z,r,l)
def ring(z,r,i,l):return cylZ(z,r,l).cut(cylZ(z-.1,i,l+.2))
def wires(points,rad):
 p=np.array(points,float)
 edge=cq.Edge.makeSpline([cq.Vector(*k) for k in p])
 return cq.Workplane(plane(p[0],np.cross([0,.1,1],edge.tangentAt(0).toTuple()),edge.tangentAt(0).toTuple())).circle(rad).sweep(cq.Wire.assembleEdges([edge]),isFrenet=True).val()
def hexagon(p,r,l,n=Y,x=Z):
 return cq.Workplane(plane(p,x,n)).polygon(6,2*r/np.cos(np.pi/6)).extrude(l).val()
def bb(s):
 b=s.BoundingBox();return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def taper(g,y,s):
 es=[e for e in g.Edges()if abs(e.BoundingBox().ymin-y)<1e-5 and abs(e.BoundingBox().ymax-y)<1e-5]
 return g.chamfer(s,None,es)
def camera():
 # z=0 at LED faces. Local +Z points back towards solder pads.
 yield 'Optical glass',cylZ(.025,1.29,.40),'134d61'
 yield 'Black bezel',ring(.03,1.6,1.3,.42),'101920'
 yield 'Ring board',ring(.45,2.72,1.28,.48),'393d42'
 yield 'Objective',cylZ(.93,2.22,1.67).fuse(cylZ(2.60,2.66,.50),cylZ(3.1,2.39,.8)),black
 for i in range(6):
  a=np.radians(i*60+90);u=np.array([np.cos(a),np.sin(a),0])
  yield 'Emitter %d'%(i+1),B(2.135*u+.225*Z,[.78,1.37,.45],.11,x=u),'fff6d9'
  yield 'Phosphor %d'%(i+1),B(2.135*u-.018*Z,[.50,1.09,.036],.085,x=u),'ffcb47'
 yield 'Sensor backing',B([0,0,4.25],[4.20,3.22,.7],.18),black
 yield 'Rigid tail PCB',B([0,0,7.3],[4.26,5.4,.52],.12,x=X,n=Y),'174b41'
 yield 'USB controller',B([0,.72,6.02],[3.25,2.36,.92],.12,x=X,n=Y),'303641'
 for i in range(3):
  yield 'SMD %d'%i,B([-1.22+i*1.22,-.54,6.14],[.74,1.18,.56],.06,x=X,n=Y),'c3ae90'
 for i,x in enumerate([-1.5,-.50,.50,1.50]):
  yield 'Top pad %d'%i,B([x,.291,9.12],[.74,1.42,.062],.06,x=X,n=Y),'d9ab58'
 for i,x in enumerate([-1.31,0,1.31]):
  yield 'Reverse pad %d'%i,B([x,-.291,9.12],[.86,1.42,.062],.06,x=X,n=Y),'d9ab58'
def leadparts():
 # Local breakout. Terminate the reference lead at the open side of the saddle.
 rad=.135
 for i,(x,s,c,z1,ye) in enumerate([(-1.5,1,'cb5044',20.34,-24.12),(-.5,1,'ddac48',19.80,-24.10),(-1.31,-1,'f0eee8',20.36,-24.62),(0,-1,'249580',19.98,-24.7),(1.31,-1,'333742',19.62,-24.53)]):
  l=P+x*X+s*.51*U
  p=l+D*10.32
  y=-25.66 if s<0 else -24.80
  pts=[l+D*9.12,l+D*9.85,p,[x,y,p[2]+.66],[x,y,17.54],[x+.27,y,18.7],[x+.98,ye+(y-ye)*.61,z1-.22],[3.1,ye,z1],[4.3,ye,z1],[5.02,ye,z1]]
  yield 'Flex core '+str(i+1),wires(pts,rad),c
 yield 'Lead jacket',cyl([4.65,-24.32,20.00],X,.80,1.85).cut(cyl([4.6,-24.32,20],X,.69,.87)),'26343c'
import trimesh as tm
target=tip+np.array([0,-1,-.2])
D=(P-target)/np.linalg.norm(P-target);U=np.cross(D,X)

tr=plane(P,X,D).location
def mount(g):return g.moved(tr)
def base():
 # Blend a single tapered hood into the bottom of the original skin.
 rings=[]
 for d,rx,ry in [(-.22,3.58,3.58),(.18,3.92,3.92),(1.6,4.04,4.01),(3.4,4.13,4.03),(6.6,5.31,4.10),(10,8.25,4.40),(13.7,10.1,4.52),(17,10.7,4.52),(21,10.75,4.52)]:
  rings.append(cq.Workplane('XY',origin=(0,0,d)).ellipse(rx,ry).val())
 shell=mount(cq.Solid.makeLoft(rings)).intersect(B([0,LIP+13.68,11],[24,28,21.1]))
 spine=taper(B([.35,-24.64,17.89],[16.8,6.75,7.18],2.16,x=X,n=-Y),-21.05,.5)
 return shell.fuse(spine).clean()
def cavity(code):
 tail=B([0,0,8.55],[5.12,4.12,9.50],.52)
 bore=cylZ(-1,2.97,5.1).fuse(cq.Solid.makeCone(3.31,2.97,.38,(0,0,-.24)),tail)
 if code=='B':
  bore=bore.fuse(B([0,4.8,1.47],[5.90,9.6,5.26]),B([0,4.8,8.45],[5.12,9.6,9.6]))
 if code=='C':
  bore=bore.fuse(B([0,5.1,5.96],[2.45,14.7,10.2],.42,x=X,n=Y))
  for i in [-1,1]:
   # Relieve a socket wall longitudinally. Outer air gap and two opening reliefs.

   bore=bore.fuse(B([i*7.7,0,3.48],[4.35,10.3,8.0],.70,x=Y,n=X))
   for j in [-1,1]:bore=bore.fuse(B([i*6.2,j*1.71,3.41],[.80,10.15,10.4],.39,x=Y,n=X))
   bore=bore.fuse(B([i*3.5,0,-.42],[3.4,3.5,1.82]))
   bore=bore.fuse(B([i*3.235,0,4.94],[1.51,2.85,9.04]))
 return mount(bore)
def spring(i):
 # Plane x,z profile. Rounded lead-in, then short ledge behind the front collar
 a=[(3.39,.49),(3.68,.49),(3.68,9.74),(2.79,9.74),(2.79,3.03),(2.94,2.76),(2.94,2.41),(2.34,2.21),(2.34,1.61)]
 w=cq.Workplane(plane([0,1.27,0],X,-Y)).polyline([(x*i,z)for x,z in a]).close().extrude(2.54)
 return mount(w.edges('|Y').fillet(.105).val())
def design(code):
 shell=base()
 if code=='B':
  for i in [-1,1]:shell=shell.cut(mount(B([i*3.60,4,2.1],[2.3,5,5.1])))
 if code=='A':
  shell=shell.cut(mount(cyl([-6,0,2.7],X,.70,12)))
 shell=shell.cut(cavity(code))
 if code=='C':
  for s in [-1,1]:shell=shell.fuse(spring(s))
 if code=='B':
  for s in [-1,1]:shell=shell.fuse(mount(B([s*3.04,1.20,1.87],[.98,1.75,1.08],.25)))
 shell=shell.cut(B([0,-24.70,20.01],[5.3,3.9,9.56],.88))
 shell=shell.cut(B([6.3,-24.27,21.85],[2.70,5.6,13],1.24,x=Y,n=X)).clean()
 return shell
def mesh(g):
 v,f=g.tessellate(.013,.15);return tm.Trimesh([p.toTuple() for p in v],f)
def unit(x):return x/np.linalg.norm(x)
def curved(pts,rad,fillet=.55):
 pts=np.array(pts)
 edges=[];p=pts[0]
 for a,b,c in zip(pts,pts[1:],pts[2:]):
  u=unit(a-b);v=unit(c-b);f=math.tan(.5*math.acos(np.clip(-u@v,-1,1)))
  if f<.001:continue
  t=min(fillet*f,np.linalg.norm(a-b)*.45,np.linalg.norm(c-b)*.45)
  r=t/f;w=unit(u+v);m=b+w*(math.hypot(t,r)-r)
  q=b+u*t
  edges.append(cq.Edge.makeLine(tuple(p),tuple(q)))
  p=b+v*t
  edges.append(cq.Edge.makeThreePointArc(tuple(q),tuple(m),tuple(p)))
 edges.append(cq.Edge.makeLine(tuple(p),tuple(pts[-1])))
 d=unit(pts[1]-pts[0])
 return cq.Workplane(plane(pts[0],np.cross(d,[.3,.34,.51]),d)).circle(rad).sweep(cq.Wire.assembleEdges(edges),isFrenet=True).val()

source=Path(__file__).resolve().parent
dest=source/'Generated'
dest.mkdir(exist_ok=True)
def make(code):
 g=design(code)
 org=cq.Shape.importBrep(str(source/'Original cover.brep'))
 r=org.fuse(g,tol=.000001).clean().cut(B([0,LIP-1.93,44],[100,4,110])).clean()
 assert r.isValid()and len(r.Solids())==1
 r.translate(tuple(datum)).exportStep(str(dest/(code+' cover.step')))
 m=mesh(r);m.update_faces(m.nondegenerate_faces(height=1e-7));m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
 assert m.is_volume and m.body_count==1
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X));m.apply_translation(-m.bounds[0])
 m.export(dest/(code+' cover.stl'))
 print(code,m.volume,m.extents)
def camera_ref():
 a=cq.Assembly(name='76 EZON camera')
 l=P-.51*U
 for k,g,c in [('EZON '+k,mount(g),c)for k,g,c in camera()]+list(leadparts()):
  if k=='Flex core 4':
   g=curved([l+D*9.12,l+D*11.49,[0,-25.66,17.78],[.74,-25.4,19.60],[1.73,-24.91,19.95],[3.11,-24.7,19.98],[5.02,-24.7,19.98]],.131,.86)
  a.add(g.Solids()[0].translate(tuple(datum)),name=k,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
 a.export(str(dest/'76 EZON camera.step'))
if __name__=='__main__':
 import sys
 make('C')
 camera_ref()
 if '--trials' in sys.argv:
  for k in 'AB':make(k)
