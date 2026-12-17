from flex import *
G=np.array([75.16253,316.98175,-4.10])
D=np.array([0,np.cos(np.pi/9),-np.sin(np.pi/9)])
E=G-12*D/D[1];F=G+12*D/D[1]
end=port(410.5)
def bez(p,t):
 v=1-t
 return np.stack([v**3,3*v*v*t,3*v*t*t,t**3],axis=-1)@p
def fixed(b=475,x=-68,ra=94,rb=91,rc=77,rd=45):
 mid=np.array([x,b,end[2]])
 j=[F,F+ra*D,mid+[rb,0,0],mid]
 k=[mid,mid-[rc,0,0],end-rd*V,end]
 return np.array([j,k])
def opt():
 from scipy.optimize import differential_evolution
 t=np.linspace(0,1,201)
 def fun(y):
  j,k=fixed(*y)
  u=1/rad(bez(j,t));v=1/rad(bez(k,t))
  return 500*max(max(u),max(v))+110*max(abs(u[-1]-v[0]),0)+.08*(y[0]-472)
 r=differential_evolution(fun,[(466,485),(-126,-25),(64,125),(58,140),(15,110),(25,70)],popsize=10,tol=.0004,seed=42)
 print(r.x,r.fun)
 for b in fixed(*r.x):
  p=bez(b,t);print(seg(p)[-1],min(rad(p)),p.max(0),p.min(0))
if __name__=='__main__':opt()
