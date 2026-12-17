import numpy as np
from scipy.spatial.transform import Rotation
O=np.array([-195.,155.8,-278.4])
B=120/np.sqrt(3)
D=185-B
P=np.array([[-120,-B,0],[120,-B,0],[0,D,0]])
base=np.array([-195,155.8-(85-B),-311.0])
def pose(angle,heading,lift):
 a,h=np.deg2rad([angle,heading]);u,w=np.cos(h),np.sin(h);d=1/np.cos(a)-1
 x=1+d*u*u;y=1+d*w*w;t=d*u*w;k=185*B/120
 psi=np.arctan2((k-120)*t,120*x+k*y);C=np.cos(psi);S=np.sin(psi)
 M=np.array([[C*x-S*t,C*t-S*y],[S*x+C*t,S*t+C*y]])
 drift=np.r_[-D*M[0,1],B*(M[1,1]-M[0,0]),0]
 R=Rotation.from_rotvec(np.array([-w,u,0])*a).as_matrix()@Rotation.from_rotvec([0,0,-psi]).as_matrix()
 pin=np.array([0,0,-47]);o=pin+[0,0,lift]-R@(pin+drift)
 dshift=P[:,:2]@(M-np.eye(2)).T+drift[:2]
 dz=((P+pin+np.c_[dshift,[0]*3])@R.T+o-pin)[:,2]
 center=base+R@(O-base)+o
 return center,R,dz
if __name__=='__main__':
 for ang in [0,10,20,30]:
  trial=[pose(ang,az,0)for az in range(360)]
  print(ang, np.max([np.linalg.norm((x[0]-O)[:2])for x in trial]),np.abs([x[2]for x in trial]).max(),pose(ang,5,0)[2])
