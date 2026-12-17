from pathlib import Path
import numpy as np,trimesh as tr,json,pickle,zipfile,io
from scipy.spatial import cKDTree
from trimesh.collision import CollisionManager
z=zipfile.ZipFile(Path.home()/'Downloads'/'Trident R2 - Routed harness 62.zip')
def load():
 obj={}
 for fname in z.namelist():
  n=fname.split(' - ',1)[1][:-4];k=n.split()[0]
  if 'sleeve' in n.lower() or k=='Plug' or k=='MOCK':k=n
  obj[k]=tr.load(io.BytesIO(z.read(fname)),file_type='stl',process=False)
 return obj
g=json.load(open('groups.json'));rows={k:p for j in g.values()for k,d,c,n,p in j}
if __name__=='__main__':
 obj=load();print('model',len(obj),sum(len(o.faces)for o in obj.values()),flush=True)
 cm=CollisionManager()
 for k,o in obj.items():
  if k in rows:cm.add_object(k,o)
  else:continue
  a=np.array(rows[k]);p=a[[0,-1],:3];v=p-a[[1,-2],:3];v/=np.linalg.norm(v,axis=1)[:,None]
  for j in range(2):
   b=o.vertices[(np.linalg.norm(o.vertices-p[j],axis=1)<3.3)]
   axial=(b-p[j])@v[j]
   if len(b)==0 or np.min(abs(axial))>.03:print('miss',k,j,len(b))
 print('Wire touches',cm.in_collision_internal(return_names=True)[1],flush=True)
 for k,o in obj.items():
  if k in rows:continue
  h=cm.in_collision_single(o,return_names=True)[1]
  if h:print(k,sorted(h),flush=True)
