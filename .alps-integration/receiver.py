from local import *
from cartridge import cap
from itertools import combinations
dy=34.749
datum=[(-9.,32.),(9.,32.),(7.5,96.)]
rad=1.12
def pair(x,z):
 tilt=math.atan2(x-2.5,z-53.3333333)
 v=np.array([math.sin(tilt),0.,math.cos(tilt)])
 y=17.9+math.sqrt((2.55+rad)**2-2.1**2)
 for d in [-1,1]:
  c=np.array([x,y,z])+2.1*d*np.array([math.cos(tilt),0.,-math.sin(tilt)])
  yield tuple(c-v*3),tuple(v)
def cy(p,v,r,L):return cq.Solid.makeCylinder(r,L,p,v)
def mount():
 a=Group()
 # Plate uses four counterbored MGN12H holes and two separate GT2 capture lanes.
 b=box((0,26.75,51),(31.8,11.9,43.4),3.4)
 b=b.fuse(box((0,23.15,62),(29.,4.7,79),4))
 b=b.fuse(box((0,31.3745,55.45),(32.,6.749,27),1.9))
 for s in [-1,1]:
  b=b.fuse(box((s*19.65,18.7,50.),(10.4,8.20,30.1),2.6))
  b=b.fuse(box((s*18.0,24.8,52.5),(9.55,8.0,34.),2.4))
  for z in [39.,60.]:
   # Rear access on the bench before MGN fitting
   b=b.cut(CY(20.8*s,12,z,1.68,26)).cut(CY(20.8*s,20.8,z,3.18,17))
   cap(a,'M3 x 10 duct to saddle',s*20.8,20.8,z,3,10,(0,-1,0),rhead=2.72,hhead=2.85)
  # Upper ear supports the vertical pivot and link stop
  ear=box((s*16.1,23.1,81.),(10.2,4.8,28),1.8)
  b=b.fuse(ear)
  for z in [78.35,91.65]:
   b=b.fuse(vbox((s*19.35,19.965,z),(6.5,7.35,3.25),1.8))
  b=b.cut(C(s*19.35,19.7,75.,1.28,21))
  # belt clamping recesses at the stored X position
  for zz in [50.45,60.45]:
   tool=box((13.15*s,34.15,zz),(18.3,2.72,6.65),.2,'X')
   b=b.cut(tool)
  for zz in [45.45,65.45]:
   b=b.cut(CY(s*10,19.,zz,1.64,23)).cut(CY(s*10,18.,zz,3.,6.75))
   cap(a,'MGN12H M3 x 14',s*10,24.75,zz,3,14,(0,1,0),rhead=2.71,hhead=2.7)
 # Planar gearbox seat and assembly access to latch pivots.
 b=b.cut(box((0,31.1,84.2),(48.,11.2,33.6)))
 for side in [-1,1]:
  b=b.cut(box((side*21.85,19.8,85),(12.55,7.24,10.04)))
  b=b.cut(C(side*19.35,19.7,93.275,2.38,2.9))
 b=b.cut(CY(-5,18,87,6.17,12))
 # Bolted drive housing
 for x,z in [(-12,73.8),(7.,73.8),(11.9,88.5),(-11.9,96)]:
  b=b.cut(CY(x,19,z,1.45,7)).cut(CY(x,18.7,z,2.32,4.4))
  cap(a,'Drive case screw M2.5 x 6',x,23.1,z,2.5,6,rhead=2.18,hhead=2.14)
 for x,z in datum:
  for start,v in pair(x,z):
   b=b.cut(cy(tuple(np.array(start)-np.array(v)*.15),v,rad+.012,6.30))
   a.put('Hardened radial seat',silver,cy(start,v,rad,6))
  b=b.cut(cq.Solid.makeSphere(2.65,(x,17.90,z),angleDegrees1=-90,angleDegrees2=90).intersect(box((x,19.4,z),(6,2.4,6))))
 a.put('7075 receiver and duct saddle',gray,b.clean())
 return a
