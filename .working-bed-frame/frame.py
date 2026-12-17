from base import *
from functools import lru_cache
Z=(0,0,1)
# Plate local mm at level. Original ball centres stay at Z -340.
B=25.
DZ=B+28-37.1
SHIFT=(.0003,0,-340+B+20+233.35)
out=Path(os.environ['OUT'])
@lru_cache(None)
def p(i):
 return cq.Shape.importBrep('r%d.brep'%i).translate(SHIFT)
def cblock(x0,x1,y0,y1,z0,z1,r=.0):
 return box((x0,y0,z0),(x1,y1,z1),r)
def nut(x,y):
 n=p(7323).translate((371.,-70.8,295.)).rotate((0,0,0),(1,0,0),180).rotate((0,0,0),Z,90 if x==-195 else 0).translate((x,y,-315.))
 return n.cut(rod((x,y,-316),(x,y,-307),2.515))
def support(x,y):
 # Custom turned 10 mm shoulder on a double threaded stud. Opposing flats on the upper end.
 stem=rod((x,y,-335),(x,y,-315),5).fuse(rod((x,y,-341.7),(x,y,-309.5),2.47))
 return stem.cut(*[cblock(x+u,x+v,y-6,y+6,-322,-316) for u,v in [(-6,-4),(4,6)]])
def m5(x,y):
 # Rotate the official WAGO fixing into a bottom slot. Original bearing plane at x -210.
 return p(6473).translate((210.,-210.4384,305)).rotate((0,0,0),(0,1,0),-90).translate((x,y,-320.))
def bridge():
 pts=[(-264,170),(-186,170),(-186,201),(-226,201),(-242,225),(-242,282),(-264,282)]
 g=cq.Workplane('XY',origin=(0,0,-320)).polyline(pts).close().extrude(5).edges('|Z').fillet(3.5).val()
 # Flush saddle surface, raised guides and two tie stations
 g=g.cut(cblock(-268,-237,261,284,-316.38,-310))
 g=g.fuse(cblock(-263.5,-242.5,264,282,-318,-311.6,2.0))
 g=g.cut(rod((-253,261,-312),(-253,286,-312),4.4))
 for x in [-259.4,-246.6]:
  for y in [269,277.5]:
   g=g.cut(cq.Workplane('XY',origin=(x,y,-323)).slot2D(5,2.3,90).extrude(16).val())
 for y in [178,194]:g=g.cut(rod((-195,y,-322),(-195,y,-313),2.7))
 # A relieved web leaves two edge ribs.
 pts=[(-258.5,175.5),(-207,175.5),(-207,195.5),(-229,195.5),(-247.5,224),(-247.5,254),(-258.5,254)]
 g=g.cut(cq.Workplane('XY',origin=(0,0,-321)).polyline(pts).close().extrude(9).edges('|Z').fillet(3.5).val())
 return comp(g)
def rails():
 # Centre hole and existing slots retained on F. A 0.10 mm offset aligns G's end with F.
 f=p(6471).intersect(cblock(-330,-60,59,82,-320,-290))
 g=p(6472).translate((0,.1,0)).intersect(cblock(-210,-180,79,290.8,-320,-290))
 # Clearance proxy for the threaded core
 g=g.cut(rod((-195,80,-305),(-195,95.1,-305),2.515))
 yield 'F front 2020 x 270',f,'383c42'
 yield 'G centre 2020 x 210',g,'383c42'
 yield 'T joint M5 x 16',p(6531),'68737d'
 for i,((x,y),j) in enumerate(zip([(-315,70.8),(-75,70.8),(-195,275.8)],[7331,7330,7328])):
  k=['FL','FR','Rear'][i]
  yield k+' M4 knurled spacer',p(7438+i),'abb5ba'
  yield k+' plate M3 nut',p(j),'979fa3'
  yield k+' ball M5 nut',nut(x,y),'979fa3'
  yield k+' M5 ball stud',support(x,y),'bd9455'
 yield 'WAGO 221-412 rail holder',p(6479),black
 for i,(n,s,y) in enumerate([(7320,6473,210.4384),(7319,6474,270.3884)]):
  yield 'WAGO M5 T nut',p(n).cut(rod((-206,y,-305),(-197,y,-305),2.52)),'9ba5ac'
  yield 'WAGO M5 x 10',p(s),'555c66'
 for j,n in enumerate([6475,6477,6476]):
  # remove nominal interference of the simplified connector with the stock molded lip
  conn=p(n).cut(p(6479))
  yield '221-412 '+['Earth','Neutral','Fused L'][j],conn,'afb7bf'
  for y in [222.46+j*15.15,228.06+j*15.15]:
   yield 'Lever',cblock(-225,-214.5,y-2.,y+2.,-308.5,-308.15,.65),'ff8023'
 yield 'Bed cable stay',bridge(),black
 for y in [178,194]:
  yield 'Stay M5 nut',nut(-195,y),'9ba5ac'
  yield 'Stay M5 x 10',m5(-195,y),'575f6c'
def current():
 return cq.importers.importStep(str(ROOT/'20 R2 magnetic lift.step')).val().Solids()
def plate():
 return [(str(i),g.translate((0,0,DZ)) if i<10 else g, '929da3')for i,g in enumerate(current()[:16])if i not in [11,13,15]]
def exact(its):
 for i,(n,g,c)in enumerate(its):
  assert g.isValid() and len(g.Solids())==1,(i,n,g.isValid(),len(g.Solids()))
  if i<13:continue
  for j,(nn,o,_) in enumerate(its[:i]):
   a,b=bounds(g);q,w=bounds(o)
   if (a>=w-1e-4).any() or (q>=b-1e-4).any():continue
   v=overlap(o,g)
   if v>.0002:print('contact',j,nn,i,n,round(v,4),flush=True)
if __name__=='__main__':
 parts=list(rails())
 for i,(n,g,c) in enumerate(parts):print(i,n,bounds(g).round(3).ravel(),g.Volume(),flush=True)
 exact(plate()+parts)
