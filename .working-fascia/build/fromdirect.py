import numpy as np, trimesh as tr, zipfile,io, re,sys
from pathlib import Path
from flushside import cleanmesh,orient
def read(kit):
 with zipfile.ZipFile(Path.home()/f'Downloads/R2 direct {kit}.zip') as z:
  for f in z.namelist():
   name=f.split(' - ',1)[1][:-4]
   if re.search('M3 x 6 black|direct exhaust|direct intake|Rear IEC|6020',name):yield name,tr.load(io.BytesIO(z.read(f)),file_type='stl')
def savepart(t,name):
 t=cleanmesh(t)
 t.apply_translation([-t.bounds[:,0].mean(),-t.bounds[:,1].mean(),-t.bounds[0,2]])
 f='Direct/'+name+' skirt.stl'
 t.export(f);m=tr.load(f)
 print(name,m.is_volume,len(m.faces),m.extents,round(m.volume,3),flush=True)
 assert m.is_volume and m.unique_faces().all() and m.nondegenerate_faces().all()
def preprocess():
 plates=dict(read('integral skirts'))
 hw=dict(read('6020 hardware'))
 print('revised',len(plates),len(hw))
 assert len(plates)==3 and len(hw)==26
 for i,(plate,t) in enumerate(plates.items()):
  idx=2 if 'Left' in plate else 3 if 'Right' in plate else 4
  print(plate,t.bounds.round(3),len(t.faces),t.volume,t.is_volume,len(t.split(only_watertight=False)),flush=True)
  t.export(f'directCAD{idx}.stl')
  if idx==4:
   t.apply_transform(tr.transformations.euler_matrix(np.pi/2,0,np.deg2rad(42.5)))
   savepart(t,'Rear')
  else:savepart(orient(t,idx),'Left' if idx==2 else 'Right')
 for k,m in hw.items():
  if 'screw' in k:continue
  m.export('directCAD_'+k+'.stl')
 for i in [2,3]:
  g=[m for k,m in hw.items() if 'screw' in k and (m.centroid[0]<-200)==(i==2)]
  print('screws',i,len(g),g[0].bounds,flush=True)
  assert len(g)==8
  tr.util.concatenate(g).export(f'directCADscrews{i}.stl')
if __name__=='__main__':preprocess()
