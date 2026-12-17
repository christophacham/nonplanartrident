"""ALPS cartridge C2. Run with ../.working-dd15/venv/bin/python. Dimensions in mm on axis, front -Y."""
from pathlib import Path
import sys
cwd=Path(__file__).resolve().parent
sys.path.insert(1,str(cwd.parent/'.alps-lift'))
from prototype import *
import functools, json
folder=root/'outputs/R2 250/ALPS mechanics'
folder.mkdir(exist_ok=True)
# Native threads represented by minor diameter, socket recess at actual driver side.
def cap(a,n,x,y,z,d,L,vec=(0,1,0),sink=0,rhead=None,hhead=None):
 r=rhead or {2:1.88,2.5:2.25,3:2.68}[d]; h=hhead or d
 R={2:.78,2.5:1.009,3:1.2}[d]
 flat={2:1.5,2.5:2,3:2.5}[d]
 axis=cq.Vector(*vec); origin=cq.Vector(x,y,z)
 base=origin-axis*h
 b=cq.Solid.makeCylinder(r,h,base,axis)
 pl=cq.Plane(origin=base-axis*.02,normal=axis)
 b=b.cut(cq.Workplane(pl).polygon(6,flat*2/3**.5).extrude(h*.58).val())
 b=b.fuse(cq.Solid.makeCylinder(R,L,origin,axis))
 a.put(n,steel,b)
def tube(a,n,c,path,r):
 # Lead envelopes made with round sections normal to the centreline.
 path=[tuple(p) for p in path]
 start,end={
  'PT1000':((0,0,1),(0,0,1)),
  'Heater':((0,0,1),(0,0,1)),
  'Gauge service bend':((0,1,0),(1,0,0)),
  'Board output':((1,0,0),(0,0,1)),
  'Fan lead':((0,1,0),(0,0,1))}[n]
 e=cq.Workplane().spline(path,tangents=[start,end],scale=False).val()
 pl=cq.Plane(origin=path[0],normal=e.tangentAt(0))
 b=cq.Workplane(pl).circle(r).sweep(e,isFrenet=False).val()
 a.put(n,c,b)
def mount():
 a=Group()
 # Keep force-sensing body free. Fasten the adaptor to the four tapped holes on the top disk.
 b=vbox((0,1.95,67.125),(22.6,25.1,4.25),3)
 b=b.fuse(vbox((0,12.10,69.75),(19.8,4.8,9.5),.95))
 b=b.fuse(C(0,0,69.2,4.65,5.30))
 b=b.cut(C(0,0,64,2.06,12))
 b=b.cut(vbox((-11.3,-8,67),(5.0,8.2,7),1.0))
 b=b.cut(vbox((12.5,.1,67),(4.0,7,7),.85))
 spine=box((0,16.25,62),(24,3.5,77),2.5).cut(CY(-5,13,87,5.95,8))
 for u,w in product([-1,1],repeat=2):
  x=u*5.656854;y=w*5.656854
  b=b.cut(C(x,y,64.5,1.4,11)).cut(C(x,y,68.55,2.65,6))
  cap(a,'M2.5 x 6 upper plate screw',x,y,68.55,2.5,6,(0,0,-1))
 for x,z in [(-9,32),(9,32),(7.5,96)]:
  s=cq.Solid.makeSphere(2.55,(x,17.90,z),angleDegrees1=-90,angleDegrees2=90)
  a.put('Datum ball',silver,s);spine=spine.cut(s)
 for x,z in [(-6.75,69.8),(6.75,69.8),(-9,78),(9,78),(-8.6,96)]:
  spine=spine.cut(CY(x,13.5,z,1.37,6)).cut(CY(x,15.45,z,2.44,4))
  if z==69.8:b=b.cut(CY(x,10.2,z,1.04,6))
  cap(a,'M2.5 x 5 rear retainer',x,15.45,z,2.5,5,(0,-1,0))
 a.put('ALPS mounting plate',teal,b.clean())
 a.put('Guide above flexure',white,C(0,0,65.35,2,9.15).cut(C(0,0,65,1.03,10)))
 a.put('Spine',gray,spine.clean())
 return a
