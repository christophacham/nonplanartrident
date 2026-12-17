from collar import cyl,cub,assem,axis,z,Y,seat,screw
from common import *
from math import sqrt,sin,cos,pi
out=root/'outputs/DownDraft16';out.mkdir(exist_ok=True)
back=-17.10277091
r=2.85
bore=1.65
def arc2(a,b,cc):
 u=np.array(a)-cc;v=np.array(b)-cc
 return np.array(cc)+np.linalg.norm(u)*(u+v)/np.linalg.norm(u+v)
def shoulder(s):
 # Full-height swept root follows the original cover wall and rounds into the screw ring.
 x=axis;lo=15.
 xo=15.220288 if s>0 else 15.279694
 zo=23.31354
 h=22.98;xx=xo+sqrt(1-(h-zo)**2)
 # top: two arcs tangent to stock wall and to the boss.
 # center B at angle phi=99deg from axis, ext. tangent to boss and to 1 mm outer corner
 phi=91*pi/180
 u=np.array([cos(phi),sin(phi)])
 D=np.array([x-xo,z-zo])+r*u
 rf=(1-D@D)/(2*(D@u-1))
 b=np.array([x,z])+u*(r+rf)
 ptop=np.array([xo,zo])+(b-[xo,zo])/(1+rf)
 pt=np.array([x,z])+u*r
 start=(xx,h)
 # bottom root: fillet tangent to the circle, then roll into the lower edge
 theta=-86*pi/180
 u2=np.array([cos(theta),sin(theta)])
 q=np.array([x,z])+u2*r
 c1=np.array([x,z])+u2*(r+.32)
 q1=c1+[.32,0]
 q2=[q1[0],15.84]
 c2=[q2[0]-.84,15.84]
 q3=[c2[0],lo]
 # cut out obsolete C-profile end then fill with one continuous outline
 w=cq.Workplane('XZ',origin=(0,back,0)).moveTo(14.55,lo).lineTo(14.55,h).lineTo(*start)
 w=w.threePointArc(tuple(arc2(start,ptop,np.array([xo,zo]))),tuple(ptop))
 w=w.threePointArc(tuple(arc2(ptop,pt,b)),tuple(pt))
 w=w.threePointArc((x+r,z),tuple(q)).threePointArc(tuple(arc2(q,q1,c1)),tuple(q1))
 w=w.lineTo(*q2).threePointArc(tuple(arc2(q2,q3,c2)),tuple(q3)).close()
 core=w.extrude(back-seat).val()
 extra=cyl(x,3.3,seat,back).intersect(cub(12,14.90,seat-1,back+1,15,22.9))
 core=core.fuse(extra).clean()
 # a gradual transition avoids the offset step on V15
 def circle(y,dx,rr):
  return cq.Wire.makeCircle(rr,cq.Vector(x+dx,y,z),cq.Vector(0,1,0))
 final=cq.Solid.makeLoft([circle(back,0,r),circle(Y,.072,2.745)],True)
 whole=core.fuse(final).clean()
 if s<0:whole=whole.mirror('YZ')
 return whole.Solids()[0]
def shape(s):
 # replace the old crescent from the counterbore depth to the rear wall
 a=cub(14.68,21.1,seat,back+.65,13,22.98)
 return a if s==1 else a.mirror('YZ')
def core16():
 v=cq.Shape.importBrep('src16.brep')
 # Shave away small remnants on the rear edge of the trimmed STEP
 v=v.cut(cub(-20,20,back,-15.94,13,16.19),tol=1e-6).clean()
 print('nubs',v.isValid(),len(v.Solids()),v.Volume())
 for s in [-1,1]:
  a=shoulder(s)
  print('shoulder',s,a.isValid(),a.Volume(),box(a))
  v=v.cut(shape(s),tol=1e-6).clean()
  print('carve',v.isValid(),len(v.Solids()))
  v=v.fuse(a,tol=1e-5).clean()
  print('join',v.isValid(),len(v.Solids()),v.Volume(),len(v.Faces()))
  v=v.cut(cyl(s*axis,2.985,-31,seat),cyl(s*axis,bore,-31,Y+1),tol=1e-6).clean()
  print('bore',v.isValid(),len(v.Solids()),v.Volume())
 if v.isValid():v.exportBrep('root16.brep')
 return v
if __name__=='__main__':core16()
