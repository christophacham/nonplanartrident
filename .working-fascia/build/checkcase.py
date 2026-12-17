from planmesh import *
from centerweave import op
from shapely import Polygon
for name in ['inset20','inset30']:
 try:
  m=tr.load(name+'.stl')
  print(name,m.is_volume,m.volume,len(m.split()))
 except:pass
