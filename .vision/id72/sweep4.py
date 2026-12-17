"""Camera supports C E F G. Local profile plane is the printing bed. All dimensions in mm."""
from reference import *
import trimesh as tm
from start import system
from scipy.optimize import brentq
from math import pi, sqrt, sin, cos
import sys
# upper / lower rail hole height, width interval, leading and trailing tangent lengths
dims={'C':(-70,-131,-7.95,8.3,18,14),'E':(-195,-262,-9.45,9.45,39,27),'F':(-71,-137,-9.45,9.45,30,31),'G':(-213,-268,-11.4,10.,13,13)}
def basis(k):
 p,R=axes(k)
 a,n,_=system(k)
 if k=='G':a=np.array([-9.,375.2,0]);n=X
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
 rail=6/(d@n) if k!="G" else 18.2/(d@n)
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
 ru,rl={'C':(11,10),'E':(11,11),'F':(11,11),'G':(10,9)}[k] if rev>=2 else (10,10)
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
 tmid={'C':[-23,-13],'E':[-25,-13],'F':[-27,-14],'G':[-22,-10]}[k]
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
   'E':(13,-14.7,-33.2,6,111,-10.6,-20.,1.7),
   'F':(14,-32.,-49.3,6,105,-20.5,-32.2,3.0),
   'C':(13,-20.8,-34.4,5,64,-11.9,-22.6,1.7),
   'G':(25,-10.3,-20.,4.,56,-6.8,-15.4,.4)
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
 # key nests in the extrusion mouth. Taper on both edges, nominal 0.3 per side in a 6 mm slot.
 side=unit(np.cross(Z,n))
 return cq.Workplane(plane(point-Z*height/2,n,Z)).polyline([(0.5,-2.65),(0,-2.65),(-1.05,-1.25),(-1.05,1.25),(0,2.65),(.5,2.65)]).close().extrude(height).val()
def interface(k):
 a,n,_=system(k)
 if k=='G':a=np.array([0.,379.99970015,0]);n=-Y
 t=12. if k=='G'else 6.
 return a,n,t,[a+Z*h for h in dims[k][:2]]
def mount(k,rev=4):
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

 g=g.moved(tr)
 if k=='G':
  a=np.array([0.,379.99970015,0]);n=-Y
  # Canted plate wraps onto the open slot beside the cable channel
  q=(cq.Workplane('XY',origin=(0,0,-300)).moveTo(-30,a[1]).lineTo(19,a[1])
    .radiusArc((23,a[1]+4),-4).lineTo(23,450).lineTo(-30,450).close().extrude(150).val())
  g=g.cut(q)
 holes=[a+Z*h for h in (upper,lower)]
 # central mount pad
 cut=B(o+u*1.7,[20.7,20.7,3.4],1.4,x=R[:,0],n=u)
 g=g.cut(cut)
 if rev>1:
  g=g.cut(bore(o-11*u,u,s,3.45,15))
  for q in holes:
   if k=='G':
    g=g.cut(cyl(q-n,n,1.8,26),cyl(q+12*n,n,3.8,12))
   else:g=g.cut(bore(q-n,n,s,1.8,10))
  g=g.fuse(rib(k,a+(upper+lower)*.5*Z,n,s))
 else:
  g=g.cut(cyl(o-u*11,u,3.45,15))
  for q in holes:g=g.cut(cyl(q-n,n,1.8,10))
 return g.clean()
if __name__=='__main__':
 for k in setup:
  p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
  g=mount(k);print(k,L,g.Volume(),g.isValid(),box(g),flush=True)
