"""One-piece DD cover, all interface coordinates in mm. X right, +Y aft, Z up."""
import cadquery as cq,numpy as np,trimesh as tm,pickle,sys
from pathlib import Path
X,Y,Z=np.eye(3)
dst=Path(__file__).resolve().parent/'Generated'
dst.mkdir(exist_ok=True,parents=True)
work=dst
datum=np.array([-195.004,153.251,-204.809])
F=-30.6
P=np.array([0.,-16.,9.8602])
D=np.array([0.,-15,10.7]);D/=np.linalg.norm(D);U=np.cross(D,X)
pitch=13.6
span=pitch/2;deck=3.11;depth=4.15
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
 pts=[(0,12.98),(7.2,12.98),(10.5,14.26),(16.16,14.26),(23.3,14.26),(27.4,17.15),(27.4,25.9),(27.4,34.15),(21.6,44.4),(21.6,55.0),(21.6,61.4),(22.0,63.2),(22.0,69.9),(22.,77.12),(18.78,79.6),(11.2,79.6)]
 q=cq.Workplane(pl([0,F,0],X,-Y)).moveTo(*pts[0])
 for j in range(1,len(pts),3):q=q.bezier(pts[j:j+3],includeCurrent=True)
 q=q.lineTo(-11.2,79.6)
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
  g=g.fuse(cyl([16.135*i,-17.50,19.445],Y,2.73,1.812))

 
 # fan housing, opening to the front, wiring left
 return g.cut(b([-.03,-15.40,35.495],[25.91,25.91,24.06],.63,x=X,n=Y),box(-18,-12,-20,-13,34.3,41.6),box(8.3,12.6,-26.4,-12,18.02,22.82)).clean()
def saddle():
 # transverse integral insert rail, tapered into the back of the fascia
 outer=b([0,-.18,depth],[21.50,7.80,6.58],3.74,x=X,n=Y)
 outer=outer.chamfer(.48,None,end(outer,1,-3.47))
 shape=optic(outer)
 webs=[b([0,-24.71,17.34],[20.10,8.65,9.55],2.62,x=X,n=Y),
       b([0,-27.51,16.86],[22.95,7.32,4.12],2.8,x=X,n=Y)]
 # The lower edge loft spans the fan and the two camera seats.
 ribs=[]
 for y,w,lo,hi in [(-29.53,29.0,13.12,16.38),(-27.15,26.,11.96,16.15),(-24.35,23.75,10.74,16.30),(-21.8,21.6,9.38,16.21),(-19.55,21.04,8.33,15.98),(-17.30,20.0,8.03,15.85)]:
  h=hi-lo
  ribs.append(cq.Workplane(pl([0,y,(hi+lo)/2],X,-Y)).slot2D(w,h).val())
 section=cq.Solid.makeLoft(ribs)
 body=shape.fuse(*webs,section).clean()
 # curved lip supports the lower ring
 rim=optic(cyl([0,0,-.14],Z,3.78,6.4))
 body=body.fuse(rim).clean()
 return body
def seatCut(g,printable):
 # U cradle and stepped axial stops, open for prewired insertion
 tools=[b([0,10.11,depth],[28,14,8.18])]
 for a,z,r in [(-2,1.13,2.96),(1.13,2.44,2.36),(3.25,4.06,2.56)]:
  tools.extend([cyl([0,0,a],Z,r,z-a),b([0,6,(a+z)/2],[2*r,12,z-a])])
 w=2.95;d=2.68*np.sqrt(2);f=2.98
 cross=[(-w,9),(-w,w-d),(f-d,-f),(d-f,-f),(w,w-d),(w,9)]
 tools.append(cq.Workplane('XY',origin=(0,0,2.44)).polyline(cross).close().extrude(.81).val())
 tools.append(b([0,0,8.45],[5.10,4.05,9.52],.44))
 tools.append(b([0,6,8.45],[5.10,12,9.52]))
 for i in [-1,1]:
  p=np.array([i*span,deck,depth])
  tools.extend([cyl(p+.12*Y,-Y,2.3 if printable else 2.5,4.32),cn(p+.01*Y,-Y,2.66,2.3,.41),cyl(p,-Y,1.72,5.72)])
 g=g.cut(*[optic(q)for q in tools])
 # open wiring groove
 return g.cut(box(8.22,12.4,-25.45,-14.25,18.42,23.25),b([0,-24.70,20.01],[5.3,3.9,9.56],.88),b([6.50,-24.27,22.1],[3.0,6.42,13.25],1.26,x=Y,n=X)).clean()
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
def hardware():
 strip=b([0,deck+.5,depth],[20.10,6.84,1.0],3.10,x=X,n=Y)
 for i,k in [(-1,'Left'),(1,'Right')]:
  q=np.array([i*span,deck,depth])
  strip=strip.cut(cyl(q-Y*.2,Y,1.68,1.45))
  ins=cyl(q,-Y,2.19,4.)
  for o,l in [(.14,1.39),(2.05,1.3)]:ins=ins.fuse(cyl(q-o*Y,-Y,2.5,l))
  ins=ins.cut(cyl(q+.2*Y,-Y,1.506,4.4))
  yield k+' M3x5x4 heat-set',optic(ins),'c98b38'
  q=q+Y
  screw=cyl(q,-Y,1.49,6).fuse(cyl(q,Y,2.85,1.65))
  screw=screw.fillet(1.23,end(screw,1,q[1]+1.65))
  screw=screw.cut(cq.Workplane(pl(q+Y*.57,X,Y)).polygon(6,2.32).extrude(1.3).val())
  yield k+' M3x6 BHCS',optic(screw),'acb7bd'
 yield 'Bridge - 1 mm stainless',optic(strip),'384855'
 pad=b([0,deck-.325,2.54],[3.18,2.18,.65],.15,x=X,n=Y).cut(cyl([0,0,.8],Z,2.66,4))
 yield 'Compliant pad',optic(pad),'12a090'
