import re,math
maxB=0.;startx=starty=0;feat=None
for s in open('r7-slice/plate_1.gcode'):
 if s.startswith('; FEATURE:'):feat=s.strip().split('FEATURE: ')[-1]
 if s.startswith('G1 '):
  info={tag:float(v)for tag,v in re.findall(r'([XYE])([-.0-9]+)',s.split(';')[0])}
  x,y=info.get('X',startx),info.get('Y',starty)
  if feat=='Bridge' and info.get('E',0)>0:maxB=max(maxB,math.hypot(x-startx,y-starty))
  startx=x;starty=y
print('longest single extruding move tagged as external bridge',maxB)