def drive_case():
 a=Group()
 b=box((0,3.5,87.75),(30,22,26.5),3.7).cut(C(0,0,73,1.1,40))
 b=b.cut(box((0,-1.95,87),(21.5,14.9,11.8),4.9))
 cover=box((0,-9.25,87.75),(30.4,3.5,26.5),3.7)
 for x in (-5,5):
  b=b.cut(CY(x,-12,87,2.0,30))
  cover=cover.cut(CY(x,-11.5,87,2,5))
  a.Y('Drive shaft',steel,x,-10.98,87,1.96,25.48 if x<0 else 25.28)
  a.put('Knurled wheel reference',silver,CY(x,-2.7,87,4.115,5.4).cut(CY(x,-3,87,1.96,6)))
  # Pitch Ø10 mm, 16 teeth. Packing model with alternating teeth, not a hob drawing.
  gear=CY(x,-7,87,4.38,3.9)
  pts=[]
  for ang in np.arange(16)*np.pi/8+(0 if x>0 else np.pi/16):
   for shift,rad in ((-.147,4.39),(-.073,4.99),(-.041,5.41),(.041,5.41),(.073,4.99),(.147,4.39)):
    pts.append((x+rad*np.cos(ang+shift),87+rad*np.sin(ang+shift)))
  gear=cq.Workplane('XZ',origin=(0,-7,0)).polyline(pts).close().extrude(-3.9).val().cut(CY(x,-8,87,1.96,6))
  a.put('Gear envelope',gold,gear)
 b=b.cut(vbox((12.65,0,86),(4.3,9.8,24),1.2))
 b=b.cut(vbox((10.8,0,98.25),(8.1,9.8,7.2),.9))
 b=b.cut(vbox((13.7,-5.2,97.5),(5.5,3.9,7.4),.6))
 for x,z in [(-9,78),(9,78),(-8.6,96)]:b=b.cut(CY(x,9.7,z,1.04,6))
 for x in [-10,10]:
  cover=cover.cut(CY(x,-11.5,97,1.75,5))
  b=b.cut(CY(x,-7.6,97,1.53,2.0))
  stem=CY(x,-19,97,1.9,8).fuse(CY(x,-11,97,1.5,5.3)).fuse(CY(x,-21,97,2.95,2))
  a.put('Shouldered dock stud',gold,stem)
 for j in [-1,1]:
  b=b.fuse(vbox((j*15.5,11,85),(1.5,6.5,11),.55))
  x=j*11.45;z=76.10
  cover=cover.cut(CY(x,-11.3,z,1.12,4.3))
  b=b.cut(CY(x,-7.6,z,.81,5.5))
 # Tapped PCB mount on cowl with clearance round drive shaft.
 boss=CY(5,-13.95,84.9,2.65,2.95)
 cover=cover.fuse(boss).cut(CY(5,-14.3,84.9,1.24,3.26))
 b=b.cut(C(0,0,96.5,3.65,5))
 a.put('Drive case',black,b.clean());a.put('Upper trim',red,cover.clean())
 drive=CY(-5,14.5,87,5.6,2.8)
 drive=drive.cut(cq.Workplane('XZ',origin=(-5,15.25,87)).polygon(6,8.9).extrude(-2.5).val())
 a.put('Drive dog',gold,drive)
 for n,c,r,z,h in [('Collet sleeve',steel,3.6,96.5,4.5),('Collet',steel,4.85,101,3.5),('Release ring',teal,5.2,104.5,1.65),('Guide lip',black,3.75,106.15,.85)]:
  a.put(n,c,C(0,0,z,r,h).cut(C(0,0,z-.5,2.08,h+1)))
 a.put('Cable anchor',dark,vbox((9,1,103.5),(7.5,8,5),1.7).cut(C(9,1,100.9,2.8,6)))
 a.put('Loom boot',wire,C(9,1,101,2.8,6).cut(C(9,1,100.95,2.45,6.15)))
 return a
