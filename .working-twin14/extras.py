from mechanism import *
def stl(g,n,turn=None):
 if turn:g=g.rotate((0,0,0),turn[0],turn[1])
 b=bounds(g)
 g=g.translate(tuple(-b[:3]))
 q=out/(n+'.stl')
 g.exportStl(str(q),tolerance=.009,angularTolerance=.10,relative=False)
 k=tm.load(q)
 print(n,'vol',k.is_volume,len(k.split()),k.extents)
 assert k.is_watertight and k.is_volume and len(k.split())==1
stl(chassis(True),'Upright - insert pilot version',(Y,-90))
stl(slide(),'Crosshead - gauge only',(X,180))
