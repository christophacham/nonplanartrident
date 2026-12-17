"""One-piece DD cover, all interface coordinates in mm. X right, +Y aft, Z up."""
import cadquery as cq,numpy as np,trimesh as tm
from pathlib import Path
X,Y,Z=np.eye(3)
dst=Path(__file__).resolve().parent/'Generated'
dst.mkdir(exist_ok=True,parents=True)
work=dst
datum=np.array([-195.004,153.251,-204.809])
F=-30.6
P=np.array([0.,-16.,9.8602])
D=np.array([0.,-15,10.7]);D/=np.linalg.norm(D);U=np.cross(D,X)
def pl(p,x=X,n=Z):return cq.Plane(origin=tuple(p),xDir=tuple(x),normal=tuple(n))
def optic(g):return g.moved(pl(P,X,D).location)
def b(p,s,r=0,x=X,n=Z):
 q=cq.Workplane(pl(p,x,n)).box(*s)
 if r:q=q.edges(cq.selectors.ParallelDirSelector(cq.Vector(*n))).fillet(r)
 return q.val()
def box(x0,x1,y0,y1,z0,z1):
 return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,(x0,y0,z0))
def cyl(p,d,r,h):return cq.Solid.makeCylinder(r,h,tuple(p),tuple(d))
def cn(p,d,r,R,h):return cq.Solid.makeCone(r,R,h,tuple(p),tuple(d))
def bounds(s):
 q=s.BoundingBox();return np.array([[q.xmin,q.ymin,q.zmin],[q.xmax,q.ymax,q.zmax]])
def mesh(s,tol=.012,ang=.14):
 v,f=s.tessellate(tol,ang);m=tm.Trimesh([p.toTuple()for p in v],f)
 m.update_faces(m.nondegenerate_faces(height=.0000001));m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
 return m
def end(s,i,val):return [e for e in s.Edges() if np.max(abs(bounds(e)[:,i]-val))<1e-4]
def shell():
 # Tangent perimeter from centre keel to waist and over the top rail.
 pts=[(0,12.72),(6,12.72),(11.6,14.14),(16.15,14.14),(22.8,14.14),(24.15,17.5),(24.15,22.6),(24.15,32.4),(19.9,45.7),(19.9,54.0),(19.9,60.5),(21.92,65.2),(21.92,70.6),(21.92,77.9),(18.6,79.6),(12.1,79.6)]
 q=cq.Workplane(pl([0,F,0],X,-Y)).moveTo(*pts[0])
 for j in range(1,len(pts),3):q=q.bezier(pts[j:j+3],includeCurrent=True)
 q=q.lineTo(-12.1,79.6)
 for j in range(len(pts)-2,1,-3):q=q.bezier([(-x,z)for x,z in pts[j:j-3:-1]] if j>2 else [(-x,z)for x,z in pts[2::-1]],includeCurrent=True)
 g=q.close().extrude(-1.88).val()
 g=g.fillet(.87,end(g,1,F))
 return g
def fanframe():
 # Front land and four-sided 25 mm fan nest. Open rear and notched lead passage.
 q=b([-.03,-27.70,45.4],[31.90,57.8,3.8],3.65,x=X,n=Y)
 ribs=[q]
 for i in (-1,1):
  ribs.append(b([14*i-.03,-22.03,44.8],[2.32,9.78,47.8],.55))
  # Upper column
  ribs.append(b([10.673*i-.0297,-19.65,70.91],[7.68,13.0,9.10],2.25))
  # Lower through-bolt stop
  ribs.append(cyl([i*16.135,-29.12,19.445],Y,2.76,12.02))
  ribs.append(b([i*13.41,-22.96,19.445],[4.86,8.96,6.6],.64))
 ribs+=[b([-.03,-22.18,49.6],[28.5,10.36,2.28],.86),
        b([-.03,-22.00,21.69],[28.,10.2,2.01],.66),
        b([-.03,-25.68,74.0],[30.,6.16,11.19],1.35),
        b([-.03,-19.98,72.95],[28.9,13.58,5.02],.94)]
 g=ribs[0].fuse(*ribs[1:]).clean()
 for i in (-1,1):
  g=g.cut(b([i*22.0,-12.06,40.8],[25,10,50.9]))
  g=g.cut(b([i*22.0,-12.06,67.42],[21.5,10,6.36]))

 for i in (-1,1):
  g=g.fuse(cyl([16.135*i,-17.50,19.445],Y,2.61,1.812))

 
 # fan housing, opening to the front, wiring left
 return g.cut(b([-.03,-15.40,35.495],[25.91,25.91,24.06],.63,x=X,n=Y),box(-18,-12,-20,-13,34.3,41.6),box(8.3,12.6,-26.4,-12,18.02,22.82)).clean()
