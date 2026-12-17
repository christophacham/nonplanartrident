import pod
from parms import *
import cadquery as cq, numpy as np, os, itertools
def dims(a):
 b=a.BoundingBox();return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],3).tolist()
A=[cq.Shape.importBrep('new'+str(i)+'.brep') for i in range(4)]
for (i,a),(j,b) in itertools.combinations(enumerate(A),2):
 u=a.intersect(b)
 print(i,j,'overlap volume',sum(s.Volume() for s in u.Solids()),flush=True)
 assert not u.Solids()
outer=cq.Shape.importBrep('together.brep').rotate((0,0,0),(0,0,1),180)
cap=cq.Solid.makeBox(400,400,42,(-200,-200,8.001))
print('original mount count',len(outer.intersect(cap).Solids()))
old=pod.seating(outer,False).intersect(cap)
new=cq.Compound.makeCompound([p for p in A[:2]]).intersect(cap)
print('original bosses',len(old.Solids()),'volume',old.Volume(),flush=True)
print('replacement bosses + insert pads',len(new.Solids()),'volume',new.Volume(),flush=True)
lost=old.cut(new)
print('missing original mount volume',sum(q.Volume() for q in lost.Solids()),flush=True)
assert not lost.Solids()
for j in new.cut(old).Solids():print('new material',dims(j))
imp=cq.importers.importStep('results/Trident 250 - BLDC hex deck.step').val()
assert imp.isValid() and len(imp.Solids())==4
print('STEP solids',len(imp.Solids()),'valid',imp.isValid(),'assembly coordinates',dims(imp),'volume',imp.Volume())
print('volume pct change',100*(imp.Volume()/(591653.6768192623+386487.6769983531)-1))
print('STEP by solid',*[round(p.Volume(),2) for p in imp.Solids()])
