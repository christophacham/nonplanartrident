"""Camera and fixture generator. Dimensions in mm. Lens at origin, cable along local +Z."""
from pathlib import Path
import cadquery as cq,numpy as np,pickle,math
from positions import axes,setup
X,Y,Z=np.eye(3)
metal='94a4ac'
ring='445260'
def unit(p):return p/np.linalg.norm(p)
def plane(p,x,n):return cq.Plane(origin=tuple(p),xDir=tuple(x),normal=tuple(n))
def B(p,s,r=0,x=X,n=Z):
 a=cq.Workplane(plane(p,x,n)).box(*s)
 if r:a=a.edges(cq.selectors.ParallelDirSelector(cq.Vector(*n))).fillet(r)
 return a.val()
def cylinder(r,z,l):return cq.Solid.makeCylinder(r,l,(0,0,z))
def cyl(p,n,r,l):return cq.Solid.makeCylinder(r,l,tuple(p),tuple(n))
def arc(s,r):return s.fillet(r,s.Edges())
def box(g):
 b=g.BoundingBox()
 return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def tess(g):
 v,f=g.tessellate(.015,.16)
 return np.array([p.toTuple()for p in v]),np.array(f)

case='202630';edge='353f49';grip='191e25';black='111720';metal='9aaab5';brass='bd8f4f';glass='096580';red='d93c32';dark='26394a'
def camera():
 # Lens
 for label,r,t,b,col in [('Lens hood',15.5,0,7.6,case),('Front bevel',15,7.6,.8,edge),('Focus ring',15.45,8.4,8.6,grip),('Index band',14.85,17,1.2,edge),('Zoom ring',15.35,18.2,8.1,case),('CS adapter',14.9,26.3,4,grip),('Silver collar',16,30.3,1.8,metal),('Receiver',16.6,32.1,5.4,case)]:
  g=cylinder(r,t,b)
  if t==0:g=g.cut(cylinder(13.6,-1,4.3));g=g.chamfer(.4,None,[e for e in g.Edges() if e.Center().z<.01])
  yield label,g,col
 yield 'Inside rim',cylinder(13.5,1.1,2.2).cut(cylinder(11.65,.5,4)),black
 yield 'Front element',cylinder(11.6,1.65,1.65).fuse(cq.Solid.makeSphere(60,(0,0,60.55),angleDegrees1=-90).intersect(cylinder(11.6,.3,1.5))),glass
 for i,(t,r,ang) in enumerate([(12.9,15.45,53),(22.25,15.35,89)]):
  a=np.radians(ang);n=np.array([np.cos(a),np.sin(a),0])
  g=cyl(t*Z+r*n,n,1.03,3.1).fuse(cyl(t*Z+(r+3.1)*n,n,2.05,4))
  g=g.cut(B(t*Z+(r+7.03)*n,[.6,6,1],x=Z,n=n))
  yield ['Focus lock','Zoom lock'][i],g,metal
 yield 'Bore lock',cyl(Z*34.7+16.6*X,X,1.45,1.85),metal
 # Three housing sections with fine black seams.
 for label,z,l,w,col in [('Front cap',37.5,11.2,40,case),('Front seam',48.7,.45,39.4,black),('Electronics',49.15,25.7,40,edge),('Back seam',74.85,.45,39.4,black),('Rear cap',75.3,11.2,40,case)]:
  g=B([0,0,z+l/2],[w,w,l],4.2)
  if z in (37.5,75.3):
   face=z if z==37.5 else z+l
   g=g.fillet(.9,[e for e in g.Edges() if abs(e.Center().z-face)<.01])
  if label=='Electronics':g=g.cut(cyl([0,-21,62],Y,3.23,5.5))
  yield label,g,col
 boss=B([0,-22.5,62],[20,20,5],2.2,x=X,n=Y).cut(cyl([0,-26,62],Y,3.23,7))
 for i in [-1,1]:
  boss=boss.cut(cyl([11*i,-26,62],Y,3,7))
  for j in [-1,1]:
   q=np.array([i*6.6,-25,62+j*6.6])
   boss=boss.cut(cyl(q-Y,Y,2.3,2.4))
   head=cyl(q+.16*Y,Y,2.14,1.24).cut(B(q,[.58,1.3,3.05]),B(q,[3.05,1.3,.58]))
   yield f'Shoe screw {i} {j}',head,black
 yield 'Mount shoe',boss,case
 for i in [-1,1]:
  for j in [-1,1]:
   p=np.array([15*i,15*j,86.5])
   yield f'Rear screw {i} {j}',cyl(p,Z,1.9,.8).cut(B(p+.8*Z,[.58,3,.75]),B(p+.8*Z,[3,.58,.75])),grip
 yield 'Grommet',cylinder(4.8,86.5,1.6).fuse(cq.Solid.makeCone(3.9,2.85,7,(0,0,88.1))),grip
 yield 'USB lead stub',cylinder(2.1,95.1,25),black
