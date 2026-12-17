from pathlib import Path
import sys,re,numpy as np
for nm in sys.argv[1:]:
 s=Path('slice'+nm+'/plate_1.gcode')
 if not s.exists():continue
 typ='';x=y=z=0
 g={}
 for ln in s.read_text().splitlines():
  if ln.startswith('; FEATURE:'):typ=ln[10:].strip()
  if ln.startswith('G1 '):
   d={a:float(b) for a,b in re.findall(r'([XYZE])(-?[.0-9]+)',ln.partition(';')[0])}
   x1,y1,z=d.get('X',x),d.get('Y',y),d.get('Z',z)
   if d.get('E',0)>0 and typ in ['Bridge','Overhang wall']:g.setdefault(typ,[]).append((np.hypot(x1-x,y1-y),x,y,x1,y1,z))
   x,y=x1,y1
 for k,r in g.items():
  print(nm,k,len(r),np.round(np.percentile(np.array(r)[:,0],[50,95,99,100]),2),np.round(max(r),2))
