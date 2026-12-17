from prod import *
from shapely.geometry import Point,LineString
def envelope(g):
 # Outside the 3.31 mm running plate, compare radii from pivot to the tower over the entire turn.
 m=mesh(g,.003)
 for y in [25.411,25.45,25.49,25.55,25.65,25.80,26.0,26.2,26.4,26.8,27,27.45,27.8,28.13]:
  ref=Point(px,pz)
  tower=min(LineString(v[:,[0,2]]).distance(ref) for v in m.section([0,1,0],[0,y,0]).discrete if v[:,0].max()>27)
  print(y,round(tower,3),flush=True)
envelope(rock())
