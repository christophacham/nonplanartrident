exec(open("examine.py").read().split('for k,p in R')[0])
import json
import trimesh as tr,zipfile
from pathlib import Path
src=Path('../outputs/R2 250/MultiHead Zero')
net={v['Wire ID']:v for v in csv.DictReader(open(next(src.glob('67*'))))}
ids=list(net); cross=[k for k in ids if min(np.array(R[k])[:,2])<-500<max(np.array(R[k])[:,2])]
real=json.load(open('../.working-full/real.json'))
def loads(k):
 z=zipfile.ZipFile(Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
 t=np.frombuffer(z.read(real[k][0]),dtype='3f,(3,3)f,u2',offset=84)['f1']
 return tr.Trimesh(t.reshape(-1,3),np.arange(len(t)*3).reshape(-1,3),process=False)
if __name__=='__main__':
 print(len(ids),cross)
 for k in cross:
  m=loads(k);a=np.array(R[k])
  pts=[]
  for z in [-500,-503,-508]:
   p=tr.intersections.mesh_plane(m,[0,0,1],[0,0,z]).reshape(-1,3)
   pts.append((p.max(0)[:2]+p.min(0)[:2])/2 if len(p) else [0,0])
  print(k,*np.round([a[0,:2],*pts],1).tolist())
 for k in ['A32','A33','A34','B01','B02','MZ1','MZ2']:print(k,R[k][0])
