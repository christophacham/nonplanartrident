from leads import *
from basecheck import *
from itertools import combinations
C=-153.4;Y=299.;Z=-322.4;HC=Z+11;ball=np.array([C,Y,Z+40])
dark='2e343b';red='d62b1e';steel='bfc7d0';metal='878f9e';offwhite='f4f3ea';brass='d4a351';void='1e1f23'
def hrod(x,X,y,z,r):return rod((x,y,z),(X,y,z),r)
def yr(x,y,Y,z,r):return rod((x,y,z),(x,Y,z),r)
def vr(x,y,z,H,r):return rod((x,y,z),(x,y,H),r)
def shank(x,y,z,L,depth=3):
 g=hrod(x-L,x+.05,y,z,1.47).fuse(hrod(x,x+depth,y,z,2.725))
 key=cq.Workplane('YZ',origin=(x+depth-1.4,y,z)).polygon(6,2.8868).extrude(2).val()
 return comp(g.cut(key))
def vertbolt(x,y,z,L):
 return shank(0,0,0,L).rotate((0,0,0),(0,1,0),90).translate((x,y,z))
def railnut(y):
 g=p(7328).translate((195,-275.8,295)).cut(vr(0,0,-7,2,1.51))
 return g.rotate((0,0,0),(0,1,0),90).translate((-185,y,-305))
rackshift=-80.
holes=[250.,273.]
def unused():
 return [t.translate((0,rackshift,0)) for t in cq.importers.importStep(str(R2/'WAGO 413/28 WAGO 3 port holder.step')).val().Solids()]
def side():
 # Flat printed face against the Mellow. Two recessed rail screws and a keyed seat.
 pts=[(244,-310.6),(244,-299.9),(249,-298.5),(276,-298.5),(307,-304.3),(309.85,-306.3),(309.85,-314.8),(305.1,-316.6),(289,-316.6),(268,-311.0)]
 g=cq.Workplane('YZ',origin=(-185,0,0)).polyline(pts).close().extrude(23).edges('|X').fillet(1.7).val()
 # Shallow front landing for both rails. A diagonal outer rib carries the tip.
 rear=cq.Workplane('XY',origin=(0,0,-331)).polyline([(-190,277),(-185,283),(-168.98,305),(-168.95,316),(-190,316)]).close().extrude(50).val()
 g=g.cut(rear)
 g=g.fuse(box((-186.1,247.2,-307.7),(-184.75,252.8,-302.3),.56,'X')).fuse(box((-186.1,270.2,-307.7),(-184.75,275.8,-302.3),.56,'X'))
 # Recesses leave 7 mm under the heads. Print with sensor face on bed.
 for y in holes:
  g=g.cut(hrod(-187,-161,y,-305,1.73)).cut(hrod(-178,-161,y,-305,3.49))
 for y in [Y-6.5,Y+6.5]:
  g=g.cut(hrod(-167.6,-161,y,HC,2.05)).cut(hrod(-162.4,-161,y,HC,2.36))
 # Pocket openings with generous perimeter ribs on the rail side
 g=g.cut(box((-186,255,-308.3),(-165.3,267.8,-301.2),2.0,'X'))
 g=g.cut(box((-186,278.65,-312.1),(-170.,290.5,-303.7),1.72,'X'))
 return comp(g)
def support():
 # Shallow under-rail stay with two 3.6 mm tie windows
 g=cblock(-227,-159,239.2,251,-318.5,-315,2)
 for x in [-170,-220]:
  for y in [241.8,248.4]:
   g=g.cut(cblock(x-2,x+2,y-1.1,y+1.1,-320,-314,.6))
 g=g.fuse(cblock(-202,-188,228,244,-318.5,-315,2))
 g=g.fuse(cblock(-197.3,-192.7,232,248,-316,-313.98,.65))
 g=g.cut(vr(-195,234,-320,-313,1.7))
 return comp(g)
def strap(x):
 a=box((x-1.5,241.35,-320.35),(x+1.5,248.85,-314.22),1.28,'X')
 b=box((x-1.7,242.08,-319.62),(x+1.7,248.12,-314.95),.58,'X')
 c=box((x-2.,247,-320.77),(x+2.,250.36,-318.54),.35,'X')
 return comp(a.cut(b).fuse(c))
