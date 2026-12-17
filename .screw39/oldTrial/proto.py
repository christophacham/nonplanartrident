from model import *
from pathlib import Path
import csv,json
name39='39C Crossbow - M3 screw alternative'
parts=out/'Parts';parts.mkdir(exist_ok=True)
@lru_cache(None)
def cap():
 g=S.read('31_35').translate(tuple(delta))
 return g.Solids()[0]
def orient(g,p,ax,angle):
 print('print',p,g.isValid(),len(g.Solids()),bounds(g),flush=True)
 assert len(g.Solids())==1 and g.isValid()
 g.exportStep(str(parts/(p+'.step')))
 if angle:g=g.rotate((0,0,0),ax,angle)
 g=g.translate(tuple(-bounds(g)[:3]))
 path=parts/(p+'.stl')
 g.exportStl(str(path),tolerance=.009,angularTolerance=.087,relative=False)
 m=tm.load_mesh(path)
 if not m.is_volume:
  m.update_faces(m.nondegenerate_faces());m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
  assert m.is_volume
  m.export(path);m=tm.load_mesh(path)
 print('solid',len(m.split()),m.is_volume,len(m.faces),m.extents,m.volume)
 assert m.is_volume and len(m.split())==1
def fit():
 # Identical transverse build direction and 7.55 mm stack, dots mark increasing bore sizes.
 a=box((0,0,0),(36,9,7.55),1.6,'|Z')
 for j,d in enumerate([3.55,3.65,3.75]):
  x=6+12*j
  a=a.cut(cyl((x,6,-.1),Z,guide_dia/2,4),cyl((x,6,3.1),Z,d/2,5))
  for i in range(j+1):
   a=a.cut(cyl((x+(i-j/2)*1.8,1.55,6.62),Z,.53,2))
 return a.clean()
if __name__=='__main__':
 orient(carriage(True),'01 M3 contact slide - slim pilot',X,90)
 orient(fit(),'02 M3 test strip - smallest to largest',X,90)
