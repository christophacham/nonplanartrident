"""Camera supports C E F G. Local profile plane is the printing bed. All dimensions in mm."""
from reference import *
import trimesh as tm
from start import system

from math import pi, sqrt, sin, cos
import sys
# upper / lower rail hole height, width interval, leading and trailing tangent lengths
dims={'C':(-70,-132,-8.4,8.6,18,14),'E':(-195,-263,-9.88,9.88,39,27),'F':(-72,-139,-9.88,9.88,33,29),'G':(-209,-260,-9.85,8.0,10,9)}
def basis(k):
 p,R=axes(k)
 a,n,_=system(k)
 upper,lower,sa,sb,l1,l2=dims[k]
 o=p+R@[0,-25,62]
 d=o-a-4.2*R[:,1];d[2]=0;d=unit(d);s=np.cross(d,Z)*(-1 if k in 'FCG' else 1);L=(o-a)@n/(d@n)
 u=R[:,1];w=np.cross(n,u);w/=s@w
 A,B=d@w,Z@w;T=-(d@u)/(Z@u)
 return p,R,a,n,o,d,s,L,u,w,A,B,T
def stamp(s,b,e):
 return cq.Solid.extrudeLinear(s.translate(tuple(b)),[],tuple(e))
def bez(q,c1,c2,end):return q.bezier([tuple(c1),tuple(c2),tuple(end)],includeCurrent=True)
def profile(k,rev=1):
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 upper,lower,sa,sb,l1,l2=dims[k]
 rail=6/(d@n)
 zz=o[2]-Bs*((o-a)@s);U=upper-zz;Lw=lower-zz
 e=unit(np.array([1,T]));b=np.array([-e[1],e[0]]);tip=np.array([L,0])
 h=(1/(Z@u))*e[0]
 tp=tip+b*1.25*h;bt=tip-b*8*h
 # Exterior of arm starts on the upper heel. Two concave landings give the tool a straight approach.
 r=2.;f=7.6
 q=cq.Workplane('XY').moveTo(0,U+f-r)
 def corner(q,c,t,a,b):
  def at(ang):return tuple(np.array(c)+t*np.array([cos(ang),sin(ang)]))
  return q.threePointArc(at(.5*(a+b)),at(b))
 q=corner(q,(r,U+f-r),r,pi,pi/2).lineTo(rail-r,U+f)
 q=corner(q,(rail-r,U+f-r),r,pi/2,0)
 ru,rl={'C':(11,10),'E':(11,11),'F':(11,11),'G':(8,7)}[k] if rev>=2 else (10,10)
 q=q.lineTo(rail,U-6)
 q=corner(q,(rail+ru,U-6),ru,pi,1.5*pi)
 A0=np.array([rail+ru,U-6-ru])
 end=tp-e*22
 q=bez(q,A0+[l1,0],end-e*l2,end)
 # Pad with a single generously rounded end
 theta=np.arctan(T);radius=4
 q=q.lineTo(*(tp+e*14))
 q=corner(q,tp+e*14-b*radius,radius,theta+pi/2,theta)
 q=q.lineTo(*(bt+e*18+b*radius))
 q=corner(q,bt+e*14+b*radius,radius,theta,theta-pi/2)
 flat=bt-e*9
 q=q.lineTo(*flat)
 # Upper and lower chords join in a broad neck, with the bolt seat left clear.
 root=np.array([rail+rl,Lw+6+rl])
 tmid={'C':[-23,-13],'E':[-25,-13],'F':[-27,-14],'G':[-19,-8]}[k]
 shoulder=bt+e*tmid[0]+b*tmid[1]
 tangent=unit(e+0.25*b)
 q=bez(q,flat-6.5*e,shoulder+7*tangent,shoulder)
 run=(shoulder-root)[0]
 q=bez(q,shoulder-tangent*run*.325,root+[run*.46,0],root)
 q=corner(q,(rail+rl,Lw+6),rl,pi/2,pi)
 q=q.lineTo(rail,Lw-f+r)
 q=corner(q,(rail-r,Lw-f+r),r,0,-pi/2).lineTo(r,Lw-f)
 q=corner(q,(r,Lw-f+r),r,-pi/2,-pi)
 return q.close().val()

def windows(k,rev):
 # Rounded root, tapered through-window and half round end, extruded in the same skew as the body.
 if rev<2:return []
 left,top,bot,r,right,rt,rb,dy={
   'E':(14,-15.3,-33.05,6,111,-10.6,-20.,1.7),
   'F':(14,-34.1,-50.1,6,105,-21.2,-32.9,3.0),
   'C':(13,-21.4,-34.4,5,64,-11.9,-22.6,1.7),
   'G':(12,-5.4,-15.2,4,37,-5.5,-12.9,.4)
 }[k]
 # Start at upper left, arcs blended into cubic rails
 q=cq.Workplane('XY').moveTo(left,bot+r).lineTo(left,top-r)
 def arc(q,x,y,rad,beg,last):
  def at(a):return x+rad*cos(a),y+rad*sin(a)
  return q.threePointArc(at((beg+last)*.5),at(last))
 q=arc(q,left+r,top-r,r,pi,pi/2)
 angle={'C':.264,'E':.13,'F':.48,'G':.033}[k]
 rx=(rt-rb)*.5;center=np.array([right,(rt+rb)*.5])
 e=np.array([cos(angle),sin(angle)]);b=np.array([-e[1],e[0]])
 ln=right-left-r
 q=bez(q,[left+r+ln*.36,top],center+rx*b-e*(ln*.32),center+rx*b)
 q=arc(q,*center,rx,pi*.5+angle,-pi*.5+angle)
 q=bez(q,center-rx*b-e*(ln*.31),[left+r+ln*.52,bot],[left+r,bot])
 q=arc(q,left+r,bot+r,r,-pi/2,-pi)
 return [q.close().val()]
