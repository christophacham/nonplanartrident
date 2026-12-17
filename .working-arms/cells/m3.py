from m2 import *
def hollow(g,rear,v):
 # Twin oblique cells transfer load to the tunnel roof
 cuts=[]
 for s in [-1,1]:
  xy=[(s*a,b) for a,b in [(8.25,-10.1),(11.7,-13.2),(12.75,-12.6),(12.75,-8.4),(10.55,-6.8),(8.25,-8.2)]]
  # captive cavity starting before rod seat and closing before cap hardware
  cuts.append(cq.Workplane('YZ',origin=(-39.,0,0)).polyline(xy).close().extrude(79.).edges('|X').fillet(.64).val())
 return one(g.cut(*cuts))
def crest(g,rear):
 # ramped, branching upper flanges
 a,b=(-96.,-68.) if rear else (-70.,-39.)
 forms=[]
 for sign in [-1,1]:
  x=a
  if not rear:x=-64. if sign>0 else -58.
  pts=[(x,4.2),(x,6.7),(x+5.,11.7),(b,11.7),(-8,5.),(-8,4.2)]
  forms.append(cq.Workplane('XZ',origin=(0,sign*10.2,0)).polyline(pts).close().extrude(-sign*3.1).val())
 return one(g.fuse(*forms))
def fold(g,r):
 # divide the high unsupported skin above the rear guide. No incursion into the magnetic slot
 cut=[]
 if r:
  cut.append(rib((-57,-8.5),(-45,7.),.95,-9,6))
  cut.append(rib((-95,-14),(-85,-21),.9))
 else:
  cut.append(rib((-63,6.),(-53,8.),.83))
 return one(g.cut(*cut))
def version(name,r):
 g=nut(cq.Shape.importBrep('../y'+str(r*2)+'.brep'),r)
 g=slimtunnel(g,r)
 if name in ['N','Q','P']:g=crest(g,r)
 g=fold(g,r)
 if name in ['N','M','P']:g=hollow(g,r,0)
 return g
def produce(fn,args):
 for name in args:
  for k in [0,1,2]:
   g=fn(name,k==2) if k!=1 else one(g.mirror('XZ'))
   assert len(g.Solids())==1 and g.isValid()
   print(name,k,g.Volume(),g.BoundingBox().zlen,flush=True)
   g.exportBrep(name+str(k)+'.brep')
   g.exportStl(name+str(k)+'.stl',.012,.09,relative=False)
if __name__=='__main__':produce(version,sys.argv[1:])
