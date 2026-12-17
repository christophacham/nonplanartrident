from study import *
import csv, pickle, trimesh as tm
from trimesh.collision import CollisionManager
import ctypes as ct
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
s=(root/'check.py').read_text()
exec(s[s.index('cc='):s.index('def mesh(')].replace("Path('bvh.so')","(root/'bvh.so')").replace("root=Path('../..')",""))
def read(n):return pickle.load(open(n+'.pkl','rb'))
sources=list(csv.reader(open('illum/clipstudy/Compact placements.csv')))[1:6]
ms={}
for a in sources:
 c=np.array(a[5:8],float);n=unit(np.array(a[8:11],float));d=unit(np.array(a[15:18],float)-np.array(a[12:15],float));length=float(a[2])+10
 tr=np.eye(4);tr[:3,:3]=np.stack([d,np.cross(n,d),n],axis=1)
 tr[:3,3]=c-n*8.5/2
 ms[a[1]]=tm.creation.box([length,18,8.5],transform=tr)
tree=Tree({k:(m.vertices,m.faces)for k,m in ms.items()})
d=np.load(root/'raster3.npz');best=[(100,'limit',0)]*4
for x,xy in zip(d['x'],d['xy']):
 cp=poles(x,xy);p=M@cp
 centers,rots=clipFrames(p,cp,x)
 z=[tree.gap(a,r,25)for a,r in zip([*p,centers],[10.5,3.5,2.5,21])]
 best=[min(a,b)for a,b in zip(best,z)]
print(len(d['x']),best,flush=True)
kit=CollisionManager()
for k,v,f,c in read('imx')+read('p73'):kit.add_object(k,tm.Trimesh(v,f,process=False))
for k,m in ms.items():
 lo,hi=m.bounds;gaps=[]
 for label in ['fixed','beam','head']:
  v,f=D[label];p=v[f,:3];cmin=p.min(1);cmax=p.max(1)
  if label=='beam':cmin[:,1]-=122.451;cmax[:,1]+=127.549
  if label=='head':cmin-=np.array([125,122.451,0]);cmax+=np.array([125,127.549,0])
  dd=np.linalg.norm(np.maximum(0,np.maximum(cmin-hi,lo-cmax)),axis=1)
  if label=='fixed':
   cm=CollisionManager();a=tm.Trimesh(v[:,:3],f[dd<45],process=False);a.remove_unreferenced_vertices();cm.add_object('frame',a);gaps.append(cm.min_distance_single(m))
  else:gaps.append(dd.min())
 print(k,'fixed, beam and head swept box, camera',np.round([*gaps,kit.min_distance_single(m)],3),flush=True)
