from mark import *
from shapely.geometry import Polygon
p=piece(1)
for c in p.section([0,0,1],[0,0,-507.9]).discrete:
 g=Polygon(c[:,:2])
 if g.centroid.y>285 and 100<g.area<240:print(g.centroid.x.round(2) if hasattr(g.centroid.x,'round') else round(g.centroid.x,2),round(g.centroid.y,2))
