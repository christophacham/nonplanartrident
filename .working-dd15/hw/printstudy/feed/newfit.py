exec(open('route3.py').read().split('a=np.array([[-1.75')[0])
from scipy.spatial import cKDTree
def runs(x,z,off=80):
 end=np.column_stack([x,x*0+241.071,z]);start=end*0+[-1.75,245.22,-207]
 pre=bez(start,start+[0,0,33],start+[0,0,56],start+[0,38,56])
 u=pre[:,-1]
 mid=np.column_stack([off+.5*x,x*0+385,(z-126)*.5])
 h=np.column_stack([x*.21-72,x*0,z*.14+72])
 lo=x*0.+285;hi=lo+224
 for i in range(12):
  mid[:,1]=(lo+hi)/2
  a=bez(u,u+[0,114,0],mid-h,mid)
  b=bez(mid,mid+h,end+[0,117,0],end)
  p=np.concatenate([a,b[:,1:]],1)
  length=np.linalg.norm(np.diff(p,axis=1),axis=-1).sum(1)
  hi=np.where(length>475,mid[:,1],hi)
  lo=np.where(length>475,lo,mid[:,1])
 return np.concatenate([pre,p[:,1:]],1)
def length(p):return np.linalg.norm(np.diff(p,axis=1),axis=-1).sum(1)
def clip(d):
 d=d.copy()
 u=d[...,0];z=d[...,2]; y=d[...,1]
 r=np.sqrt(((u+1.75)/1.15)**2+np.maximum(abs(z+168)-39,0)**2)
 adjustment=np.clip((1-(r/70)**2),0,1)**3 *np.maximum(0,y-225)
 d[...,1]-=adjustment * np.clip((np.arange(65)-7)/21,0,1)
 return d

p=runs(x,z,38)