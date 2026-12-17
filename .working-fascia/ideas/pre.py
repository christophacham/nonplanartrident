import cadquery as cq, math, numpy as np
from pathlib import Path
from cadquery import Vector as V
from math import sqrt, sin, cos, pi, radians
import sys
from shapely.geometry import Polygon,box as rectangle
from scipy.spatial import ConvexHull
def block(x,X,y,Y,z,Z):
 return cq.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))
def hull(vertices):
 v=np.array(vertices)
 H=ConvexHull(v)
 faces=[]
 for ix,eq in zip(H.simplices,H.equations):
  a,b,c=v[ix]
  if np.dot(np.cross(b-a,c-a),eq[:3])<0:b,c=c,b
  faces.append(cq.Face.makeFromWires(cq.Wire.makePolygon([tuple(a),tuple(b),tuple(c)],close=True)))
 sh=cq.Solid.makeSolid(cq.Shell.makeShell(faces)).clean()
 assert sh.isValid()
 return sh
def poly(pts,post,vec):
 return cq.Solid.extrudeLinear(cq.Wire.makePolygon([post(x,y) for x,y in pts],close=True),[],vec)
def plan(p,z,Z):return poly(p,lambda x,y:(x,y,z),(0,0,Z-z))
def front(p,y,Y):return poly(p,lambda x,z:(x,y,z),(0,Y-y,0))
def side(p,x,X):return poly(p,lambda y,z:(x,y,z),(X-x,0,0))
def tilt(s):return s.rotate((0,0,0),(1,0,0),35).translate((0,-4.441,-521))
def flat(p,z,Z):return tilt(poly(p,lambda x,t:(x,-t,z),(0,0,Z-z)))
def pair(s):return [s,s.mirror('YZ')]
def mirrorPts(prof):
 return prof+[(-x,z) for x,z in prof[::-1]]
def octo(w,a,b,t):
 return mirrorPts([(w-t,a),(w,a+t),(w,b-t),(w-t,b)])
def rim(w,a,b,t):return flat(octo(w,a,b,t),-6,-.72).fuse(flat(octo(w,a,b,t),-.78,.69).cut(flat(octo(72.2,-.4,91.98,3.35),-2,3))).clean()
def paint(shapes,path):
 t=cq.Compound.makeCompound(shapes)
 t.exportStl(path+'.stl',tolerance=.04,angularTolerance=.175)
def hexes(bx,bX,z0,z1,pitch,cx,cz,r,lim=None):
 polylist=[]
 for m in range(-6,7):
  for n in range(-12,13):
   x=cx+(n+0.5*(m%2))*pitch
   z=cz+m*pitch*sqrt(3)/2
   pg=Polygon([(x+r*cos(pi/6+j*pi/3),z+r*sin(pi/6+j*pi/3)) for j in range(6)])
   g=pg.intersection(rectangle(bx,z0,bX,z1))
   if lim is not None:g=g.intersection(Polygon(lim))
   if g.area>28:
    g=g.buffer(-.9).buffer(.9,quad_segs=3)
    if g.area>27:polylist.append(list(g.exterior.coords)[:-1])
 return polylist
def base():
 # visible deck, frame and joint returns
 paint([block(-185,185,-7.75,95,-504,-500),block(-157,157,6.6,9,-585,-519),block(-184,184,9.5,95,-584,-582),block(-194,194,88,92,-582,-512)],'support')
 paint([block(-205,-185,-10,86,-520,-500),block(185,205,-10,86,-520,-500)],'ends')
 paint([tilt(cq.Workplane('XY').box(134,82,.09).edges('|Z').fillet(2.3).val().translate((0,-45.73,.015)))],'lcd')
 # spacer under glass
 paint([flat(octo(71,.5,91,4),-13.2,-.8)],'spacer')
def grille(s,x,X,p,offset,deep=6):
 holes=[front(poly,-21,-10+deep) for poly in hexes(x,X,-580,-526.2,p,offset,-544.95,(p-3)/sqrt(3))]
 return s.cut(*holes).clean()
def wall(x0,x1,y0,y1,z0,z1,top,th=3.5):
 p=[(x0,y0),(x1,y1),(x1,y1+th),(x0,y0+th)]
 q=plan(p,z0,z1)
 if top:
  m,b=top
  q=q.cut(front([(x0-2,m*(x0-2)+b),(x1+2,m*(x1+2)+b),(x1+2,-480),(x0-2,-480)],-105,4))
 return q
