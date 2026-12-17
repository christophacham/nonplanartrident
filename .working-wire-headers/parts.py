from pathlib import Path
import numpy as np,io,trimesh as tr
from zipfile import ZipFile
def load(zname):
 z=ZipFile(Path.home()/'Downloads'/zname)
 members={}
 for n in z.namelist():
  m=tr.load(io.BytesIO(z.read(n)),file_type='stl',process=False)
  key=n.split(' - ',1)[1].split('.stl')[0]
  members[key]=m
 return members
def dump(members):
 for n,m in sorted(members.items()):
  print('%-32s'%n[:31], ' '.join('%8.3f'%c for c in np.r_[m.bounds.mean(0),m.extents]),len(m.faces))
pi=lambda:load('R2 52 Pi and four USB references.zip')
bay=lambda:load('R2 direct 6020 hardware.zip')
if __name__=='__main__':
 for name,func in [('pi',pi),('bay',bay)]:
  import contextlib
  with open(name+'.txt','w') as f,contextlib.redirect_stdout(f):dump(func())
