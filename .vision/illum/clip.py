# Check rectangular packaging envelopes against the moving service routes
import numpy as np
a=np.load('illum/sweep.npy',mmap_mode='r')
for lab in ['left','right','front']:
 for c,width,wide in ([(v,250,30)for v in [-413,-420,-425,-430,-440]] if lab=='left' else ([(v,300,24)for v in [11,13,15,17,18,20]] if lab=='right' else [(-18,300,26)])):
  centre=np.array([c,147 if c<0 else 180,-77.])if lab!='front'else np.array([-195.,-18,-64])
  ax=np.array([0,1,0]) if lab!='front'else np.array([1,0,0])
  n=np.array([-195,155.8,-228])-centre;n-=ax*(ax@n);n/=np.linalg.norm(n)
  t=6 if lab=='right'else 8
  vecs=np.stack([ax,np.cross(n,ax),n]);pos=centre-n*t*.5
  ix=abs(a[:,0]-centre[0])<70 if lab!='front'else abs(a[:,1]-centre[1])<100
  q=a[ix]
  di=np.linalg.norm(np.maximum(0,abs((q[:,:3]-pos)@vecs.T)-np.array([width,wide,t])*.5),axis=1)-q[:,3]
  print(lab,c,round(di.min(),2),q[di.argmin()].round(1))
