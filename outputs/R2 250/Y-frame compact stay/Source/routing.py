from space import *
from stay import B,u
def bendctrl(m,d):
 r,o=m['bed'];h=m['z2'][1][2];a=r@[-253.,282.,-312.]+o;b=B+[0,0,h];w=(b-a)*[0,1,1];n=np.linalg.norm(w);k=(n-80)/40
 dx=(b[0]-a[0])/40;z=r[2,1]
 mid=(a+b)*.5+np.array([-d,-1.017+1.108*k,-15.334+19.936*k+10.54*z])
 t=w/n*(20+2*k)+np.array([5.665-7.211*k+7.134*dx,-24.066+3.945*k,-8.137-3.067*k])
 return [a,a+r[:,1]*(25.894+1.276*k+3.017*z),mid-t,mid,mid+t,b-u*(19.244+4.493*k+16.242*dx),b]
def bez(m,d,n=24):
 p=bendctrl(m,d)
 return np.vstack((seg(p[:4],n),seg(p[3:],n)[1:]))
def dval(m):
 lo,hi=0,100
 for _ in range(14):
  test=(lo+hi)/2
  if ds(bez(m,test))<141:lo=test
  else:hi=test
 return .5*(lo+hi)
def hook(m):
 h=m['z2'][1][2];b=B+[0,0,h];a=np.array([-248.,364.05,h-344])
 return [b,b+u*19,a-[0,0,25],a]
def newpath(m):
 h=m['z2'][1][2];old=lead(*m['bed'],h)
 z=-295.25+.5*h
 t=np.linspace(0,np.pi,25)
 arch=np.stack([-276.5+28.5*np.cos(t),t*0+364.05,z+28.5*np.sin(t)],axis=1)
 def vertical(a,b):return np.linspace(a,b,math.ceil(np.linalg.norm(a-b)/5)+1)[1:-1]
 tail=old[-21:]
 return np.vstack((bez(m,dval(m),24),seg(hook(m),24)[1:],vertical(hook(m)[-1],arch[0]),arch,vertical(arch[-1],tail[0]),tail))
