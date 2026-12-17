import re
from pathlib import Path
g=Path('trial/plate_1.gcode').read_text().split('; CHANGE_LAYER')[1:5]
for n,lay in enumerate(g):
 for at in [72,80,88]:
  cuts=[]
  for line in lay.split('; FEATURE: Outer wall\n')[1:]:
   blob=line.split('; FEATURE:')[0]
   xy=[tuple(map(float,q)) for q in re.findall('^G[123] X([.0-9]+) Y([.0-9]+).* E',blob,flags=re.M)]
   for (x,y),(u,v) in zip(xy,xy[1:]):
    if 289<x<320 and 289<u<320 and (y<=at<v or v<=at<y) and abs(u-x)<5: cuts.append(round(x+(u-x)*(at-y)/(v-y),3))
  print(n+1,at,len(cuts),sorted(cuts))
