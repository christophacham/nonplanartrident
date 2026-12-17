from layout import *
from shapely.geometry import Point,LineString
from pathlib import Path
for r in [0,1]:
 x,y=nut(r); print('rear',r)
 phi=0 if r else -ANG
 studs=[Point(x+8.1315*cos(phi+i*pi/2),y+8.1315*sin(phi+i*pi/2)) for i in range(4)]
 print('studs',[(round(h.x,1),round(h.y,1)) for h in studs])
 for i in range(4):
  a=phi+(i+.5)*pi/2
  print('radial',i,[(round(x+rr*cos(a),1),round(y+rr*sin(a),1)) for rr in (8.4,12.7)])
for p in [(-76.3,.35),(-70.,-4.25),(-85,6.6),(-76.7,.9),(-72,1.25)]:print(p,(p[0]*C-p[1]*S,p[0]*S+p[1]*C))
