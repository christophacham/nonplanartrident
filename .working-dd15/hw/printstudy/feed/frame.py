import numpy as np
r=np.loadtxt('actual.txt')
x,z=r.T
print(x.min(),x.max(),z.min(),z.max())