def drive():
 a=Group()
 # Common geared motor. Motor / transmission outlines, not production internals.
 boxg=box((-.5,28.75,87.5),(30,6.5,33),3.2).cut(CY(-5,23,87,6.0,11))
 for x,z in [(-12,73.8),(7,73.8),(11.9,88.5),(-11.9,96)]:
  boxg=boxg.cut(CY(x,24,z,1.10,5.8))
 a.put('Reduction case - reserved',dark,boxg)
 back=box((-.5,41.25,88.0),(34.,18.5,34.),3.7).cut(CY(-5,31,87,5.6,2.4))
 for x,z in product([-13.45,12.45],[75.,101.]):
  back=back.cut(CY(x,47.5,z,2.06,4))
  a.Y('Motor end bell fastener',steel,x,47.5,z,1.99,2.85)
 a.put('Common motor envelope',black,back)
 shaft=CY(-5,18.65,87,5.45,13.50)
 # Spring-following hex, coaxial in the seated pose. Retreat 2.1 to disengage.
 key=cq.Workplane('XZ',origin=(-5,18.65,87)).polygon(6,8.55).extrude(3.12).edges('<Y').chamfer(.41).val()
 a.put('Floating hex drive',gold,shaft.fuse(key))
 a.cube('Rear loom landing',dark,(10.85,52.,92),(10.7,3.0,14.0),1.9)
 a.Y('Motor service port',teal,11,53.5,92,4.4,1.5)
 return a
def catches(opened=False):
 a=Group()
 for s in [-1,1]:
  # Rocker jaws in a horizontal plane. Outward turn frees both shoulders.
  X0=s*19.35
  crank=vbox((s*18.8,13.0,85),(4.74,16.5,9.7),1.2)
  crank=crank.fuse(vbox((s*18.24,6.30,85),(5.80,2.85,9.7),.49))
  crank=crank.fuse(C(X0,19.7,80.15,3.15,9.7))
  crank=crank.cut(C(X0,19.7,79.,1.29,14)).clean()
  if opened:crank=crank.rotate((X0,19.7,0),(X0,19.7,1),s*11.6)
  a.put('Swing latch '+('R' if s>0 else 'L'),gold,crank)
  a.Z('Latch pivot',steel,X0,19.7,76.8,1.24,16.475)
  a.Z('Pivot head',black,X0,19.7,93.275,2.19,1.5)
 return a
def ducts(v='I'):
 a=Group();folder=root/'.alps-cooling/shape'
 for s in [-1,1]:
  g=read(folder/(v+'-fitted.brep'))
  ii=read(folder/'inserts.brep')
  if s<0:g=g.mirror('YZ');ii=ii.mirror('YZ')
  a.put('Arc outlet '+('R' if s>0 else 'L')+' '+v,dark,g)
  for q in ii.Solids():a.put('M3 heat-set reference',gold,q)
 return a
def head(v='I',opened=False):
 f=Group();f.put('15 mm CPAP Y header',dark,read('fork.brep'))
 return {'Manifold':f,'Seat':mount(),'Drive':drive(),'Jaws':catches(opened),'Outlets':ducts(v)}
if __name__=='__main__':
 print('test',flush=True)
 p=head(sys.argv[1]if len(sys.argv)>1 else 'I')
 car=loadmesh('mech','alps')
 for k,g in p.items():
  print(k,'parts',len(g.cad),'quality',[(n,len(s.Solids()),s.isValid())for n,c,s in g.cad if len(s.Solids())!=1 or not s.isValid()],flush=True)
  pairs(car,g)
 for k1,k2 in combinations(p,2):
  print(k1,k2,flush=True);pairs(p[k1],p[k2])
 print('release',flush=True)
 pairs(catches(True),p['Seat']);pairs(catches(True),p['Outlets'])
 dump('head',Group(merged(p)))
