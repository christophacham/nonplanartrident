from generate import *
from scipy.spatial import cKDTree
import numpy as np
s=read('liveleft');t=read('liveright')
def sig(s):return np.array([[*f.Center().toTuple(),f.Area()**.5]for f in s.Faces()])
def diff(s,t,exclude=False):
 a,b=sig(s),sig(t)
 d=cKDTree(b).query(a)[0]
 av=a[d>0.015]
 print('max diff',round(d.max(),6),'changed',len(av))
 if exclude:
  print('diff positions',av.min(0),av.max(0))
  assert all((-360<x<-358 and 161<y<201 and -277<z<-244) or area>110 for x,y,z,area in av)
 else: assert d.max()<.015
diff(s,t)
diff(t,s)
o=read('400')
diff(s,o,True)
diff(o,s,True)
# Entire floor of the mark has 2.5 mm of stock behind it.
for q in [s,t]:
 slug=cq.Solid.makeBox(2.5,37.8,30.7125,(-362.1,162.1,-276.10625))
 print(slug.Volume(),slug.cut(q).Volume(),flush=True)
 assert slug.cut(q).Volume()<0.001
s2=cq.importers.importStep('pack/Nonplanar duct - print twice.step').val()
print('reopen solid',len(s2.Solids()),s2.isValid(),bounds(s2))
