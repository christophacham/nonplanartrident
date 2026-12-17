from checkmm import *
poses=np.load('../.working-bed-frame/frames.npz');r,o,hh=(poses[k]for k in ['R','O','hh'])
h=pieces()
rear=wrap(tm.util.concatenate(h['rear']))
a=list(assembly())
# All other parts were screened on this grid. Recompute all changed elements against the complete rear support.
probe=wrap(tm.util.concatenate([mesh(g)for n,g,c in a if n.startswith(('G rail','Rail M3'))]))
w=[]
for i in range(len(r)):
 trsf(probe,r[i],o[i]-[0,0,hh[i,2]])
 w.append(dist(probe,rear)[0])
 if i%2500==0:print(i,min(w),flush=True)
print('min rail set',min(w),w[0],w[5371],np.argmin(w))
np.save('keyed.npy',w)
