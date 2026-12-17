from mount import *
def c20(r=11.79):
 g=at(20);a=cq.Solid.makeCylinder(r,13,(0,0,56.8))
 b=g.fuse(a,tol=.00001)
 print('fusion',len(b.Solids()),box(b),b.Volume(),b.isValid())
 p=8/np.sqrt(2)
 c=lambda r,z,x,y:cq.Solid.makeCylinder(r,82-z,(x,y,z))
 b=b.cut(c(2.25,55,0,0),*[c(1.50,55,x,y).fuse(c(2.75,61.8,x,y)) for x in [-p,p] for y in [-p,p]],tol=.00001)
 print('cut',len(b.Solids()),box(b),b.Volume(),b.isValid())
 assert len(b.Solids())==1 and b.isValid() and abs(box(b)[4]-56.8)<.01 and b.Volume()>15500
 return b.Solids()[0]
def b20():
 g=rd('../stock42');h=g.cut(cq.Solid.makeCylinder(2.55,3.5,(0,0,45.4)))
 print('B pilot',len(h.Solids()),h.isValid(),h.Volume(),h.intersect(rd('../bbodyfix'),tol=.00001).Volume())
 return h.Solids()[0]
if __name__=='__main__':
 for n,f in [('B',b20),('H',c20)]:
  b=f();b.exportBrep('base'+n+'.brep');b.exportStl('base'+n+'.stl',tolerance=.012,angularTolerance=.17,relative=False)