def body():
 g=cq.Workplane(obj=cblock(C-8.6,C+8.6,Y-10,Y+10,Z,Z+22)).edges().chamfer(.29).val()
 for x in [C-5,C+5]:
  for y in [Y-8,Y+8]:
   g=g.cut(vr(x,y,Z+17,Z+23,1.35))
 for y in [Y-6.5,Y+6.5]:
  g=g.cut(hrod(C-9,C+9,y,HC,1.7)).cut(hrod(C+5.3,C+9,y,HC,3.0))
 g=g.cut(cblock(C-4.15,C+4.15,Y-11,Y-6,Z-1,Z+8))
 return comp(g)
def assembly():
 yield 'G rail adapter - 13 pitch',side(),dark
 yield 'Signal cable stay',support(),red
 for y in holes:
  yield 'Rail M3 slot nut',railnut(y),metal
  yield 'Rail M3 x 12',shank(-178,y,-305,12),void
 yield 'Stay M3 slot nut',p(7328).translate((195,-275.8,295)).cut(vr(0,0,-7,2,1.52)).rotate((0,0,0),(0,1,0),180).translate((-195,234,-315)),metal
 yield 'Stay washer 1 mm',vr(-195,234,-319.5,-318.5,3.5).cut(vr(-195,234,-320,-318,1.64)),steel
 yield 'Stay M3 x 10',vertbolt(-195,234,-319.5,10),void
 for y in [Y-6.5,Y+6.5]:
  yield 'Voron M3 heat insert - installed core',hrod(-166,-162,y,HC,2.05).cut(hrod(-167,-161,y,HC,1.5)),brass
  yield 'Sensor M3 x 18',shank(C+5.3,y,HC,18),metal
 yield 'Mellow MultiHead Zero - 20 x 17.2 x 22',body(),steel
 yield 'Guide barrel',vr(C,Y,Z+22,Z+32,5.5).cut(vr(C,Y,Z+21,Z+33,4.25)),metal
 yield 'Bushing',vr(C,Y,Z+22,Z+32,4.25).cut(vr(C,Y,Z+21,Z+33,2.53)),brass
 yield 'Stylus and ball - verify diameter 10',vr(C,Y,Z+22,Z+37,2.5).fuse(cq.Solid.makeSphere(5,tuple(ball),angleDegrees1=-90)),steel
 yield 'NC switch',cblock(C-3.94,C+3.94,Y-9.2,Y-6,Z+.8,Z+7.8,.24),void
 yield 'XH two position lead exit',cblock(C-3.6,C+3.6,Y-15,Y-9.2,Z+1.26,Z+6.87,.35),offwhite
 for x in [-170,-220]:yield 'Signal tie 3 mm',strap(x),void
 for i,(n,q) in enumerate(zip(['MZ1 white PG14','MZ2 black GND'],leadpts())):yield n,tube(q,.5),offwhite if i==0 else void
def leadpts():
 for j in range(2):
  x=C+1.27-j*2.54;y=244.4+j*1.4
  yield [(x,Y-15,Z+4.1),(x,269,Z+4.1),(x,257,-319.1),(x,y,-319.1),(-171,y,-319.1),(-225,y,-319.1),(-235+j*1.6,y,-319.1),(-239+j*.4,249+j*1.7,-308.7),(-247,250.3+j*2.5,-304.8-j*2.1),(-252.91+j*2.61,257,-305.2-j*1.8),(-252.91+j*2.61,264,-309-j*1.7),(-253.4+j*3.1,266.4,-309-j*1.7),(-253.4+j*3.1,268,-309-j*1.7)]
def audit(a):
 prior=plate()+material()
 for i,(n,g,c) in enumerate(a):
  if not g.isValid() or len(g.Solids())!=1:print('bad',n,len(g.Solids()))
  for nn,b,_ in prior+a[:i]:
   vol=overlap(g,b)
   if vol>.0002:print('intersect',n,nn,round(vol,3),flush=True)
if __name__=='__main__':
 a=list(assembly());audit(a);print('pieces',len(a))
