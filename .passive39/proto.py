from model import *
from pathlib import Path
import csv,json
name39='39 Crossbow - passive prototype'
parts=out/'Parts';parts.mkdir(exist_ok=True)
@lru_cache(None)
def cap():
 g=S.read('31_35').translate(tuple(delta)).fuse(face()).clean()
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
 # small test strip for guide friction, heat-set sizes and pin bore.
 a=box((0,0,0),(51,16,5.5),2.4)
 slot=cq.Workplane('XY').moveTo(13,8).slot2D(20,4.3).extrude(9).val()
 a=a.cut(slot)
 for x,d,t in [(28.25,4.4,4.53),(38.75,3.2,3.43),(46.6,3.08,7)]:
  a=a.cut(cyl((x,8,5.5-t),Z,d/2,10),cyl((x,8,-1),Z,(3.3 if x==28.25 else 2.26)/2,8))
 return a
if __name__=='__main__':
 orient(post(True),'01 Fixed guide - M3 pilot',Y,-90)
 orient(carriage(True),'02 Slider - M3 and M2 pilots',X,90)
 orient(cap(),'03 Upper plate with drive rib',Z,0)
 orient(fit(),'04 Fit coupon',Z,0)
