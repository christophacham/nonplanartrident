from revise42 import *
from parts import box,cyl,Z
def mount(x=-165.5,sx=-172.5,z=-427):
 dx=sx-x
 # same existing 12 mm mounting foot, offset arm to the hook
 seat=box((sx-6,376.6,z-6),(sx+6,379.6,z+6),1.9,'|Y')
 pts=[(x-4.9,364),(x+4.9,364),(x+4.9,369),(sx+4.9,377.9),(sx-4.9,377.9),(x-4.9,370)]
 stem=cq.Workplane('XY',origin=(0,0,z-5)).polyline(pts).close().extrude(10)
 stem=stem.edges('|Z').fillet(.82).edges('not |Z').fillet(.8).val()
 hook=cyl((x,364,z-5),Z,5.3,10)
 hold=seat.fuse(stem).fuse(hook).cut(cyl((x,364,z-7),Z,3.18,14)).cut(box((x-2.27,355,z-6),(x+2.27,364,z+6))).clean()
 pad=box((sx-5.8,379.6,z-5.8),(sx+5.8,380,z+5.8),1.7,'|Y')
 assert hold.isValid() and len(hold.Solids())==1
 return hold,pad
if __name__=='__main__':
 from scan import groups,wrap,combined,distance,setz,fixed,bounds,bboxgap
 arm=wrap(combined(groups[2]))
 for x in [-166.,-165.,-164.]:
  g,p=mount(x)
  m=mesh(g);c=wrap(m)
  vals=[]
  for z in np.arange(-110,90.1,1):
   setz(arm,z);vals.append((distance(c,arm),z))
  near=[]
  for i,o in fixed.items():
   if i in (322,173,261):continue
   if bboxgap(bounds(m[0]),bounds(o[0]))<10: near.append((distance(c,wrap(o)),i))
  print(x,min(vals),sorted(near)[:5],flush=True)
