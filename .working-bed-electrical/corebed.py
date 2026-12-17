from pathlib import Path
import sys,numpy as np, csv, math,json
sys.path.insert(0,str(Path('../outputs/R2 250/T-frame/Source').resolve()))
import leads,base,build
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from itertools import combinations
plate=leads.routes()
orig=build.tube
build.tube=lambda p,r:(p,r)
tails=[(n,t[1],t[0]) for n,t,c in build.staticparts() if n.startswith('Bay tail')]
build.tube=orig
indices=[6,7,8,4,5]
top=(np.array([plate[i][2][-1]for i in indices])-[-253.,268.,-312.])[:,[0,2]]*[1,-1]
low=(np.array([t[2][0]for t in tails])-[-269.95,373.3,-531])[:,:2]*[1,-1]
rads=np.array([1.22,1.15,1.15,.6,.6])
ids=['BH01','BH02','BH03','BH04','BS01','BS02','BC34','BC33','BC32']
def packing():
 n=10
 ij=np.array(list(combinations(range(5),2)))
 i,j=ij.T
 pad=0.16
 def fun(w):
  x=np.vstack([top[None],w.reshape(n-1,5,2),low[None]])
  delta=np.diff(x,axis=0)
  bend=np.diff(delta,axis=0)
  f=(delta**2).sum()+3*(bend**2).sum()
  g=np.zeros_like(x);g[:-1]-=2*delta;g[1:]+=2*delta;g[2:]+=6*bend;g[1:-1]-=12*bend;g[:-2]+=6*bend
  for u in [0.,.5]:
   p=x[:-1]*(1-u)+x[1:]*u
   v=p[:,i]-p[:,j];dist=np.linalg.norm(v,axis=2)+1.e-12
   pen=np.minimum(0,dist-(rads[i]+rads[j]+pad));d=2*pen[:,:,None]*v/dist[:,:,None];gg=np.zeros_like(x[:-1])
   for k,(a,b) in enumerate(ij):
    gg[:,a]+=d[:,k];gg[:,b]-=d[:,k]
   rr=np.linalg.norm(p,axis=2)+1e-12
   bump=np.maximum(rr+rads-3.77,0)
   gg+=2*bump[:,:,None]*p/rr[:,:,None]
   f+=wt*((pen**2).sum()+(bump**2).sum())
   g[:-1]+=wt*(1-u)*gg;g[1:]+=wt*u*gg
  return f,g[1:-1].ravel()
 rng=np.random.default_rng(2)
 for trial in range(10):
  w0=np.linspace(top,low,n+1)[1:-1]+rng.standard_normal((n-1,5,2))*.35
  for wt in [10,175,900]:
   fit=minimize(fun,w0.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':320});w0=fit.x
  pp=np.vstack([top[None],w0.reshape(n-1,5,2),low[None]])
  q=CubicSpline(np.arange(n+1),pp)(np.linspace(0,n,1001))
  m=np.min(np.linalg.norm(q[:,i]-q[:,j],axis=2)-rads[i]-rads[j]);d=(np.linalg.norm(q,axis=2)+rads).max()
  print(trial,fit.fun,m,d,flush=True)
  if m>.085 and d<3.84:np.save('pack.npy',pp);break
if __name__=='__main__':
 print(top,low)
 packing()
