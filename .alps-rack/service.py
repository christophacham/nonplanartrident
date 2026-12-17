"""Main rear supply for the integrated live receiver. R2 world coordinates throughout."""
import math,pickle,sys
from pathlib import Path
import numpy as np
from functools import lru_cache
w=Path(__file__).resolve().parent
sys.path.insert(0,str(w))
from rack import Group,cq,tm,out,aset,export,tethers
cp=w.parent/'.working-cpap'
P=np.array((-195.,153.251,-215.45))
B=np.array([-99.786376629,355.364834,-366.882935182])
D=np.array([-math.sin(math.pi/30),0,math.cos(math.pi/30)])
oldxy=np.load(cp/'hose.npy')[140]
sep=15.6
def V(p):return cq.Vector(*p)
def ln(a,b):return cq.Edge.makeLine(V(a),V(b))
def arc(a,b,c):return cq.Edge.makeThreePointArc(V(a),V(b),V(c))
def bez(*pts):return cq.Edge.makeBezier([V(a)for a in pts])
def sweep(e,r,hole=None):
 a=e[0].startPoint()
 d=e[0].tangentAt(0)
 return cq.Solid.sweep(cq.Wire.makeCircle(r,a,d),[cq.Wire.makeCircle(hole,a,d)] if hole else [],cq.Wire.assembleEdges(e),True,False,transitionMode='transformed')
ht=-55.;yy=260.251
radius=(363.4-yy)/2
a0=P+[0,50,125]
a1=P+[11,55,92]
p0=np.array([-257.,yy,ht])
p1=p0-[0.,0.,sep]
def entry(wire):
 if wire:
  return bez(a1,a1+[0,43,0],p1+[51,0,0],p1)
 return bez(a0,a0+[0,44,0],p0+[47,0,0],p0)
def service_x():
 # Keep original 496.37 mm to the rear keeper datum at Z -160.
 return .5*(p0[0]-222.+entry(False).Length()+radius*math.pi+40*math.pi+25-496.372)
def station(dg,x=0.,y=0.,z=0.,r=0.):
 u=math.radians(dg)
 return np.array((x-r*math.sin(u),y+r*(1-math.cos(u)),z))
def motion(wire=False):
 x=service_x();z=ht-wire*sep
 def pos(dg):return station(dg,x,yy,z,radius)
 j=80.-sep*wire;xc=-222+j
 a=np.array([xc,363.4,-184.])
 drop=np.array([xc,363.4,-135])
 e=[entry(wire),ln(p1 if wire else p0,pos(0)),arc(pos(0),pos(90),pos(180)),ln(pos(180),[-222,363.4,z]),
    arc([-222,363.4,z],[-222+j/math.sqrt(2),363.4,-135+j/math.sqrt(2)],drop),ln(drop,a)]
 if wire:
  target=np.array([-165.5,364.,-402.])
  e.extend([bez(a,a-[0,0,75],target+[0,0,95],target),ln(target,[-165.5,364.,-483.])])
 else:
  end=B+12*D
  e.append(bez(a,a-[0,0,83],end+70*D,end))
 return e
def saved(n):return cq.Shape.importBrep(str(cp/('P'+n+'.brep')))
def inlet():
 # Split the cubic at the outlet for the molded hose end. The rigid entry
 # stays on the 19 OD straight at Y40 to Y50 in head coordinates.
 v=np.array([a0,a0+[0,44,0],p0+[47,0,0],p0])
 def head(t):
  u=v.copy();pts=[v[0]]
  for j in range(3):
   u=(1-t)*u[:-1]+t*u[1:]
   pts.append(u[0])
  return bez(*pts)
 block=Group()
 def P0(s):return a0+[0,s,0]
 body=sweep([ln(P0(-10),a0),head(.080)],11.8,9.57)
 block.put('Flex sleeve over manifold and hose','252D38',body)
 block.put('Manifold clamp band','D71C32',sweep([ln(P0(-8),P0(-4.3))],12.55,11.82))
 block.put('Flexible hose band','D71C32',sweep([head(.062).trim(.028/.062,1.)],12.55,11.82))
 return block
@lru_cache(None)
def service(hardware=True):
 g=Group()
 g.put('CPAP supply 15 bore 19 OD','E3E6E6',sweep(motion(),9.5,7.5))
 g.put('Main drive loom 6 OD to M04','262F3B',sweep(motion(True),3.))
 if not hardware:return g
 g.attach(inlet())
 for n,c in [('Blower - flexible cuff 22 mm','E3E6E6'),('Blower - red cuff band','C0172A'),('Rear cable keeper','C0172A'),('Rear clip bond pad','C0172A')]:
  g.put(n,c,saved(n))
 for i,dg in enumerate([15,90,165]):
  source=station(dg,*oldxy,(363.4-oldxy[1])/2)
  here=station(dg,service_x(),yy,ht,radius)
  n='Dual saddle '+str(i+1)
  g.put(n,'D51A28',saved(n).translate(tuple(here-source)))
 clip=w.parent/'.working-arms/truss/install/loom10.brep'
 g.put('Offset M04 clip for four-wall rear arm','282E35',cq.Shape.importBrep(str(clip)))
 return g
def points(e):
 return np.vstack([[q.positionAt(t).toTuple() for t in np.linspace(0,1,1+int(math.ceil(q.Length()*2)))[:-1]] for q in e]+[[e[-1].endPoint().toTuple()]])
if __name__=='__main__':
 from scipy.spatial import cKDTree
 for wire in [False,True]:
  e=motion(wire)
  print('Motion',wire,service_x(),sum(i.Length() for i in e),sum(i.Length() for i in e[:6])-24)
  q=points(e)
  print('Endpoints',q[0],q[-1],'min radius',tethers._bend(q))
 print('gap',cKDTree(points(motion(True))).query(points(motion(False)))[0].min()-12.5)
 g=service()
 for n,c,m in g:print(n,m.bounds.round(2).flatten(),m.is_watertight)
 with (w/'service.pkl').open('wb')as f:pickle.dump(Group(g),f)
 for i,(n,c,s) in enumerate(g.cad):
  for j,(name,d,other) in enumerate(g.cad[:i]):
   v=s.intersect(other).Volume()
   if v>1.e-5:print('HIT',n,name,v)
 export(aset('R2 CPAP and M04 run',g),'CPAP and drive loom')
