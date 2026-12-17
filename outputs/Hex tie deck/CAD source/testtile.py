from models import *
from math import radians
# Seven cells on the same closed floor as the bay.
xy=[(0.,0.)]+[(17.6*cos(radians(a)),17.6*sin(radians(a))) for a in range(0,360,60)]
# Full hex perimeter with a 2 mm frame beyond the outer bevels
tile=levels([section(27.,0),section(27.,7.5),section(26.5,8.)])
d=die()
tile=subtract(tile,[d.translate((x,y,0)) for x,y in xy])
ts=[]
for i,(x,y) in enumerate(xy):
 for u,v in xy[:i]:
  if abs((x-u)**2+(y-v)**2-17.6**2)>1e-2:continue
  ts.append(portal().rotate((0,0,0),(0,0,1),np.degrees(np.arctan2(y-v,x-u))).translate(((x+u)/2,(y+v)/2,0)))
tile=subtract(tile,ts).clean()
log('sample',len(ts),tile.isValid(),len(tile.Solids()),dims(tile),tile.Volume())
assert len(ts)==12 and tile.isValid() and len(tile.Solids())==1
tile.exportStl('results/Hex tie test.stl',.02,.1)
