import numpy as np
q=np.load('wire2.npy')
for i,u,v in [('L',q[:,0]+390,q[:,1]-165),('R',-q[:,0],q[:,1]-165),('F',q[:,1],q[:,0]+195)]:
 t=np.c_[u,-40-q[:,2],v];t=t[(abs(t[:,0])<25)&(t[:,1]<30)&(t[:,1]>-12)&(abs(t[:,2])<150)]
 print(i,len(t))
 for y in [-4,-3,-2,0,2]:
  a=(t[:,:2]-[y,5.5])@np.array([[1,1],[-1,1]])/np.sqrt(2)
  gap=np.linalg.norm(np.maximum(np.c_[abs(a[:,0])-6,abs(a[:,1]-1.5)-3,abs(t[:,2])-136],0),axis=1)
  print(y,gap.min(initial=30),t[gap<1].shape,t[gap<1][:,2].min(initial=200))
