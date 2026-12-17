from setup import *
from math import sin,cos,radians,pi
from functools import lru_cache
X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
def pt(v):return cq.Vector(*v)
def line(p,q):return cq.Edge.makeLine(pt(p),pt(q))
def arc(p,v,q):return cq.Edge.makeThreePointArc(pt(p),pt(v),pt(q))
def bez(p):return cq.Edge.makeBezier([pt(i) for i in p])
def wp(p,r,v):return cq.Wire.makeCircle(r,pt(p),pt(v))
def sweep(edges,r,inner=0):
 w=cq.Wire.assembleEdges(edges)
 a=edges[0].startPoint().toTuple();v=edges[0].tangentAt(0).toTuple()
 return cq.Solid.sweep(wp(a,r,v),[wp(a,inner,v)] if inner else [],w,True,False,transitionMode='transformed')
def cyl(p,d,r,h):return cq.Solid.makeCylinder(r,h,pt(p),pt(d))
def tube(p,d,r,h,t):return cyl(p,d,r,h).cut(cyl(p,d,t,h))
def box(a,b,rd=0,ax='|Z'):
 x,y,z=np.subtract(b,a)
 w=cq.Workplane().box(x,y,z,centered=False)
 if rd:w=w.edges(ax).fillet(rd)
 return w.val().translate(a)
def mirror(g,s):return g if s>0 else g.mirror('YZ')
def add(k,g,col,group='35',local=True):
 if not g.isValid() or not g.Solids(): raise ValueError(k)
 print(k,round(g.Volume(),1),len(g.Solids()),flush=True)
 save(g,'P'+k)
 with open('parts'+group+'.txt','a') as f:print(k,col,int(local),file=f,sep='|')
def start(n):
 Path('parts'+n+'.txt').write_text('')
black='272d36';rubber='202327';red='dc2028';dark='363f4b';silver='b1b9c3';gold='cc9648'
def bolt(p,v,d=2.5,l=6):
 u=cq.Vector(*v)
 shaft=cyl(p,v,d/2,l)
 cap=cyl((pt(p)-u.multiply(1.55)).toTuple(),v,2.35,1.55)
 cap=cap.fillet(.48,[f for f in cap.Edges() if f.geomType()=='CIRCLE' and (f.Center()-pt(p)).dot(u)<-1])
 t=cq.Workplane(cq.Plane(origin=(pt(p)-u.multiply(1.6)),normal=u)).polygon(6,2.31).extrude(.97).val()
 return shaft.fuse(cap).cut(t)
