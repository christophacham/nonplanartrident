from lower import *
lower=biarc(h[-1])
low=[]
for i,e in enumerate(lower):
 for k in [20,19,21,17]:
  d=rib([e],e.Length()/k)
  if len(d.Solids())==1 and d.isValid():
   save(d,'ls'+str(i));low.append(d);break
assert len(low)==2
lo=low[0].fuse(low[1])
print('down',lo.isValid(),len(lo.Solids()),flush=True)
a=read('ribs_upper')
v=a.fuse(lo)
print('whole',v.isValid(),len(v.Solids()),flush=True)
if len(v.Solids())==1 and v.isValid():save(v,'ribs2')
