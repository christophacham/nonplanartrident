"""74 | DownDraft dual-purpose clamp. Dimensions in mm in the DD17 coordinate system."""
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
def bridge():
 # Smooth swept shoulder into the M3 registration eyes. Datum faces touch the unmodified wave cover.
 w=cq.Workplane(plane([0,LIP,0],X,-Y)).moveTo(-5.2,22.05).lineTo(5.2,22.05)
 w=w.bezier([(10.2,22.05),(12.9,23.36),(16.135,23.36)],includeCurrent=True)
 w=w.threePointArc((20.05,19.445),(16.135,15.53)).bezier([(12,15.53),(11,12.12),(6.65,12.12)],includeCurrent=True)
 w=w.lineTo(-6.65,12.12).bezier([(-11,12.12),(-12,15.53),(-16.135,15.53)],includeCurrent=True).threePointArc((-20.05,19.445),(-16.135,23.36))
 w=w.bezier([(-12.9,23.36),(-10.2,22.05),(-5.2,22.05)],includeCurrent=True)
 g=taper(w.close().extrude(2.15).val(),front,.42)
 for side in [-1,1]:
  p=np.array([16.135*side,LIP,19.445])
  boss=cyl(p,Y,2.63,1.55).fuse(cq.Solid.makeCone(2.63,2.38,.26,tuple(p+1.55*Y),tuple(Y)))
  g=g.fuse(boss)
  g=g.cut(cyl(p-3*Y,Y,1.78,6),cq.Solid.makeCone(2.34,1.78,.57,tuple(p-2.16*Y),tuple(Y)))
  # counterbore is decorative, with a full shoulder for the M2 head
  q=np.array([side*S,front,H])
  g=g.cut(cyl(q-Y,Y,1.16,5),cyl(q-.02*Y,Y,2.13,.26))
 # three small recessed parallel grooves
 for x in [-2.4,0,2.4]:
  g=g.cut(B([x,front,17.05],[1.05,4.6,.88],.5,x=.955*X+.296*Z,n=-Y))
 return g.clean()
def carrier():
 # Back saddle with a shallow semi-round keel and raised contact surfaces
 g=B([0,BACK+2.88,16.62],[19.9,9.64,5.76],1.45,x=X,n=-Y)
 g=taper(g,BACK+5.76,.42)
 # Thin lower edge at the rear of the wave cover
 barrel=cylZ(.12,3.77,10.6)
 barrel=barrel.chamfer(.31,None,[e for e in barrel.Edges()if e.Center().z<.13])
 g=g.fuse(lens(barrel))
 # Fair the transition between barrel and saddle
 stem=B([0,-21.12,14.96],[8.12,7.76,4.95],2.28,x=X,n=-Y)
 g=g.fuse(stem).clean()
 # seat for head and clearance for the tail
 tunnel=cylZ(-.5,2.97,4.5).fuse(B([0,0,8.45],[5.08,4.0,9.65],.53))
 g=g.cut(lens(tunnel))
 # lead bend, radius relief and open cord trough
 g=g.cut(B([0,-24.77,19.83],[5.08,3.75,9.5],.88))
 g=g.cut(B([6.3,-24.27,21.85],[2.70,5.54,13],1.25,x=Y,n=X))
 g=g.cut(B([6.66,-24.2,18.02],[2.5,.92,9],.38,x=X,n=Y))
 g=g.cut(B([6.66,-27.02,20.1],[2.5,5.25,1.92],.37,x=X,n=Y))
 g=g.cut(B([6.66,-24,22.25],[2.50,3.26,8],.34,x=X,n=Y))
 # Two opposing holes for removable silicone retention
 g=g.cut(lens(cyl([-6,0,2.74],X,.69,12)))
 for side in [-1,1]:
  p=np.array([side*S,BACK,H])
  g=g.cut(cyl(p-Y,Y,1.16,8))
  g=g.cut(hexagon([side*S,-25.42,H],2.14,6))
 return g.clean()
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
def fasteners():
 for s,k in [(-1,'L'),(1,'R')]:
  p=np.array([s*S,front+.24,H])
  m=cyl(p,Y,.99,8).fuse(cyl(p-2*Y,Y,1.90,2))
  m=m.chamfer(.16,None,[e for e in m.Edges() if e.Center().y<p[1]-1.98])
  m=m.cut(hexagon(p-2.1*Y,.757,1.18))
  yield 'M2x8 socket '+k,m,'8797a4'
  b=np.array([s*S,-25.42,H])
  yield 'M2 hex nut '+k,hexagon(b,2,1.6).cut(cyl(b-.1*Y,Y,1.01,2)),hardware
def leadparts():
 # Local breakout. Terminate the reference lead at the open side of the saddle.
 rad=.135
 for i,(x,s,c,z1,ye) in enumerate([(-1.5,1,'cb5044',20.34,-24.12),(-.5,1,'ddac48',19.80,-24.10),(-1.31,-1,'f0eee8',20.36,-24.62),(0,-1,'249580',19.98,-24.7),(1.31,-1,'333742',19.62,-24.53)]):
  l=P+x*X+s*.51*U
  p=l+D*10.32
  y=-25.66 if s<0 else -24.80
  pts=[l+D*9.12,l+D*9.85,p,[x,y,p[2]+.66],[x,y,17.54],[x+.27,y,18.7],[x+.98,ye+(y-ye)*.61,z1-.22],[3.1,ye,z1],[4.3,ye,z1],[5.02,ye,z1]]
  yield 'Flex core '+str(i+1),wires(pts,rad),c
 # Dark grey sleeve, right exit
 yield 'Lead jacket',cyl([4.65,-24.32,20.00],X,.86,5.68).cut(cyl([4.6,-24.32,20],X,.69,.87)),'26343c'
 for k,x in enumerate([6.31,7.01]):
  w=cq.Workplane(plane([x,0,0],Y,X)).moveTo(-25.87,18.02).lineTo(-21.52,18.02).radiusArc((-20.94,18.60),-.58).lineTo(-20.94,20.49).radiusArc((-21.52,21.07),-.58).lineTo(-25.87,21.07).radiusArc((-26.45,20.49),-.58).lineTo(-26.45,18.60).radiusArc((-25.87,18.02),-.58).wire().val()
  yield 'Lacing pass '+str(k+1),cq.Workplane(plane([x,-25.87,18.02],X,Y)).circle(.20).sweep(w,isFrenet=True).val(),'b18445'

def parts():
 yield '74-01 Front clamp',bridge(),face
 yield '74-02 Camera cradle',carrier(),'3d4e59'
 yield from fasteners()
 yield from leadparts()
 for n,g,c in camera():yield 'EZON '+n,lens(g),c
def tess(g):
 v,f=g.tessellate(.006,.113);return np.array([p.toTuple()for p in v]),np.array(f)
if __name__=='__main__':
 for n,g,c in parts():print(n,g.isValid(),len(g.Solids()),bb(g).flatten().round(2),flush=True)
