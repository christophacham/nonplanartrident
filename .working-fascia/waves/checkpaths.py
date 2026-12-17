import re
from collections import defaultdict
from pathlib import Path
text=Path('slice/plate_1.gcode').read_bytes()[-16000000:].decode(errors='ignore')
for k in range(197,204):
 lay=text.split('; layer num/total_layer_count: '+str(k)+'/215')[1].split('; CHANGE_LAYER')[0]
 paths=[]
 for chunk in lay.split('; FEATURE: Outer wall\n')[1:]:
  g=chunk.split('; FEATURE:')[0]
  xy=[tuple(map(float,q))for q in re.findall('^G[123] X([.0-9]+) Y([.0-9]+).* E',g,flags=re.M)]
  p=[q for q in xy if 57<q[0]<99 and 135<q[1]<185]
  if len(p)>3:paths.append((len(p),round(min(q[0] for q in p),2),round(max(q[0] for q in p),2),round(min(q[1] for q in p),2),round(max(q[1] for q in p),2)))
 print(k,paths)
