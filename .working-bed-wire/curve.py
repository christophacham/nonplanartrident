from flex import *
def mk(rs,control,target=125):
 t=np.linspace(0,1,41);from scipy.special import comb
 ids=np.arange(6)
 mt=((1-t[:,None])**(5-ids)*t[:,None]**ids)*comb(5,ids)
 a=np.array([r@[-253.,282.,-312.]+o for r,o,h in rs])
 b=np.array([[-248.,335.65,-372.5+h]for r,o,h in rs])
 u=np.array([r[:,1]for r,o,h in rs]);v=np.array([0.,1.,0.])
 def points(x):
  return mt@np.stack(control(a,b,u,v,x[:,None]),axis=1)
 def lengths(p):return np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)
 lo=np.zeros(len(rs));hi=lo+112
 for i in range(14):
  mid=(lo+hi)/2;short=lengths(points(mid))<target;lo=np.where(short,mid,lo);hi=np.where(short,hi,mid)
 ps=points(mid);tg=np.diff(ps,axis=1)
 L=np.linalg.norm(tg,axis=2)
 tg=tg/L[:,:,None]
 rad=(.5*(L[:,:-1]+L[:,1:])/np.maximum(1.e-10,np.linalg.norm(np.diff(tg,axis=1),axis=2))).min(1)
 return np.array([lengths(ps),rad,mid]).T,ps
def rule(a,b,u,v,x):
 V=np.array([1.,0.,0.])
 return a,a+u*28,a+u*30-x*V,b-v*30-x*V,b-v*28,b
if __name__=='__main__':
 poses=[reference(i)for i in range(4)]+[placed(30,d)for d in range(0,360,15)]
 print(mk(poses,rule)[0].round(1))
