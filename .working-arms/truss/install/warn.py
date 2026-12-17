from limits import *
from itertools import product
def limit(pts,low,high):
 result=np.full(len(R),-1.e4)
 for j in range(4):
  p=pts[:,j,:];q=pts[:,(j+1)%4,:]
  result=np.maximum(result,np.where((p[:,1]>=low)&(p[:,1]<=high),p[:,2],-1e4))
  for y in (low,high):
   f=(y-p[:,1])/np.where(abs(q[:,1]-p[:,1])>1.e-9,q[:,1]-p[:,1],-1e-15)
   result=np.maximum(result,np.where((f>=0)&(f<=1),p[:,2]+f*(q[:,2]-p[:,2]),-1e4))
 return -170-result
pts=np.array([[x,y,-294.3] for x,y in [(-322,28.8),(-68,28.8),(-68,282.8),(-322,282.8)]])
v=pts@R.transpose(0,2,1)+B[:,None,:]
for a0,a1 in [(201,221),(201.2,220.8),(202,220)]:
 l=limit(v,a0,a1);f=ang[:,3];h=np.load('safe.npy');m=h<f-.0001
 print(a0,np.sum(f>l),np.sum(m&(l>h+.001)),np.round(np.percentile((h-l)[m],[0,50,100]),4))
np.save('warning',limit(v,201,221))
print('beam mins',fixed[1963][0][np.argsort(fixed[1963][0][:,2])[:5]])
