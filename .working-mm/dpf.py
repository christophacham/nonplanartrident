exec(open('free.py').read().split('for R in')[0])
top=np.array([[.94,-2.7],[2.21,-2.12]])
R=.5
def go(a,b,ob=None):
 hist=[];uv=x[(np.linalg.norm(x[:,:,None]-seq[0],axis=-1)-r).min(2)>R+.08];uv=uv[np.linalg.norm(uv,axis=-1)<3.34];uv=uv if ob is None else uv[np.linalg.norm(uv-ob[0],axis=1)>2*R+.08];cost=.1*np.linalg.norm(uv-a,axis=1)
 for i,q in enumerate(seq[1:],1):
  c=np.minimum((np.linalg.norm(x[:,:,None]-q,axis=-1)-r).min(2),3.98-np.linalg.norm(x,axis=-1))
  if ob is not None:c=np.minimum(c,np.linalg.norm(x-ob[i],axis=-1)-R)
  v=x[c>R+.08]
  from scipy.spatial.distance import cdist
  d=cdist(v,uv,'sqeuclidean');allc=cost[None,:]+d
  j=np.argmin(allc,1)
  hist.append((uv,j))
  cost=allc[np.arange(len(v)),j]
  if i<100:cost+=.001/np.maximum(c[c>R+.08]-R,.01)
  uv=v
 j=np.argmin(cost+.12*np.linalg.norm(uv-b,axis=1));t=[uv[j]]
 for v,k in hist[::-1]:
  j=k[j];t.append(v[j])
 v=np.array(t[::-1]);return v
for l in [np.array([[-2.46,-1.98],[-1.21,-2.98]]),np.array([[-2.37,2.14],[-1.14,3.01]])]:
 for h in [l,l[::-1]]:
  for a,b in [(0,1),(1,0)]:
   v=np.zeros((101,2,2));v[:,a]=go(top[a],h[a]);v[:,b]=go(top[b],h[b],v[:,a])
   print('step',np.linalg.norm(np.diff(v,axis=0),axis=-1).max(),flush=True)
   if np.linalg.norm(np.diff(v,axis=0),axis=-1).max()<.52:
    print(v[::10].round(2).tolist());np.save('start.npy',v);quit()
