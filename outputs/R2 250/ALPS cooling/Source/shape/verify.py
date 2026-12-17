from make import *
from scipy.spatial import cKDTree
from pathlib import Path
import sys
def regions(p):
 t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(p).mean(axis=1),axis=0),axis=1))]
 a=CubicSpline(t,np.array(p),bc_type='natural')(np.linspace(0,t[-1],280))
 i=np.roll(a,-1,axis=1)
 w=np.clip(np.ceil(np.max(np.linalg.norm(a-i,axis=2),axis=0)*3).astype(int),3,200)
 return np.concatenate([(a[:,j,None,:]*(1-h[None,:,None])+i[:,j,None,:]*h[None,:,None]).reshape(-1,3) for j,l in enumerate(w) for h in [np.linspace(0,1,l,endpoint=False)]])
def check(k):
 p,w=profiles(k);q=regions(p);s=regions(w)
 d,i=cKDTree(s).query(q);j=d.argmin()
 print('min gap',k,'mm',d[j].round(3),'from',q[j].round(2),'to',s[i[j]].round(2),flush=True)
 for a,b in [(14,24),(24,35),(35,72),(72,98)]:
  sel=np.where((q[:,2]>a)&(q[:,2]<b))[0];j=sel[d[sel].argmin()]
  print(' ',a,'..',b,d[j].round(3),q[j].round(3),flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:check(k)
