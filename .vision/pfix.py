from bounds import *
import zipfile,io,trimesh as tm
from pathlib import Path
folder=Path.home()/'Downloads'/'R2 full routing - 65 check.zip'
z=zipfile.ZipFile(folder)
data=[]
for n in z.namelist():
 if n.endswith('.stl'):
  a=np.frombuffer(z.read(n),dtype='3f,(3,3)f,u2',offset=84)['f1']
  idx=(((a.min(1)<[-58,407,-138])&(a.max(1)>[-160,305,-303])).all(1))
  if not idx.any():continue
  v=a[idx].reshape(-1,3);f=np.arange(len(v)).reshape(-1,3)
  print(n[-46:],bounds(v),flush=True);data.append((n[-46:],v.copy(),f))
pickle.dump(data,open('p65.pkl','wb'))
