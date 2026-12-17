import os,sys,numpy as np,trimesh as tm,json,zipfile,shutil
from pathlib import Path
F=Path(os.environ['F'])
t=tm.load('new.stl')
t.apply_transform(tm.transformations.euler_matrix(np.pi/2,0,np.deg2rad(42.4)))
t.apply_translation([-t.bounds[:,0].mean(),-t.bounds[:,1].mean(),-t.bounds[0,2]])
assert t.is_volume and t.body_count==1 and t.unique_faces().all() and t.nondegenerate_faces().all()
t.export('Direct/Rear skirt.stl')
print('mesh',t.extents,t.volume,flush=True)
s=(F/'done3mf.py').read_text().replace("Path('flushprint.py')","(F/'flushprint.py')").replace('exec(s)',"""exec(s.replace('rimpack/H2S - curved front.3mf',str(Path(os.environ['O'])/'03 - Rear.3mf')).replace('from flushside import orient,cleanmesh',''))""")
exec(s)
