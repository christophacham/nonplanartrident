from check import bb
from final import *
array=tri(*fuse([(bb(key).vertices,bb(key).faces)for key in keys]))
for sc in [0,1,3,4]:
 t=np.load('illum/h'+str(sc)+'cpap.npz');q=t['q']
 for j,(p,r,f) in enumerate(camlist):
  mask=t['mask'][:,j].any(0)
  x=visible(array,np.broadcast_to(p,q.shape),q-p)
  print(sc,list(cams)[j],int((mask&~x).sum()))
for k in heads:
 t=np.load('illum/h2'+k+'.npz');q=t['q'];ring=t['ring']
 p0=ledO+ledN*.12
 saw=visible(headsGeo[k],np.broadcast_to(p0,q.shape),q-p0)
 print(k,'ring centre visibility',saw.sum(),(saw&(ring>0)).sum(),(saw&(ring>=3)).sum(),flush=True)
 for j in [1,2]:
  tp=np.load('illum/h'+str(j)+k+'.npz')
  if j==1:
   mask=tp['n'][:,1]>.5
   print('rear face geometric',k,[(round(100*((tp['stats'][:,:n,mask]>1e-5).sum(1)>=2).mean(),3))for n in (3,5,7)])
   print('rear received mean',k,[np.round(tp['stats'][:,i,mask].mean(),5) for i in range(7)])
