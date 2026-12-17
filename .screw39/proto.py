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
 # Keep the horizontal test bores in the same print orientation as the slide.
 a=box((0,0,0),(45,10,7.55),1.8,'|Z')
 for j,d in enumerate([4.30,4.40,4.50]):
  x=7.5+15*j
  a=a.cut(cyl((x,6.5,-.1),Z,guide_dia/2,4),cyl((x,6.5,3.02),Z,d/2,5))
  for i in range(j+1):
   a=a.cut(cyl((x+(i-j/2)*1.8,1.55,6.62),Z,.53,2))
 return a.clean()
def trackFit():
 a=box((0,0,0),(27,13,5.5),2.)
 slot=cq.Workplane('XY').moveTo(13.5,6.5).slot2D(21.5,5.5).extrude(7).val()
 return a.cut(slot).clean()
if __name__=='__main__':
 orient(post(True),'01 Frame guide',Y,-90)
 orient(carriage(True),'02 M3 slide',X,90)
 orient(guideBush(),'03 Flanged guide bush x2',X,90)
 orient(spool(),'04 Spring collar x4',X,90)
 orient(fit(),'05 M3 seat test strip',X,90)
 orient(trackFit(),'06 Slot gauge',Z,0)
