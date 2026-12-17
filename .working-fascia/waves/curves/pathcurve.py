from pathlib import Path
import re
text=Path('slice/plate_1.gcode').read_bytes()[-16000000:].decode(errors='ignore')
for k in range(198,203):
 lay=text.split('; layer num/total_layer_count: '+str(k)+'/215')[1].split('; CHANGE_LAYER')[0]
 counts=[]
 for center in (93.7,160,226.3):
  peaks=[]
  for chunk in lay.split('; FEATURE: Outer wall\n')[1:]:
   g=chunk.split('; FEATURE:')[0]
   xy=[tuple(map(float,q))for q in re.findall('^G[123] X([.0-9]+) Y([.0-9]+).* E',g,flags=re.M)]
   for (x,y),(u,v) in zip(xy,xy[1:]):
    if 52<x<112 and 52<u<112 and (y<=center<v or v<=center<y) and abs(u-x)<5:peaks.append(round(x+(center-y)*(u-x)/(v-y),2))
  print(k,center,sorted(peaks))
  counts.append(len(peaks))
 print(counts)
