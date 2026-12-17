import cadquery as cq,numpy as np,json,time,os,sys
from parms import *
import pod
from math import sin,cos,pi,sqrt
t0=time.time()
def log(*a):print(round(time.time()-t0,2),*a,flush=True)
def rect(x1,y1,z1,x2,y2,z2):
 return cq.Solid.makeBox(x2-x1,y2-y1,z2-z1,(x1,y1,z1))
def dims(a):
 b=a.BoundingBox();return np.round([b.xlen,b.ylen,b.zlen],3).tolist()
def face(pts):return cq.Face.makeFromWires(cq.Wire.makePolygon(pts,close=True))
def levels(vs):
 faces=[face(vs[-1]),face(vs[0][::-1])]
 for l,h in zip(vs,vs[1:]):
  for i in range(len(l)):
   j=(i+1)%len(l);faces.append(face([l[i],l[j],h[j],h[i]]))
 return cq.Solid.makeSolid(cq.Shell.makeShell(faces))
def section(r,z):
 return [(r*2/sqrt(3)*cos((i+.5)*pi/3),r*2/sqrt(3)*sin((i+.5)*pi/3),z) for i in range(6)]
def die():
 # The faceted middle is a lead-out ramp for feeding the tail from the electronics side.
 tool=levels([section(6.8,3.),section(6.8,7.6),section(7.6,8.4)])
 ramp=levels([section(5.35,2.8),section(1.55,6.6)])
 return tool.cut(ramp).Solids()[0]
def portal():
 v=[(-2.8,3),(2.8,3),(2.8,7.),(1.4,5.6),(-1.4,5.6),(-2.8,7.)]
 return cq.Solid.extrudeLinear(cq.Wire.makePolygon([(x,-2.4,z) for x,z in v],close=True),[],(0,4.8,0))
def which(x,y):
 if x<cx-7:return 0 if y>front+7 or (x<-130 and y>-125.25) else 2
 return 1 if y<rear+7 else 3
L=json.load(open('lattice.json'))
def protected(tool,x,y):
 # Retain at least 2 mm of the upper ledge above mating areas
 if 0<x<11.5: tool=tool.cut(rect(-30,-200,0,cx+7.65,200,6))
 if x<-14 and -124<y<-115:tool=tool.cut(rect(-190,front-7.65,0,0,0,6))
 if x>20 and 108<y<117:tool=tool.cut(rect(0,rear-7.65,0,190,200,6))
 assert len(tool.Solids())==1
 return tool.Solids()[0]
def screw(x,y):
 # 90 degree through countersink, 3.5 clearance, 5.8 AF pocket 2.6 deep
 shank=cq.Solid.makeCylinder(1.75,11,(x,y,-1))
 cone=cq.Solid.makeCone(3.6,1.75,1.85,(x,y,-.10))
 if x==cx:
  pilot=cq.Solid.makeCylinder(2.2,6,(x,y,4))
  return shank.fuse(cone,pilot).clean()
 nut=cq.Workplane("XY",origin=(x,y,5.4)).polygon(6,2*5.8/sqrt(3)).extrude(3.2).val()
 return shank.fuse(cone,nut).clean()
def mask(i):
 blocks=[]
 for layer in [0,1]:
  x=cx+(7 if not layer else -7)
  y=front+(-7 if not layer else 7)
  z=rear+(-7 if not layer else 7)
  g=.125
  x0,y0,x1,y1=[(-220,y+g,x-g,220),(x+g,-220,220,z-g),(-220,-220,x-g,y-g),(x+g,z+g,220,220)][i]
  blocks.append(pod.joint(layer,i==0,x-g,y,g) if i in (0,2) else rect(x0,y0,4 if layer else -2,x1,y1,50 if layer else 4))
 return blocks[0].fuse(blocks[1]).clean()
def base():
 s=cq.Shape.importBrep('together.brep').rotate((0,0,0),(0,0,1),180)
 s=pod.seating(s).fuse(pod.pod()).clean()
 p=s.fuse(*[cq.Solid.makeCone(6,5,1,(x,y,8)) for x,y in holes[:6]]).clean()
 p=p.cut(*[screw(x,y) for x,y in holes]).clean()
 log('bolts',p.isValid(),len(p.Solids()),p.Volume())
 p.exportBrep('bolts.brep')
 for i in range(4):
  b=p.intersect(mask(i)).clean()
  b.exportBrep('base%d.brep'%i)
  log('base',i,len(b.Solids()),b.Volume())
def subtract(a,tools):
 from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
 from OCP.TopTools import TopTools_ListOfShape
 b=BRepAlgoAPI_Cut();X=TopTools_ListOfShape();X.Append(a.wrapped);Y=TopTools_ListOfShape()
 for obj in tools:Y.Append(obj.wrapped)
 b.SetArguments(X);b.SetTools(Y);b.SetNonDestructive(True);b.SetRunParallel(False);b.Build()
 assert b.IsDone()
 return cq.Shape.cast(b.Shape())
def part(i):
 s=cq.Shape.importBrep('base%d.brep'%i)
 D=die()
 assert D.isValid()
 solids=[protected(D.translate((x,y,0)),x,y) for x,y in L['cells'] if which(x,y)==i]
 P=portal()
 tunnels=[P.rotate((0,0,0),(0,0,1),round(a/60)*60).translate((x,y,0)) for x,y,a,u,v in L['portals'] if which(x,y)==i]
 log(i,'tools',len(solids),len(tunnels),len(D.Faces()))
 a=subtract(s,solids)
 log(i,'first pass',len(a.Faces()),len(a.Solids()),a.Volume())
 a.exportBrep('hex%d.brep'%i)
 b=subtract(a,tunnels)
 log(i,'second pass',len(b.Faces()),len(b.Solids()),b.Volume())
 b=b.clean()
 log(i,'result',len(b.Faces()),len(b.Solids()),b.Volume(),dims(b),b.isValid())
 assert len(b.Solids())==1 and b.isValid()
 b=b.Solids()[0];b.exportBrep('new%d.brep'%i)
 b.exportStl('results/'+names[i]+'.stl',.016,.095)
 log(i,'done')
def bundle():
 a=cq.Assembly(name='Trident 250 - BLDC hex deck')
 for i,name in enumerate(names):
  b=cq.Shape.importBrep('new%d.brep'%i)
  a.add(b.rotate((0,0,0),(0,1,1),180).translate((-195,500,195)),name=name,color=cq.Color('#4c5762'))
 a.export('results/Trident 250 - BLDC hex deck.step',write_pcurves=False)
 log('STEP complete')
if __name__=='__main__':
 if sys.argv[1]=='base':base()
 elif sys.argv[1]=='bundle':bundle()
 else:part(int(sys.argv[1]))
