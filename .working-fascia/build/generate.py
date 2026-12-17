from inspectcad import *
from model import across, face, box, seat, plate, strip, drill, span, cutplane
from trunk import hood
import time, math
from shapely.geometry import Polygon, box as rect
t0=time.time()
def status(k,o):
 print('%5.1f'%(time.time()-t0),k, 'valid',o.isValid(),'solids',len(o.Solids()),'V',round(o.Volume()),flush=True)
 if not o.isValid():o.exportBrep('bad.brep');raise ValueError(k)
 return o

def base():
 # Retain the assembly location, clip seats, frame keys and 4 display mounts.
 v=getsrc().intersect(box(-151.25,151.25,-11,11,-587,-518))
 v=v.cut(box(-74,74,-12,4.5,-600,-516),box(-74,74,4,12,-600,-526)).clean()
 add=[];cut=[]
 for s in (-1,1):
  add += [across(*span(s,76,78.6),[(-4,-524),(-9,-524),(-79,-573.9),(-73,-583.8),(-13,-585.5),(-4,-582)]),
          plate(*span(s,67.2,78.6),0,92,-4.5,-.7),plate(*span(s,72.25,78.6),0,92,-1,.45),plate(*span(s,47.85,55.85),4,87,-14.4,-10.4)]
  cut.append(box(*span(s,93,126),-5.9,1.3,-590,-581.8))
  cut.extend([drill(s*86,0,-526,-518,1.65),drill(s*86,0,-525.5,-523,3.1)])
  for t in (20.23,71.23):cut.extend([seat(drill(s*51.85,-t,-15,-10,1.4)),seat(drill(s*51.85,-t,-15,-12.8,2.75))])
  cut.append(strip(-25,4,[(s*x,t) for x,t in [(73.6,96.6),(81,89.2),(81,102),(73.6,102)]]))
 cut.append(across(-81,-74,[(-43,-580),(-43,-553),(-33,-543),(1,-543),(1,-580)]))
 add.extend([plate(-78,78,0,6,-14.4,-.7),plate(-78,78,85,91.5,-11.7,-.7),plate(-78.6,78.6,91.35,95.6,-7.2,-.7),plate(-78.6,78.6,91.99,95.6,-1,.45)])
 body=status('core',v.fuse(*add).clean().cut(*cut).clean())
 # Retain all stepped cable tray features, omit previous fascia decoration
 body=hood(body,[None,None])
 return status('mounts + tray',body)

def rounded(points, radius):
 w=c.Wire.makePolygon([(x,-95,z) for x,z in points],close=True)
 f=c.Face.makeFromWires(w)
 f=f.fillet2D(radius,f.Vertices())
 return c.Solid.extrudeLinear(f.outerWire(),[],(0,110,0))
def cells():
 # Cell centres follow the 25 mm stock pitch and the adjacent donor cell at each end
 tools=[]
 for row in [0,1,2]:
  z=-544.9554+(1-row)*21.650635
  for x in ([85.64,110.64,135.64,160.64] if row==1 else [73.14,98.14,123.14,148.14]):
   if x>162:continue
   u=10.94;v=u/math.sqrt(3)
   pts=[(x+dx,z+dy) for dx,dy in [(0,2*v),(u,v),(u,-v),(0,-2*v),(-u,-v),(-u,v)]]
   pol=Polygon(pts).intersection(rect(79.4,-579.75,174,-525.2))
   if pol.area<15:continue
   tools.append(rounded(list(pol.exterior.coords)[:-1],1.42))
 return tools
# A smooth changing section with a flat land at the end rail
X=[76.55,89,104,120,132,139,144,148,151.05]
D=[63.1,53.3,40.3,24.7,12.2,5.52,2.05,.42,0]
def loft(layer):
 # front perimeter, 6.2 mm deep webs, 3.2 mm solid backs, blind openings
 rings=[]
 for x,d in zip(X,D):
  y=-10-d
  if layer=='web':
   pts=[(-10,-520.25),(y,-575.6),(y,-584.9),(y+1,-585.9),(y+6.8,-585.9),(y+6.8,-575.6),(-3.2,-520.25)]
  elif layer=='skin':
   pts=[(-4.2,-520.25),(y+6.0,-575.6),(y+6.0,-582.6),(y+9.65,-582.6),(y+9.65,-575.6),(-0.35,-520.25)]
  elif layer=='trim':
   pts=[(-2.5,-520.0),(y+8.2,-575.6),(y+8.2,-589),(-98,-589),(-98,-520)]
  elif layer=='floor':
   pts=[(y+1.3,-581.4),(y+1.3,-585.9),(-7,-585.9),(-7,-581.4)]
  rings.append(c.Wire.makePolygon([(x,a,b) for a,b in pts],close=True))
 return c.Solid.makeLoft(rings,ruled=False)
if __name__=='__main__':
 b=base();b.exportBrep('core.brep')
