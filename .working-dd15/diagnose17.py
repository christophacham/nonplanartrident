from smoothmesh import *
from sys import argv
p=tm.load(argv[1]);qq=M(p)
print(p.is_volume,p.body_count,p.volume,p.is_watertight,qq.status(),qq.volume())
bad0=issues(p);print(sum(bad0),p.triangles_center[bad0].round(1)[:4])
if qq.volume()>11000:
 for t in [1e-5,.0001,.001,.0025]:
  m=tmfm(qq.simplify(t));bad1=issues(m)
  print(t,len(m.faces),m.is_volume,m.body_count,m.volume,sum(bad1))
  if m.is_volume and m.body_count==1 and bad1.sum()==0:break
 u=M(tm.load('conceptB.stl'))
 for q in [(qq-u),(u-qq)]:
  print(q.volume(),q.bounding_box())
  for ob in sorted(q.decompose(),key=lambda g: -g.volume())[:8]:print(round(ob.volume(),3),np.round(ob.bounding_box(),3))
