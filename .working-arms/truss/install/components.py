import numpy as np,pickle
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
s,m,c=pickle.load(open('main.pkl','rb'))
def split(i):
 j,r,p,b=s[i];v,f,mc=m[j];v=v@r[:3,:3].T+r[:3,3]
 if i>731:
  yield v,f,mc
  return
 pts=np.round(v*1000).astype(np.int64)
 z=(pts[:,0]*2000001+pts[:,1])*2000001+pts[:,2]
 _,k=np.unique(z,return_inverse=True);k=k.reshape(-1)
 vfirst=k[f];M=k.max()+1
 rows=vfirst[:,:2].ravel();cols=vfirst[:,1:].ravel()
 n,parts=connected_components(coo_matrix((np.ones(len(rows),np.int8),(rows,cols)),shape=(M,M)),directed=False)
 comp=parts[vfirst[:,0]]; ix=comp.argsort()
 cuts=np.nonzero(np.diff(comp[ix]))[0]+1
 for a in np.split(ix,cuts):
  fi=f[a];uniq,ind=np.unique(fi.ravel(),return_inverse=True)
  yield v[uniq],ind.reshape((-1,3)),mc[a]
def bbox(v):return np.r_[v.min(axis=0),v.max(axis=0)]
def center(b):return (b[:3]+b[3:])/2
if __name__=='__main__':
 allc=[]
 for i in s:
  if i>731:break
  for v,f,mat in split(i):allc.append((i,bbox(v),v,f,mat))
 pickle.dump(allc,open('pieces.pkl','wb'),protocol=5)
 ref=[]
 for i in range(109):
  import trimesh as tm
  ref.append(tm.load('../bed%d.stl'%i).bounds.flatten())
 bb=np.array([q[1]for q in allc]);dis,idx=cKDTree(bb).query(ref)
 np.save('matching',idx); np.save('geom',bb)
 print('connected',len(allc),'matches',len(set(idx)),np.percentile(dis,[50,75,95,100]))
 for i,(n,d) in enumerate(zip(idx,dis)):
  if d>.2 or i in (16,17,18,47,48,49,78,79,80): print(i+1,n,allc[n][0],round(d,4),np.round(bb[n],3),np.round(ref[i],2),flush=True)
 with open('unmapped.txt','w') as h:
  for n,(i,b,v,f,mat) in enumerate(allc):
   if n not in idx and b[5]>-504:print(n,i,len(f),*np.round(b,3),s[i][2][-1][:36],file=h)
