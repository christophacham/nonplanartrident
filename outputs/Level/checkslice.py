from pathlib import Path
import collections,math,re,json
a=Path('validation/plate_1.gcode')
z=0;mode='';x=y=0
worst={}
cha=collections.Counter()
for l in a.open():
 if l.startswith('; Z_HEIGHT:'):z=float(l.split()[2])
 if l.startswith('; FEATURE:'):mode=l.strip().split(': ')[1]
 if l.startswith('G1 X') and ' Y' in l:
  d=l.split()
  if d[2][0]!='Y':continue
  u,v=float(d[1][1:]),float(d[2][1:])
  if ' E' in l and mode=='Bridge':
   length=math.hypot(u-x,v-y)
   if z not in worst or length>worst[z][0]:worst[z]=[round(length,2),x,y,u,v]
   cha[z]+=1
  x,y=u,v
print('Max single bridge extrusion segment per layer, including lead-in over solid material')
for k in worst:print(k,worst[k],cha[k])
