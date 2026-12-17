from tune import *
from scipy.optimize import minimize
def ctl(p):
 def rule(a,b,u,v,x):
  V=np.array([1.,0.,0.])
  w=b-a;w[:,0]=0;n=np.linalg.norm(w,axis=1)[:,None]
  d=w/n;k=(n-80)/40
  m=(a+b)/2-x*V+(p[0]+k*p[1])*v+(p[2]+p[3]*k)*np.array([0.,0.,1.])
  t=d*(p[4]+p[5]*k)+v*(p[6]+p[7]*k)+np.array([0.,0.,p[8]])+(p[9]+p[10]*k)*V
  h=p[11]+p[12]*k
  return a,a+u*h,m-t,m,m+t,b-v*(p[13]+p[14]*k),b
 return rule
def objective(p,pr=False):
 r,m=mk(poses,ctl(p),p[15]);l=r[:,0];ra=r[:,1]
 if pr:print('controls',p.round(2),r.round(1))
 return np.sqrt(np.maximum(0,16-ra).dot(np.maximum(0,16-ra))/len(poses))+np.max(l-p[15])*6+.6*max(0,10-ra.min())+np.maximum(0,21-ra[:4]).mean()*.14+.1*max(0,-308-m[:,:,0].min())+np.max(np.maximum(0,m[:,:,1]-338))*.7
if __name__=='__main__':
 x=[0,0,0,0,21,9,0,0,0,0,0,29,-4,29,-4,124.]
 for i in range(3):
  res=minimize(objective,x,method='Powell',bounds=[(-8,8)]*4+[(9,42),(-15,25)]+[(-10,10)]*5+[(15,40),(-14,14)]*2+[(114,136)],options={'xtol':.14,'ftol':.005,'maxiter':5})
  x=res.x;objective(x,True)