def edgesAt(g,z,tol=.00002):
 return [e for e in g.Edges() if abs(e.BoundingBox().zmax-z)<tol and abs(e.BoundingBox().zmin-z)<tol]
def bore(pt,n,up,r,length):
 # Compass top. Arc tangent to two 45 degree shoulders, with a short bridge at the crown.
 ey=unit(up-n*(n@up));ex=unit(np.cross(ey,n));theta=np.radians(49.);a=r*sin(theta);p=.33 if r<2 else .57;top=r/cos(theta)-p*np.tan(theta)
 return (cq.Workplane(plane(pt,ex,n)).moveTo(-a,r*cos(theta)).threePointArc((0,-r),(a,r*cos(theta)))
    .lineTo(p,top).lineTo(-p,top).close().extrude(length).val())
def rib(k,point,n,s,height=17.):
 # key nests in the extrusion mouth. Taper on both edges, nominal 0.35 mm per side in a 6 mm slot.
 side=unit(np.cross(Z,n))
 return cq.Workplane(plane(point-Z*height/2,n,Z)).polyline([(0.5,-2.65),(0,-2.65),(-1.05,-1.25),(-1.05,1.25),(0,2.65),(.5,2.65)]).close().extrude(height).val()
def interface(k):
 a,n,_=system(k)
 t=6.
 return a,n,t,[a+Z*h for h in dims[k][:2]]
def mount(k,rev=7):
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 upper,lower,sa,sb,l1,l2=dims[k]
 # spin the print so the exposed cheek is on top
 zz=o[2]-Bs*((o-a)@s)
 flip= -1 if k in 'FCG' else 1
 tr=plane(a+Z*zz,d,s*flip).location
 wc=np.array([A,Bs,flip])
 g=stamp(profile(k,rev),wc*sa,wc*(sb-sa))
 if rev>1:
  for wi in windows(k,rev):g=g.cut(stamp(wi,wc*(sa-1),wc*(sb-sa+2))).clean()
  for z,r in [(sb*flip,{'E':1.48,'F':1.28,'C':.82,'G':1.52}[k])]:
   g=g.fillet(r,edgesAt(g,z))

 if rev>=5:
  x0,yy={'E':(7.2,-24.0),'F':(7.2,-42.),'C':(6.6,-28),'G':(6.3,-10.3)}[k]
  outer=plane([x0+A*sb,yy+Bs*sb,flip*sb],X*flip,Z*flip)
  tag=cq.Workplane(outer).text(k,8.6,.84,font="DejaVu Sans",kind="bold",combine=False).val().translate((0,0,-flip*.50))
  g=g.cut(tag)
 g=g.moved(tr)
 holes=[a+Z*h for h in (upper,lower)]
 # Keep the full flat land on the slot lips. Set back the edges by 0.32 to clear
 # extrusion radii, end curls and elephant foot without moving the screw datum.
 if rev>=7:
  side=unit(np.cross(Z,n))
  low,high={'C':(-8.1,8.1),'E':(-8.05,8.05),'F':(-8.05,8.05),'G':(-8.05,6.05)}[k]
  # side = cross(Z,n), positive Y at G and positive X on the front posts
  mid=a+Z*((upper+lower)*.5)
  land=B(mid+side*((high+low)/2),[high-low,upper-lower+9,4],1.4,x=side,n=n)
  trim=B(mid-.34*n,[32,upper-lower+38,1.32],0,x=side,n=n).cut(land)
  g=g.cut(trim).clean()
 # Optional adjustments for a measured shoe, in millimetres.
 # The chamfer takes 0.50 mm off each side of this cutter at the seat.
 cut=B(o+u*1.7,[21.7,21.7,3.4],1.9,x=R[:,0],n=u)
 if rev>=5:cut=cut.chamfer(.5,None,[edge for edge in cut.Edges()if abs((np.array(edge.Center().toTuple())-o)@u)<1.e-4])
 g=g.cut(cut)
 if rev>1:
  g=g.cut(bore(o-11*u,u,s,3.45,15))
  for q in holes:
   g=g.cut(bore(q-n,n,s,1.8,10))
  g=g.fuse(rib(k,a+(upper+lower)*.5*Z,n,s))
 else:
  g=g.cut(cyl(o-u*11,u,3.45,15))
  for q in holes:g=g.cut(cyl(q-n,n,1.8,10))
 return g.clean()
if __name__=='__main__':
 for k in setup:
  p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
  g=mount(k);print(k,L,g.Volume(),g.isValid(),box(g),flush=True)