def clasp():
 # Open spring ring. Moulded lead-ins outside a full arc around the neck.
 w=cq.Workplane("XY",origin=(0,0,1.20)).moveTo(0,-2.265)
 w=w.threePointArc((2.265,0),(2.04118,.98174))
 w=w.bezier([(1.975,1.12),(1.974,1.20),(2.063,1.336)],includeCurrent=True)
 w=w.lineTo(2.53,1.98).threePointArc((2.78,2.073),(2.979,1.86))
 w=w.bezier([(3.064,1.51),(3.185,.49),(3.185,0)],includeCurrent=True)
 w=w.threePointArc((0,-3.185),(-3.185,0))
 w=w.bezier([(-3.185,.49),(-3.064,1.51),(-2.979,1.86)],includeCurrent=True)
 w=w.threePointArc((-2.78,2.073),(-2.53,1.98)).lineTo(-2.063,1.336)
 w=w.bezier([(-1.974,1.20),(-1.975,1.12),(-2.04118,.98174)],includeCurrent=True)
 w=w.threePointArc((-2.265,0),(0,-2.265)).close()
 clip=w.extrude(1.22).val()
 edges=end(clip,2,1.2)+end(clip,2,2.42)
 clip=clip.fillet(.115,edges)
 # root goes beneath the collar and joins the tapered body behind the clip
 root=b([0,-3.21,2.42],[2.95,1.00,2.44],.36)
 return optic(clip.fuse(root).clean())
def saddle():
 rings=[]
 for d,rx,ry in [(2.89,3.61,3.70),(3.34,3.99,4.05),(5.2,4.41,4.10),(8,5.76,4.10),(10.8,8.17,4.37),(14,10.36,4.53),(17.4,10.72,4.62),(21.,10.73,4.7)]:
  rings.append(cq.Workplane('XY',origin=(0,0,d)).ellipse(rx,ry).val())
 skin=optic(cq.Solid.makeLoft(rings)).intersect(box(-11.3,11.3,-29.25,-10,5,21.85))
 # The tail sits in an open channel, with shoulder grooves on both sides
 spine=b([.46,-24.57,17.80],[15.7,7.9,6.83],2.54,x=X,n=-Y)
 spine=spine.fillet(.45,end(spine,1,-24.57+6.83/2))
 return skin.fuse(spine).clean()
def seatCut(g,printable):
 tools=[]
 for a,z,r in [(2.42,3.24,2.74),(3.24,4.075,2.47)]:
  tools.extend([cyl([0,0,a],Z,r,z-a),b([0,6,(a+z)/2],[2*r,12,z-a])])
 tools.append(b([0,0,8.49],[4.60,3.94,9.48],.40))
 tools.append(b([0,6,8.49],[4.60,12,9.48]))
 # lower both edges at the nose
 tools.append(b([0,6.97,6.35],[13,10,7.3]))
 g=g.cut(*[optic(q)for q in tools])
 return g.cut(box(8.15,12.4,-25.45,-14.25,18.42,23.25),b([0,-24.70,20.01],[5.3,3.9,9.56],.88),b([6.50,-24.27,22.1],[3.0,6.42,13.25],1.26,x=Y,n=X)).fuse(clasp()).clean()
