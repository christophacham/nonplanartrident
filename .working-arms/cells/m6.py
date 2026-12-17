from m4 import *
def gusset(g,r,h):
 # bridge the return at the rail with an angled gusset; preserve access to the screw heads
 if r:
  aug=vert([(-117.,-28.6),(-116.,-30.-h),(-89.,-30.-h),(-77.,-27.9),(-94.,-28.6)],-31,5,1.6)
  cut=[cq.Solid.makeCylinder(3.28,26,(x,-27.0003,z),(0,-1,0)) for x in [-121.7,-106.7] for z in [-1.,-17.]]
 else:
  sn,cs=sin(.6162969373960713),cos(.6162969373960713)
  def coord(x,y):return (x*cs+y*sn,-x*sn+y*cs)
  aug=vert([coord(-84,-42.1),coord(-84,-40.8+h),coord(-63,-40.8+h),(-64,13.5),(-59,14),(-62.,7.7),(-72.,.2)],-31,5,1.25)
  cut=[cq.Solid.makeCylinder(3.28,33,(*coord(x,-43.8),z),(sn,cs,0)) for x in [-82.5,-67.5] for z in [-1.,-17.]]
 return one(g.fuse(aug.cut(*cut)))
def pocket(g,r):
 # Split the large roof above the long rear tunnel with an elongated hexagonal cell
 if r:
  g=g.cut(vert([(-60,0),(-54.8,-5.2),(-42.8,-5.2),(-37.6,0),(-42.8,5.2),(-54.8,5.2)],-10.65,6,1.8))
  g=g.cut(rib((-95,-15),(-85,-21),.9))
 return one(g)
def design(name,r):
 g=nut(cq.Shape.importBrep('../y'+str(2*r)+'.brep'),r)
 g=structure(g,r,top=-12.65,bottom=-29.2)
 g=crest(g,r)
 g=pocket(g,r)
 g=web(g,26.8)
 if name in ['G','D']:g=gusset(g,r,2.4)
 return g
if __name__=='__main__':produce(design,sys.argv[1:])
