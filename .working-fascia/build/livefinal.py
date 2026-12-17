import numpy as np, trimesh as tr,zipfile,io,re,sys
from pathlib import Path
def read(kit):
 z=zipfile.ZipFile(Path.home()/f'Downloads/R2 {kit} check.zip')
 for n in z.namelist():
  if kit=='inboard hardware' and not re.search('M3 x (5|30)|6020|7399 |7419 |7409 |7389 ',n):continue
  yield n.split(' - ',1)[1][:-4],tr.load(io.BytesIO(z.read(n)),file_type='stl')
if __name__=='__main__':
 for kit in ['concealed base','inboard hardware']:
  for name,m in read(kit):
   print(name, int(m.is_volume),round(m.volume,2),np.round(m.bounds.flatten(),3),flush=True)
   m.export('liveV_'+name+'.stl')
