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
for idx,(label,tag,off,attach)in enumerate([('Bed','imu',ax,np.array([10,85,-10])),('Frame','ref',np.zeros(3),np.array([-400.,0,-329.]))]):
 def put(n,g,c):
  if idx:g=g.rotate((0,0,0),(0,0,1),180)
  add(label+' '+n,g.translate(tuple(attach)),c,tag,off)
 put('shelf',br,cyan)
 for j,y in enumerate([-10,10]):
  put('M3 head '+str(j),cyl(np.array([4.,y,0]),X,2.7,1.65),titan)
 for si in (-1,1):
  put('support '+str(si),slab([21,7.76*si,11.5],[20,2,5],.25),dark)
 put('XIAO Sense',slab([21,0,14.55],[21,17.8,1.1]),'0c7963')
 put('processor',slab([18,0,15.8],[8,10,1.4],.45),titan)
 put('USB C',slab([29,0,16.65],[7.5,9,3.1],.65),titan)
 put('port opening',slab([32.77,0,16.65],[.08,7.7,1.9],0),dark)
 put('IMU',slab([20.5,0,13.5],[2.6,3,1],.28),dark)
 for j in range(7):
  for side in [-1,1]:put('contact %s %s'%(side,j),slab([13.38+j*2.54,side*8,15.16],[1.4,1.5,.12],.23),bright)
br.exportStep(str(dest/'IMU shelf.step'))
m=tm.Trimesh(*tess(br.rotate((0,0,0),(1,0,0),90)));m.apply_translation(-m.bounds[0]);assert m.is_volume;m.export(dest/'IMU shelf - side down.stl')
# Reference envelopes on bridge. Base of crossbar z=210, lens face z 185
for j,x in enumerate([-390,0]):
 add('Bridge leg '+str(j),slab([x,155.8,95],[20,20,230]),blue,'bridge')
 add('Bridge foot '+str(j),slab([x,155.8,-7],[27,39,26]).cut(slab([x,155.8,-7],[20,20,30],0)),blue,'bridge')
add('Overhead bridge',slab([-195,155.8,220],[410,20,20]),blue,'bridge')
add('Thermal cradle',slab([-195,155.8,207],[78,42,6],2),blue,'bridge')
add('TC001 envelope',slab([-195,155.8,197],[71,42,14],3),bright,'bridge')
for r,z,t,c,name in [(11,187,3,dark,'lens'),(8,185,2,'71301c','window')]:add('LWIR '+name,cyl(np.array([-195.,155.8,z]),Z,r,t),c,'bridge')
# front stereo module
add('Front clip',slab([-195,-14,-30],[73,8,20]),blue,'stereo')
def pitch(g):return g.rotate((0,0,0),(1,0,0),-34).translate((-195,-34,-46))
add('Stereo pod',pitch(slab([0,0,0],[104,16,28],2)),purple,'stereo')
for x in [-31,31]:
 for y,r,t,c in [(8,8,8,dark),(16,6,1,'2083b5')]:add('OV %s %s'%(x,y),pitch(cyl(np.array([x,y,0.]),Y,r,t)),c,'stereo')
for j,x in enumerate([-390,0,-195]):
 # dashed by color in viewer, envelopes only
 p=[[-406,14,-350],[16,14,-350],[-213,406,-350]][j]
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
 add('Air '+str(i),slab([p[0]+(-16 if i<2 else 16),p[1],p[2]],[12,19,24]),'68b376','air')
add('Filament monitor zone',slab([63,297,18],[42,32,26]),'68b376','feed')
add('Tool vibration zone',slab([-184,131,-74],[19,8,23]),cyan,'acc')
add('Carrier vibration zone',slab([-14,80,-10],[8,22,19]),cyan,'accBed',ax)
bed=CollisionManager()
for n,v,f,c,t,k in pickle.load(open('bed','rb')):bed.add_object(n,tm.Trimesh(v+ax,f))
for n,m in hw.items():
 if n.startswith('Bed ') or n.startswith('Carrier '):
  vv=bed.in_collision_single(m,return_names=True)
  if vv[0]:print(n,vv)
  if n.startswith('Bed '):
   others=CollisionManager()
   for nn,v,f,c,t,k in pickle.load(open('bed','rb')):
    if not nn.startswith('Arm 3'): others.add_object(nn,tm.Trimesh(v+ax,f))
   print(n,others.min_distance_single(m,return_name=True))
json.dump(rows,open('addons.json','w'))
geo.export(str(dest/'Proposed instrumentation - level.step'))
parts=cq.importers.importStep(str(dest/'Proposed instrumentation - level.step')).solids().vals()
print(len(parts),'parts',all(p.isValid() for p in parts))
