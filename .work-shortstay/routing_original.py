from space import *
from stay import B,u
def bendctrl(m,d):
 r,o=m['bed'];h=m['z2'][1][2];a=r@[-253.,282.,-312.]+o;b=B+[0,0,h];w=(b-a)*[0,1,1];n=np.linalg.norm(w);k=(n-80)/40
 mid=(a+b)*.5+np.array([-d,1.28-1.84*k,.07+6.76*k])
 t=w/n*(21.6-.33*k)+np.array([-.33-5.34*k,-8.22-8.15*k,-9.91])
 return [a,a+r[:,1]*(24.44-1.37*k),mid-t,mid,mid+t,b-u*(26.69-5.89*k),b]
def bez(m,d,n=12):
 p=bendctrl(m,d)
 return np.vstack((seg(p[:4],n),seg(p[3:],n)[1:]))
def dval(m):
 lo,hi=0,100
 for _ in range(14):
  test=(lo+hi)/2
  if ds(bez(m,test))<144:lo=test
  else:hi=test
 return .5*(lo+hi)
def hook(m):
 h=m['z2'][1][2];b=B+[0,0,h];a=np.array([-248.,364.05,h-344])
 return [b,b+u*19,a-[0,0,25],a]
def newpath(m):
 h=m['z2'][1][2];old=lead(*m['bed'],h)
 return np.vstack((bez(m,dval(m),24),seg(hook(m),24)[1:],old[45:]))
