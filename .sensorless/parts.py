import json,struct,os,re,numpy as np
from pathlib import Path
root=Path.cwd().parent
with open(Path.home()/'Downloads/00 Trident R2 250 - Nonplanar.glb','rb') as f:
 f.seek(12);n=struct.unpack('<I',f.read(4))[0];f.read(4);d=json.loads(f.read(n))
def parts(i=0,T=np.eye(4)):
 a=d['nodes'][i]; M=T@np.array(a.get('matrix',np.eye(4))).reshape(4,4).T
 if 'translation'in a:M[:3,3]=M[:3,3]+T[:3,:3]@a['translation']
 if 'mesh'in a:
  p=[d['accessors'][t['attributes']['POSITION']]for t in d['meshes'][a['mesh']]['primitives']]
  from itertools import product
  b=(M@np.c_[list(product(*zip(np.min([v['min']for v in p],axis=0),np.max([v['max']for v in p],axis=0)))),np.ones(8)].T)[:3].T
  print(i,a['name'],np.r_[b.min(0),b.max(0)].round(5).tolist())
 for j in a.get('children',[]):parts(j,M)
for j in d['scenes'][0]['nodes']:parts(j)
