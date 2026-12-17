import numpy as np, pickle
from scipy.optimize import least_squares
m=next(row[-1] for row in pickle.load(open('../../10.pkl','rb')) if row[0]==686)
v=m.vertices
def d(x):
 a,b,theta=x
 return np.hypot(v[:,0]-a,(v[:,1]-316.98175)*np.sin(theta)+(v[:,2]-b)*np.cos(theta))
x=[75.18,-4.1,np.pi/9]
for k in [.035,.01,.001,.0001]:
 index=np.abs(d(x)-2.1)<k
 x=least_squares(lambda p:d(p)[index]-2.1,x).x
 print(index.sum(),x,x[2]*180/np.pi)
print(v[index].min(0),v[index].max(0))
