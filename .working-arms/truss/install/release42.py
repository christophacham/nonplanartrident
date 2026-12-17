from revise42 import *
from parts import box,cyl,Z
def mount(x=-165.5,sx=-174.,z=-427):
 seat=box((sx-6,376.6,z-6),(sx+6,379.6,z+6),1.9,'|Y')
 pts=[(x-4.9,364),(x+4.9,364),(x+4.9,369),(sx+4.9,378.1),(sx-4.9,378.1),(x-4.9,370)]
 stem=cq.Workplane('XY',origin=(0,0,z-6)).polyline(pts).close().extrude(11).edges('|Z').fillet(.82)
 hook=cyl((x,364,z-6),Z,5.3,11)
 hold=seat.fuse(stem.val()).fuse(hook).cut(cyl((x,364,z-7),Z,3.18,14)).cut(box((x-2.27,355,z-7),(x+2.27,364,z+6))).clean()
 assert hold.isValid() and len(hold.Solids())==1
 return hold.Solids()[0]
def final():
 p=components()
 p[1]=update(-165.5)[0]
 p[10]=mount()
 return p
if __name__=='__main__':
 import revise42
 g=final()
 revise42.revised=lambda x:g
 revise42.export(-165.5)
 for i in [1,10,11]:
  g[i].exportBrep('loom%d.brep'%i)
 h=g[10]; b0=bbox(h)
 h=h.translate(tuple(-b0[:3]))
 h.exportStl('Rear cable clip - four-wall lift.stl',.008,.06,relative=False)
 cq.exporters.export(h,'Rear cable clip - four-wall lift.step')
 p=cq.Shape.importBrep('eco.brep').Solids()[15]
 print('clip',bbox(h),'support',g[11].translate((0,.1,0)).intersect(p).Volume()/(g[11].Volume()*.25))
 for i in [1,10,11]:
  for j,q in enumerate(g):
   if i==j:continue
   if np.prod(np.maximum(0,np.minimum(bbox(g[i])[3:],bbox(q)[3:])-np.maximum(bbox(g[i])[:3],bbox(q)[:3])))==0:continue
   vol=sum(s.Volume() for s in g[i].intersect(q).Solids())
   print(i,j,'shared volume',vol)
