from geom import *
import shapely as s
for k in ['01 Controller and BLDC.stl','02 Power.stl']:
 o=get(k)
 for z in [-503.1,-507.9,-509,-511,-516,-521,-527,-533]:
  a=o.section([0,0,1],[0,0,z])
  if not a: continue
  for v in a.discrete:
   p=s.Polygon(v[:,:2]).buffer(0).intersection(s.box(-39,78,-10,144) if k.startswith('01') else s.box(-380,230,-350,277))
   if p.is_empty:continue
   print(k[:2],z,p.simplify(.55).wkt[:300])
