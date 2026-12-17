import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
p=np.load('../.working-bed-electrical/pack.npy')
r=np.array([1.22,1.15,1.15,.6,.6])
seed=np.load("start.npy")[::10];top=seed[0]
R=.5
def solve():
 def loss(w):
  t=np.vstack([top[None],w.reshape(-1,2,2),low[None]])
  v=np.diff(t,axis=0);a=np.diff(v,axis=0)
  f=(v*v).sum()+2.*(a*a).sum()
  g=np.zeros_like(t);g[1:]+=2*v;g[:-1]-=2*v;g[2:]+=4*a;g[:-2]+=4*a;g[1:-1]-=8*a
  for s in (0,.25,.5,.75):
   y=(1-s)*t[:-1]+s*t[1:];x=(1-s)*p[:-1]+s*p[1:]
   u=y[:,:,None,:]-x[:,None,:,:];d=np.linalg.norm(u,axis=3);e=np.minimum(d-r-R-.17,0)
   pen=e**2;grad=(u*(2*e/d)[:,:,:,None]).sum(2)
   d=np.linalg.norm(y,axis=2);e=np.maximum(d+R-3.86,0);grad+=y*(2*e/d)[:,:,None]
   f+=wt*(pen.sum()+(e*e).sum())
   u=y[:,0]-y[:,1];d=np.linalg.norm(u,axis=1);e=np.minimum(d-2*R-.17,0)
   h=u*(2*e/d)[:,None];grad[:,0]+=h;grad[:,1]-=h;f+=wt*(e*e).sum()
   g[:-1]+=wt*(1-s)*grad;g[1:]+=wt*s*grad
  return f,g[1:-1].ravel()
 for end in [seed[-1]]:
  for low in [np.array(end),np.array(end)[::-1]]:
   for start in [seed]:
    x=start[1:-1].ravel()
    for wt in (1,80,900):
     fit=minimize(loss,x,jac=True,method='L-BFGS-B',options=dict(maxiter=400));x=fit.x
    t=np.vstack([top[None],x.reshape(-1,2,2),low[None]])
    xp=np.linspace(0,10,101);u=CubicSpline(np.arange(11),t)(xp);ref=CubicSpline(np.arange(11),p)(xp)
    d=min((np.linalg.norm(u[:,:,None,:]-ref[:,None,:,:],axis=3)-r-R).min(),np.linalg.norm(u[:,0]-u[:,1],axis=1).min()-2*R)
    q=(np.linalg.norm(u,axis=2)+R).max()
    print('separation',round(d,3),'extent',round(q,3),flush=True)
    if d>.035 and q<4.02:
     print(t.round(3).tolist());np.save('cores.npy',t);return
solve()
