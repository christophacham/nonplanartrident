from clamp import *
from cap import stage_new
from export_y import exploded as oldexplode
import math
def explodednew(g):
    base=oldexplode(g)
    return [(n,sh.translate((0,0,-19 if "Rail stop" in n else -36 if "Cap M3x" in n else 0)),c,m,k)for n,sh,c,m,k in base]
import csv
def lift_new():
 rows=[*join(),*list(groups('lift'))[1:],*ties()]
 report=[];cases=[]
 for i,(n,c,m,l,g)in enumerate(rows):
    cases.append((n,g,c,m,0))
    b=bb(g)
    report.append([i+1,n,m,l,*b.mean(axis=0).round(5),*(b[1]-b[0]).round(5)])
 with (here/'CAD/Part map.csv').open('w',newline='')as f:
    w=csv.writer(f);w.writerow(['No','Name','Motion','Layer','X','Y','Z','dX','dY','dZ']);w.writerows(report)
 assert len(rows)==256
 s=next((Path(os.environ['KIT'])/'CAD').glob('5D*.fs')).read_text().replace('size(solids)!=247','size(solids)!=256').replace('the 247 bodies','the 256 bodies')
 (here/'CAD/5D Y-frame - pose.fs').write_text(s)
 sg('5B Y-frame - adjustable lift',cases,here/'CAD')
def detail():
 p=stage_new()
 print(len(p),p[0][0],bb(p[0][1]))
 offset=bb(p[0][1]).mean(0)-bb(placed(hub())).mean(0)
 print('offset',offset)
 assert len(p)==94 and np.allclose(offset,[195,-155.8,331])
 fixed=[(n,g.translate(tuple(offset)),c,m,-1)for n,c,m,l,g in join()]
 group=fixed+p[1:]
 sg('5A Y-frame - rails and hub',group,here/'CAD')
 ex=explodednew(group)
 for i in range(1,10):
    n,g,c,m,_=fixed[i];k=(i-1)//3
    t=math.radians(anglesOut[k])
    lat=signs[k]*[0,23,42][(i-1)%3]
    dx=12*math.cos(t)-lat*math.sin(t)
    dy=12*math.sin(t)+lat*math.cos(t)
    ex[i]=(n,g.translate((dx,dy,0)),c,m,-1)
 sg('5C Y-frame - exploded',ex,here/'CAD')
if __name__=='__main__':
 import sys
 (lift_new if 'lift' in sys.argv else detail)()
