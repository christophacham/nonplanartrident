import cadquery as cq,numpy as np,sys
from pathlib import Path
sys.path.insert(0,'B')
from fit import routes
import shapely.geometry as sh
from shapely.ops import unary_union
exec(open('B/audit.py').read().split('def rnd')[1].split('if __name__')[0].join(['def rnd','']))
out=Path('../outputs/R2 250/Daylight U');out.mkdir(exist_ok=True)
def cyl(x,y,r,z,h):return cq.Solid.makeCylinder(r,h,(x,y,z))
def prism(ps,z,h):return cq.Workplane('XY',origin=(0,0,z)).polyline(list(ps)).close().extrude(h).val()
def box(x,y,b,d,z,h):return cq.Solid.makeBox(b,d,h,(x,y,z))
def model(k):
 l=k[1]=='L';f=k[0]=='F'
 x0=-390 if l else 0;y0=0 if f else 390
 a=1 if l else -1;b=1 if f else -1
 X=84 if l else 32;Y=85 if f else 31
 holes=[(0,Y-4)]+([(X-4,0)]if f else [])
 xy=[(-9.8,Y-.35),(-9.8,14),(-6.8,11),(10.95,11),(10.95,-6.8),(13.95,-9.8),(X-.35,-9.8),(X-.35,9.8),(29.7,9.8),(9.8,29.7),(9.8,Y-.35)]if f else [(-9.8,Y-.35),(-9.8,14),(-6.8,11),(9.8,11),(12,13.2),(12,19.8),(9.8,22),(9.8,Y-.35)]
 g=prism(xy,-13.5,13.5)
 # angled underside on chamber side, wrap clipped nose around upright
 def bevel(test,d):
  nonlocal g
  es=[e for e in g.Edges() if e.BoundingBox().zmax<-13.49 and test(*e.Center().toTuple()[:2])]
  if es:g=g.chamfer(d,None,es)
 if f:bevel(lambda x,y:abs(x-9.8)<.01 or abs(y-9.8)<.01 or abs(x+y-39.5)<.1,5.6)
 else:bevel(lambda x,y:abs(x-12)<.01,3.5)
 bevel(lambda x,y:abs(x+9.8)<.01 or abs(y+9.8)<.01,2.4)
 g=g.chamfer(.45,None,[e for e in g.Edges()if e.BoundingBox().zmax<-13.49])
 # recessed socket seats, share original extrusion nuts
 for x,y in holes:
  c=box(-4.28,Y-9.65,10.57,12,-3.45,4) if not x else box(X-9.65,-4.28,12,10.57,-3.45,4)
  g=g.cut(c,cyl(x,y,1.73,-15,17),cyl(x,y,3.17,-15,7.55),cq.Solid.makeCone(3.52,3.17,.35,(x,y,-13.5)))
 # open raceway swept around both existing 1.2 mm conductors
 if k!='RL':
  tag={'FL':'DL3','FR':'DL2','RR':'DL1'}[k]
  paths=[]
  for s in 'PN':
   pts=curve(routes()[tag+s])
   pts=pts[pts[:,2]>-59]
   paths.append(sh.LineString(((pts[:,:2]-[x0,y0])*[a,b]).tolist()).buffer(1.62,quad_segs=4))
  poly=unary_union(paths).simplify(.12)
  for area in getattr(poly,'geoms',[poly]):
   cc=prism(list(area.exterior.coords)[:-1],-6.45,8)
   g=g.cut(cc)
 # three recessed witness marks across the elbow
 if f:
  for t in [-4,0,4]:
   s=cq.Workplane('XY',origin=(15+t*.707,15-t*.707,-14)).slot2D(8,1.55,55).extrude(1.5).val()
   g=g.cut(s)
 else:
  for yy in (14.6,17.6,20.6):
   g=g.cut(cq.Workplane('XY',origin=(.5,yy,-14)).slot2D(8,1.3,10).extrude(1.3).val())
 g=g.clean()
 if a<0:g=g.mirror('YZ')
 if b<0:g=g.mirror('XZ')
 g=g.translate((x0,y0,-40))
 print(k,g.isValid(),len(g.Solids()),g.Volume(),flush=True);assert g.isValid()and len(g.Solids())==1
 return g,[(x0+x*a,y0+y*b)for x,y in holes]
if __name__=='__main__':
 ass=cq.Assembly(name='80J Daylight U');wired=cq.Assembly(name='Daylight U wired')
 def add(g,n,c,wire=False):
  if not wire:ass.add(g,name=n,color=c)
  wired.add(g,name=n,color=c)
 for g,k,t,c in cq.Assembly.load('../outputs/R2 250/Daylight B/80F Wired assembly.step'):
  n=k.split('/')[-1]
  if 'Rail screw' not in n:add(g.moved(t),n,c,n.startswith('DL'))
 for k,name in zip(['FL','FR','RL','RR'],['Front left','Front right','Rear left','Rear right feed']):
  g,holes=model(k);add(g,k+' '+name,cq.Color(.17,.19,.22))
  p=g.rotate((0,0,0),(1,0,0),180);bb=p.BoundingBox();p=p.translate((-(bb.xmin+bb.xmax)/2,-(bb.ymin+bb.ymax)/2,-bb.zmin))
  for ext in ['step','stl']:cq.exporters.export(p,str(out/(k+' '+name+'.'+ext)),tolerance=.02,angularTolerance=.15)
  for j,(x,y)in enumerate(holes):
   screw=cyl(x,y,1.48,-47.45,12).fuse(cyl(x,y,2.75,-49.12,1.67)).cut(cq.Workplane('XY',origin=(x,y,-49.2)).polygon(6,2.31).extrude(1.18).val())
   add(screw,k+' M3x12 '+str(j+1),cq.Color(.11,.125,.14))
 ass.export(str(out/'80J Daylight U.step'));wired.export(str(out/'Daylight U wired.step'))
