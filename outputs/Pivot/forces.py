from pivot import *
def run(mass,bed=2.6):
 A,H=sweep(1,1)
 R,O,Z,S=solve(P,D,A,H)
 N=np.c_[-D[:,1],D[:,0],np.zeros(3)]
 normal=np.tile(R[:,None,:,2],(1,3,1))
 side=N@R.transpose(0,2,1)
 L=np.concatenate((normal,side),axis=1)
 pts=np.broadcast_to(np.c_[P,np.zeros(3)],(len(A),3,3)).copy();pts[:,:,2]=Z
 M=np.cross(np.tile(pts,(1,2,1)),L)
 K=np.concatenate((L,M),axis=2).transpose(0,2,1)
 C=O+R[:,:,2]*(mass*(PRINT+100)+bed*47)/(mass+bed)
 F=np.broadcast_to([0,0,9.81*(mass+bed)],C.shape)
 W=np.c_[F,np.cross(C,F)]
 a=np.linalg.solve(K,W[:,:,None])[:,:,0]
 assert np.max(abs((K@a[:,:,None])[:,:,0]-W))<1.e-6
 q=normal*a[:,:3,None]+side*a[:,3:,None]
 norm=np.linalg.norm(q,axis=2)
 print('payload',mass,'vertical',q[:,:,2].min(0),q[:,:,2].max(0),'norm',norm.max(0),'transverse',abs(a[:,3:]).max(0),'normal',a[:,:3].min(0),a[:,:3].max(0),'angle',H[norm.argmax(0)])
 print('Travel',S.min(0),S.max(0),'split',np.max(np.ptp(Z,axis=1)),'z range',Z.min(0),Z.max(0))
 return np.c_[A,H,S,Z,a,q.reshape(len(A),9)]
if __name__=='__main__':
 for kg in (18,36):
  a=run(kg)
  np.savetxt('load%d.csv'%kg,a,delimiter=',',comments='',header="tilt_deg,low_heading_deg,"+','.join(n+'_'+i for n in ['slide_mm','rise_mm','normal_N','cross_N'] for i in ['FL','FR','Rear'])+','+','.join(i+'_'+n for i in ['FL','FR','Rear'] for n in ['Fx_N','Fy_N','Fz_N']),fmt='%.6f')
