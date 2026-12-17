from curve import *
import inspect
f=inspect.getsource(mk).replace('ids=np.arange(6)','ids=np.arange(4)').replace('5-ids','3-ids').replace('comb(5,ids)','comb(3,ids)').replace('return mt@np.stack(control(a,b,u,v,x[:,None]),axis=1)','p=control(a,b,u,v,x[:,None]);return np.concatenate([mt@np.stack(p[:4],axis=1),(mt@np.stack(p[3:],axis=1))[:,1:]],axis=1)')
exec(f)
def controls(a,b,u,v,x):
 V=np.array([1.,0.,0.])
 w=b-a;w[:,0]=0;n=np.linalg.norm(w,axis=1)[:,None]
 d=w/n
 m=(a+b)/2-x*V
 k=np.maximum(0,90-n)
 t=d*(.27*n+.08*k)
 h=21+0.3*x
 return a,a+u*h,m-t,m,m+t,b-v*h,b
poses=[reference(i)for i in range(4)]+[placed(30,d)for d in range(0,360,15)]
if __name__=='__main__':print(mk(poses,controls,120)[0].round(1))
