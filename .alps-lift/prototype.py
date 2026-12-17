"""R2 HC4 ALPS motion and mechanical package. XYZ in mm at the selected nozzle tip."""
from geom import *
from itertools import product
from pathlib import Path
hcdir=root/'.working-dd15/hot18/heatcore'
yellow='F4AC34';cool='76D5CA';pcb='174948';boardc='18766C'
def C(x,y,z,r,h):return cq.Solid.makeCylinder(r,h,(x,y,z))
def CY(x,y,z,r,h):return cq.Solid.makeCylinder(r,h,(x,y,z),(0,1,0))
def vbox(c,d,r=0):return box(tuple(c),tuple(d),r,'Z')
def loadshape(p):return cq.Shape.importBrep(str(p))
def wrap(a,fn,v):
 n0=len(a);fn(a,*v)
 return n0,len(a)
def core():
 a=Group()
 for i,n in enumerate(['throat','gauge screw 1','guide','pillar A','gauge strip','force ring','nozzle','pillar B','heat block','sleeve','bolt L','gauge screw 2','heater','upper plate','clamp','bush','neck','bolt R','fin pack','silicone sock']):
  g=loadshape(hcdir/('H%d.brep'%i)).translate((-95.98594,-8,25.4)).rotate((0,0,0),(0,0,1),180)
  c={4:pcb,5:'A9B9C3',6:gold,8:copper,13:silver,16:copper,18:'ADBCC9',19:'202731'}.get(i,gray if i in [1,11,10,17] else steel)
  a.cad.append(('HC4 '+n,c,g))
  a.put('HC4 '+n,c,tm.load(hcdir/('H%d.stl'%i)).apply_scale([-1.,-1.,1.]))
 return a
def plate():
 a=Group()
 # An aluminium plate on the fixed upper face of ALPS. Top-down hardware installed before the drive.
 b=vbox((0,1.5,67.125),(22.9,25.6,4.25),3.25)
 b=b.fuse(vbox((0,13.5,69.75),(20.5,4.2,9.5),1.6))
 b=b.fuse(vbox((0,0,71.875),(10,10,5.25),2.8))
 b=b.cut(C(0,0,64,2.2,12))
 b=b.cut(vbox((-11.3,-8,67),(5,8.2,7),1.25))
 b=b.cut(vbox((12.5,.1,67),(3.45,7,7),.85))
 b=b.cut(vbox((0,10.55,72.4),(7.2,3.6,6),.8))
 for u,w in product([-1,1],repeat=2):
  x=u*5.656854;y=w*5.656854
  b=b.cut(C(x,y,64.5,1.4,11)).cut(C(x,y,69.25,2.77,6))
  a.Z('Plate screw shank',steel,x,y,63.25,1.01,6.)
  cap=C(x,y,69.25,2.25,2.5).cut(cq.Workplane('XY',origin=(x,y,70.58)).polygon(6,2.32).extrude(1.5).val())
  a.put('M2.5 head',steel,cap)
 a.put('ALPS mounting plate',teal,b.clean())
 a.put('Guide above flexure',white,C(0,0,65.25,2,9.25).cut(C(0,0,65,1.02,10)))
 # Stepped pilot on the receiver, no contact with heat sink below the sensing element
 spine=box((0,16.25,62),(24,3.5,77),2.5).cut(CY(-5,13,87,5.95,8))
 spine=spine.cut(vbox((0,14.35,69.77),(21,2.55,9.96),.35))
 for x,z in [(-9,32),(9,32),(7.5,96)]:
  s=cq.Solid.makeSphere(2.55,(x,17.90,z),angleDegrees1=-90,angleDegrees2=90)
  a.put('Datum ball',silver,s);spine=spine.cut(s)
 for x in [-7,7]:
  spine=spine.cut(CY(x,12.2,69.85,1.22,7))
  a.Y('Adapter retainer',steel,x,13.2,69.85,1.03,4.8)
 a.put('Spine',gray,spine)
 return a
