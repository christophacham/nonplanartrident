from arm import *
import shapely as shp
def p2(wire,count=240):
 pts=[]
 for e in wire.Edges():
  pts.extend([(e.positionAt(j/40,'parameter' if False else 'length').toTuple())[:2]for j in range(41)])
 return shp.Polygon([wire.positionAt(j/count).toTuple()[:2]for j in range(count)])
for k in setup:
 pp=p2(profile(k,2))
 print(k)
 for x in range(5,165,5):
  a=pp.intersection(shp.LineString([(x,-160),(x,40)]))
  if not a.is_empty:print(x,np.round([a.bounds[3],a.bounds[1]],1))
