from old import *
from math import hypot,cos,sin,pi
import sys
def nut(g,r):
 x,y=(-82.2,0) if r else (-55.204056,-3.542906)
 # more polymer around the 4 bosses and barrel
 g=g.fuse(cq.Solid.makeCylinder(5.86,36,(x,y,-31)))
 cuts=[cq.Solid.makeCylinder(5.30,38,(x,y,-32))]
 for a in range(4):
  theta=pi*a/2 if r else pi*a/2-0.6162969373960713
  dx=x+8.1315*cos(theta);dy=y+8.1315*sin(theta)
  cuts.extend([cq.Solid.makeCylinder(2.2,6.2,(dx,dy,-32)),cq.Solid.makeCone(2.6,2.2,.4,(dx,dy,-31))])
 return one(g.cut(*cuts))
def vert(xy,z0,z1,r):
 w=cq.Workplane('XY',origin=(0,0,z0)).polyline(xy).close().extrude(z1-z0)
 return w.edges('|Z').fillet(r).val()
def rib(p,q,w,z0=-32,z1=6):
 x,y=p;u,v=q
 dx,dy=u-x,v-y
 nx,ny=-dy/hypot(dx,dy),dx/hypot(dx,dy)
 return vert([(x+nx*w,y+ny*w),(x-nx*w,y-ny*w),(u-nx*w,v-ny*w),(u+nx*w,v+ny*w)],z0,z1,w*.94)
def roots(g,rear):
 # small rounded cells position paired runs of perimeters from bottom to the top skin
 if rear:
  c=[rib((-100,-24.6),(-85,-24.6),.94),rib((-94,-19),(-88,-10),.96),
     rib((-82,-19),(-73,-12),1.),rib((-93,9),(-88,11.5),1.),
     rib((-75,10.5),(-70,6),1.),rib((-69,-7),(-69,1),.95),
     rib((-61,3),(-49,10),1.,-10,6),rib((-45,-8),(-55,-5),1.,-10,6)]
 else:
  c=[rib((-71,-.4),(-68,7),.92),rib((-62,9),(-50,11),1.),
     rib((-52,-16.4),(-44,-12),.95),rib((-42,-6),(-42,3),.95)]
 return one(g.cut(*c))
def channel(g,rear):
 # flat, stiff floor and a pitched roof
 b,h,w,c=-28.55,-12.1,12.45,4.35
 v=cq.Workplane('YZ',origin=(-62 if rear else -36,0,0)).polyline([(-w,b),(w,b),(w,h-w+c),(c,h),(-c,h),(-w,h-w+c)]).close().extrude(130).edges('|X').fillet(1.35).val()
 return one(g.cut(v))
def cheeks(g,rear,style):
 # both sides at once, flat faces against the beam
 start=-62 if rear else -38
 end=39
 length=end-start
 outer=16.9
 base=cq.Workplane('XZ').polyline([(start,-26),(end,-26),(end,-.4),(start,-.4)]).close().extrude(outer,both=True).val()
 win=[]
 if style=='T':
  n=4 if rear else 3
  pitch=length/n
  for j in range(n):
   x=start+pitch*j
   win.append([(x+1.7,-26.6),(x+pitch-1.7,-26.6),(x+pitch/2,-8.1)])
   if j:
    win.append([(x-pitch/2+1.7,.1),(x+pitch/2-1.7,.1),(x,-18.4)])
 elif style=='H':
  n=5 if rear else 4
  pitch=length/n
  for j in range(n):
   x=start+pitch*(j+.5);w=pitch/2-1.6
   win.append([(x-w,-18),(x,-26.7),(x+w,-18),(x+w,-8),(x,0),(x-w,-8)])
 cuts=[cq.Workplane('XZ').polyline(a).close().extrude(20,both=True).edges('|Y').fillet(2.).val() for a in win]
 base=base.cut(*cuts)
 # avoid tall overhang under lower ledge, taper ends
 def bit(s):
  mask=cq.Workplane("YZ",origin=(-100,0,0)).polyline([(14*s,-28),(15*s,-28),(outer*s,-26.1),(outer*s,1.2),(14*s,1.2)]).close().extrude(154).val()
  return base.intersect(mask)
 return one(g.fuse(bit(-1),bit(1)))
def make(name,k):
 r=k==2
 g=cq.Shape.importBrep('../y'+str(k)+'.brep')
 if name=='z':return g
 g=roots(nut(g,r),r)
 if name in ['T','H','F']:g=channel(g,r)
 if name in ['T','H']:g=cheeks(g,r,name)
 return g
def save(name):
 for k in [0,1,2]:
  g=make(name,k) if k!=1 else one(g.mirror('XZ'))
  print(name,k,g.Volume(),len(g.Faces()),flush=True)
  g.exportBrep(name+str(k)+'.brep')
  g.exportStl(name+str(k)+'.stl',.012,.09,relative=False)
if __name__=='__main__':
 for name in sys.argv[1:]:save(name)
