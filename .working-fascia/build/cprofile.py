from pathlib import Path
from shapely import Polygon
s=Path('screenone.py').read_text()
s=s.replace("hexes.append(wire([(a2+u+aa,b+bb) for aa,bb in [(0,2*h),(-radius,h),(-radius,-h),(0,-2*h),(radius,-h),(radius,h)]]))",'''p=Polygon(profile); points=Polygon([(u+aa,b+bb) for aa,bb in [(0,2*h),(-radius,h),(-radius,-h),(0,-2*h),(radius,-h),(radius,h)]])
   if not p.buffer(-.12).contains(points):print('out',n,k,u,b,points.bounds)''')
exec(s[:s.index(' sheet=c.Solid')])
newhex(2)
