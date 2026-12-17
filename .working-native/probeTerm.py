import json,numpy as np,trimesh as tr,pickle
p=json.load(open('n2.json'));f=json.load(open('../.working-native/dist.json'))
d=pickle.load(open('obs.pkl','rb'))
for k in ['A01','A02','A11','A20','D01','A35','C01','B01','K02','K03','Z2','PU2','P01','P03','P05']:
 for j in [0,-1]:
  a=np.array(p[k]);x=a[j];v=a[j]-a[1 if j==0 else -2];v=v/np.linalg.norm(v);b=f[k][j][1]
  if b not in d:continue
  u,t=d[b];m=tr.Trimesh(u,t,process=False);q=m.ray.intersects_location([x],[v])[0]
  if not len(q):continue
  vv=q[np.linalg.norm(q-x,axis=1).argmin()]
  if np.linalg.norm(vv-x)<15:print(k,j,b[:8],x.round(1),vv.round(2))
