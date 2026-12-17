from pathlib import Path
import sys
sys.path.insert(0,'..')
from reference import *
import trimesh as tm, json,base64
from trimesh.collision import CollisionManager
dest=Path('../../../outputs/R2 250/Sensor mockup');dest.mkdir(exist_ok=True)
geo=cq.Assembly(name='Y120 sensor study at zero tilt')
rows=[];hw={}
def add(label,part,c,tag,offset=(0,0,0)):
 assert part.isValid()
 world=part.translate(tuple(offset));geo.add(world,name=label,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
 v,f=tess(part)
 def enc(a):return base64.b64encode(a.tobytes()).decode()
 rows.append([tag,c,enc(v.astype('f4')),enc(f.astype('u4'))]);hw[label]=tm.Trimesh(v+offset,f)
ax=np.array([-195,155.8-(85-120/3**.5),-311])
cyan='0cb9bd';dark='21313f';bright='f8b134';titan='c5d3d8';blue='3e6686';purple='aa75ec'
def slab(p,size,r=1):return B(np.array(p,float),size,r)
# 20 x 20 rear profile to the right. Side-print along Y.
outline=[(0,-9),(4,-9),(4,3.5),(5.5,5),(34,5),(34,9),(0,9)]
br=cq.Workplane('XZ').polyline(outline).close().extrude(16,both=True).val()
for dy in [-10,10]:
 br=br.cut(cyl(np.array([-1.,dy,0]),X,1.83,10))
br=br.fillet(1.2,[e for e in br.Edges()if abs(e.Center().x-34)<.01 and e.Length()>30])
# Board underside on nonconductive adhesive mounting layer
sample=cq.Assembly(name='Sensor shelf')
for idx,(label,tag,off,attach)in enumerate([('Bed','imu',ax,np.array([10,85,-10])),('Frame','ref',np.zeros(3),np.array([-390.,-9.99970015,-329.]))]):
 def put(n,g,c):
  if idx:g=g.rotate((0,0,0),(0,0,1),-90)
  add(label+' '+n,g.translate(tuple(attach)),c,tag,off)
 put('shelf',br,cyan)
 for j,y in enumerate([-10,10]):
  put('M3 head '+str(j),cyl(np.array([4.,y,0]),X,2.7,1.65),titan)
 for si in (-1,1):
  put('support '+str(si),slab([21,7.76*si,11.5],[20,2,5],.25),dark)
 put('XIAO Sense',slab([21,0,14.55],[21,17.8,1.1]),'0c7963')
 put('processor',slab([18,0,15.8],[8,10,1.4],.45),titan)
 put('USB C',slab([29,0,16.65],[7.5,9,3.1],.65),titan)
 put('port opening',slab([32.79,0,16.65],[.08,7.7,1.9],0),dark)
 put('IMU',slab([20.5,0,13.5],[2.6,3,1],.28),dark)
 for j in range(7):
  for side in [-1,1]:put('contact %s %s'%(side,j),slab([13.38+j*2.54,side*8,15.16],[1.4,1.5,.12],.23),bright)
br.exportStep(str(dest/'IMU shelf.step'))
m=tm.Trimesh(*tess(br.rotate((0,0,0),(1,0,0),90)));m.apply_translation(-m.bounds[0]);assert m.is_volume;m.export(dest/'IMU shelf - side down.stl')
# Reference envelopes on bridge. Base of crossbar z=210, lens face z 185
for j,x in enumerate([-390,0]):
 add('Bridge leg '+str(j),slab([x,195,95],[20,20,230]),blue,'bridge')
 add('Bridge foot '+str(j),slab([x,195,-7],[27,39,26]).cut(slab([x,195,-7],[20,20,30],0)),blue,'bridge')
add('Overhead bridge',slab([-195,195,220],[410,20,20]),blue,'bridge')
# PT3 hole pattern, USB location and socket centre from GroupGets board CAD.
# USB connector faces the back. Stand-offs give 11 mm rear clearance.
add('Bridge sensor plate',slab([-195,176,208],[42,60,4],3),blue,'bridge')
def pc3(n,g,c):
 g=g.rotate((0,0,0),(1,0,0),180).translate((-205.348,174.583,195))
 add(n,g,c,'bridge')
pcb=slab([10.3378,11.9253,.79],[25.7556,28.9306,1.58],2.54)
for i,(x1,y1) in enumerate([(0,0),(20.6756,0),(0,23.8506),(20.6756,23.8506)]):
 p1=np.array([x1,y1,0])
 pcb=pcb.cut(cyl(p1-Z,Z,1.1,4))
 pc3('M2 standoff '+str(i),cyl(p1-11*Z,Z,2.05,11).cut(cyl(p1-12*Z,Z,1.05,13)),titan)
 pc3('M2 head '+str(i),cyl(p1+1.58*Z,Z,1.8,1.1),titan)
pc3('PureThermal 3 USB carrier',pcb,bright)
pc3('USB C connector',slab([10.34,1.24,3.18],[9,7.3,3.2],.5),titan)
pc3('Lepton socket',slab([10.348,18.783,3.705],[10.78,10.6,4.25],.4),dark)
pc3('FLIR Lepton 3.5 envelope',slab([10.348,18.783,7.53],[12.7,11.8,3.4],.8),dark)
pc3('Lepton window',cyl(np.array([10.348,18.783,9.23]),Z,4.25,.77),'71301c')
for j,x1 in enumerate([-.99,21.77]):
 pc3('I O header clearance '+str(j),slab([x1,11.925,-4.25],[2.5,19.4,8.5],.35),'253545')
# front stereo module
def pitch(g):return g.rotate((0,0,0),(1,0,0),-34).translate((-195,-36,-46))
pod=pitch(slab([0,0,0],[104,16,28],2))
add('Front clip',slab([-195,-18,-30],[73,16,20]).cut(pod),blue,'stereo')
add('Stereo pod',pod,purple,'stereo')
for x in [-31,31]:
 for y,r,t,c in [(8,8,8,dark),(16,6,1,'2083b5')]:add('OV %s %s'%(x,y),pitch(cyl(np.array([x,y,0.]),Y,r,t)),c,'stereo')
for j,x in enumerate([-390,0,-195]):
 # dashed by color in viewer, envelopes only
 p=[[-410,14,-350],[20,14,-350],[-213,416,-350]][j]
 add('Proposed scale '+str(j),slab(p,[2,10,300] if j<2 else [10,2,300],0),bright,'tape')
 p[2]=-359
 if j==0:p[0]-=6
 elif j==1:p[0]+=6
 else:p[1]+=6
 add('Reader zone '+str(j),slab(p,[8,16,30] if j<2 else [16,8,30]),bright,'read'+str(j))
# rebase reader to bed origin coordinates
for j,r in enumerate(rows):
 if r[0].startswith('read'):r[2]=base64.b64encode((np.frombuffer(base64.b64decode(r[2]),'f4').reshape(-1,3)-ax).astype('f4').tobytes()).decode()
# auxiliary sensor zones
for i,p in enumerate([[-390,0,-102],[-390,0,-424],[0,390,-340]]):
 add('Air '+str(i),slab([-390,-16,-424] if i==1 else [p[0]+(-16 if i<2 else 16),p[1],p[2]],[19,12,24] if i==1 else [12,19,24]),'68b376','air')
add('Filament monitor zone',slab([63,297,18],[42,32,26]),'68b376','feed')
add('Tool vibration zone',slab([-184,131,-74],[19,8,23]),cyan,'acc')
add('Carrier vibration zone',slab([-14,80,-10],[8,22,19]),cyan,'accBed',ax)
bed=CollisionManager()
for n,v,f,c,t,k in pickle.load(open('bed','rb')):bed.add_object(n,tm.Trimesh(v+ax,f))
for n,m in hw.items():
 if n.startswith('Bed ') or n.startswith('Carrier '):
  vv=bed.in_collision_single(m,return_names=True)
  if vv[0]:print(n,vv)
for h,ds in [('Bed shelf',ax),('Frame shelf',np.zeros(3))]:
 b=hw[h]
 print(h,b.bounds)
for j,((name,part,loc,col)) in enumerate(geo):
 if 'shelf' in name or 'M3' in name:
  print(name,part.isValid())
json.dump(rows,open('addons.json','w'))
geo.export(str(dest/'Proposed instrumentation - level.step'))
parts=cq.importers.importStep(str(dest/'Proposed instrumentation - level.step')).solids().vals()
print(len(parts),'parts',all(p.isValid() for p in parts))
