from concept import *
def wire(path,ds):
 v=np.array(path,float);edges=[];last=v[0]
 for j in range(1,len(v)-1):
  p=v[j];a=v[j-1]-p;b=v[j+1]-p;a/=np.linalg.norm(a);b/=np.linalg.norm(b)
  r=ds[j-1]
  assert abs(a@b)<.00001
  u=p+r*a;w=p+r*b;mid=p+(a+b)*r*(1-1/sqrt(2))
  assert (last-u)@a>-.00001,(last,u,a)
  if np.linalg.norm(last-u)>.0001:edges.append(cq.Edge.makeLine(tuple(last),tuple(u)))
  edges.append(cq.Edge.makeThreePointArc(tuple(u),tuple(mid),tuple(w)));last=w
 edges.append(cq.Edge.makeLine(tuple(last),tuple(v[-1])))
 return cq.Wire.assembleEdges(edges),tuple(v[0]),tuple(v[1]-v[0])
def bundle(path,ds,r=1.6):
 c,p,d=wire(path,ds)
 s=cq.Solid.sweep(cq.Wire.makeCircle(r,cq.Vector(*p),cq.Vector(*d)),[],c,True,False)
 return s,c.Length()
Q1=[(-364.45,17.5,-70.009),(-364.45,17.5,-50),(-390,17.5,-50),(-390,42,-50)]
Q2=[(-390,62,-50),(-390,76,-50),(-390,76,-37),(-390,354,-37),(-390,354,-48),(-390,377,-48),(-376.8,377,-48),(-376.8,397,-48),(-354,397,-48),(-354,415,-48),(-354,415,-531.5)]
d1=[9.,9.];d2=[6.1,6.1,5.3,5.3,6.0,5.5,7.,5.8,7.]
def terminus():
 a=cham(box((-394.4,42,-53.3),(-385.6,51.8,-46.7),.9,'|Y'),.3,'not |Y')
 b=cham(box((-394.65,51.8,-53.5),(-385.35,62,-46.5),.84,'|Y'),.32,'not |Y')
 b=b.fuse(box((-392.3,52.55,-54.65),(-387.7,59.05,-53.0),.46))
 # A stationary snap saddle supports the two-piece plug beneath the extrusion.
 bracket=box((-396.45,46,-52),(-383.55,58,-40.05),.95,'|Y')
 bracket=bracket.cut(box((-394.96,45,-54),(-385.04,60,-46.05),.6,'|Y'))
 bracket=bracket.fuse(box((-392.65,46.5,-40.8),(-387.35,57.5,-37.5),.45))
 return [('Servo plug',a,gray),('Inline latch',b,black),('Plug saddle',bracket,red2)]
def guard(y,h):
 v=[(-4.5,-1.24),(4.5,-1.24),(4.5,-.11),(2.92,-.11),(2.92,2.12),(3.62,2.12),(3.62,2.42),(2.68,3.18),(2.1,3.18),(2.1,.04),(-2.1,.04),(-2.1,3.18),(-2.68,3.18),(-3.62,2.42),(-3.62,2.12),(-2.92,2.12),(-2.92,-.11),(-4.5,-.11)]
 return xz([(x-390,z-40) for x,z in v],y,h)
def turnclip(z):
 g=box((-359.75,406,z-5),(-348.25,418.3,z+5),.8)
 g=g.cut(cyl((-354,415,z-6),Z,1.95,12),box((-355.45,415,z-6),(-352.55,419,z+6)))
 g=g.cut(box((-358.4,408.1,z-6),(-349.6,411.6,z+6),.65))
 return g
def bendx():
 g=box((-395.6,368.5,-51.35),(-384.4,372.9,-40),.85,'|Y')
 g=g.cut(cyl((-390,368,-48),Y,1.97,6),box((-391.5,368,-52),(-388.5,374,-48)))
 return g
@lru_cache(None)
def cables():
 w1,l1=bundle(Q1,d1);w2,l2=bundle(Q2,d2)
 print('path length',l1,l2,flush=True)
 g=[('Lead from servo',w1,accent),('Servo extension',w2,accent)]+terminus()
 g+=[('Rail cover '+str(i+1),guard(y,125.5),graph)for i,y in enumerate([89.,215.])]
 g.append(('Rear corner lead clip',bendx().translate((0,-3.0,0)),red2))
 g.append(('Rear panel grommet',tube((-354,402.05,-48),Y,5.45,2.2,.95).fuse(tube((-354,403,-48),Y,3.95,2.2,3),tube((-354,406,-48),Y,5.45,2.2,1.15)).clean(),black))
 g.extend([('Rear cable saddle '+str(j+1),turnclip(z),graph if j else red2)for j,z in enumerate([-77.,-207.,-337.,-470.])])
 return g
def complete(u=13):return slideUnit(u)+cables()
if __name__=='__main__':
 test(complete())
 test(slideUnit(0))
 test(slideUnit(6.5))
