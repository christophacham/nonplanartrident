from pathlib import Path
import sys,os
work=Path(__file__).resolve().parent
root=work.parent
outdir=root/'outputs/R2 250/Cutter dock'
os.chdir(root/'.working-cpap')
sys.path.insert(0,str(Path.cwd()))
from examine import *
from shapely.geometry import LineString,Polygon,MultiPoint
from shapely.ops import unary_union
from math import sqrt
from trimesh.transformations import rotation_matrix,translation_matrix
dwork=root/'.working-integral'
roller=np.array([-47.75,-3.5,84.85])
pivot=np.array([-9.986,-23.106,0.])
angle=19.
zcut=origin[2]+84.85
xb=-318.
dockY=39.
datum=np.array([-320,30.8,origin[2]])
lever=read('31_50')
def rot(a):return rotation_matrix(radians(a),Z,pivot)
def tip(a):return (rot(a)@np.r_[roller,1])[:3]
def pos(a=0,x=xb,ofs=0):return np.array([x,dockY-3.5-tip(a)[1]+ofs,origin[2]])
def ey(a):return pos(a)[1]-30.8
def move(g,a):return g.rotate(tuple(pivot),tuple(pivot+Z),float(a))
def tower(poly,z1,z2):
 p=[(x,y,z1) for x,y in poly]
 return cq.Solid.extrudeLinear(cq.Wire.makePolygon(p,close=True),[],(0,0,z2-z1))
def fil(g,r,sel):
 return cq.Workplane(obj=g).edges(sel).fillet(r).val()
def bevel(g,r,sel):return cq.Workplane(obj=g).edges(sel).chamfer(r).val()
def clamp():
 # The lip bears on the inside arc. Nothing is inserted behind the outer corner of the lever.
 pp=[(-47.75,-1.75),(-42.2,-2.92),(-38.2,-3.48),(-35.05,-1.1),(-29.5,-1.1),(-28.5,-2.1),(-28.5,-6.7),(-33,-10.9),(-35.5,-10.9),(-48.85,-6.82)]
 def ext(z,h):
  g=tower(pp,z,h).fuse(cyl((-47.75,-3.5,z),Z,3.5,h-z)).clean()
  ed=[e for e in g.Edges() if e.geomType()=='LINE' and abs(e.Length()-(h-z))<.002 and e.Center().x>-46]
  g=g.fillet(.78,ed)
  return bevel(g,.19,'not |Z')
 cam=mesh(lever)
 regions=[Polygon(a[:,:2]).buffer(0) for a in cam.section([0,0,1],[0,0,83.2]).discrete]
 reg=max(regions,key=lambda p:p.area).buffer(.11,join_style=1,quad_segs=5).simplify(.015)
 cut=tower(list(reg.exterior.coords)[:-1],81.998,87.702)
 g=ext(80.4,84.72).cut(cut)
 h=ext(84.98,89.30).cut(cut)
 # M2.5 clearance including a flat nut seat on the outside.
 bolts=[]
 for x,y in [(-47.75,-3.5),(-34.65,-7.9)]:
  hole=cyl((x,y,78),Z,1.385,16)
  g=g.cut(hole);h=h.cut(hole)
  def hexagon(r,z0,z1):
   return tower([(x+r*cos(t*pi/3),y+r*sin(t*pi/3)) for t in range(6)],z0,z1)
  head=fil(cyl((x,y,89.3),Z,2.22,1.55),.48,'>Z').cut(hexagon(.87,89.92,91.4))
  nut=bevel(hexagon(2.82,78.42,80.4),.17,'not |Z').cut(cyl((x,y,78),Z,1.25,3))
  bolts.extend([cyl((x,y,77.3),Z,1.25,12).fuse(head),nut])
 return [g.clean(),h.clean()]+bolts
def mount():
 # Upright 480. Rearward arm cranks outwards to miss the leftward excursion of the clamp.
 back=box((-379.992,-9,-127.6),(-371.65,10,-92.4),2.5,'|X')
 pts=[(-379.992,4),(-371.65,4),(-371.65,10.85),(-377.5,20),(-377.5,37.8),(-375.6,40.5),(-364.05,40.5),(-364.05,47.4),(-382,47.4),(-386.15,43.25),(-386.15,18.2),(-379.992,11.5)]
 arm=tower(pts,zcut-6,zcut+6)
 arm=fil(arm,1.25,'|Z')
 arm=bevel(arm,.5,'not |Z')
 g=back.fuse(arm).clean()
 bolts=[]
 for z in [-120,-100]:
  cut=cyl((-381,0,z),X,2.72,14).fuse(cyl((-375.6,0,z),X,5.1,6))
  g=g.cut(cut)
  head=fil(cyl((-375.6,0,z),X,4.7,2.75),1.6,'>X')
  key=tower([(1.80*cos(t*pi/3),1.80*sin(t*pi/3))for t in range(6)],0,3).rotate((0,0,0),Y,90).translate((-374.75,0,z))
  bolts.append(head.cut(key).fuse(cyl((-385.6,0,z),X,2.5,10)))
 pad=box((-374.6,dockY,zcut-5.15),(-364.1,40.5,zcut+5.15),.78,'|Y')
 pad=bevel(pad,.13,'not |Y')
 return [g,pad]+bolts
def generate():
 d=mount(); c=clamp()
 for name,parts in [('stop',d),('shoe',c)]:
  for j,s in enumerate(parts):
   print(name,j,s.isValid(),len(s.Solids()),round(s.Volume(),3),bounds(s))
   save(s,work/(name+str(j)))
 for a in [0,5,10,15,angle,20,22]:
  print(a,pos(a)-datum,'pin',pos(a)+tip(a))
if __name__=='__main__':generate()
