from study import *
from scipy.spatial import cKDTree
V=[]
for i,(x,xy) in enumerate(zip(X,XY)):
 cp=poles(x,xy);p=M@cp
 centers,rots=clipFrames(p,cp,x)
 V.append(np.vstack([np.c_[a[::8],np.full(len(a[::8]),r)]for a,r in zip(p,[10.5,3.5,2.5])]+[np.c_[centers,np.full(6,21)]]))
V=np.vstack(V)
np.save('loopcloud.npy',V.astype('f4'))
for f in ('front','rear','left','right'):
 print(f)
 u=0 if f in ('front','rear')else 1
 p=V[:,1-u]
 w=p-(-10 if u==0 else -400) if f in ('front','left') else (400 if u==0 else 10)-p
 print('zone',list(range(0,410,20)))
 for z in range(-20,-151,-10):
  d=[]
  for k in range(0,410,20):
   c=V[:,u]+(400 if not u else 10)
   ok=(abs(V[:,2]-z)<(V[:,3]+5))&(abs(c-k-10)<10+V[:,3])
   d.append(int(np.min(w[ok]-V[ok,3],initial=99)))
  print(z,*d)
