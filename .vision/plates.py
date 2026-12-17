import trimesh as tm
import numpy as np
import pickle
from pathlib import Path
from trimesh.transformations import rotation_matrix
path=Path('../outputs/R2 250/Internal cameras')
d=pickle.load(open('inner.pkl','rb'))
for k,v,f,c in d:
 if 'wedge' not in k and 'cradle' not in k:continue
 m=tm.Trimesh(v,f)
 if k[0] in 'EF':m.apply_transform(rotation_matrix((-1 if k[0]=='E' else 1)*np.pi/2,[0,1,0]))
 else:m.apply_transform(rotation_matrix(np.pi,[1,0,0]))
 if m.extents[1]>m.extents[0]:m.apply_transform(rotation_matrix(np.pi/2,[0,0,1]))
 m.apply_translation(-m.bounds[0]);p=path/'Print'/(k+'.stl');m.export(p);m=tm.load(p)
 print(k,m.extents.round(2),m.is_volume,len(m.split()))
 assert m.is_volume and len(m.split())==1
