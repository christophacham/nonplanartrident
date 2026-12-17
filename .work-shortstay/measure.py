from routing import *
from stay import *
from near import sdf,CubicSpline
def bendr(p):
 d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];s=CubicSpline(d,p);t=np.linspace(.4,d[-1]-.4,300);radius=np.linalg.norm(s(t,1),axis=1)**3/np.maximum(1e-10,np.linalg.norm(np.cross(s(t,1),s(t,2)),axis=1));i=radius.argmin()
 return radius[i],t[i],s(t[i])
S=sdf(fork());T=sdf(band())
for a,h in [(0,0),(20,5),(30,0),(30,90),(30,135),(30,180),(30,270),(30,300)]:
 m=pos(a,h,0);s=newpath(m)-m['z2'][1];q=CubicSpline(np.r_[0,np.cumsum(np.linalg.norm(np.diff(s,axis=0),axis=1))],s)(np.arange(0,223,.25));z=S(q)-4.25;y=T(q)-4.25
 print(a,h,'fork',z.min().round(3),q[z.argmin()].round(2),'tie',y.min().round(3),'length',round(ds(s),2), 'bend',np.round(bendr(s)[0:2],1),'d',dval(m),flush=True)
