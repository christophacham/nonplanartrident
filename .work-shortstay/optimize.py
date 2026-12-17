from routing import *
from scipy.optimize import least_squares
def many(t,h):
 m=pos(t,h,0)
 return np.array([apply([-253,282,-312],m['bed'])-m['z2'][1],m['bed'][0][:,1]])
Q=np.array([many(t,h)for t in [0,20,30] for h in (range(0,360,20) if t else [0])])
A=Q[:,0];U=Q[:,1];D=B-A;dx=D[:,0:1]/40;D[:,0]=0.;N=np.linalg.norm(D,axis=1)[:,None];K=(N-80)/40;W=D/N;z=U[:,2:3]
def basis(n):
 t=np.linspace(0,1,n)[:,None];k=np.arange(4)
 return np.hstack([(((1-t)**(3-k))*(t**k)*np.array([1,3,3,1]))])
M=basis(19)
def evaluate(x,dbg=False):
 a0,a1,a2,b0,b1,b2,tx,tx1,tx2,ty,ty1,tz,tz1,dy,dy1,dz,dz1,dd=x
 p=A+U*(a0+a1*K+a2*z);q=B-u*(b0+b1*K+b2*dx)
 T=W*(20+K*2)+np.hstack([tx+tx1*K+tx2*dx,ty+ty1*K,tz+tz1*K])
 mid=.5*(A+B)+np.hstack([0*K,dy+dy1*K,dz+dz1*K+dd*z])
 def profile(d):
  mm=mid.copy();mm[:,0]-=d
  cp=np.stack([A,p,mm-T,mm,mm+T,q,np.broadcast_to(B,A.shape)],axis=1)
  return cp,np.concatenate([M@cp[:,:4],(M@cp[:,3:])[:,1:]],axis=1)
 def length(d):
  return np.linalg.norm(np.diff(profile(d)[1],axis=1),axis=2).sum(1)
 L=141.
 v=np.full(len(A),45.)
 for _ in range(5):
  y=length(v);v=np.clip(v+(L-y)/np.maximum(.22,(length(v+.05)-y)*20),.1,100)
 cp,P=profile(v);l=length(v);r=[]
 for g in [cp[:,:4],cp[:,3:]]:
  a0,a1,a2,a3=g.transpose(1,0,2);t=np.linspace(0,1,17)[:,None,None]
  vel=3*((1-t)**2*(a1-a0)+2*(1-t)*t*(a2-a1)+t*t*(a3-a2))
  acc=6*((1-t)*(a2-2*a1+a0)+t*(a3-2*a2+a1))
  r.append(np.linalg.norm(np.cross(vel,acc),axis=2)/np.maximum(1e-6,np.linalg.norm(vel,axis=2))**3)
 k=np.concatenate(r,axis=0)
 if dbg:print('min radius',1/k.max(),'length',l.min(),l.max(),'bow',v.min(),v.max(),x)
 return np.r_[((k*20)**4).ravel(),5*(l-L),.02*(x-initial)]
initial=np.array([24.,-1,0,26,-6,0,-.3,-5,0,-8,-8,-10,0,1,-2,0,6,0])
evaluate(initial,True)
fit=least_squares(evaluate,initial,loss='linear',max_nfev=44)
evaluate(fit.x,True);np.savetxt('best.txt',fit.x)
