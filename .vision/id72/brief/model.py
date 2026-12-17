from pathlib import Path
import cadquery as cq,numpy as np,math
from math import sin,cos,pi,radians
from functools import lru_cache
dst=Path('../../../outputs/R2 250/Carrier comparison');dst.mkdir(exist_ok=True)
# X centred on bed, Y origin on front mounting line. Z in 20A mount stack.
rt=14.87
shift=(-195.,70.8,-236.)
def fil(g,r):return cq.Workplane().newObject([g]).edges('|Z').fillet(r).val()
def one(s):return s.Solids()[0]
def prof(q,z=0,d=6):return cq.Workplane('XY',origin=(0,0,z)).polyline(q).close().extrude(d).val()
def disk(p,r,z=-1,d=8):return cq.Solid.makeCylinder(r,d,(*p,z))
def sym(q):return q+[(-x,y)for x,y in q[::-1]]
def slot(x,y,l,d,a,z=-1,t=8):return cq.Workplane('XY',origin=(x,y,z)).slot2D(l,d,a).extrude(t).val()
def xyz(x,y,z,vec):return cq.Solid.makeCylinder(1.27,9,(x,y,z),vec)
def drill(g,pts):
 for j,(x,y) in enumerate(pts):
  g=g.cut(disk((x,y),6),disk((x,y),7.015,2,5))
  for i in range(6):
   a=radians(60*i+(30 if j<2 else 0));g=g.cut(disk((x+9.9*cos(a),y+9.9*sin(a)),1.50 if i%2==0 else 1.25))
 return g.clean()
def features(size):
 h=(size-250)/2
 return [(-175-h,-22),(175+h,-22),(0,255.8+2*h)],[(-120-h,0),(120+h,0),(0,205+2*h)]
@lru_cache(None)
def makeT(size):
 piv,pads=features(size)
 H=(size-250)/2;Y=205+2*H;P=120+H;L=175+H
 # Left and right tangent lines meet circular ends. Outer boundary data traced by scaled drawing.
 dx=H*.055
 q=[(9.1,Y+39),(9.1,Y+36),(20,Y+23),(20,Y-15),(10,Y-27),(10,103+H),(90+dx,10),
    (P-20,10),(P-10,13.5),(P,14.6),(P+10,13.5),(P+20,10),(L-3,10),(L+12.6,-14.104)]
 a=math.atan2(7.896,12.6)
 q[-1]=(L+rt*cos(a),-22+rt*sin(a))
 b=math.atan2(-8.3,-12.34)
 # curve around each outboard bearing lug, avoiding a seam between arcs
 low=[(L+rt*cos(b),-22+rt*sin(b)),(L-26,-10),(P+20,-10),(P+10,-13.5),(P,-14.6),(P-10,-13.5),(P-20,-10),(80+dx,-10),(43+dx,33)]
 rearY=piv[-1][1]
 # Start at the bottom of the left to right rear arc
 sy=rearY-10
 sx=(rt**2-100)**.5
 out=cq.Workplane('XY').moveTo(-sx,sy).threePointArc((0,rearY+rt),(sx,sy))
 for pt in q:out=out.lineTo(*pt)
 out=out.threePointArc((L,-22-rt),low[0])
 for pt in sym(low)[1:]:out=out.lineTo(*pt)
 out=out.threePointArc((-L,-22-rt),(-q[-1][0],q[-1][1]))
 for x,y in q[-2::-1]:out=out.lineTo(-x,y)
 g=out.close().extrude(6).val()
 g=fil(g,2.6)
 g=g.cut(fil(prof([(-31,46),(31,46),(0,82+H)],-1,8),3))
 g=drill(g,piv)
 for i,(x,y) in enumerate(pads):
  # Two pin slots. M3 pilot locations use the drawing proportions. Nominal only.
  a=radians(90 if i==2 else 37 if i==0 else 143)
  u=np.array([cos(a),sin(a)]);v=np.array([-sin(a),cos(a)]);c=np.array([x,y])
  for sign in (-1,1):
   g=g.cut(slot(*(c+5*v*sign),24,3.84,math.degrees(a)))
   g=g.cut(disk(c+15*u*sign,1.25))
  if i!=2:
   for sign in (-1,1):g=g.cut(disk(c+[20*sign,0],1.25))
 # edge M3 pilot holes for cable blocks in right and left arms
 for sign in (-1,1):
  for h in (0,64.1):g=g.cut(xyz(-11*sign,Y-h-27.15,3,(sign,0,0)))
  for h in [0,50]:
   a=radians(40.65);v=np.array([sin(a),-cos(a)]);normal=np.array([cos(a),sin(a)])
   pt=np.array([10.,103+H])+v*(27+h)+normal*1
   g=g.cut(xyz(pt[0]*sign,pt[1],3,(-sign*normal[0],-normal[1],0)))
 return g.clean()
