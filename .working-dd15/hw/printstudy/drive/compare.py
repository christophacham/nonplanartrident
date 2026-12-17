import numpy as np,pickle
from scipy.spatial import cKDTree
for name,idx in [('A',361),('B',362)]:
 pts=np.unique(np.loadtxt(str(idx)+'.txt'),axis=0)
 pts=pts[(abs(pts[:,0]+195)>23.)|(pts[:,1]>220)]
 data=np.loadtxt(name+'.csv',delimiter=',')
 d,i=cKDTree(data[:,1:3]).query(pts)
 offsets=((pts-data[i,1:3])*data[i,3:]).sum(1)
 print(name, 'at backing and teeth',np.percentile(offsets,[0,.5,50,99.5,100]),'distance over 1.05',np.sum(d>1.05),'of',len(pts))
 print(pts[d.argmax()])
 m=pts[(pts[:,1]<188.1)&(pts[:,1]>186.55)&(abs(pts[:,0]+195)<130)]
 d,i=cKDTree(data[:,1:3]).query(m)
 print('pitch center candidates',np.percentile((data[i,0]%2)[d>.96],[1,50,99]))
