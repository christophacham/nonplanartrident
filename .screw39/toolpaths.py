import re
from collections import defaultdict
for p in ['Fit','Fine','Graphite']:
 log=defaultdict(list); id=0;z=0
 for line in open('Plate/'+p+'/plate_1.gcode'):
  if line.startswith('; Z_HEIGHT:'):z=float(line.split()[-1])
  if line.startswith('; start printing object, unique'):id=int(line.split()[-1])
  if line.startswith('; stop printing object'):id=0
  if id and re.search('^G[123] .*E[.0-9]',line):log[id].append(z)
 print(p,{i:(max(v),sum(a>3.62 for a in v))for i,v in sorted(log.items())})
