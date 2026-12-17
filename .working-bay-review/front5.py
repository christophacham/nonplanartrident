from basic import *
import cadquery as cq
from math import pi
def box(x0,x1,y0,y1,z0,z1,rad=0):
 w=cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=(False,False,False)).translate((x0,y0,z0))
 if rad:w=w.edges('|Z').fillet(rad)
 return w.val()
def mesh(s):
 v,f=s.tessellate(.013,.16)
 return tr.Trimesh(np.array([e.toTuple()for e in v]),f)
xc=-120.58
ys=28.9
a=26.4
Y=46.99952893
seat=13.6
def receiver():
 body=box(-35.3,35.3,16.3,50.9,0,2.8,2)
 addon=[]
 # Raised rails lift the ports clear of the left fan bundle
 for x in [-34.05,-16.5,0,16.5,34.05]:
  addon.append(box(x-1.17,x+1.17,17.5,39.6,2.4,seat))
 addon.append(box(-35.2,35.2,16.85,19.1,2.4,seat))
 # Tray floor
 addon.append(box(-35.3,35.3,16.3,40,seat-2.2,seat,1.9))
 # side partitions and rear stops
 for x in [-34.05,0,34.05]:
  addon.append(box(x-1.15,x+1.15,17.5,39.94,seat-.5,seat+7.3,.5))
 addon.append(box(-34.8,34.8,16.6,19.28,seat-.4,seat+8,.8))
 # short capture ledges near connector ends. The lever field stays clear
 for cx in [-16.48,16.48]:
  for sgn in [-1,1]:
   x=cx+sgn*14.88
   addon.append(box(x-1.15,x+1.15,38.55,40,seat-.1,seat+2.1,.26))
   addon.append(box(x-1.26,x+1.26,18,20.52,seat+6.60,seat+8.85,.26).cut(box(x-2,x+2,19.26,22,seat+5,seat+8.18)))
 body=body.fuse(*addon).clean()
 holes=[]
 for x in [-8.8,a]:
  for dx in [-5.4,5.4]:holes.append(box(x+dx-1.55,x+dx+1.55,Y-2.38,Y+2.38,-1,4,.52))
 # relieve under each tie arc from above, retain 6.4 mm central post
 for x in [-8.8,a]:
  for dx in [-4.55,4.55]:holes.append(box(x+dx-1.33,x+dx+1.33,Y-2.22,Y+2.22,1.4,4,.31))
 holes += [box(-36,-29.0,47.33,52,-1,4,.76),box(-1.1,4.88,47.4,52,-1,4,.85)]
 body=body.cut(*holes).clean()
 assert body.isValid() and len(body.Solids())==1
 return body
def wago(x):
 m=obj('2782').copy()
 m.apply_translation([-m.bounds.mean(0)[0],-m.bounds.mean(0)[1],-m.bounds[1,2]])
 m.apply_transform(np.diag([-1,-1,1,1]))
 m.apply_translation([x,ys,-508-seat])
 return m
def loop(x,H=11.92):
 w=2.8;th=.82
 r=min(2.2,H-8.05)
 def outer(b):
  u=3.55+b;v=r+b;dx=5.4+b;dz=H+b;t=2**-.5
  return (cq.Workplane('XZ',origin=(0,w/2 if b>0 else w/2+.2,0)).moveTo(-1.85,4.3-b).lineTo(1.85,4.3-b).threePointArc((1.85+u*t,7.85-u*t),(dx,7.85)).lineTo(dx,H-r).threePointArc((5.4-r+v*t,H-r+v*t),(5.4-r,dz)).lineTo(-5.4+r,dz).threePointArc((-5.4+r-v*t,H-r+v*t),(-dx,H-r)).lineTo(-dx,7.85).threePointArc((-1.85-u*t,7.85-u*t),(-1.85,4.3-b)).close().extrude(w if b>0 else w+.4).val())
 b=outer(th/2).cut(outer(-th/2))
 hd=cq.Workplane('XY').box(4.1,4.0,2.15).edges('|Y').fillet(.36).translate((0,0,H+1.23)).val()
 return b.fuse(hd).clean().rotate((0,0,0),(1,0,0),180).translate((x,Y,-500))
def new():
 b=receiver().rotate((0,0,0),(0,1,0),180).translate((xc,0,-508))
 return {'saddle':mesh(b),'dc_a':wago(xc-16.48),'dc_b':wago(xc+16.48),'tie_a':loop(xc-a),'tie_b':loop(xc+8.8)}
out=Path('branch');out.mkdir(exist_ok=True)
ass=cq.Assembly(name='69 DC carrier - two WAGO 221-415')
def add(n,s,c):
 assert s.isValid() and len(s.Solids())==1
 print(n,round(s.Volume(),2),s.BoundingBox().center.toTuple(),flush=True)
 ass.add(s,name=n,color=cq.Color(*np.array(list(bytes.fromhex(c)))/255))
add('03 - DC tray - HX008 and HX002',receiver().rotate((0,0,0),(0,1,0),180).translate((xc,0,-508)),'354953')
for i,x in enumerate([xc-16.48,xc+16.48]):
 s=cq.Shape.importBrep('w13.brep')
 b=s.BoundingBox()
 s=s.translate((-b.center.x,-b.center.y,-b.zmax)).rotate((0,0,0),(0,0,1),180).translate((x,ys,-508-seat))
 add('WAGO 221-415 - '+('24 V proposal' if not i else '0 V proposal'),s,'f98c20')
for x,tag in [(xc-a,'HX008'),(xc+8.8,'HX002')]:
 add('Tray tie - '+tag,loop(x),'f8bd49')
fn=out/'69 DC tray - WAGO pair.step'
ass.export(str(fn))
print('BRep checks',[(round(v.Volume(),2),v.isValid()) for v in cq.importers.importStep(str(fn)).solids().vals()])
