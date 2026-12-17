import numpy as np
data=np.load('frames.npz')
R,O,hh=(data[k] for k in ['R','O','hh'])
zones={"F270":[-330,-60,60.8,80.8],"G210":[-205,-185,80.8,290.8],"strap":[-263,-180,172,213],"side":[-263,-240,190,285],"holder":[-231,-205,210,282],"M5":[-200,-190,191,217]}
def param(i):return ((i-1)//360+1,(i-1)%360) if i else (0,0)
for j,k in enumerate(['fl','fr','rear']):
 m=data[k]
 q=m[m[:,2]>-366]
 print(k,m.shape,len(q))
 for name,(x,X,y,Y) in zones.items():
  if k=='rear' and 'F' in name or k!='rear' and 'F' not in name:continue
  span=np.where((q[:,0]>=x-41)&(q[:,0]<=X+41)&(q[:,1]>=y-41)&(q[:,1]<=Y+41))[0]
  high=np.zeros(len(R))-999
  if not len(span):continue
  for l in range(0,len(R),120):
   ix=slice(l,l+120)
   inv=R[ix].transpose(0,2,1)
   pos=O[ix].copy();pos[:,2]-=hh[ix,j]
   p=np.einsum('nij,nkj->nki',inv,q[span][None,:,:]-pos[:,None,:],optimize=True)
   high[ix]=np.where((p[:,:,0]>=x-1)&(p[:,:,0]<=X+1)&(p[:,:,1]>=y-1)&(p[:,:,1]<=Y+1),p[:,:,2]+340,-999).max(axis=1)
  print(name,np.round([high[0],high[14*360+331],*(high[:360*n+1].max() for n in [10,15,20,25,30])],2),param(high.argmax()),flush=True)
