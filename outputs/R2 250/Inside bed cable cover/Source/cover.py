"""Internal bed-cable cover for the R2 250 four-wall lift. Dimensions in mm.
Run with CadQuery 2.8 and trimesh. Output coordinates match the R2 master.
The moving saddle is at the level datum. Adjust it with the rear carriage.
"""
import cadquery as cq, math, numpy as np
from pathlib import Path
import sys
D=Path(__file__).resolve().parents[1]
left,right=-316.60,-239.
low,high=-497.,-187.
yf,yj,ys,yb=354.6,357.2,377.,379.6
lidholes=[(x,z) for z in [-195.,-490.] for x in [-307.8,-248.7]]
fixed=[(-261.,-199.),(-294.,-473.),(-249.,-473.)]
up=[-273.,-248.]
down=[-307.,-262.]
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
def one(s):
 s=s.clean()
 assert s.isValid() and len(s.Solids())==1 and s.Volume()>0
 return s.Solids()[0]
def b(x,X,y,Y,z,Z,r=0,axis='Y'):
 w=cq.Workplane('XY',origin=(x,y,z)).box(X-x,Y-y,Z-z,centered=False)
 if r:w=w.edges('|'+axis).fillet(r)
 return w.val()
def pin(p,d,r,l):return cq.Solid.makeCylinder(r,l,p,d)
def yhole(x,z,r,a=345,h=50):return pin((x,a,z),Y,r,h)
def slot(x,z,length,width,ang,a,e):
 return cq.Workplane('XZ',origin=(x,e,z)).slot2D(length,width,ang).extrude(e-a).val()
def pilots(x,z,a):
 return [yhole(x,z,2.2,a-.01,6.5),cq.Solid.makeCone(2.56,2.2,.36,(x,a-.01,z),Y)]
def cover():
 # The face is laid on the bed, including the four shallow wave recesses.
 g=b(left,right,yf,yj,low,high,5)
 g=g.cut(b(-259.4,-228,350,362,-483.5,-221,4.2))
 # Ease slot tips and the lower edge of the face.
 w=cq.Workplane(obj=g)
 e=[t for t in w.edges('|Y').vals() if t.Center().x>right-.1 and -485<t.Center().z<-219]
 g=w.newObject(e).fillet(2.6).val()
 g=cq.Workplane(obj=g).faces('<Y').edges().chamfer(.54).val()
 g=cq.Workplane(obj=g).faces('>Y').edges().fillet(.72).val()
 tools=[yhole(x,z,1.8) for x,z in lidholes]
 # Four closed outlines taken from the side fan. Keep the original logo centre.
 curves=cq.Shape.importBrep(str(D/'Source'/'NonplanarSlicer wave.brep')).Wires()
 assert len(curves)==4
 for wire in curves:
  edge=wire.scale(19/30).translate((-277.8,yf+.6,-207))
  tools.append(cq.Solid.extrudeLinear(edge,[],(0,-1.6,0)))
 # twin interrupted pinstripes
 for i in [0,3.5]:tools.append(slot(left+7+i,-348,221.-i*5,1.3,90,yf-1,yf+.4))
 return one(g.cut(*tools))
def tray():
 # Back plate and shoulders. The open side clears the moving saddle.
 base=b(left,right,ys,yb,low,high,5)
 g=b(left,right,yj,yb,low,high,5)
 inside=b(left+2.6,right-2.6,350,ys,low+2.6,high-2.6,3)
 g=g.cut(inside)
 g=g.cut(b(-260.,-232.,350,ys,-483.5,-221,4.2))
 # Relieve the rear lip beside the two moving bolt heads.
 g=g.cut(b(-243.,-230.,374,382,-475.,-235.,3.0))
 g=g.cut(b(-282.,-260.,350,385.,-504.,-454.,5))
 # Four pads for the front inserts, ribs connect them to the outer wall.
 parts=[];cut=[]
 for x,z in lidholes:
  parts.append(yhole(x,z,5.35,yj,ys-yj+.5))
  parts.append(b(x-3,x+3,yj,ys+.35,min(z,low+1.1) if z< -400 else z,z if z< -400 else high-1.1))
  cut+=pilots(x,z,yj)
 for x,z in fixed:
  if z>-300:cut.append(yhole(x,z,1.75))
  else:cut.append(slot(x,z,6.6,3.6,90,375,382))
 g=one(g.fuse(*parts))
 # Two narrow tie passages per station. A radiused support lifts the loom clear of the back.
 for z in [-412.,-396.]:
  pad=b(-309.7,-300.3,368.4,378,z-5.4,z+5.4,1.45,'Z')
  pad=cq.Workplane(obj=pad).faces('<Y').edges('|X').fillet(.95).val()
  g=one(g.fuse(pad))
  for x in [-311.5,-298.5]:cut.append(slot(x,z,5.,2.2,90,376.5,381))
 g=one(g.cut(*cut))
 # Break the edges of the rear wire exit.
 w=cq.Workplane(obj=g)
 e=[t for t in w.edges().vals() if abs(t.Center().y-ys)<.001 and -283<t.Center().x< -259 and t.Center().z<-450 and t.Length()>4]
 if e:g=one(w.newObject(e).fillet(.75).val())
 return g
