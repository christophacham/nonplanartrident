from sidehardware import *
for i in [2,3]:
 h=dict(sethw(i,-.363 if i==2 else 1))
 screws=c.Compound.makeCompound([o for k,o in h.items() if k>200])
 print(i,bb(screws),flush=True)
 screws.exportStl(f'directbolt{i}.stl',tolerance=.012,angularTolerance=.09,relative=False)
 for k,p in h.items():
  if k>200:print(k,np.round(bb(p),3))
