from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import numpy as np,trimesh as tr
out=Path('../../outputs/R2 250/Curved front')
with ZipFile(Path.home()/'Downloads/R2 curved front meshes.zip') as z:
 for f in z.namelist():
  if not f.endswith('.stl'): continue
  m=tr.load(BytesIO(z.read(f)),file_type='stl'); print(f,m.is_volume,len(m.faces))
  if not m.is_volume: print('sealed',m.fill_holes())
  if m.extents[0]>300:
   n='Front - one color'
   m.apply_transform(tr.transformations.euler_matrix(np.deg2rad(-35),0,np.deg2rad(42.5)))
  else:
   r=m.center_mass[0]>-195
   if m.extents[2]>12:
    n='A right front corner' if r else 'B left front corner'
    m.apply_transform(tr.transformations.rotation_matrix((1 if r else -1)*np.pi/2,[0,1,0]))
   else:
    n='A right pad' if r else 'B left pad'
  m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
  m.export(str(out/(n+'.stl')))
  mm=tr.load(str(out/(n+'.stl')))
  print(n,mm.is_volume,mm.volume,mm.extents,len(mm.split(only_watertight=False)))
