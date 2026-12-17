from parts import *
from math import sqrt
sep=15.6
def b(x,y,z):return np.array([x,y,z],float)
# global coordinates in Trident
theta=radians(44)
u=b(-cos(theta),sin(theta),0)
head=origin+b(0,18,166)+34*u
B=b(-99.786376629,355.364834,-366.882935182)
dirB=b(-sin(pi/30),0,cos(pi/30))

def along(edges,t):return sum(e.Length() for e in edges)
def cuff(k,p,v,back):
 # dimensions along fitting axis from tip (-16 .. +14)
 def circle(s,r):return wp(p+s*v,r,v)
 def skin(start,end,s0,s1):
  return cq.Solid.makeLoft([circle(s0,start),circle(s1,end)],True)
 def ring(r0,r1,s,h):return tube(tuple(p+s*v),v,r0,h,r1)
 a=ring(13,11.37,-back,back+.26).fuse(ring(13,9.55,.26,2.74)).fuse(skin(13,10.65,3,12).cut(skin(9.55,7.6,3,12))).clean()
 add(k+' - flexible cuff 22 mm',a,black,'42',False)
 add(k+' - red cuff band',ring(13.47,13,-back+1.8,4),red,'42',False)
p0=head+u*12
turn=70.
p1=p0+b(-turn*sin(theta),turn*(1-cos(theta)),0)
r=(363.4-p1[1])/2
cx=-279
cy=p1[1]+r
def arch(shift=0):
 z=head[2]-shift
 n=lambda a:b(cx-r*sin(a),cy-r*cos(a),z)
 # semicircle and radius into the existing rear anchor
 p=b(-232,363.4,z)
 j=90-shift
 q=b(-142-shift,363.4,z-j)
 start=b(cx,p1[1],z)
 return [arc(start,n(pi/2),b(cx,363.4,z)),line(b(cx,363.4,z),p),arc(p,(-232+j/sqrt(2),363.4,z-j+j/sqrt(2)),q),line(q,(-142-shift,363.4,-184))]
def paths():
 p=head+u*12
 q=B+dirB*12
 near=b(-142,363.4,-184)
 hose=[arc(p,p1+b(turn*sin(theta/2),turn*(cos(theta/2)-1),0),p1),line(p1,b(cx,p1[1],head[2]))]+arch()+[bez([near,near-b(0,0,83),q+dirB*70,q])]
 a=origin+b(-1.91,59.45,141.5);f=b(cx,p1[1],head[2]-sep)
 e=b(-142-sep,363.4,-184);t=b(-174,364,-402)
 th=radians(0)
 C=b(cx-r*sin(th),cy-r*cos(th),head[2]-sep)
 lead=[bez([a,a+b(0,0,26),a+b(-17,22,33),f+b(41,7,-1),C+b(17,0,0),C])]
 ca=arch(sep)
 ca[0]=arc(C,(cx-r,cy,f[2]),(cx,363.4,f[2]))
 tail=[bez([e,e-b(0,0,75),t+b(0,0,95),t]),line(t,(-174,364,-483))]
 return hose,lead+ca+tail
def clip():
 a=cyl((0,0,-3.6),Z,11.5,7.2).fuse(cyl((0,-sep,-3.6),Z,5.25,7.2)).fuse(box((-4.65,-15.6,-3.6),(4.65,-9,3.6)))
 a=a.cut(cyl((0,0,-5),Z,9.72,10)).cut(cyl((0,-sep,-5),Z,3.26,10))
 a=a.cut(box((-7.6,0,-5),(7.6,20,5))).cut(box((-2.4,-25,-5),(2.4,-sep,5))).clean()
 a=a.fillet(.52,[e for e in a.Edges() if e.geomType()=='LINE' and abs(e.Length()-7.2)<.01])
 return a.fillet(.29,[e for e in a.Edges() if e.geomType()=='CIRCLE' and e.Length()>25])
def clips():
 g=clip().rotate((0,0,0),X,90)
 for i,deg in enumerate([15,90,165]):
  t=radians(deg)
  p=(cx-r*sin(t),cy-r*cos(t),head[2])
  a=g.rotate((0,0,0),Z,90-deg).translate(p)
  add('Dual saddle '+str(i+1),a,red,'42',False)
 j=g.rotate((0,0,0),Z,90).rotate((0,0,0),Y,90).translate((-142,363.4,-141))
 add('Rear cable keeper',j,red,'42',False)
if __name__=='__main__':
 start('42')
 h,c=paths()
 print('flex',along(h[:-1],1)-24,'hose',along(h,1),'cable',along(c,1),'lead',c[0].Length())
 for k,l in [('hose',h),('cable',c)]:
  v=np.array([e.positionAt(t).toTuple() for e in l for t in np.linspace(0,1,70)])
  np.save(k+'.npy',v)
  for e in l:
   if e.geomType()!='LINE':
    a=np.array([e.positionAt(t).toTuple() for t in np.linspace(0,1,101)])
    print(k,round(e.Length(),2),round(1/max(np.linalg.norm(np.diff(a,2,axis=0),axis=1))*(e.Length()/100)**2,2))
 add('Eco Turbo - 19 mm hose',sweep(h,9.5,7.6),'414955','42',False)
 add('SHT36 - 6 mm umbilical',sweep(c,3),'191d26','42',False)
 cuff('Blower',B,dirB,16)
 cuff('Toolhead',head,u,15)
 clips()
 # Cable saddle bonds on the front of the existing Eco cradle.
 seat=box((-180,376.6,-433),(-168,379.6,-421),1.9,'|Y')
 stem=box((-178.9,364,-432),(-169.1,377.4,-422),1,'|Y')
 hook=cyl((-174,364,-432),Z,5.3,10)
 hold=seat.fuse(stem).fuse(hook).cut(cyl((-174,364,-434),Z,3.18,14)).cut(box((-176.27,355,-433),(-171.73,364,-421))).clean()
 add('Rear loom clip - on Eco bracket',hold,black,'42',False)
 add('Rear clip bond pad',box((-179.8,379.6,-432.8),(-168.2,380,-421.2),1.7,'|Y'),red,'42',False)
