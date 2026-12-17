from geo import *
from pathlib import Path
from itertools import combinations
from scipy.spatial import cKDTree
w=unused();t=list(assembly())
j=0
for k,u in enumerate(w):
 for n,v,c in t+plate()+material():
  if n.startswith('G centre'):continue
  a,b=bounds(u);d,e=bounds(v)
  if np.any((a>=e-.001)|(d>=b-.001)):continue
  val=overlap(u,v)
  if val>.0001:print('overlap',k,n,val)
  j+=1
print('checked candidate pairs',j,flush=True)
s=[]
for n,g in enumerate(w):
 b=bounds(g);width=b[1]-b[0]
 if width[1]>80:name,col='Three-place 413 carrier','30363a'
 elif width[0]>17:name,col='Unwired 221-413','bbc6ce'
 elif width[2]<2:name,col='Lever','ed861f'
 elif width[0]>8:name,col='M5 x 10','525d6a'
 else:name,col='T-nut','989faa'
 s.append((name,g,col))
r,o,h=reference(2)
export(s,'413 - Forward level',Path('output/Forward WAGO 413 - level.step'))
export([(name,moved(g,r,o),c) for name,g,c in s],'413 - Forward saved',Path('output/Forward WAGO 413 - saved tilt.step'))
