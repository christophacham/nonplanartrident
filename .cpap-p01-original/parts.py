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
if __name__=='__main__':
 start('35')
 # Fan cassettes. Outlet perimeter lands on the existing rectangular seat.
 for s,side in [(1,'Right'),(-1,'Left')]:
  a=19.84
  g=box((a,-27.88,24.91),(29.28,11.37,64.42),2.9,'|X')
  g=g.fillet(.3,[e for e in g.Edges() if e.geomType()=='LINE' and e.Length()>30])
  # tapered, hollow large fan pocket opens into the 3-channel DD13 outlet
  p=cq.Workplane('YZ',origin=(a+1.14,0,0)).moveTo(-22.1,23).lineTo(5.21,23).lineTo(5.21,39).threePointArc((1.75,49.65),(-8.75,54.3)).lineTo(-10.55,54.3).threePointArc((-18.72,50.65),(-22.1,42)).close().extrude(7.16).val()
  g=g.cut(p)
  # Internal posts shield the threads from the airstream
  for y in [-19.65,.15]:
   g=g.fuse(cyl((20.24,y,44.65),X,2.36,8.9).intersect(box((19.86,-27.6,25),(29.24,11.16,64))))
   g=g.cut(cyl((22.9,y,44.65),X,1.28,8))
  g=g.cut(cyl((26.85,-9.75,44.65),X,6.05,4)).clean()
  for z in [58.8]:
   g=g.cut(box((20.95,-25.25,56.1),(28.2,8.7,66),1.75))
  add(side+' - hollow fan cassette',mirror(g,s),black)
  # Thin gasket under saddle and two outboard screws
  def flange(x1,x2,r):
   g=box((x1,-22.6,35.95),(x2,3.10,53.35),6.0,'|X')
   for y in [-19.65,.15]:g=g.cut(cyl((x1-1,y,44.65),X,1.42,x2-x1+2))
   if r:g=g.cut(cyl((x1-1,-9.75,44.65),X,r,x2-x1+2))
   return g
  add(side+' - port gasket',mirror(flange(29.28,29.86,6.15),s),red)
  for i,y in enumerate([-19.65,.15]):
   add(side+' - M2.5 retainer '+str(i+1),mirror(bolt((31.86,y,44.65),(-1,0,0)),s),silver)
  seat=flange(29.86,31.86,0)
  # Loft a thin oval leg. The broad face turns to present area to the stream above the fan seat.
  pts=[(37.25,36.25,-9.75,2.32,3.58),(39.55,36.25,-9.75,4.98,6.44),(44.65,36.25,-9.75,5.42,7.25),(49.9,36.25,-9.65,5.42,8.3),(58,36.25,-8.6,5.42,10.45),(66,36.25,-4.45,5.42,10.75),(72,36.40,1.7,5.45,10.45),(77,37.48,7.82,5.69,9.98),(82,38.70,12.18,6.08,9.2),(87,38.29,15.44,6.28,8.5),(95,33.90,18.21,7.15,7.57),(101.2,30.8,18.7,7.25,7.25),(105.85,30.8,18.7,7.25,7.25)]
  def leg(t):
   rings=[]
   for i,(z,x,y,rx,ry) in enumerate(pts):
    if t and i==0:z+=1.4
    if t and i==len(pts)-1:z+=.65
    rings.append(cq.Wire.makeEllipse(rx-t,ry-t,(x,y,z),Z,X))
   return cq.Solid.makeLoft(rings,False)
  outer=leg(0)
  inner=leg(1.16)
  neck=cyl((31.02,-9.75,44.65),X,7.20,5.28)
  r=outer.fuse(seat.fuse(neck)).fuse(cyl((30.8,18.7,100.55),Z,8.72,5.45))
  r=r.cut(inner.fuse(cyl((28.4,-9.75,44.65),X,5.95,8.2))).cut(cyl((30.8,18.7,101.5),Z,7.47,6)).clean()
  add(side+' - swept riser',mirror(r,s),dark)
  add(side+' - joint band',mirror(tube((30.8,18.7,103.2),Z,9.10,2.65,8.735),s),red)
if __name__=='__main__':
 for s,side in [(1,'Right'),(-1,'Left')]:
  pad=box((19.90,-26,24.591),(29.2,9.53,24.91),1.4).cut(box((20.55,-22.29,24.3),(28.61,5.53,25.3),.35))
  add(side+' - outlet foam seal',mirror(pad,s),rubber)
