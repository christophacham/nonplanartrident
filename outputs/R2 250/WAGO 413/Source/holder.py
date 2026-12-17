"""Three 221-413s along a 20 mm rail. Build from the flat face up.
Local x points towards the wire ports. The level fit is on the right face of G.
Run with CadQuery 2.8 and trimesh. Dimensions are mm.
"""
import cadquery as cq
from pathlib import Path
import math
from functools import lru_cache
import numpy as np
out=Path(__file__).resolve().parents[1]
X=(1,0,0)
Y=(0,1,0)
Z=(0,0,1)
yc=228.38841283
pitch=22.6
centers=(-pitch,0,pitch)
land=2.20
boreZ=7.20
hh=13.20
def slab(x,X,y,Y,z,Z,r=0,a='Z'):
 w=cq.Workplane('XY',origin=(x,y,z)).box(X-x,Y-y,Z-z,centered=False)
 return (w.edges('|'+a).fillet(r) if r else w).val()
def shaft(x1,x2,y,z,r):
 return cq.Solid.makeCylinder(r,x2-x1,(x1,y,z),X)
def world(g):
 return g.rotate((0,0,0),X,180).translate((-185.,yc,-297.8))
def finish(g):
 g=g.clean()
 assert len(g.Solids())==1 and g.isValid() and g.Volume()>0
 return g.Solids()[0]
def end(s):
 # Rounded mounting ear with a flat 5 mm bearing wall for a button head
 y=s*43
 pad=slab(0,5,min(s*35.75,s*51),max(s*35.75,s*51),0,hh)
 w=cq.Workplane(obj=pad)
 es=[e for e in w.edges('|X').vals() if e.Center().y*s>50.9]
 pad=w.newObject(es).fillet(3.4).val()
 roof=cq.Workplane('YZ',origin=(-1,y,boreZ)).polyline([(-1.91,1.91),(1.91,1.91),(.65,3.17),(-.65,3.17)]).close().extrude(7).val()
 return pad.cut(shaft(-1,7,y,boreZ,2.70).fuse(roof))
@lru_cache(None)
def holder():
 # Floor, bed-side lip stops and stiff continuous spine. Layers run along the rail.
 body=slab(0,23.2,-36.9,36.9,0,land,1.65)
 body=cq.Workplane(obj=body).faces('<Z').edges().chamfer(.32).val()
 stem=slab(0,2.2,-36.9,36.9,1.,hh)
 lip=cq.Workplane('XZ',origin=(0,36.9,0)).polyline([(2,10.93),(3.65,10.93),(3.65,11.85),(2.3,13.2),(2,13.2)]).close().extrude(73.8).val()
 body=body.fuse(stem,lip,end(-1),end(1))
 for i,y in enumerate([-33.9,-11.3,11.3,33.9]):
  rib=slab(1.5,21.8,y-1.6,y+1.6,1.9,7.4)
  w=cq.Workplane(obj=rib)
  rib=w.newObject([e for e in w.edges('|Y').vals() if e.Center().z>7 and e.Center().x>21]).fillet(1.95).val()
  body=body.fuse(rib)
 for y in centers:
  # Individual low nose stops below the conductor openings.
  toe=slab(21.35,23.20,y-8.3,y+8.3,1.6,2.85,.52)
  body=body.fuse(toe)
 body=body.clean()
 # Each 3.3 x 2.7 aperture can pass two thin adjacent return tails.
 for y in (-33.9,-11.3,11.3,33.9):
  tool=slab(3.95,7.25,y-1.35,y+1.35,-1,16,.34)
  body=body.cut(tool,slab(3.85,7.35,y-1.75,y+1.75,land,15))
 body=body.clean()
 # Relieve the outer face above and below the tie passages.
 w=cq.Workplane(obj=body)
 es=[e for e in w.edges().vals() if abs(e.Center().z)<.001 and 3.8<e.Center().x<7.4 and abs(e.Center().y)<35.3]
 if es:body=w.newObject(es).chamfer(.20).val()
 return finish(body)
def flat(g):
 return g.rotate((0,0,0),Z,90).translate((50,0,0))
if __name__=='__main__':
 import trimesh as tm
 g=flat(holder())
 g.exportStl(str(out/'WAGO 3x 221-413.stl'),.008,.07,relative=False)
 cq.exporters.export(g,str(out/'WAGO 3x 221-413.step'))
 a=tm.load(out/'WAGO 3x 221-413.stl')
 print(g.Volume(),a.extents,a.body_count,a.is_volume)
 assert a.is_volume and a.body_count==1
