from inspect_live import *
import trimesh as tm
from collections import Counter
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def bone(i):
 if i<len(pieces):return pieces[i][2:4]
 j,r,p,b=scene[i];v,f,mc=meshes[j];return v@r[:3,:3].T+r[:3,3],f
def label(i):
 if i<len(pieces):return classify(i)
 return scene[i][2][-1]
def subparts(i):
 v,f=bone(i)
 pts=np.round(v*5000).astype(np.int64)
 z=(pts[:,0]*11000003+pts[:,1])*11000003+pts[:,2]
 _,k=np.unique(z,return_inverse=True);k=k.reshape(-1)
 vfirst=k[f];M=k.max()+1
 rows=vfirst[:,:2].ravel();cols=vfirst[:,1:].ravel()
 n,parts=connected_components(coo_matrix((np.ones(len(rows),np.int8),(rows,cols)),shape=(M,M)),directed=False)
 comp=parts[vfirst[:,0]];ix=comp.argsort()
 cuts=np.nonzero(np.diff(comp[ix]))[0]+1
 for a in np.split(ix,cuts):
  fi=f[a];uniq,ind=np.unique(fi.ravel(),return_inverse=True)
  yield v[uniq],ind.reshape((-1,3))
def bounds(v):return np.r_[v.min(axis=0),v.max(axis=0)]
if __name__=='__main__':
 print('type',[(i,scene[i][2][-1])for i in sorted(scene) if i in range(722,750)])
 for i in [64,173]:
  v,f=bone(i)
  print(i, len(f),[(int(z),np.r_[p.min(axis=0),p.max(axis=0)].round().astype(int).tolist()) for z in range(-490,0,40) if len(p:=v[(v[:,2]>=z)&(v[:,2]<z+40),:2])])
 for i in range(len(pieces)):
  if classify(i)=='head' and bb[i,2]<-195: print(i,bb[i],scene[pieces[i][0]][2][-1][:44])
 print('frame',Counter(p[2].split(' <')[0] for i,(_,_,p,b) in scene.items() if i>731))
 print([(i,label(i)[:30],np.round(b).astype(int).tolist()) for i,(_,_,p,b) in scene.items() if i>731 and ((b[5]<-395 and b[5]>-498 and b[2]<-420 and (b[3]-b[0])>10) or (b[2]<-240 and b[5]-b[2]>140))][:32])
