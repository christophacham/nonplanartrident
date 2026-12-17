import numpy as np
d=np.loadtxt('upper2.csv',delimiter=',',skiprows=1)
for j in range(9):
 for rev in [0,1]:
  q=d[j*101+50*rev:j*101+51+50*rev];neg=(q[:,23:]<-.001).any(1)
  print(j,rev,int(q[0,1]),'contact',neg.sum(),np.round(q[:,5:8].min(0),1),'errs',np.abs(q[:,2:5]).max().round(3),'gap',q[:,23:].min().round(3))
