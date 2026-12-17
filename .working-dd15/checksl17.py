import re,numpy as np
from collections import defaultdict,Counter
from pathlib import Path
k=0;x=y=0;w=.5
feats=defaultdict(Counter);paths=defaultdict(list)
for l in Path('r17slice/plate_1.gcode').read_text().splitlines():
 if l.startswith('; CHANGE_LAYER'):k+=1
 if k>71:break
 if not k:continue
 if l.startswith('; FEATURE:'):f=l.split(':')[-1].strip()
 if l.startswith('; LINE_WIDTH:'):w=float(l.split(':')[-1])
 if l.startswith(('G1 ','G2 ','G3 ','G0 ')):
  d={r:float(v) for r,v in re.findall(r'([XYEIJ])([-+.0-9]+)',l.split(';')[0])}
  X,Y=d.get('X',x),d.get('Y',y)
  if d.get('E',-1)>0 and (X!=x or Y!=y) and (abs(x-142.50)<4 or abs(X-142.50)<4):
   for side in (-1,1):
    if min(abs(Y-160-16.135*side),abs(y-160-16.135*side))<4:
     feats[(k,side)][f]+=1;paths[k,side].append((y,x,Y,X,w,f))
  x,y=X,Y
for side in [-1,1]:
 print(side,[i for i in range(1,71) if any('Support' in j for j in feats[i,side])])
for k in [1,30,40,41,42,43,44,45,46,66]:print(k,feats[k,1])
import matplotlib.pyplot as pl
fig,axs=pl.subplots(2,3,figsize=(10,6.6),layout='constrained')
for k,a in zip([1,42,43,44,45,66],axs.flat):
 for x,y,X,Y,w,f in paths[k,1]:
  a.plot([x,X],[y,Y],lw=w*19,color='#358084' if 'Support' in f else '#d85d33',solid_capstyle='round')
 a.set(aspect='equal',xlim=[172,180.3],ylim=[137.8,146.1],title=str(k))
fig.savefig('sl17.png',dpi=88)
