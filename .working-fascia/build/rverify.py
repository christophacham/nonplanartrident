from rearbuild import *
a=load('endsRev')
for j in [483,484,493,496,504,505,508,509,510,645,646,647,648,649,650,651,652,653,701]:
 k=load('chassis%d'%j)
 hits=solids(a.intersect(k))
 if hits:print(j,hits[:4],flush=True)
for p in Path('.').glob('rearhw*.brep'):
 h=load(p.stem)
 if bb(h)[1]<-259 or bb(h)[0]>-111:
  hits=solids(a.intersect(h))
  if hits:print(p.name,hits[:2],flush=True)
for j in [499,489]:
 part=load('chassis%d'%j)
 w=load('chassis%d'%(501 if j==499 else 491))
 print('stock rubber',j,solids(w.intersect(part))[:4],flush=True)
print('interface change',solids(a.cut(rear).intersect(box(-352.99,-37.01,340,455,-600,-510))),solids(rear.cut(a).intersect(box(-352.99,-37.01,340,455,-600,-510))))
