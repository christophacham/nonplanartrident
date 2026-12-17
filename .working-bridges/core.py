import numpy as np, re, sys
from pathlib import Path
import shapely as s
from collections import Counter
xy=[(-342,158),(-342,246),(-203,130),(-203,276)]
for k,X,Y in [('D',170,160),('B',170.9,117),('C',170.9,110)]:
 centers=np.array([[X+y-168.4375,Y+x+281.58241272] for x,y in xy])
 print(k,'positions',centers,flush=True)
 corners=s.box(centers[:,0]-1.80,centers[:,1]-3.4,centers[:,0]+1.80,centers[:,1]+3.4)
 segments=[];z=0;typ='';w=.45;lastX=0;lastY=0
 pat=re.compile(r'([XYEIJ])([-.0-9]+)')
 for line in open('final'+k+'/plate_1.gcode'):
  if line.startswith('; Z_HEIGHT:'):
   z=round(float(line[11:]),3)
   if z>11.2:break
  if z<8.0: continue
  if line.startswith('; FEATURE: '):typ=line[11:].strip()
  if line.startswith('; LINE_WIDTH:'):w=float(line[13:])
  if not line.startswith(('G1 ','G2 ','G3 ')):continue
  d={a:float(b) for a,b in pat.findall(line)}
  x=d.get('X',lastX);y=d.get('Y',lastY)
  if d.get('E',0)>0 and (x!=lastX or y!=lastY):
   pts=[(lastX,lastY),(x,y)]
   if line.startswith(('G2 ','G3 ')) and 'I' in d and 'J' in d:
    ox=lastX+d['I'];oy=lastY+d['J'];a=np.arctan2(lastY-oy,lastX-ox);b=np.arctan2(y-oy,x-ox);r=np.hypot(d['I'],d['J']);sign=(-1 if line.startswith('G2 ') else 1)
    da=((b-a)*sign)%(2*np.pi)*sign
    th=np.linspace(a,a+da, max(3,int(abs(da)*r/.22)+1))
    pts=list(zip(ox+r*np.cos(th),oy+r*np.sin(th)))
   for p,q in zip(pts,pts[1:]):segments.append((p,q,z,w,typ))
  lastX,lastY=x,y
 lines=s.linestrings([[p,q] for p,q,*_ in segments]);Z=np.array([r[2] for r in segments]);W=np.array([r[3] for r in segments])
 for j,b in enumerate(corners):
  dis=s.distance(lines,b)-W/2
  core=(Z>=8.6)&(Z<=10)
  gap=dis[core].min()
  roof=Counter((z,typ) for (a,c,z,w,typ),t in zip(segments,dis) if z>=10.4 and t<0)
  print(j,'3.6x1.4 margin in slice',round(gap,3),'roof',roof.most_common(4),flush=True)
  assert gap>0
  assert any('bridge' in kind.lower() for (z,kind) in roof)
