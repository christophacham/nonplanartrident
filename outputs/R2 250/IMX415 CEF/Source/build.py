"""Camera and fixture generator. Dimensions in mm. Lens at origin, cable along local +Z."""
from pathlib import Path
import cadquery as cq,numpy as np,pickle,math
from imxpose import axes,setup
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
def screws(h,n):
 for j,a in enumerate(h):
  x=X if n[2] else Z
  s=cyl(a-4*n,n,1.49,8).fuse(cyl(a+4*n,n,2.8,1.7))
  s=s.fillet(.85,[e for e in s.Edges() if np.dot(np.array(e.Center().toTuple())-a,n)>5.69])
  s=s.cut(cq.Workplane(plane(a+4.55*n,x,n)).polygon(6,2.31).extrude(2).val())
  yield 'M3x8 '+str(j+1),s,metal
  yield 'Slot nut '+str(j+1),B(a-3.1*n,[9.8,7.8,2.2],.55,x=x,n=n).cut(cyl(a-6*n,n,1.51,6)),ring
def box(g):
 b=g.BoundingBox()
 return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def tess(g):
 v,f=g.tessellate(.015,.16)
 return np.array([p.toTuple()for p in v]),np.array(f)

out=Path('Generated');pr=out/'Print';pr.mkdir(parents=True,exist_ok=True)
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
def bridge(a,b,top1,top2,bot1,bot2,width):
 a,b=np.array(a,float),np.array(b,float);direc=unit(b-a);L=np.linalg.norm(b-a);nd=np.cross(direc,Z)
 return cq.Workplane(plane(a-nd*width/2,direc,nd)).polyline([(0,top1),(L,top2),(L,bot2),(0,bot1)]).close().extrude(width).val()
def mount(k):
 p,R=axes(k);loc=plane(p,R[:,0],R[:,2]).location
 def at(s):return s.moved(loc)
 # plate, +X of right post slightly offset in original assembly
 a=np.array([-390.,-9.99970015,0]) if k=='E' else np.array([-.00029985,-10.,0])
 n=-Y
 pad=at(B([0,-28,56.5],[29,40,6],6.5,x=X,n=Y))
 if k=='C':
  a=np.array([-399.99970015,390.,0]);n=-X
  holes=[a+Z*b for b in (-85,-135)]
  plate=B(a+2*n-110*Z,[18,64,4],1.9,x=Y,n=X)
  base=bridge(a+n*3.5,a+n*23,-98,-99,-122,-120,15.5)
  t=np.array([-451,355,0])
  reach=bridge(a+n*15,t,-100,-101,-120,-117,16)
  rise=bridge(t+[4,3,0],[-471,339,0],-101,-78,-117,-94,16)
  post=base.fuse(reach,rise)
 else:
  h=-222 if k=='E' else -103
  holes=[a+Z*b for b in (h+13,h-37)]
  plate=B(a+2*n+(h-12)*Z,[18,64,4],1.9,x=X,n=Y)
  t=a+n*(99 if k=='E' else 89)
  u=a+n*(127 if k=='E' else 121)
  base=bridge(a+3.5*n,t,h,h,h-27,h-16,15.5)
  reach=bridge(t-n*2,u,h,h+(12 if k=='E' else 32),h-16,h+(-5 if k=='E' else 5),15.5)
  post=base.fuse(reach)
  # cable tie slots
  for b in (19,66):post=post.cut(B(a+b*n+Z*(h-9),[7,4,26],1.5,x=Y,n=X))
 # Keep the shoe flush and clear the bottom of the case.
 post=post.cut(at(B([0,27,55],[160,108,95])))
 g=post.fuse(plate,pad)
 # oblong mounting bore with coaxial driver access
 g=g.cut(at(B([0,-35,62],[6.9,11,35],3.4,x=X,n=Y)))
 g=g.cut(at(cyl([0,-65,62],Y,10.5,34)))
 for h in holes:g=g.cut(cyl(h-n,n,1.76,7))
 return g.clean(),holes,n,loc
def items(k):
 g,holes,n,loc=mount(k)
 yield 'Bracket',g,dark
 yield from screws(holes,n)
 washer=cyl([0,-32,62],Y,8,1).cut(cyl([0,-33,62],Y,3.35,3))
 yield 'Flat washer',washer.moved(loc),metal
 # Switch between metric or 1/4 inch with a 3mm engagement reference
 bolt=cyl([0,-32,62],Y,3,10).fuse(cyl([0,-35.7,62],Y,5.3,3.7))
 bolt=bolt.cut(cq.Workplane(plane([0,-36,62],X,Y)).polygon(6,4.62).extrude(2.65).val())
 yield 'Screw check pitch',bolt.moved(loc),edge
 for name,g,c in camera():yield name,g.moved(loc),c

import trimesh as tm
def add(assembly,k,g,c):
 assert g.isValid() and len(g.Solids())==1,(k,len(g.Solids()))
 assembly.add(g.Solids()[0],name=k,color=cq.Color(*[b/255 for b in bytes.fromhex(c)]))
def printit(n,g,k):
 m=tm.Trimesh(*tess(g))
 if k in ('E','F'):m.apply_transform(tm.transformations.rotation_matrix((-1 if k=='E'else 1)*np.pi*.5,[0,1,0]))
 if k=='C':m.apply_transform(tm.transformations.rotation_matrix(-np.pi/2,[1,0,0]))
 m.apply_translation(-m.bounds[0]);m.export(pr/(n+'.stl'));r=tm.load(pr/(n+'.stl'))
 print(n,r.is_volume,len(r.split()),r.extents.round(3),flush=True)
 assert r.is_volume and len(r.split())==1
cameraA=cq.Assembly(name='IMX415 USB 2.8-12 mm')
for k,g,c in camera():add(cameraA,k,g,c)
cameraA.export(str(out/'IMX415 - camera.step'))
kit=cq.Assembly(name='72 IMX415 CEF')
rec=[];objects=[]
for label in setup:
 parts=list(items(label));a=cq.Assembly(name=label+' IMX415 fixture')
 for name,g,c in parts:
  tag=label+' '+name
  add(kit,tag,g,c);add(a,tag,g,c)
  rec.append((tag,*tess(g),c));objects.append((tag,g))
  if name=='Bracket':
   g.exportStep(str(out/(label+' - bracket.step')))
   printit(label+' - '+{'C':'Rear left','E':'Front left','F':'Front right'}[label],g,label)
 a.export(str(out/(label+' - assembled.step')))
kit.export(str(out/'Cameras and brackets.step'))
