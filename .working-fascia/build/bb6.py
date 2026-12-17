from openrear import *
from trunk import plan
def start(black):
 if not black:return loadb('reform')
 return c.Shape.importBrep('reformblack.brep')
def original():
 cuts=[drill(i,0,-529,-523,3.18) for i in [-147,147]]+[drill(i,0,-524,-518,1.72) for i in [-86,86,-147,147]]
 v=usb(closed(loadb('main').cut(*cuts).clean()))
 v.exportBrep('reformblack.brep')
def wedges(i):
 # Trapezoid approximations overlap the existing 3.65 mm skin by 1.6 mm.
 X0=[90,98,106,120,132,139,144,148,151.05]
 D0=[53.,46.8,39.4,24.7,12.2,5.52,2.05,.42,0]
 wires=[]
 for h in [4.8,55.7]:
  coords=[(i*x,-1.91-d*h/55.6,-520-h) for x,d in zip(X0,D0)]+[(i*X0[-1],10,-520-h),(i*X0[0],10,-520-h)]
  wires.append(c.Wire.makePolygon(coords,close=True))
 v=c.Solid.makeLoft(wires,ruled=True)
 # Cut the open cavity from the back.
 pocket=across(*span(i,70,158),[(12,-522.85),(-25,-559.85),(-80,-559.85),(-80,-594),(12,-594)])
 pocket=pocket.intersect(plan(-595,-520,[(i*x,y) for x,y in [(65,12),(149.15,12),(65,-72.15)]]))
 return v.cut(pocket)
def optimize(q):
 adds=[];cuts=[]
 # Return to the top rail across the full width.
 adds.append(across(-78.6,78.6,[(10,-520.22),(-4.45,-520.22),(-3.98,-521.4),(3.52,-532.34),(3.83,-532.81),(10,-527.4)]))
 # Flat lower brace tapering up to the lip behind the narrow red accent.
 shelf=across(-76.5,76.5,[(10,-586),(-68.5,-586),(-74,-582.5),(-75,-580),(-72,-575.4),(-64,-575.4),(-56,-583.4),(10,-583.4)])
 for x0,x1 in [(-57,-22),(-13,13),(22,57)]:
  f= -50 if x1!=13 else -43
  a=(x1-x0)/2-1.5
  shelf=shelf.cut(plan(-588,-574.85,[(x0+4,5),(x1-4,5),(x1,1),(x1,f),(x1-a,f-a),(x0+a,f-a),(x0,f),(x0,1)]))
 adds.append(shelf)
 for i in [-1,1]:
  adds+=[wedges(i),box(*span(i,73.4,77),-11,10,-584.4,-581.3)]
  # Keep the original clip groove. Back its roof continuously and slope the entry.
  adds.append(across(*span(i,74,150.6),[(10,-581.8),(10,-579.5),(-10,-579.5),(-10,-581.8)]))
  cuts.append(across(*span(i,92.95,126.05),[(-5.9,-581.8),(-11.3,-587.2),(-5.9,-587.2)]))
  cuts.append(across(*span(i,75.5,79.15),[(15,-579.5),(-66,-579.5),(-66,-579.2),(-4,-528.6),(15,-528.6)]))
  for x,r in [(147,3.18),(86,3.6)]:
   cuts.append(drill(i*x,0,-591,-523.0,r))
  # Point the access bores towards the front to eliminate a long horizontal ceiling.
  for x,r in [(147,3.18),(86,3.6)]:
   # The short flat over the outer access keeps the blind honeycomb intact.
   top=3.28 if x==147 else 4.86
   d=r*1.4142-top
   cuts.append(plan(-588,-525.06,[(i*x-2,-r*1.4142+2),(i*x+2,-r*1.4142+2),(i*x+d,-top),(i*x-d,-top)]))
  cuts.append(drill(i*109.5,5.5,-583,-577,3.3 if i<0 else 2.23))
 b=q.fuse(*adds).clean()
 b=status('bulk',b)

 b=status('trim',b.cut(*cuts).clean())
 return b
if __name__=='__main__':
 if not Path('reformblack.brep').exists():
  for base,t in [('openrear','reform'),('unpainted','reformblack')]:
   u=loadb(base)
   k=u.cut(box(-190,-44,-120,65,-610,-490))
   k=k.fuse(k.cut(box(-180,44,-120,65,-610,-490)).mirror('YZ')).clean()
   # Restore the shallow rest for the USB jackets.
   land=across(-137,-96,[(-12.8,-581.6),(-5.6,-574.4),(9.1,-574.4),(10,-575.3),(10,-579.6),(2,-581.5)])
   k=k.fuse(land).clean()
   k.exportBrep(t+'.brep')
 name=sys.argv[1]
 u=optimize(start('black' in name))
 u.exportBrep(name+'.brep')
 ext(u,name)