def board():
 a=Group()
 g=box((0,-14.65,84.9),(35,1.4,14),1.35).cut(CY(5,-16,84.9,1.65,4))
 a.put('ALPS PCB estimate',pcb,g)
 a.put('Locating eye',gold,CY(5,-15.5,84.9,2.63,.15).cut(CY(5,-16,84.9,1.6,2)))
 cap(a,'PCB M3 x 4 low cap',5,-15.5,84.9,3,4,rhead=2.45,hhead=1.7)
 for j in [-1,1]:
  x=j*14.95
  b=box((x,-17.05,84.9),(4.24,3.4,9.25),.4).cut(box((16.7*j,-17.1,84.9),(3.65,2.74,7.65),.18))
  a.put('Board socket',white,b)
  a.cube('Mated plug',gray,(j*16.8,-17.1,84.9),(3.8,2.55,7.45),.28)
  for i in range(4):a.cube('Contact',gold,(x,-18.85,82.45+1.65*i),(1.7,.2,.58),.05)
 for z in [80.3,89.5]:
  a.cube('Adjust pad',steel,(5,-16,z),(3.75,1.3,3.35),.38)
  a.Y('Set button',white,5,-17.8,z,1.33,1.15)
 a.cube('Signal conditioning',black,(-5.4,-16.15,84.8),(6.2,1.6,4.3),.4)
 for j in range(10):
  for z in [82.1,87.5]:a.cube('Signal pin',steel,(-8.32+.65*j,-15.76,z),(.31,.82,1.00),.07)
 for z in [79.8,89.9]:
  for x in [-11,-7.8,-4.6,-1.4,1.8]:a.cube('SMD',steel,(x,-15.8,z),(1.67,.9,.82),.13)
 for z,c in [(82.5,'85F1BA'),(85.4,yellow),(88.3,red)]:a.Y('Indicator',c,10,-16.25,z,.72,.9)
 a.cube('USB reserve',steel,(-7,-12.575,84.9),(8.1,2.75,4),.6)
 return a
def cooling():
 a=Group()
 f=48.5
 for i in (0,1):
  g=loadshape(root/f'.working-cpap/31_{i}.brep').translate((.0295,0,f-35.496))
  if i:
   g=box((0,-21.4527,f),(25.5,10.50,25.5),2.52).cut(CY(0,-27,f,11.94,12))
   for x,j in product([-10,10],repeat=2):g=g.cut(CY(x,-27,f+j,1.45,12))
   # Motor flange and fan stays. Hub recess leaves the rotor free.
   g=g.fuse(CY(0,-17.91,f,7.6,1.7073))
   for h in [0,120,240]:
    t=box((0,-16.98,f+9.8),(1.5,1.3,5.4),.45).rotate((0,0,f),(0,1,f),h)
    g=g.fuse(t)
   g=g.clean()
  a.put('2510 fan' if i else '2510 rotor',black if i else dark,g)
 capz=box((0,-27.9527,54.15),(28,2.50,39.6),3.6).cut(CY(0,-31,f,11.52,6))
 ring=box((0,-14.7027,f),(27.8,3,27.8),2.75).cut(CY(0,-17,f,11.8,5))
 for j in (-1,1):
  for z in (38.5,58.5):
   capz=capz.cut(CY(j*10,-30,z,1.39,5))
   ring=ring.cut(CY(j*10,-17,z,1.04,5))
   cap(a,'M2.5 x 16 fan bolt',j*10,-29.2027,z,2.5,16)
  tab=box((j*11.45,-12.60,69.35),(4.9,3.2,16.9),2.2)
  ring=ring.fuse(tab.cut(CY(j*11.45,-15,76.10,1.15,5)))
  cap(a,'M2 x 10 fan yoke bolt',j*11.45,-14.2,76.10,2,10,rhead=1.70)
 ring=ring.cut(CY(10.65,-17,54,2.05,5))
 a.put('Fan yoke',red,ring.clean())
 for j in range(4):
  tools=[]
  pts=[(x,-29.195,64.+2.0*j+.57*cos(x*pi/6)) for x in np.linspace(-6,6,15)]
  path=cq.Workplane().spline(pts).val()
  pl=cq.Plane(origin=pts[0],normal=path.tangentAt(0))
  tool=cq.Workplane(pl).circle(.59).sweep(path,isFrenet=False).val()
  capz=capz.cut(tool)
 a.put('Scarlet fascia',red,capz)
 return a
