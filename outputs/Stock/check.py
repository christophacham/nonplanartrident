from test import *
L=group()
for k in range(3):
 s=L[k+1][0][1];cq.exporters.export(s,'Parts/Arm%d.step'%k)
for i,(n,g,c) in enumerate(L[0]):
 if i>9: print(i,n,bbox(g))
