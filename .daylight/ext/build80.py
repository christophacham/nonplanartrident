from fit import *
import cadquery as cq
from scipy.spatial import ConvexHull
from itertools import product
r=json.load(open('pcb.json'))['270']
a=cq.Assembly(name='80 Daylight')
ink='252C34';metal='8592A2';accent='D83132';white='FFF8DC'
def box(l,w,h,x,y,z):return cq.Workplane().box(l,w,h).translate((x,y,z)).val()
def drill(x,y,z,r,h):return cq.Solid.makeCylinder(r,h,(x,y,z))
def add(s,name,col):
 assert s.isValid(),name
 a.add(s,name=name,color=cq.Color(*[i/255 for i in bytes.fromhex(col)]))
def place(i,g):
 c,R=configs[i];return g.moved(cq.Plane(tuple(c),tuple(R[0]),tuple(R[2])).location)
outline=[(-135,-3.18),(-131,-5.5),(131,-5.5),(135,-3.18),(135,3.18),(131,5.5),(-131,5.5),(-135,3.18)]
holes=[(*p,1.6)for p in r['MountingHole']]+[(e*109.5,d*1.27-.005*e,.5)for d,e in product([-1,1],repeat=2)]
for x,y in r['MountingHole']:
 holes.extend((x+2.4*np.cos(t),2.4*np.sin(t),.25)for t in np.arange(8)*np.pi/4)
pcb=cq.Workplane('XY',origin=(0,0,-2)).polyline(outline).close().extrude(1.6).val().cut(*[drill(x,y,-3,r1,4) for x,y,r1 in holes])
# Raised packages on reference PCB
pcb=pcb.fuse(*[box(2.5,3.2,.6,x,y,-.1)for x,y in r['R']],*[box(2.8,3.5,.8,x,y,0) for x,y in r['LED']])
cq.exporters.export(pcb,str(out/'80 PCB 270.step'))
# bonded black channel with reveal for terminals and independent shoes
section=[(-7,-4),(7,-4),(7,1.6),(5.7,1.6),(5.7,-2.2),(-5.7,-2.2),(-5.7,1.6),(-7,1.6)]
channel=cq.Workplane('YZ',origin=(-92,0,0)).polyline(section).close().extrude(184).val()
channel=cq.Workplane(obj=channel).edges('|X').fillet(.32).val()
cq.exporters.export(channel,str(out/'80 Recess 184.stl'))
braces=[]
for i in 'LRF':
 add(place(i,pcb),i+' Daylight 270 v1.2',white)
 add(place(i,channel),i+' Graphite baffle',ink)
 c,R=configs[i];axis,b,n=R
 perp=np.array([1,0,0]) if i!='F' else np.array([0,1,0])
 u=perp if np.cross(axis,perp)[2]>0 else -perp
 rail={'L':-390,'R':0,'F':0}[i]
 for x,_ in r['MountingHole']:
  sign=np.sign(x);label=i+('1'if sign<0 else '2')
  center=pos(i,x,0,0)
  foot=center.copy();foot[2]=-40;foot+=perp*(rail-foot@perp)
  # angled strut to a low profile flange above the LED
  high=foot.copy();high+=perp*({'L':-30,'F':-14,'R':4}[i]);high[2]=-44.4
  sec=np.array([pos(i,x,y,z) for y,z in product([-4.4,4.4],[-2,-9])]+[high+u*h for h in [-3.4,3.4]]+[high+u*h+[0,0,4.4] for h in [-3.4,3.4]])
  pts=(sec-center)@np.stack([u,[0,0,1]]).T
  hull=pts[ConvexHull(pts).vertices]
  pl=cq.Plane(tuple(center-axis*5),tuple(u),tuple(axis))
  body=cq.Workplane(pl).polyline(hull.tolist()).close().extrude(10).val()
  def flange(pt,l,w):
   return cq.Workplane(cq.Plane(tuple(pt-[0,0,2.2]),tuple(axis),(0,0,1))).box(l,w,4.4).edges('|Z').fillet(1.8).val()
  tab=flange(foot-axis*sign*6.7,23.4,14)
  bridge=flange((foot+high+[0,0,4.4])/2,10,abs((high-foot)@u)+6.8)
  screw=foot-axis*sign*12.5
  body=body.fuse(tab,bridge).clean()
  body=body.cut(cq.Solid.makeCylinder(2.3,6.2,tuple(center-1.9*n),tuple(-n)),drill(*list(screw-[0,0,8]),1.7,12)).clean()
  assert len(body.Solids())==1
  add(body,label+' shoe',ink);braces.append(body)
  cq.exporters.export(body,str(out/(label+' shoe.stl')))
  fast=drill(x,0,-6.4,1.45,6).fuse(drill(x,0,-.4,2.7,1.55));add(place(i,fast),label+' M3x6',metal)
  add(place(i,drill(x,0,-6.2,2.25,4).cut(drill(x,0,-7,1.5,6))),label+' M3 insert','C99B52')
  add(drill(*(screw-[0,0,4.4]),1.48,8).fuse(drill(*(screw-[0,0,6.1]),2.75,1.7)),label+' rail M3x8',metal)
  print(label,'screw',screw,'web',round(body.Volume()),'PCB overlap',body.intersect(place(i,pcb)).Volume(),'channel',body.intersect(place(i,channel)).Volume(),flush=True)
# rear post adhesive raceway with outward opening cover
track=box(2,10,360,11,390,-265).fuse(*[box(5,1.4,360,14.5,390+sg*4.3,-265)for sg in [-1,1]]).clean()
add(track.rotate((0,390,0),(0,390,1),90).translate((-41,6.25,0)),'D1 rear panel wire channel',ink)
add(box(10,1.3,360,-41,413.9,-265),'D2 rear wire cap',ink)
a.export(str(out/'80 Daylight installed.step'))
