import cadquery as c
from pathlib import Path
import sys
sys.path.insert(0,'..')
from layout import *
def getsrc():
 return c.Shape.importBrep('../trimmed.brep')
def stock():
 return c.Shape.importBrep('../black.brep')
def profile(o,x):
 a=o.intersect(box(x,x+.01,-100,30,-600,-500))
 for f in a.Faces():
  b=bb(f)
  if abs(x-b[0])<.0001 and abs(b[1]-x)<.0001:
   print('x',x, ' '.join(f'({v.Y:.1f},{v.Z:.1f})' for v in f.outerWire().Vertices())[:300])
if __name__=='__main__':
 for x in (77,90,109.3,139,147,152,155.7,158.5,160.7,161.1,168):profile(getsrc(),x)
 for a in getsrc().Faces():
  b=bb(a)
  if b[0]>141 and a.geomType()=='CYLINDER' and a.Area()>12:print(a.geomType(),*b)
