from local import *
from cadquery import Vector as V
from functools import lru_cache
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
inletY=50
def octagon(z,w,b,c,x=32.1,y=7.25):
 a=w/2;d=b/2
 return cq.Wire.makePolygon([(x+u,y+v,z)for u,v in [(-a+c,-d),(a-c,-d),(a,-d+c),(a,d-c),(a-c,d),(-a+c,d),(-a,d-c),(-a,-d+c)]],close=True)
def prism(z,h,w,b,c):
 return cq.Solid.extrudeLinear(octagon(z,w,b,c),[],V(0,0,h))
def circ(x,y,z,r):return cq.Wire.makeCircle(r,V(x,y,z),V(0,0,1))
def loft(p):return cq.Solid.makeLoft(p,ruled=False)
def curve(p,r):
 e=cq.Edge.makeBezier([V(*x)for x in p])
 return cq.Solid.sweep(cq.Wire.makeCircle(r,e.startPoint(),e.tangentAt(0)),[],cq.Wire.assembleEdges([e]),True,False)
def branch(internal):
 r=5.45 if internal else 7.04
 if internal:
  f=prism(97.589799,4.050201,9.80,9.95,2.)
  p=[octagon(101.64,9.8,9.95,2),octagon(103.0,9.8,9.95,2),circ(32.1,7.25,106.3,r)]
 else:
  f=prism(97.88,3.82,11.89,11.94,2.55)
  p=[octagon(101.639799,14.59,14.52,3.1),octagon(103.,14.59,14.52,3.1),circ(32.1,7.25,106.3,r)]
 b=loft(p)
 # Start vertical at each socket then blend continuously into a rear-facing spigot.
 arch=curve([(32.1,7.25,106.3),(32.1,7.25,120.8),(25.,7.25,125),(16.,12.,125)],r)
 arch2=curve([(16.,12.,125),(7.,16.75,125),(4.42,21,125),(4.42,27.,125)],r)
 end=CY(4.42,27,125,r,4.)
 sh=f.fuse(b,arch,arch2,end,tol=2.e-6).clean()
 print('branch',internal,sh.isValid(),len(sh.Solids()),flush=True)
 assert len(sh.Solids())==1 and sh.isValid()
 return sh
def flow(internal):
 b=branch(internal)
 twin=b.fuse(b.mirror('YZ')).clean()
 # Transition from a round inlet to the two shoulder bores.
 r=7.5 if internal else 9.5
 def lens(y,w,h):
  return cq.Workplane('XZ',origin=(0,y,125)).ellipse(w,h).val()
 blend=loft([lens(23.5,9.35 if internal else 10.72,4.36 if internal else 5.48),lens(29.,10.25 if internal else 12.15,5.99 if internal else 7.78),lens(36,r,r)])
 tail=CY(0,36,125,r,15 if internal else 14)
 out=twin.fuse(blend,tail,tol=2.e-6).clean()
 print('joined',internal,len(out.Solids()),out.isValid(),out.Volume(),flush=True)
 assert out.isValid() and len(out.Solids())==1
 return out
def make():
 a=flow(False);a.exportBrep("ext.brep");b=flow(True);b.exportBrep("int.brep")
 g=a.cut(b).clean()
 print('Hollow',len(g.Solids()),g.isValid(),g.Volume(),bounds(g),flush=True)
 assert g.isValid() and len(g.Solids())==1
 g.exportBrep('fork.brep');b.exportBrep('fork-air.brep')
 return g
if __name__=='__main__':make()
