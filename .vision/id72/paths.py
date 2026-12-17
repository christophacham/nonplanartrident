import re,math,sys
import shapely as sh
import numpy as np
from itertools import groupby
def test(prev,bb,z):
 if not bb:return
 q=sh.linestrings(prev)
 tree=sh.STRtree(q)
 results=[]
 for a,c in bb:
  l=sh.LineString((a,c))
  if l.length<1:continue
  t=tree.query(l,'dwithin',distance=.22)
  pts=sh.points(np.linspace(a,c,int(l.length/.1)+1))
  covered=sh.STRtree(q[t]).query(pts,predicate='dwithin',distance=.22)[0]
  mask=np.ones(len(pts),bool);mask[covered]=False
  longest=max([len(list(v))for k,v in groupby(mask)if k]+[0])
  results.append([round(.1*longest,1),round(l.length,1),a,c])
 if results:print(z,len(results),max(results),flush=True)
p=(0.,0.);feat=None;z=0;prev=[];tracks=[];bb=[]
for s in open(sys.argv[1]+'-slice/plate_1.gcode'):
 if s.startswith('; Z_HEIGHT:'):
  test(prev,bb,z);prev=tracks;tracks=[];bb=[];z=float(s.split()[-1])
 if s.startswith('; FEATURE:'):feat=s.split(':',1)[1].strip()
 if s.startswith(('G1 ','G2 ','G3 ')):
  info={tag:float(v) for tag,v in re.findall(r'([XYE])([-.0-9]+)',s.split(';')[0])}
  a=(info.get('X',p[0]),info.get('Y',p[1]))
  if info.get('E',0)>0 and a!=p:
   tracks.append((p,a))
   if feat=='Bridge':bb.append((p,a))
  p=a
test(prev,bb,z)