def loom():
 a=Group()
 tube(a,'Gauge service bend',cool,[(0,10.7983,58.6),(-.65,12.35,58.6),(-2.25,12.98,58.55),(-4.5,12.96,58.4),(-8.6,11.92,57.8),(-12.18,8,57),(-12.68,2,58.6),(-12.4,-4,62),(-11,-7,65),(-10.9,-8.0,69.45),(-10.1,-9.2,72),(-15,-10,74.3),(-19.25,-15,76.95),(-20.08,-16.99,80),(-20.08,-17.1,83.15),(-19.68,-17.1,84.37),(-18.7,-17.1,84.9)],.65)
 for j,n,c in [(-1,'PT1000',gold),(1,'Heater',wine)]:
  y=1.85*j
  begin=[(0,5,30),(0,5,31.5),(0,5.1,35),(.65,5,37.85),(3,4.85,38.68),(7.0,4.65,38.62),(10,4.85,39.),(12.35,4,40),(12.8,2.3,43),(12.87,1.85,47)] if j>0 else [(5,-1,33.60),(5,-1,36.8),(5.75,-1.95,38.45),(8.5,-3.5,38.6),(11,-3.5,39),(12.35,-3.5,40),(12.8,-2.3,43),(12.87,-1.85,47)]
  tube(a,n,c,begin+[(12.94,y,52),(12.86,y,60),(12.57,y,64.9),(11.78,y*.8,69.2),(11.82,y*.65,73),(12.2,y*.64,80),(12.2,y*.69,89),(12.15+j*.6,.85+j*1.21,94),(11.95+j*.7,.95+j*1.0,95.6),(10.42+j*1.12,1.85+j*.8,97.9),(9+j*.95,2.04,101),(9+j*.95,2.04,104),(9+j*.95,2.04,107)],.69 if j>0 else .54)
 tube(a,'Board output',teal,[(18.7,-17.1,84.9),(19.65,-16.84,85.3),(20.1,-15.93,86.5),(20.06,-13.4,89),(17.6,-6.7,94.15),(14.4,-4.8,96.1),(12.3,-2.4,97.9),(9.95,-.04,101),(9.95,-.04,104),(9.95,-.04,107)],.78)
 tube(a,'Fan lead',gray,[(10.78,-16.2027,54),(10.55,-15.14,54.12),(9.9,-14.2,54.5),(8.23,-13.15,55.2),(7,-12.1,58.5),(6.5,-12,65),(7.35,-12.0,69),(8.5,-8.9,71),(10.5,-6,72),(11.55,-3.2,73),(12.05,-3.27,76.5),(12.2,-3.2,89),(11.70,-3.2,94.1),(11.35,-3.00,95.7),(9.4,-1.80,97.9),(8.05,-.03,101.0),(8.05,-.03,104),(8.05,-.03,107)],.65)
 return a
def parts2():
 return {'HeatCore and ALPS':core(),'Mount':mount(),'Feed drive':drive_case(),'ALPS board':board(),'Heatsink cooling':cooling(),'Loom':loom()}
def package(*args):
 p={}
 for n,fun in [('HeatCore and ALPS',core),('Mount',mount),('Feed drive',drive_case),('ALPS board',board),('Heatsink cooling',cooling),('Loom',loom)]:
  p[n]=Group(fun());print(n,len(p[n]),flush=True)
 for n,v in [('groups',p),('alps',merged(p))]:
  pickle.dump(v,open(cwd/(n+'.pkl.tmp'),'wb'));(cwd/(n+'.pkl.tmp')).replace(cwd/(n+'.pkl'))
if __name__=='__main__':package()
