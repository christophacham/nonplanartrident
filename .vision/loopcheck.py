import numpy as np,pickle
V=np.load('loopcloud.npy')
rec=pickle.load(open('inner.pkl','rb'))
for k,v,f,c in rec:
 if k[0] not in 'ALC':continue
 lo,hi=v.min(0),v.max(0)
 ok=(V[:,:3]>lo-35).all(1)&(V[:,:3]<hi+35).all(1)
 if not ok.any():continue
 p=V[ok,:3];r=V[ok,3]
 ds=np.linalg.norm(np.maximum(np.maximum(lo-p,p-hi),0),axis=1)-r
 j=ds.argmin()
 if ds[j]<7: print(k,'loop margin',round(ds[j],2),p[j],r[j])
