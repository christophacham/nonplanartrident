from readbay import *
for i,s in enumerate(get(51).Solids()[2:],2):
 d=1 if i==2 else -1
 x= -380 if d>0 else -10.0006
 y0=157.5 if i==2 else 157.875
 print(i)
 for r in (26,27,27.5,28):
  v=c.Solid.makeCylinder(r,2,(x+d*.002,y0,-551.9218),(-d,0,0))
  p=s.intersect(v);print(r,bb(p) if p.Solids() else '-',round(p.Volume(),3) if p.Solids() else 0)