def add(a,k,g,c):
 assert g.isValid()and len(g.Solids())==1,k
 a.add(g.Solids()[0],name=k,color=cq.Color(*[b/255 for b in bytes.fromhex(c)]))
def stepcheck(path,n):
 gs=cq.importers.importStep(str(path)).solids().vals()
 print(path.name,len(gs),[round(x.Volume(),3)for x in gs],flush=True)
 assert len(gs)==n and all(x.isValid()for x in gs)
 return gs
def top():
 return [cq.Shape.importBrep(str(Path(__file__).resolve().parent/('32_'+str(i)+'.brep'))).translate(tuple(datum)) for i in range(1,5)]
def assembly(g):
 a=cq.Assembly(name='DownDraft Bambu - cover and hardware')
 names=['Bambu - rounded wave cover','Left M3x6 top BHCS','Left M3 top heat-set','Right M3x6 top BHCS','Right M3 top heat-set']
 for k,n in enumerate([g.translate(tuple(datum))]+top()):add(a,names[k],n,'ed311e'if k==0 else ('c89a46' if k%2==0 else 'a9b6c2'))
 for name,s,c in hardware():add(a,'78 '+name,s.translate(tuple(datum)),c)
 path=dst/'32 DownDraft Bambu - wave cover.step'
 a.export(str(path))
 back=stepcheck(path,11)
 assert abs(back[0].Volume()-g.Volume())<.05
 for b_,t in zip(back[1:5],top()):
  assert np.abs(bounds(b_)-bounds(t)).max()<.002
 return a
def ready(s,name):
 m=mesh(s,.007,.105)
 assert m.is_volume and m.body_count==1
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X))
 m.apply_translation(-m.bounds[0]);path=dst/(name+'.stl');m.export(path)
 r=tm.load(path);print(name,r.extents,r.volume,r.is_volume,r.body_count,flush=True)
 assert r.is_volume and r.body_count==1
def prints():
 g=build(True)
 assert g.isValid() and len(g.Solids())==1
 g.exportBrep(str(work/'_print.brep'))
 path=dst/'78 Print master - pre-installation.step'
 g.translate(tuple(datum)).exportStep(str(path));stepcheck(path,1)
 ready(g,'78 Faceplate')
 sample=g.intersect(box(-12.2,12.2,-34,-9,5,22.34)).clean()
 assert len(sample.Solids())==1 and sample.isValid()
 ready(sample,'78 Bench sample')
def drawing():
 strip=cq.Workplane('XY').rect(20.10,6.84).extrude(1.).edges('|Z').fillet(3.10).faces('>Z').workplane().pushPoints([(-span,0),(span,0)]).hole(3.36).val()
 path=dst/'78 Bridge 1mm.step';strip.exportStep(str(path))
 s=stepcheck(path,1)[0]
 assert abs(s.Volume()-list(hardware())[-2][1].Volume())<.0001
 cq.exporters.exportDXF(cq.Workplane('XY').newObject([strip]).section(.5),str(dst/'78 Bridge 1mm.dxf'))


import ezdxf,shutil
from PIL import Image,ImageDraw,ImageFont
def flat():
 f=dst/'78 Bridge 1mm.dxf'
 file=ezdxf.readfile(f)
 for e in file.modelspace():
  if e.dxftype()=='LINE':
   for k in ['start','end']:
    x,y,z=e.dxf.get(k);e.dxf.set(k,(x,y,0))
  else:
   x,y,z=e.dxf.center;e.dxf.center=(x,y,0)
 file.saveas(f)
 file=ezdxf.readfile(f)
 assert file.units==4
 from ezdxf import bbox
 sp=file.modelspace();bounds=bbox.extents(sp)
 assert np.allclose(bounds.size,[20.10,6.84,0])
 assert [tuple(e.dxf.center) for e in sp.query('CIRCLE')]==[(-6.8,0,0),(6.8,0,0)]
 assert all(e.dxf.radius==1.68 for e in sp.query('CIRCLE'))
 print('DXF',bounds.size,len(sp))
if __name__=='__main__':
 work.mkdir(exist_ok=True)
 drawing();flat();assembly(build());prints()