def mx(a,b,y,Y,v):return y+(Y-y)/(b-a)*(v-a)
def pieces(k,mode=1):
 bs=[];rs=[]; shade=[]; floor=[]; gr=[]
 def sides(s):bs.extend(pair(s))
 def red(s):rs.extend(pair(s))
 def recess(s):shade.extend(pair(s))
 def vent(s):gr.extend(pair(s))
 def ends(x,dx,origin,sp=25):
  # Front wing recessed webs across the fixed part
  face=block(x,160.9,-10,-4.85,-585.82,-520.22)
  face=grille(face,x+1.55,157.7,sp,origin,6.5)
  sides(face)
  sides(block(75,160.9,-9.8,5,-525.5,-520.1))
  sides(block(75,160.9,-9.95,5,-585.82,-581.12))
  recess(block(x+.1,160.8,1,3,-585,-522.4))
 def lower(a,b,u,v,t):
  return plan([(a,u-.55),(b,v-.55),(b,v+.35),(a,u+.35)],-582.62,-582.62+t)
 # block views into the rear electronics
 if k=='A':
  ends(123.25,0,145.4,23)
  bs.append(rim(78,-.67,96,5.4))
  # Single crisp facet, only the tapered front facet is pierced.
  x,X,y,Y=77,124,-79.6,-10
  m=.7002*(Y-y)/(X-x)-.21
  b=-524.28+.7002*(y+10)-m*x
  Z=lambda u,v:-524.28+.7002*(v+10)-.21*(u-x)
  p=[(x,y),(X,Y),(x,Y)]
  def tops(a):return [(u,v,Z(u,v)+a) for u,v in p]
  sides(hull(tops(0)+tops(-3.2)))
  sides(front([(x,-521.2),(X,-521.2),(X,Z(X,Y)-.12),(x,Z(x,Y)-.12)],-10,-7.2))
  q=wall(x,X,y,Y,-582.9,-510,(m,b),4.25)
  # dark diagonal inset parallel to the taper and three fluted openings
  def strip(a,B,dh,m0=.0,inset=1.9):
   u=lambda i:mx(x,X,y,Y,i)
   pts=[(a,b+m*a-dh),(B,b+m*B-dh),(B-1,b+m*(B-1)-dh-inset),(a-1,b+m*(a-1)-dh-inset)]
   return front(pts,-90,6).intersect(plan([(x,y-1),(X,Y-1),(X,Y+1),(x,y+1)],-594,-517))
  for i,a in enumerate([91,98.6,106.2,113.8]):
   r=[(a,m*a+b-3.8),(a+4.9,m*(a+4.9)+b-3.8),(a+3.3,-578.7),(a-1.6,-578.7)]
   q=q.cut(front(r,-108,0))
  sides(q)
  recess(wall(x+4,X-1,mx(x,X,y,Y,x+4)+4.0,Y+2.5,-581,-516,(m,b-1),1.1))
  sides(plan([(x,y),(X,Y),(x,Y)],-583.6,-581))
  # lip and taper red cut
  red(flat([(74,56),(76.63,53.37),(76.63,89),(73.96,91.67)],.65,1.10))
  rs.append(flat(mirrorPts([(72.05,92.55),(76.65,87.95),(76.65,90.55),(72.35,94.93)]),.65,1.1))
  # lip bridge across the recess
  sides(front([(77,-583.45),(79,-583.45),(79,-576.8),(77,-576.8)],-78,-12))
  bs.append(front(mirrorPts([(71,-577.2),(77.9,-577.2),(77.9,-582),(74,-584.5)]),-76,-70))
  sides(side([(-80.5,-575.7),(-12,-527.6),(-9,-527),(-9,-584.5),(-73,-584.5)],73.6,77.15))
  red(front([(128.5,-583.5),(159,-583.5),(159,-581.65),(130.35,-581.65)],-10.38,-9.96))
 elif k=='B':
  ends(148,0,159,22.5)
  bs.append(rim(77.9,-.72,95.8,4.6))
  x,X,y,Y=77,149,-58,-10
  # Full field of point-up cells across a shallow wraparound face
  m=.7002*(Y-y)/(X-x)
  b=-524.1+.7002*(y+10)-m*x
  outer=wall(x,X,y,Y,-585.6,-510,(m,b),5.5)
  stretch=sqrt(1+((Y-y)/(X-x))**2)
  lim=[(0,-580.5),(83,-580.5),(83,m*(77+83/stretch)+b-3.7),(0,m*77+b-3.7)]
  cut=[]
  for pol in hexes(1.4,83,-580.5,-525.6,21.7,15.0,-545,10.9,lim):cut.append(front([(77+u/stretch,z) for u,z in pol],-83,1))
  sides(outer.cut(*cut).clean())
  recess(wall(x,X-1,y+6.7,Y+6.7,-584,-516,(m,b-0.7),1.5))
  back=flat([(75,6.45),(149,6.45),(77,66.1),(75,66.1)],-5,-.24)
  lim=[(79,10),(141.5,10),(79,61.2)]
  cut=[flat(pol,-7,1.6) for pol in hexes(79,142,10,63,21.65,91,24.5,10.55,lim)]
  sides(back.cut(*cut).clean())
  recess(flat([(75,6.45),(149,6.45),(77,66.1),(75,66.1)],-8.35,-7.8))
  sides(side([(-80.3,-575.9),(-11,-527.7),(-8.5,-527.6),(-8.5,-584),(-71,-584),(-80.3,-580)],73.4,77.05))
  sides(plan([(76.6,-57.9),(149,-10),(148,-7.1),(76.6,-7.1)],-585.64,-581.2))
  # continuous red lower sill wrapping around the pod
  bs.append(plan([(-77,-58),(-77,-76),(-72.5,-81),(72.5,-81),(77,-76),(77,-58)],-585.55,-574.9))
  rs.append(plan(mirrorPts([(160,-10.62),(149.15,-10.62),(77.58,-58.34),(77.58,-76.28),(72.79,-81.65)])+[(s*a,v) for s in [-1,1] for a,v in ([(72.4,-80.8),(76.9,-75.9),(76.9,-57.8),(148.9,-9.92),(160,-9.92)] if s==-1 else [])] if False else [(-160,-10.6),(-149.15,-10.6),(-77.55,-58.3),(-77.55,-76.3),(-72.8,-81.6),(72.8,-81.6),(77.55,-76.3),(77.55,-58.3),(149.15,-10.6),(160,-10.6),(160,-9.9),(148.93,-9.9),(76.9,-57.9),(76.9,-75.9),(72.4,-80.95),(-72.4,-80.95),(-76.9,-75.9),(-76.9,-57.9),(-148.93,-9.9),(-160,-9.9)],-583.2,-580.5))
  red(flat([(73.6,9),(76.1,6.5),(76.1,29),(73.6,31.5)],.6,1.1))
 elif k=='C':
  ends(132.5,0,145.3,23)
  x,X,y,Y=71,133.7,-54,-10
  bs.append(rim(76.6,-.51,95.3,5))
  # fastback louvres and a tucked display, inclined lower chin
  m=.48*(Y-y)/(X-x)
  b=-535.2-m*X
  skin=wall(x,X,y,Y,-581,-510,(m,b),4.4)
  cuts=[]
  for j in range(6):
   a=80+8.5*j
   pg=[(a,-576.05),(a+5,-576.05),(a+12.3,m*(a+12.3)+b-3.8),(a+7.3,m*(a+7.3)+b-3.8)]
   cuts.append(front(pg,-80,1))
  sides(skin.cut(*cuts).clean())
  recess(wall(x,X-1,y+5.5,Y+5.5,-582,-510,(m,b-1),1.6))
  # shallow z-fold
  def capz(a,v):return -535.2+.48*(v+10)
  pts=[(x,y),(X,Y),(x,Y)]
  sides(hull([(a,v,capz(a,v)+d)for a,v in pts for d in [0,-3]]))
  sides(front([(74,-521),(134,-521),(134,-536),(74,-536)],-10,-5))
  sides(plan([(x,y),(X,Y),(x,Y)],-581,-578.4))
  sides(side([(-78,-576),(-10,-528),(-6,-527),(-6,-582),(-46,-582),(-63,-579)],70.5,74.0))
  bs.append(flat(octo(74,6,94,6.3),-8.7,-4.5))
  # Red cast shadow beneath the thin glass bezel
  rs.append(flat(octo(76.8,1,95.7,5),-6.3,-3.15).cut(flat(octo(73,1,92.3,5),-8,-1)))
  red(flat([(73.35,71),(75.65,68.7),(75.65,89.8),(71.1,94.35),(53,94.35),(55.05,92.3),(70,92.3),(73.35,88.95)],.65,1.11))
  red(front([(101,-584),(160.25,-584),(160.25,-581.8),(103.2,-581.8)],-10.4,-9.94))
  # side-wall bridge
  sides(block(72.7,75,-50,-9.5,-576,-554))
 for name,arr in [('body',bs),('red',rs),('shadow',shade)]:
  for it,q in enumerate(arr):
   if not q.isValid():print('check',name,it)
  paint(arr,k+name)
if __name__=='__main__':
 base()
 for opt in sys.argv[1:]:pieces(opt)
