"""39F. Millimetres, CadQuery 2.8.0. Run this script to regenerate the STEP and STL files beside it."""
from pathlib import Path
import cadquery as cq
from math import sqrt
out=Path(__file__).resolve().parent
mount=(-380,0,-124.809)
heights=(7.25,28.75)
seat=5.0
def cyl(x,z,r,h):return cq.Solid.makeCylinder(r,h,(x,0,z),(1,0,0))
def round_edges(s,r,pred):
 edges=[e for e in s.Edges() if pred(e,e.Center())]
 return s.fillet(r,edges)
def part():
 # Backplate and diagonal brace. The uninterrupted bottom is the print face.
 side=(cq.Workplane('YZ').moveTo(-9.4,0).lineTo(-9.4,31.4)
       .radiusArc((-4.8,36),4.6).lineTo(4,36)
       .threePointArc((9.13,35.1),(13.1,32.8))
       .lineTo(36.35,13.55).threePointArc((39.0,11.15),(40.1,9.6)).lineTo(40.1,4).lineTo(41.8,4)
       .lineTo(41.8,0).close().extrude(9.6).val())
 # Swept outside of the heel, leading to a straight 7 mm deep wear face.
 sole=(cq.Workplane('XY').moveTo(0,-9.4).lineTo(9.6,-9.4).lineTo(9.6,6)
       .bezier([(9.6,14),(13.45,17),(13.45,25)],includeCurrent=True)
       .lineTo(13.45,31.6).radiusArc((16.65,34.8),3.2)
       .lineTo(25.6,34.8).radiusArc((27,36.2),-1.4).lineTo(27,39.6)
       .radiusArc((24.8,41.8),-2.2).lineTo(0,41.8).close().extrude(10.8).val())
 sole=round_edges(sole,.65,lambda e,p: abs(p.z-10.8)<.001 and p.x>24.5 and e.geomType()=="LINE" and p.y>35)
 body=side.fuse(sole).clean()
 # Soft triangular window with a deep solid web under the slope.
 window=(cq.Workplane('YZ',origin=(-1,0,0)).moveTo(10.3,12.4).lineTo(10.3,29.3)
         .lineTo(30.7,12.4).close().extrude(12).edges('|X').fillet(2.65).val())
 body=body.cut(window).clean()
 # Edge breaks along the sloping web and both rims of the window.
 body=round_edges(body,.82,lambda e,p:e.geomType()=='LINE' and ((abs(p.x-9.6)<.001 or abs(p.x)<.001) and p.z>13 and p.y>8 and e.Length()>6))
 body=cq.Workplane(obj=body).edges('<Z').chamfer(.48).val()
 for z in heights:
  body=body.cut(cyl(-1,z,1.7,13)).cut(cyl(seat,z,3.3,7))
  body=body.cut(cq.Solid.makeCone(3.3,3.78,.48,(9.12,0,z),(1,0,0)))
  body=body.cut(cq.Solid.makeCone(2.05,1.70,.35,(0,0,z),(1,0,0)))
 return body.clean()
def screw(z):
 head=cq.Workplane(obj=cyl(seat,z,2.75,3.0)).edges('>X').fillet(.17).val()
 key=cq.Workplane('YZ',origin=(seat+1,0,z)).polygon(6,5/sqrt(3)).extrude(4).val()
 return head.cut(key).fuse(cyl(seat-10,z,1.49,10.05)).clean()
def nut(z):
 return cq.Shape.importBrep(str(out/'R2-M3.brep')).translate((195.000299855,-275.8,233.35)).rotate((0,0,0),(0,1,0),90).rotate((0,0,0),(1,0,0),90).translate((0,0,z))
def components():
 yield '39F M3 - Dual 4010 fixed stop',part(),'F45524'
 for i,z in enumerate(heights):
  yield ('Lower','Upper')[i]+' M3 x 10 SHCS',screw(z),'A5B0BE'
  yield ('Lower','Upper')[i]+' M3 drop-in T-nut slot 6',nut(z),'707F8E'
if __name__=='__main__':
 assembly=cq.Assembly(name='39F Dual 4010 - fixed stop')
 for i,(name,g,c) in enumerate(components()):
  print(name,g.Volume(),g.isValid(),len(g.Solids()))
  assert g.isValid() and len(g.Solids())==1
  assembly.add(g.translate(mount),name=name,color=cq.Color(*[k/255 for k in bytes.fromhex(c)]))
  if i==0:
   g.exportStep(str(out/'39F M3 - bracket.step'))
   g.translate((0,9.4,0)).exportStl(str(out/'39F M3 - print one.stl'),tolerance=.008,angularTolerance=.10,relative=False)
 assembly.export(str(out/'39F Dual 4010 - fixed stop.step'))
