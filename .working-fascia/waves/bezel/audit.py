from generate import *
from scipy.spatial import cKDTree
s=read('liveleft');t=read('liveright')
def sig(s):return np.array([[*f.Center().toTuple(),f.Area()**.5]for f in s.Faces()])
def diff(s,t,exclude=False):
 a,b=sig(s),sig(t)
 d=cKDTree(b).query(a)[0]
 av=a[d>0.015]
 print('max diff',round(d.max(),6),'changed',len(av))
 if exclude:
  assert all((-360<x<-358 and 26<abs(y-181)<100 and -296<z<-233) or area>110 for x,y,z,area in av)
 else: assert d.max()<.015
diff(s,t)
diff(t,s)
o=read('../curves/liveleft')
diff(s,o,True)
diff(o,s,True)
for q in [s,t]:
 pockets=[f for f in q.Faces() if abs(bounds(f)[0]+359.6)<.0001 and abs(bounds(f)[1]+359.6)<.0001 and bounds(f)[4]>-302]
 assert len(pockets)==10
 side=[f for f in pockets if abs(f.Center().y-181)>40]
 assert len(side)==6
 print('min gap',min(a.distance(b)for i,a in enumerate(side) for b in pockets if a!=b))
 stock=cq.Compound.makeCompound([cq.Solid.extrudeLinear(f.outerWire(),[],(-2.5,0,0)) for f in pockets])
 gap=stock.cut(q)
 print(stock.Volume(),gap.Volume(),flush=True)
 assert gap.Volume()<.0001
s2=cq.importers.importStep('pack/Nonplanar duct - print twice.step').val()
print('reopen solid',len(s2.Solids()),s2.isValid(),bounds(s2))
