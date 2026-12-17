from layout import *
from shapely.geometry import Point,LineString
from pathlib import Path
exec('def vertical(r):'+Path('ribset.py').read_text().split('def vertical(r):')[1].split('def cells')[0])
exec('def towers(r):'+Path('truss.py').read_text().split('def towers(r):')[1].split('def diagonal')[0])
for r in [0,1]:
 print('rear',r)
 x,y=nut(r)
 a=0 if r else -ANG
 holes=[Point(x+8.1315*cos(a+i*pi/2),y+8.1315*sin(a+i*pi/2)) for i in range(4)]
 for func in [vertical,towers]:
  print(func.__name__)
  for p,q in func(r):
   l=LineString([p,q]).buffer(.78,cap_style='flat')
   print(p,q,round(l.distance(Point(x,y))-5.3,2),round(min(l.distance(h) for h in holes)-2.5,2))
