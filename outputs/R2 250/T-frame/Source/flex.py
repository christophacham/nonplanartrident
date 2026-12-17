from base import *
def seg(p,N):
 from scipy.special import comb
 a=np.arange(len(p))[None,:];u=np.linspace(0.,1.,N+1)[:,None]
 return ((1-u)**(len(p)-1-a)*u**a*comb(len(p)-1,a))@p
def ds(v):
 return np.linalg.norm(np.diff(v,axis=0),axis=1).sum()
def bend(v):
 t=np.diff(v,axis=0);L=np.linalg.norm(t,axis=1);t/=L[:,None]
 return (.5*(L[:-1]+L[1:])/np.maximum(1.e-10,np.linalg.norm(t[1:]-t[:-1],axis=1))).min()
