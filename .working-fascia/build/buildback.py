from openrear import *
from trunk import plan
def start(black):
 if not black:return loadb('openrear')
 return c.Shape.importBrep('unpainted.brep')
def original():
 cuts=[drill(i,0,-529,-523,3.18) for i in [-147,147]]+[drill(i,0,-524,-518,1.72) for i in [-86,86,-147,147]]
 v=usb(closed(loadb('main').cut(*cuts).clean()))
 v.exportBrep('unpainted.brep')
def wedges(i):
 # Trapezoid approximations overlap the existing 3.65 mm skin by 1.6 mm.
 X0=[78.6,89,104,120,132,139,144,148,151.05]
 D0=[61.,51.7,39.,24.2,12.2,5.8,2.5,.55,0]
 wires=[]
 for h in [4.8,56]:
  coords=[(i*x,-1.91-d*h/55.6,-520-h) for x,d in zip(X0,D0)]+[(i*X0[-1],10,-520-h),(i*X0[0],10,-520-h)]
  wires.append(c.Wire.makePolygon(coords,close=True))
 v=c.Solid.makeLoft(wires,ruled=True)
 # Cut the open cavity from the back.
 pocket=across(*span(i,70,158),[(12,-522.8),(-25,-559.5),(-80,-559.5),(-80,-594),(12,-594)])
 pocket=pocket.intersect(plan(-595,-520,[(i*x,y) for x,y in [(65,12),(149,12),(106,-31),(65,-72)]]))
 return v.cut(pocket)
def optimize(q):
 adds=[];cuts=[]
 # Return to the top rail across the full width.
 adds.append(across(-78.6,78.6,[(10,-520.22),(-4.45,-520.22),(-3.98,-521.4),(3.52,-532.34),(3.83,-532.81),(10,-527.4)]))
 # Flat lower brace tapering up to the lip behind the narrow red accent.
 shelf=across(-76.5,76.5,[(10,-586),(-70.8,-586),(-74,-582.8),(-75,-580),(-72,-575.4),(-64,-575.4),(-56,-583.4),(10,-583.4)])
 for x,X,y,f in [(-57,-21,-50.8,-66),(-14,39,-31,-56),(46,57,-52,-56.8)]:
  a=y-f
  shelf=shelf.cut(plan(-588,-579,[(x,14),(X,14),(X,y),(X-a,f),(x+a,f),(x,y)]))
 adds.append(shelf)
 for i in [-1,1]:
  adds+=[wedges(i)]
  # Keep the original clip groove. Back its roof continuously and slope the entry.
  adds.append(across(*span(i,74,150.6),[(10,-581.8),(10,-579.5),(-10,-579.5),(-10,-581.8)]))
  cuts.append(across(*span(i,92.95,126.05),[(-5.9,-581.8),(-11.3,-587.2),(-5.9,-587.2)]))
  cuts.append(across(*span(i,75.5,78.6),[(15,-579.5),(-65,-579.5),(-65,-578.2),(-4,-529),(15,-529)]))
  for x,r in [(147,3.24),(86,3.6)]:
   cuts.append(drill(i*x,0,-591,-525.1,r))
  cuts.append(drill(i*109.5,5.5,-583,-577,3.3 if i<0 else 2.23))
 b=status('top',q.fuse(adds[0]).clean())
 b=status('base',b.fuse(adds[1]).clean())
 for j,a in enumerate(adds[2:]):
  b=status('add '+str(j),b.fuse(a).clean())
 b.exportBrep('bulk.brep')
 for j,a in enumerate(cuts):
  b=status('cut '+str(j),b.cut(a).clean())
 return b
if __name__=='__main__':
 if not Path('unpainted.brep').exists():original()
 name=sys.argv[1]
 u=optimize(start('black' in name))
 u.exportBrep(name+'.brep')
 ext(u,name)
