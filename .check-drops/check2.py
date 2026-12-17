from scan import *
import shapely as s
for k in ['fan0','fan6']:
 if k not in nodes:continue
 o=tr.Trimesh(*nodes[k])
 for z in [-416,-422,-434,-443,-468,-490]:
  a=o.section([0,0,1],[0,0,z])
  for v in a.discrete:
   p=s.Polygon(v[:,:2]).buffer(0).intersection(s.box(-380,227,-350,272) if k=='fan0' else s.box(-40,99,-10,135))
   if p.is_empty:continue
   print(k,z,s.set_precision(p.simplify(.5),.1).wkt[:168])
for x,y in [(-17,103),(-25,105),(-23,124.5),(-28,125.5),(-35,119),(-36,115),(-20,124.5),(-373,257),(-372,267),(-362,257),(-355,256),(-69,365),(-146,365)]:
 rad=3 if x>-50 or x<-280 else 4
 print(x,y,list(hits(x,y,rad,-423 if rad==3 else (-484 if x<-100 else -450),-499.9,.3)),list(hits(x,y,rad,-508.01,-523,2)))
