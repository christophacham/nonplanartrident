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
def lead(r,o,h,verbose=False):
 a=r@[-253.,282.,-312.]+o;b=np.array([-248.,335.65,-372.5+h])
 u=r[:,1];v=np.array([0,1,0])
 def loop(x,N):
  l=np.array([-x,0.,0.])
  return seg([a,a+u*28,a+u*34+l,b-v*34+l,b-v*28,b],N)
 z=-281+h*.5
 aim=111.
 x0=brentq(lambda x:ds(loop(x,24))-aim,0,112) if ds(loop(0,24))<aim else 0.
 tail=loop(x0,32)
 if verbose: print('Flex',round(h,2),np.round(a,2),np.round(b,2),'length',round(ds(tail),1),'bow',round(x0,2),'radius',round(bend(loop(x0,100)),2))
 t=np.linspace(0.,np.pi/2,12)
 hook=np.stack([0*t-248,335.65+28.5*np.sin(t),h-344-28.5*np.cos(t)],axis=1)
 t=np.linspace(0.,np.pi,23)
 arch=np.stack([-276.5+28.5*np.cos(t),t*0+364.15,z+28.5*np.sin(t)],axis=1)
 def vertical(a,b):return np.linspace(a,b,8,endpoint=False)[1:]
 end=seg([[-305.,364.15,-418],[-305,364.15,-448],[-269.95,373.3,-456],[-269.95,373.3,-488]],16)
 v=np.vstack([tail,hook[1:],vertical(hook[-1],arch[0]),arch,vertical(arch[-1],end[0]),end,[-269.95,373.3,-496],[-269.95,373.3,-505],[-269.95,373.3,-515],[-269.95,373.3,-525]])
 return v
if __name__=='__main__':
 for i in range(4):
  q=lead(*reference(i),True);print('tot',ds(q))
 for dir in range(0,360,30):lead(*placed(30,dir),True)
