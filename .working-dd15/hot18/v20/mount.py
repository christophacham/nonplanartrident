from repos import *
from cut import *
def at(n):
 g=rd('../dd'+str(n)).moved(cq.Location(cq.Vector(195.00063261,-158.90028064,210.90574685)))
 return g
def custom():
 b=at(20);j=box(b)[4];h=j-56.8
 print('blank base',j,'ext',h,flush=True)
 def cyl(r,z,z2,x=0,y=0):return cq.Solid.makeCylinder(r,z2-z,(x,y,z))
 # Add a boss at the center of the blank and carry through the filament path.
 ring=cyl(11.80,56.8,70.5).cut(cyl(2.25,55,71.0))
 b=b.fuse(ring).clean();print('joined',len(b.Solids()),b.isValid())
 p=8/np.sqrt(2)
 holes=[cyl(1.5,55,81,x,y).fuse(cyl(2.75,61.8,82,x,y)) for x in (-p,p) for y in (-p,p)]
 b=b.cut(*holes).clean();print('finished',len(b.Solids()),b.isValid(),box(b),flush=True)
 assert len(b.Solids())==1 and b.isValid()
 return b.Solids()[0]
if __name__=='__main__':
 for n in list(range(21,34))+[20]:
  g=at(n) if n!=20 else custom()
  print(n,g.isValid(),len(g.Solids()),box(g)[4:],flush=True)
  g.exportBrep('base'+str(n)+'.brep')
  g.exportStl('base'+str(n)+'.stl',tolerance=.012,angularTolerance=.17,relative=False)
