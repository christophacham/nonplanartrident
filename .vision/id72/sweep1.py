"""Camera supports C E F G. Local profile plane is the printing bed. All dimensions in mm."""
from reference import *
import trimesh as tm
from start import system
from scipy.optimize import brentq
from math import pi, sqrt, sin, cos
import sys
# upper / lower rail hole height, width interval, leading and trailing tangent lengths
dims={'C':(-70,-131,-7.45,8.56,18,14),'E':(-195,-262,-9.45,9.45,39,27),'F':(-69,-144,-9.45,9.45,37,27),'G':(-211,-259,-6.5,9.4,10,9)}
def basis(k):
 p,R=axes(k)
 a,n,_=system(k)
 upper,lower,sa,sb,l1,l2=dims[k]
 o=p+R@[0,-25,62]
 d=o-a;d[2]=0;L=np.linalg.norm(d);d/=L;s=np.cross(d,Z)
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
 U=upper-o[2];Lw=lower-o[2]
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
 ru,rl=(10,10) if k!='G' else (8,7)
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
 tmid={'C':[-23,-13],'E':[-25,-13],'F':[-28,-16],'G':[-19,-8]}[k]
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
def mount(k,rev=1):
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 upper,lower,sa,sb,l1,l2=dims[k]
 tr=plane(a+Z*o[2],d,s).location
 wc=np.array([A,Bs,1])
 g=stamp(profile(k,rev),wc*sa,wc*(sb-sa))
 g=g.moved(tr)
 holes=[a+Z*h for h in (upper,lower)]
 # central mount pad
 g=g.cut(B(o+u*1.7,[20.7,20.7,3.4],1.4,x=R[:,0],n=u))
 g=g.cut(cyl(o-u*11,u,3.45,15))
 for q in holes:g=g.cut(cyl(q-n,n,1.8,10))
 return g.clean()
if __name__=='__main__':
 for k in setup:
  p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
  g=mount(k);print(k,L,g.Volume(),g.isValid(),box(g),flush=True)
