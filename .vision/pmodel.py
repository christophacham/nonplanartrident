from zem import B,plane,cyl,cylinder,camera,box,unit,tess,screws,X,Y,Z,keeper,web,cutgate
from pathlib import Path
import cadquery as cq,numpy as np,math,pickle
out=Path('../outputs/R2 250/Rear camera 73');out.mkdir(parents=True,exist_ok=True)
# Optical front at [X,Y,Z]. Angles toward left from -Y and down from level.
origin=np.array([-107.,351.,-200.])
yaw=24.;pitch=1.6
def orient(a,b):
 a,b=np.radians([a,b])
 r=np.array([-np.cos(a),np.sin(a),0]);w=np.array([np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),np.sin(b)])
 return np.stack([r,np.cross(w,r),w],1)
R=orient(yaw,pitch)
T=plane(origin,R[:,0],R[:,2]).location
def local(s):return s.moved(T)
def cable():
 # 3.6 OD clearance proxy for a captive pigtail. Tangent lead-in to a 15 mm radius quarter turn.
 q=cq.Workplane(plane([0,0,0],Z,-X)).moveTo(22,0).lineTo(29,0).radiusArc((44,-15),15).lineTo(44,-63).wire().val()
 return cq.Workplane('XY',origin=(0,0,22)).circle(1.8).sweep(q,isFrenet=True).val()
def carrier():
 # back strut below horizontal 2020, U socket and sliding capture fork
 a=np.array([-122,386,-170.0000005]);h=[a-7*X,a+7*X]
 plate=B(a-2*Z,[26,15.8,4],1.8)
 m=origin+R@[0,11,18.1]
 base=np.array([-122,375,-185.])
 end=np.array([m[0],m[1],-185.])
 top=B(a-Z*8.5-Y*3,[7.,9.6,12],.98)
 neck=B(a-Z*14-Y*6.5,[7,17.,9],1.25)
 arm=B((base+end)/2,[np.linalg.norm(end-base)+8,10.,8.],2.6,x=unit(end-base))
 boss=B([m[0],m[1],-188.7],[12.,9,6.9],1.35,x=R[:,0])
 g=plate.fuse(top,neck,arm,boss,local(web()))
 # Clear camera and rear retainer channel through any merged material
 g=g.cut(local(B([0,0,21],[15.55,15.55,14])))
 g=g.cut(local(B([0,0,23.3],[26,17.25,2])))
 for o in h:g=g.cut(cyl(o+Z,-Z,1.8,7))
 return g.clean(),h
def parts():
 b,h=carrier()
 yield '73-01 Drop bracket',b,'237778'
 yield '73-02 Fork',local(keeper()),'ed6937'
 for k,g,c in screws(h,-Z):yield k,g,c
 for k,g,c in camera():yield 'Module '+k,local(g),c
 yield 'USB bend allowance',local(cable()),'dd8438'
def exportit():
 import trimesh as tm
 a=cq.Assembly(name='73 Rear camera - prototype');rec=[];bodies=[]
 rail=cq.Shape.importBrep('../.feed43/motion/corner/frame273.brep')
 for k,g,c in parts():
  print(k,len(g.Solids()),g.isValid(),box(g).ravel().round(3),'rail',round(g.intersect(rail).Volume(),6),flush=True)
  assert g.isValid()and len(g.Solids())==1
  for n,q in bodies:
   if np.min(np.minimum(box(q)[1],box(g)[1])-np.maximum(box(q)[0],box(g)[0]))>1e-5:
    i=q.intersect(g).Volume()
    assert i<1e-4,(n,k,i)
  a.add(g.Solids()[0],name=k,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
  v,f=tess(g);rec.append((k,v,f,c));bodies.append((k,g))
  if k.startswith('73'):
   m=tm.Trimesh(v,f)
   if k.startswith('73-01'):m.apply_transform(tm.transformations.rotation_matrix(np.pi,[1,0,0]))
   else:m=tm.Trimesh(*tess(keeper()))
   m.apply_translation(-m.bounds[0]);m.export(out/(k+'.stl'))
   check=tm.load(out/(k+'.stl')); print('stl',check.extents,check.is_volume,len(check.split()))
   assert check.is_volume and len(check.split())==1
   g.exportStep(str(out/(k+'.step')))
 pickle.dump(rec,open('p73.pkl','wb'))
 a.export(str(out/'73 Rear camera - prototype.step'))
 back=cq.importers.importStep(str(out/'73 Rear camera - prototype.step')).solids().vals()
 assert len(back)==len(bodies)
 for b,(name,g) in zip(back,bodies):assert b.isValid() and abs(b.Volume()-g.Volume())<.01
 print('step pass')
if __name__=='__main__':exportit()
