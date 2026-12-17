from measured import *
for k,v in orig.items():
 if k.startswith('413 -') or 'WAGO' in k or 'bar' in k or 'G centre' in k:
  g=((v.vertices-o)@r)
  print(k[:23],np.r_[g.min(0),g.max(0)].round(2),round(abs(v.volume),1))
