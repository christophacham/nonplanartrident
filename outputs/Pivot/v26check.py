import numpy as np
from motion import *
P,D=geo(110,80,122,52)
a,d=sweep(.5,1.)
R,O,Z,S=solve(P,D,a,d)
for l in (18,36):
 q=np.loadtxt(f'load{l}.csv',delimiter=',',skiprows=1)
 print(l,'peak arm deflection check')
 for k in [0,1,2]:
  m=np.load(f'Parts/Arm{k}_2.1.npz')
  Q=-q[:,14+3*k:17+3*k]
  u=Q@m['H'].T
  print(k,np.linalg.norm(u,axis=1).max(),abs(u[:,2]).max(),abs(q[:,11+k]).max()*.021)
for k,(low,high) in enumerate([(-26,54),(-26,54),(-42.5,52.5)]):
 e=S[:,k]
 print(k,e.min(),e.max(),min(e.min()-low,high-e.max())-14.95)
for A,heading in [(15,330),(30,90)]:
 r,o,z,s=solve(P,D,[A],[heading])
 print(A,heading,'R',r,'o',o,'z',z,'s',s)
print('Kinematic check on continuous sampled path',np.max(abs((np.concatenate((P+D*S[:,:,None],np.zeros((len(a),3,1))),axis=2)@R.transpose(0,2,1)+O[:,None,:])[:,:,:2]-P)))