def apertures(g,printable):
 p=np.array([-.0295,F,35.496])
 g=g.cut(cyl(p-.5*Y,Y,11.95,6.0),cn(p-.01*Y,Y,13.67,11.94,1.78))
 for i in [-1,1]:
  # the lower screws seat 5 mm in front of the carriage-side face
  x=i*16.135
  g=g.cut(cyl([x,F-.5,19.445],Y,3.04,-20.688-F+.5),cyl([x,F,19.445],Y,1.67,16),cn([x,F-.01,19.445],Y,3.76,3.04,.74))
  g=g.cut(cyl([x,F-.5,71.0575],Y,2.94,20),cn([x,F-.01,71.0575],Y,3.77,2.93,.85))
  p=np.array([10.673*i-.0297,-17.2027,75.4618])
  g=g.cut(cyl(p+.2*Z,-Z,2.3 if printable else 2.5,4.49),cn(p+.01*Z,-Z,2.65,2.3,.40),cyl(p,-Z,1.68,5.03))
 return g.clean()
def build(pr=False):
 e=shell();f=fanframe();j=saddle()
 g=e.fuse(f,j).clean()
 print('RAW',len(g.Solids()),g.isValid(),flush=True)
 g=seatCut(g,pr);g=apertures(g,pr)
 # relief below the impeller key line
 g=g.cut(b([-.03,-15.4,35.495],[25.91,25.91,24.06],.63,x=X,n=Y))
 for xx in [-10.0295,9.9705]:
  pin=cyl([xx,-28.05,45.496],Y,1.275,3.8)
  g=g.fuse(pin.chamfer(.27,None,end(pin,1,-24.25)))
 # three gently curved recesses, cut into the skin
 for j in [-1,0,1]:
  z=59.6+j*2.83
  s=cq.Workplane(pl([0,F-.1,0],X,-Y)).moveTo(-6.1,z+.40)
  s=s.bezier([(-1.5,z+3.55),(1.5,z-1.75),(6.1,z+1.14)],includeCurrent=True).threePointArc((6.85,z+.85),(6.75,z+.02)).bezier([(1.0,z-3.72),(-1.,z+1.73),(-5.52,z-.86)],includeCurrent=True).threePointArc((-6.48,z-.70),(-6.1,z+.40)).close()
  g=g.cut(s.extrude(-1.08).val())
 g=g.clean()
 print('body',len(g.Solids()),g.isValid(),g.Volume(),bounds(g),flush=True)
 return g

def add(a,k,s,c):
 assert s.isValid() and len(s.Solids())==1,k
 a.add(s.Solids()[0],name=k,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
def chk(path,count):
 gs=cq.importers.importStep(str(path)).solids().vals()
 assert len(gs)==count and all(g.isValid()for g in gs)
 print('verified',path,len(gs),gs[0].Volume(),flush=True);return gs
def ready(g,name):
 assert len(g.Solids())==1 and g.isValid()
 m=mesh(g,.005,.07)
 print(name,m.is_volume,m.body_count,len(m.faces),m.volume,flush=True)
 assert m.is_volume and m.body_count==1
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X));m.apply_translation(-m.bounds[0]);f=dst/(name+'.stl')
 m.export(f);q=tm.load(f);assert q.is_volume and q.body_count==1
 print('Size',name,q.extents,flush=True)
def export():
 g=build();g.exportBrep(str(work/'Cover.brep'));a=cq.Assembly(name='DownDraft Bambu - cover and hardware')
 names=['Bambu - rounded wave cover','Left M3x6 top BHCS','Left M3 top heat-set','Right M3x6 top BHCS','Right M3 top heat-set']
 u=[g]+[cq.Shape.importBrep(str(Path(__file__).resolve().parent/('32_'+str(i)+'.brep')))for i in range(1,5)]
 for i,k in enumerate(names):add(a,k,u[i].translate(tuple(datum)),'ed311e' if not i else ('a9b6c2' if i%2==1 else 'c89a46'))
 s=dst/'32 DownDraft Bambu - wave cover.step';a.export(str(s));bk=chk(s,5)
 for m,l in zip(bk,u):assert np.max(abs(np.array(m.Center().toTuple())-datum-l.Center().toTuple()))<.001
 g=build(True);g.exportBrep(str(work/'_print.brep'))
 path=dst/'81 Printable cover.step';g.translate(tuple(datum)).exportStep(str(path));chk(path,1)
 ready(g,'81 Faceplate')
 q=g.intersect(box(-12.2,12.2,-34,-8,5,22.34)).clean()
 ready(q,'81 Fit sample')
if __name__=='__main__':export()