def drive():
 a=Group()
 b=box((0,3.5,87.75),(30,22,26.5),3.7).cut(C(0,0,73,1.12,40))
 b=b.cut(box((0,-.4,87),(21.25,14.5,11.6),4.9))
 for x in [-5,5]:b=b.cut(CY(x,-12,87,2.15,29))
 # side fork for heater and fan conductors, outlet into strain relief
 b=b.cut(vbox((12.38,0,86),(3.7,9.2,24),1.2))
 b=b.cut(vbox((10.61,0,98.25),(7.85,9.2,6.9),1.3))
 b=b.cut(vbox((14.,-5.8,76.25),(3.6,4.1,4.7),.42))
 b=b.cut(vbox((-14.,-5.8,76.25),(3.6,4.1,4.7),.42))
 a.put('Drive case',black,b.clean())
 for j in [-1,1]:
  a.cube('Lock land',steel,(j*15.5,11,85),(1.5,6.5,11),.55,'Z')
  x=j*5
  a.Y('Shaft',steel,x,-9,87,1.94,23)
  a.put('Feed wheel',silver,CY(x,-2.7,87,4.16,5.4).cut(CY(x,-3,87,1.97,6)))
  a.put('Reduction hub',gold,CY(x,-7,87,4.65,3.9).cut(CY(x,-8,87,1.97,6)))
  for h in np.arange(14)*pi/7+(0 if j>0 else pi/14):a.Y('Tooth proxy',gold,x+4.68*np.cos(h),-7,87+4.68*np.sin(h),.46,3.8,6)
  a.Y('Docking stud',steel,j*10,-19,97,1.9,8.2)
  a.Y('Head of docking stud',gold,j*10,-21,97,2.95,2)
 a.cube('Upper trim',red,(0,-9.25,87.75),(30.4,3.5,26.5),3.7)
 a.Y('Drive dog',gold,-5,14.5,87,5.6,2.80)
 for n,c,r,z,h in [('Collet',steel,4.85,101,3.5),('Release ring',teal,5.2,104.5,1.65),('Guide lip',black,3.75,106.15,1.25)]:
  a.put(n,c,C(0,0,z,r,h).cut(C(0,0,z-.5,2.08,h+1)))
 a.put('Cable anchor',dark,vbox((9,1,103.5),(7.5,8,5),1.7).cut(C(9,1,101.,2.85,6)))
 a.put('Loom boot',wire,C(9,1,103,2.8,5).cut(C(9,1,102,2.55,7)))
 return a
def module():
 a=Group()
 # Provisional board reference. Reserve the full USB and plug envelope plus bends in the cowl.
 a.put('ALPS PCB estimate',pcb,box((0,-14.65,84.9),(35,1.4,14),1.35).cut(CY(5,-16,84.9,1.65,4)))
 a.put('Locating eye',gold,CY(5,-15.5,84.9,2.63,.2).cut(CY(5,-16,84.9,1.6,2)))
 a.Y('Board support',black,5,-13.95,84.9,2.8,3)
 a.Y('Button-head screw proxy',steel,5,-16.25,84.9,1.5,4.6)
 for x in [-14.95,14.95]:
  a.cube('Board socket',white,(x,-17.05,84.9),(4.24,3.4,9.25),.6)
  for i in range(4):a.cube('Terminal',gold,(x,-18.85,82.45+1.65*i),(2.2,.3,.58),.1)
 for z in [80.3,89.5]:
  a.cube('Adjust pad',steel,(5,-16,z),(3.75,1.3,3.35),.38)
  a.Y('Set button',white,5,-17.8,z,1.33,1.2)
 a.cube('Signal conditioning',black,(-5.4,-16.15,84.8),(6.2,1.6,4.3),.65)
 for j in range(10):
  for z in [82.1,87.5]:a.cube('Signal pin',steel,(-8.32+.65*j,-15.86,z),(.31,.74,1.18),.07)
 for z in [79.8,89.9]:
  for x in [-11,-7.8,-4.6,-1.4,1.8]:a.cube('SMD',steel,(x,-15.84,z),(1.67,.9,.82),.13)
 for z,c in [(82.5,'85F1BA'),(85.4,yellow),(88.3,red)]:a.Y('Indicator',c,10,-16.24,z,.72,.9)
 a.cube('USB reserve',steel,(-7,-12.5,84.9),(8.1,2.75,4),.6)
 for z in [76.5,93.2]:a.cube('Edge guard',red,(0,-12.65,z),(31,3,1.42),.55,'Z')
 for x in [-14.3,14.3]:a.cube('Card tab',red,(x,-12.2,84.9),(2.3,2.3,16.5),.72)
 return a
