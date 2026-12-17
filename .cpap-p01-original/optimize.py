from route import *
from scipy.spatial.distance import cdist
from scipy.optimize import minimize
f=b(cx,head[1],head[2]-sep);a=origin+b(-1.91,59.45,141.5)
P=head+u*12
A=np.vstack([np.linspace(head+u*12,head-u*15,40)]);archpts=np.vstack([[cx-r*sin(t),cy-r*cos(t),head[2]] for t in np.linspace(0,pi/2,80)])
def lead(t,info=False):
 l,dx,dy,h,x0,y0,z0,ang,deg=t
 th=radians(deg)
 C=b(cx-r*sin(th),cy-r*cos(th),head[2]-sep)
 e=bez([a,a+b(0,0,l),a+b(-dx,dy,h),f+b(x0,y0,z0),C+b(cos(th),-sin(th),0)*ang,C])
 w=np.array([e.positionAt(k).toTuple() for k in np.linspace(0,1,80)])
 d=cdist(w,A).min()
 da=cdist(w,archpts).min()
 fin=cdist(w,[[-195-i,201,-47] for i in range(9)]).min()
 rr=1/max(np.linalg.norm(np.diff(w,2,axis=0),axis=1))*(e.Length()/79)**2
 if info:print(t,rr,e.Length(),d,fin,w[:,2].max(),da)
 return -rr+.04*e.Length()+sum(max(0,v)**2 for v in [17.6-d,7-fin,w[:,2].max()+30,14-da])*120
initial=[32,26,10,29,3,8,1,25,30]
lead(initial,True)
if __name__=='__main__':
 res=minimize(lead,initial,method='Powell',bounds=[(15,51),(8,67),(-5,33),(10,56),(-9,27),(-7,35),(-21,12),(12,40),(20,44)],options={'maxiter':9})
 lead(res.x,True)
