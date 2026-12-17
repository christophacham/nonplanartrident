exec(open('checkfit.py').read().split('p=runs')[0])
def check(x,z):
 p=runs(x,z,38)
 ax=np.clip(5+x/25,0,10);ay=np.clip(5+(39.2-z)/25,0,10)
 i=np.clip(ax.astype(int),0,9);j=np.clip(ay.astype(int),0,9);ix=i*11+j
 a=(ax-i)[:,None,None];b=(ay-j)[:,None,None]
 cur=d[:,ix]*(1-a)*(1-b)+d[:,ix+1]*(1-a)*b+d[:,ix+11]*a*(1-b)+d[:,ix+12]*a*b
 for k,rad in [(0,12),(1,5)]:
  data=cur[k];data=np.concatenate([data,(data[:,1:]+data[:,:-1])*.5],axis=1)
  dst=np.array([cKDTree(c).query(v) for c,v in zip(data,p)])
  arr=dst[:,0];ind=dst[:,1]
  a1=arr.min(1)<rad
  idx=np.unravel_index(arr.argmin(),arr.shape)
  print(k,'min distance',arr.min().round(2),'n intersect',a1.sum(),'at worst',x[idx[0]],z[idx[0]],idx[1],p[idx].round(1),ind[idx])
  if a1.any():print(x[a1].min(),x[a1].max(),z[a1].min(),z[a1].max())
check(x,z)
check(np.repeat(np.arange(-85,111,4),40),np.tile(np.arange(-41.,119.,4),49))