def shroud():
 a=Group()
 f=48.5
 for i in (0,1):
  g=loadshape(root/f'.working-cpap/31_{i}.brep').translate((.0295,0,f-35.496))
  if i:
   g=box((0,-21.4527,f),(25.5,10.5,25.5),2.52).cut(CY(0,-27,f,11.735,12))
   for x,j in product([-10,10],repeat=2):g=g.cut(CY(x,-27,f+j,1.43,12))
  a.put('2510 fan' if i else '2510 rotor',black if i else dark,g)
 cap=box((0,-27.95,54.15),(28,2.35,39.6),3.6)
 cap=cap.cut(CY(0,-31,f,11.52,6))
 for j in (-1,1):
  for h in (f-10,f+10):
   cap=cap.cut(CY(j*10,-30,h,1.39,5))
   a.bolt(j*10,-29.12,h,1.86)
  m=vbox((j*13.46,-20.08,56.48),(1.25,13.54,34.1),.48)
  m=m.fuse(vbox((j*13.42,-10,70.75),(1.7,10.55,5.55),.66))
  if j<0:m=m.cut(vbox((-13,-14.6,74.6),(5,6.9,6.7),.81))
  m=m.fuse(vbox((j*13.42,-5.75,74.8),(1.72,3.15,6.8),.57))
  for z in (47,51,55,59):
   m=m.cut(box((j*13.46,-19.8,z),(3,6.2,1.85),.78,'X'))
  a.put('Vent cheek',red,m.clean())
 a.put('Scarlet fascia',red,cap)
 for j in range(4):
  a.wire('Wave',black,[(x,-29.19,64.+2.0*j+.57*cos(x*pi/6)) for x in np.linspace(-6,6,15)],.55,24)
 return a
def harness():
 a=Group()
 # The sensor pigtail takes the left side. Two loose leads on the right are service envelopes.
 a.wire('Gauge service bend',cool,[(0,11.65,58.6),(-1.75,12.7,58.7),(-4.5,12.96,58.4),(-8.6,11.92,57.8),(-12.18,8,57),(-12.68,2,58.6),(-12.4,-4,62),(-11,-7,65),(-10.9,-8.0,69.45),(-10.1,-12,72),(-11.76,-14.4,73.8),(-16.5,-16.7,74.55),(-20.3,-16.9,78.1),(-20,-17.4,83.6),(-17.5,-17.5,85)],.72,100)
 for y,n,c in [(-1.85,'PT1000',gold),(1.85,'Heater',wine)]:
  a.wire(n,c,[(12.85,y,34.6),(12.88,y,38.4),(12.87,y,44),(12.94,y,52),(12.86,y,60),(12.57,y,64.9),(11.78,y,69.2),(11.82,y,73),(12.2,y*.64,80),(12.2,y*.61,91),(12.2,y*.61,95.95),(11.4,1+y*.57,98.4),(9,1+y*.57,101),(9,1+y*.57,104)],.79,105)
 a.wire('Board output',teal,[(17.61,-17.4,85),(19.25,-17,86),(20.06,-13.1,90),(19.35,-8,96),(16.8,-4.2,103),(12.7,-1.5,109.5),(9.9,1,110.8)],1.04,75)
 a.wire('Fan lead',gray,[(9.7,-16.25,52),(9.7,-13.7,56),(9.7,-13.15,66),(9.7,-11.3,70.75),(10.5,-6,72),(11.55,-3.2,73),(12.05,-3.27,76.5),(12.2,-3.2,89),(12.05,-3.2,95.95),(9.8,-2.85,98),(8,-.25,101),(8,1.,104)],.72,65)
 return a
def parts():
 return {'HeatCore and ALPS':core(),'Mount':plate(),'Feed drive':drive(),'ALPS board':module(),'Heatsink cooling':shroud(),'Loom':harness()}
def merged(p):
 r=Group()
 for a in p.values():r.attach(a)
 return r
def saveMeshes(d):
 p={k:Group(v) for k,v in d.items()}
 save('groups',p);save('alps',merged(p))
 for n,o in [('lift',moving('Lift')),('head',newhead()),('supports',frame('Lift'))]:
  save(n,Group(o))
if __name__=='__main__':
 p=parts()
 for n,a in p.items():print(n,len(a),len(a.cad),[i for i,c,g in a.cad if not g.isValid()],flush=True)
 saveMeshes(p)
