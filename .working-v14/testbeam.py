from fit import *
ms=pickle.load(open(base/'ms.pkl','rb'))
lower=np.array([0,-122.451,0]);upper=np.array([0,127.549,0])
from scipy.spatial import cKDTree
for tag in ['10']:
 results=[]
 for k,n,c,b,m in S.hw(10):
  if not ((157<=k<=271 and not 261<=k<=268) or 287<=k<=292 or 334<=k<=346):continue
  u,v=m.bounds+[lower,upper]
  for i,d in enumerate(ms):
   if i==18:
    a,z=d.triangles.min(1),d.triangles.max(1)
    md=np.linalg.norm(np.maximum(0,np.maximum(u-z,a-v)),axis=1).min()
    results.append((round(float(md),3),k,i))
    continue
   a,z=d.bounds
   md=float(np.linalg.norm(np.maximum(0,np.maximum(u-z,a-v))))
   results.append((round(md,3), k,i))
 print('station to x beam envelope',sorted(results)[:4])
