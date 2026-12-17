from check import *
body=pickle.load(open('obs.pkl','rb'));w=Tree(body[3])
for name in ['usable2','all2','upper2','raster2']:
 a=np.load(name+'W.npy');d=np.load(name+'.npz');z=d['xy'];v=d['x']
 print(name,len(z),np.sum(a<0,axis=0));ns=np.where(a.min(1)<0)[0];print('range',z[ns].min(0),z[ns].max(0))
 for k in range(3):
  i=a[:,k].argmin()
  if a[i,k]>=0:continue
  l=z[i];p=(M@poles(v[i],l))[k]-np.r_[l-[125,122.451],0]
  gap,part,ix=w.gap(p,[9.5,3,2][k])
  print(l,k,gap,part,ix,(p[ix]-O).round(1))
 print('ids',ns[:10])
