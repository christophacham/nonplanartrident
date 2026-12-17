from restore import *
for n in [2,3]:
 m=tr.load('sideLive%d.stl'%n)
 print('side',n)
 for y in [44,45,47,48,50,51,58,68,75,120,195,270,315,326,332,341,343,345,347]:
  a=np.array([[-377 if n==2 else -13,y+.012,-520.2-h] for h in range(1,62)])
  p,k,j=m.ray.intersects_location(a,np.tile([(-1 if n==2 else 1),0,0],(len(a),1)),multiple_hits=True)
  from itertools import groupby
  f=sorted(k[np.abs(p[:,0]+(380 if n==2 else 10.0006))<.002])
  print(y,[(int(min(g)),int(max(g))) for g in [list(q) for _,q in groupby(f,key=lambda id:id-f.index(id))] if len(g)>2])