def mapxy():
 # Perspective rectification of the pressure carrier using the 3 presumed support eyes and 3 bed fasteners
 src=[[36,580],[760,560],[390,114],[152,528],[649,516],[389,177]]
 dst0=sum(features(250),[])
 rows=[];b=[]
 for (x,y),(u,v)in zip(src,dst0):
  rows.extend([[x,y,1,0,0,0,-x*u,-y*u],[0,0,0,x,y,1,-x*v,-y*v]]);b.extend([u,v])
 H=np.r_[np.linalg.lstsq(rows,b,rcond=None)[0],1].reshape(3,3)
 def mm(x,y):
  a=H@[x,y,1];return a[:2]/a[2]
 print('photo fit mm',[(mm(*pt)-u).round(1)for pt,u in zip(src,dst0)])
 return mm
def pressure():
 piv,pads=features(250)
 # Rounded triangular perimeter approximated from the product photo
 t=255.8
 q=[(9,t-10),(161,2),(167,-3),(185,-13),(181,-26),(161,-29),(150,-12),(138,-12),(136,-17),(104,-17),(102,-12)]
 g=prof(sym(q))
 g=g.fuse(prof([(-9,t-13),(-7,t),(7,t),(9,t-13)]))
 for j,p in enumerate(piv):
  g=g.fuse(disk(p,rt,0,6))
 g=g.clean()
 def win(pts,r=2.1):return fil(prof(pts,-1,8),r)
 # centre and symmetrical openings
 g=g.cut(win(sym([(40,33),(60,11)])),win([(-29,45),(29,45),(0,79)]))
 for sign in [-1,1]:
  def cut(q):return win([(sign*x,y)for x,y in q])
  g=g.cut(cut([(11,104),(36,68),(93,90),(55,142),(11,126)]),
          cut([(11,139),(51,152),(19,198),(17,186),(11,181)]),
          cut([(45,55),(98,83),(149,11),(138,11),(137,19),(103,19),(101,11),(83,11)]))
 for x in (-22,22):
  for y in (39,95):g=g.cut(disk((x,y),1.25))
 g=drill(g,piv)
 for x,y in pads:
  for i in (-14,14):
   for j in (-14,14):g=g.cut(disk((x+i,y+j),1.1))
  g=g.cut(disk((x,y),7))
 return g.clean()
def loadpad(x,y):
 g=fil(cq.Workplane('XY').box(34,34,3,centered=(True,True,False)).val(),3)
 for i in (-14,14):
  for j in (-14,14):g=g.cut(disk((i,j),1.14))
 g=g.cut(disk((0,0),2.15))
 for a in [-1,1]:
  g=g.cut(slot(0,10*a,20,2,0),slot(11*a,2.6*a,13,2,90),slot(-5*a,-2*a,9,2,90))
 return g.translate((x,y,6))
def sz(g):
 b=g.BoundingBox()
 return np.round([b.xlen,b.ylen,b.zlen],4)
def asm(title,ps,out=dst):
 a=cq.Assembly(name=title)
 for n,p,col in ps:
  assert p.isValid() and len(p.Solids())==1,(n,p.isValid(),len(p.Solids()))
  a.add(one(p),name=n,color=cq.Color(*[i/255 for i in bytes.fromhex(col)]))
 f=out/(title+'.step');a.export(str(f));back=cq.importers.importStep(str(f)).solids().vals();assert len(back)==len(ps)and all(m.isValid()for m in back)
 print(title,len(back),sz(back[0]),flush=True)
def kits():
 K=[('DoubleT 250 drawing estimate',makeT(250).translate(shift),'315569')]
 P=[('Sensor plate 250 photo estimate',pressure().translate(shift),'4c5364')]+[('Sensor zone '+n,loadpad(x,y).translate(shift),'e3ae58')for n,(x,y)in zip(['L','R','B'],features(250)[1])]
 return K,P
if __name__=='__main__':
 mapxy()
 for p in [[(300,525),(415,398),(479,401),(310,256),(362,189),(362,159),(370,263),(286,275)]]:
  f=mapxy();print([f(*a).round(1)for a in p])
 for tag,ps in zip(['20K DoubleT 250 - drawing study','20S Sensor 250 - photo study'],kits()):
  asm(tag,ps);print(ps[0][1].Volume())
 asm('DoubleT 300 - drawing study only',[('300 study',makeT(300),'415c75')])
