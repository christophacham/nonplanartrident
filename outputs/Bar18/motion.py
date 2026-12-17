import numpy as np
from scipy.spatial.transform import Rotation as Rot
def unit(d):return np.c_[np.cos(np.deg2rad(d)),np.sin(np.deg2rad(d))]
def geo(x=125.,y=77.,r=124.,a=12.,b=90.,dx=0.):
 return np.array([[-x,-y],[x,-y],[dx,r]]),unit([180+a,-a,b])
def solve(P,D,t,d):
 t,d=np.array(t).flatten(),np.array(d).flatten()
 u=unit(d)
 T=Rot.from_rotvec(np.deg2rad(t)[:,None]*np.c_[-u[:,1],u[:,0],np.zeros(len(u))]).as_matrix()
 B=np.linalg.inv(T[:,:2,:2])
 N=D[:,::-1]*[-1,1]
 e=np.cross(N[:,0],N[:,1])
 A=P@B
 a=(N*A).sum(2); b=(N*(A[:,:,::-1]*[1,-1])).sum(2)
 p,q,r=a@e,b@e,(P*N).sum(1)@e
 psi=np.arctan2(q,p)-np.sign(q)*np.arccos(np.clip(r/np.hypot(p,q),-1.,1.))
 R=T@Rot.from_rotvec(np.c_[psi*0,psi*0,psi]).as_matrix()
 l=P@np.linalg.inv(R[:,:2,:2]).transpose(0,2,1)
 w=(((P-l)*N).sum(2))@np.linalg.pinv(N).T
 h=l+w[:,None,:]-P
 s=(h*D).sum(2)
 assert abs((h*N).sum(2)).max()<.00001
 O=-(R[:,:,:2]@w[:,:,None])[:,:,0];O[:,2]=0
 z=O[:,2:]+((s[:,:,None]*D+P)*R[:,None,2,:2]).sum(2)
 return R,O,z,s
def sweep(step=5,da=1):
 a,d=np.meshgrid(np.arange(da,30.0001,da),np.arange(0,360,step),indexing='ij')
 return np.r_[0,a.flatten()],np.r_[0,d.flatten()]
if __name__=='__main__':
 for a in [0,8,15,25,33,40,48,58,70]:
  P,D=geo(a=a)
  R,O,z,s=solve(P,D,*sweep(2,5))
  print(a,np.round(s.min(0),1),np.round(s.max(0),1),np.round(np.ptp(s,axis=0),1),np.round(abs(O).max(0),1),'lift',np.round(np.ptp(z,axis=1).max(),1))