def tear(x,y,a,d,r):
 # Horizontal clearance with a 45 degree roof towards the front in the print frame.
 g=pin((x,y,a),Z,r,d)
 q=[(x-r*.707,y-r*.707),(x+r*.707,y-r*.707),(x+.5,y-(r*math.sqrt(2)-.5)),(x-.5,y-(r*math.sqrt(2)-.5))]
 return g.fuse(cq.Workplane('XY',origin=(0,0,a)).polyline(q).close().extrude(d).val())
def bracket(top):
 # Both brackets print on the large rear planar face, pilots pointing up.
 if top:
  g=b(-279.4,-241.6,379.6,395.6,-175.2,-170,1.6,'Z')
  g=g.fuse(b(-267,-255,379.6,395.6,-205,-173,2.3))
  cut=[tear(x,386,-177,9,2.7) for x in up]+pilots(-261,-199,379.6)
 else:
  g=b(-313.8,-242,380.7,398.4,-500,-494.8,1.8,'Z')
  cut=[tear(x,390,-501,8,2.7) for x in down]
  for x,z in fixed[1:]:
   g=g.fuse(b(x-6,x+6,380.7,398.4,-497,-466.8,2.2))
   g=g.fuse(b(x-6,x+6,379.6,398.4,-489,-466.8,2.2))
   cut+=pilots(x,z,379.6)
 return one(g.cut(*cut))
def saddle():
 # The two annular seats are carried by separate metal tubes to the original counterbore floors.
 side=b(-237.0003,-232.0003,368.4,389.3,-362.6,-326.,2.,'Z')
 wing=b(-258.5,-233.6,368.4,372.4,-362.6,-326.,1.4,'Z')
 g=one(side.fuse(wing))
 w=cq.Workplane(obj=g)
 corners=[t for t in w.edges('|Z').vals() if abs(t.Center().x+237)<.02 and abs(t.Center().y-372.4)<.02]
 if corners:g=one(w.newObject(corners).fillet(2.15).val())
 cut=[]
 for z in [-341.,-357.]:
  cut.append(pin((-242,382.5,z),X,1.76,12))
  cut.append(cq.Workplane('YZ',origin=(-242,382.5,z)).polyline([(-1.24,1.24),(1.24,1.24),(.4,2.1),(-.4,2.1)]).close().extrude(12).val())
 for z in [-332.,-341.]:
  for x in [-254.5,-241.5]:cut.append(slot(x,z,4.9,2.2,90,366,376))
 g=one(g.cut(*cut))
 # Ease exit toward the short under-plate flex section.
 w=cq.Workplane(obj=g)
 e=[t for t in w.edges('|X').vals() if abs(t.Center().y-368.40)<.01 and t.Length()>8]
 return one(w.newObject(e).fillet(1.25).val())
def kit():
 return [('01 Full length cover',cover()),('02 Open tray',tray()),('03 Upper mount',bracket(True)),('04 Lower mount',bracket(False)),('05 Rear saddle',saddle())]
def printpose(g,i):
 if i<=3:
  g=g.rotate((0,0,0),X,90 if i==0 else -90)
  if i<=1:g=g.rotate((0,0,0),Z,90)
 bb=g.BoundingBox()
 return g.translate((-bb.xmin,-bb.ymin,-bb.zmin))
def build():
 import trimesh as tm
 (D/'CAD').mkdir(exist_ok=True);(D/'Print STLs').mkdir(exist_ok=True)
 parts=kit()
 a=cq.Assembly(name='Trident 250 inside cable cover - level')
 for i,(name,g) in enumerate(parts):
  p=printpose(g,i)
  stl=D/'Print STLs'/(name+'.stl')
  p.exportStl(str(stl),.008,.08,relative=False)
  mesh=tm.load(stl)
  print(name,np.round(mesh.extents,3),mesh.is_volume,mesh.body_count,round(mesh.volume/1000,2),flush=True)
  assert mesh.is_volume and mesh.body_count==1
  a.add(g,name=name,color=cq.Color(*[(int(['30333b','454951','333740','333740','cc2320'][i][k:k+2],16)/255) for k in (0,2,4)]))
  cq.exporters.export(g,str(D/'CAD'/(name+'.step')))
 a.export(str(D/'Inside cover - level.step'),write_pcurves=False)
if __name__=='__main__':build()
