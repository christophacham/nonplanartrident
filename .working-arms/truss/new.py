"""R2 tri-cell lift arms · CadQuery 2.8 · local datum at the level ball center.
Millimeters. +X points from the carriage into the bed. +Z points up.
"""
from layout import *
import cadquery as cq,sys
from pathlib import Path
TIP=47.35
def box(a,b,c,d,e,f):return cq.Solid.makeBox(b-a,d-c,f-e,(a,c,e))
def cyl(p,d,r,l):return cq.Solid.makeCylinder(r,l,p,d)
def ax(a,b,y,z,r):return cyl((a,y,z),(1,0,0),r,b-a)
def one(g):
 g=g.clean()
 assert g.isValid() and len(g.Solids())==1 and g.Volume()>0
 return g.Solids()[0]
def poly(plane,pts,a,b,fillet=0):
 origin={'XY':(0,0,a),'XZ':(0,-a,0),'YZ':(a,0,0)}[plane]
 w=cq.Workplane(plane,origin=origin).polyline(pts).close().extrude(b-a)
 if fillet:w=w.edges('|'+{'XY':'Z','XZ':'Y','YZ':'X'}[plane]).fillet(fillet)
 return w.val()
def shell(r,spread=0):
 # Continuous tapered load-bearing box. The sloped nose sits on a 45 degree return.
 pts=outline(r,spread)
 w=cq.Workplane('XY',origin=(0,0,-31)).polyline(pts).close().extrude(45)
 edges=[e for e in w.edges('|Z').vals() if e.Center().x<40]
 outer=w.newObject(edges).fillet(1.6).val()
 prof=poly('XZ',roof(r)+[(49,-14.65),(32.65,-31.),(-130,-31.)],-50,50)
 return one(outer.intersect(prof))
def hardware(r):
 x,y=nut(r)
 cuts=[cyl((x,y,-32),(0,0,1),5.30,49)]
 for a in range(4):
  theta=pi*a/2-(0 if r else ANG)
  dx=x+8.1315*cos(theta);dy=y+8.1315*sin(theta)
  cuts.extend([cyl((dx,dy,-32),(0,0,1),2.20,6.2),cq.Solid.makeCone(2.60,2.20,.4,(dx,dy,-31))])
 for s in [-1,1]:
  for z in [-17.,-1.]:
   pt=(-114.2+7.5*s,-20.0003) if r else tolocal(-75+7.5*s,-50.8)
   u,v=(0,-1) if r else (S,C)
   cuts.extend([cyl((pt[0]-u,pt[1]-v,z),(u,v,0),1.7,9),cyl((pt[0]+7*u,pt[1]+7*v,z),(u,v,0),3.15,63)])
 return cuts
def seat():
 # Ø12 ball rides on the two 70 mm guides. Keep both magnet ledges clear.
 z=-math.sqrt(7.5**2-6.3**2)
 top=cq.Workplane(obj=box(-20.6,38.,-9.7,9.7,-4.,18))
 top=top.edges('|Z and <X').fillet(3).val()
 cuts=[top,poly('YZ',[(-5.4,2),(5.4,2),(5.4,-4),(4,-5.35),(-4,-5.35),(-5.4,-4)],-20.6,38),
        box(-19.5,38.,-4.,4.,-6.35,-5.25),box(-35.5,50.,-5.2,5.2,-9.6,-6.25)]
 for s in [-1,1]:
  scale=7.45/7.5
  cuts.extend([ax(-23.35,39,s*6.30*scale,z*scale,1.55),ax(38.,49,s*6.3,z,1.68),ax(TIP-5.2,49,s*10.5,-8.6,2.2)])
 return cuts
def blank(r,spread=0):
 return one(shell(r,spread).cut(*hardware(r),*seat()))
def pilot(name,r):
 g=blank(r)
 print(name,r,g.Volume(),len(g.Faces()),flush=True)
 g.exportBrep(f'{name}{2*r}.brep')
if __name__=='__main__':
 for r in (0,1):pilot('blank',r)
