from inspect43 import *
step=next(root.glob('43*.step'))
r=cq.Assembly.load(str(step))
for s,n,l,c in r:
 print(n.split('/')[-1],s.isValid(),len(s.Solids()),s.Volume(),flush=True)
print('all',len(r.toCompound().Solids()),r.toCompound().isValid())
