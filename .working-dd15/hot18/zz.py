from section import *
from pathlib import Path
def arr(g):
 vs,fs=g.tessellate(.007,.13)
 m=tm.Trimesh([v.toTuple() for v in vs],fs)
 if m.volume<0:m.invert()
 return m
for nm in ['Rshell0','Rshell1','R26','D0','C1','C2','C3','D9','R20']:
 g=rd(nm);m=arr(g);m.export(nm+'.stl')
 print(nm,m.volume,m.is_volume,m.body_count,len(m.faces),flush=True)
 if nm.startswith('Rshe'):
  from collections import Counter
  ix=np.bincount(m.edges_unique_inverse)==1
  es=m.vertices[m.edges_unique[ix]];print('opened',ix.sum(),es.min(axis=(0,1)),es.max(axis=(0,1)))
