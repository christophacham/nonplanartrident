from geo import *
from basecheck import *
kit=list(assembly())
old=cq.importers.importStep(str(R2/'WAGO 413/28 WAGO 3 port holder.step')).val().Solids()
print('413 parts',len(old),np.round(bounds(cq.Compound.makeCompound(old)),2))
for n,g,c in kit:
 for i,v in enumerate(old):
  vol=overlap(v,g)
  if vol>.0001:print('hit',i,n,vol)
a=wrap(tm.util.concatenate([mesh(g)for n,g,c in kit]))
b=wrap(tm.util.concatenate([mesh(g)for g in old]))
print('kit gap',dist(a,b))
