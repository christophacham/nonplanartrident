from route import *
from scipy.spatial.distance import cdist
from scipy.optimize import minimize
f=b(cx,head[1],head[2]-sep);a=origin+b(-1.91,59.45,141.5)
P=head+u*12
def lead(t,info=False):
 l,h,dx,dy,dz,x0,off,ang=t
 e=bez([a,a+b(0,0,l),a+b(-dx,dy,h),f+b(x0,off,dz),f+b(ang,0,0),f])
 w=np.array([e.positionAt(k).toTuple() for k in np.linspace(0,1,80)])
 # outlet, cuff and rear fin keepouts
 ab=cdist(w,np.array([P,P-u*9,P-u*21,P-u*30]))
 d=np.min(ab-[14.8,17.1,17.1,16.5])
 g=np.array([-195,201,-47])
 fin=cdist(w,[g+[-i,0,0] for i in range(8)]).min()
 r=1/max(np.linalg.norm(np.diff(w,2,axis=0),axis=1))*(e.Length()/79)**2
 if info:print(t,r,e.Length(),d,fin,w[:,2].max())
 return -r+.05*e.Length()+sum(max(0,v)**2 for v in [-d,7-fin,w[:,2].max()+31])*80
initial=[18,19,18,-2,0,30,6,12]
lead(initial,True)
if __name__=='__main__':
 res=minimize(lead,initial,method='Powell',bounds=[(10,30),(10,36),(7,42),(-8,14),(-20,8),(14,47),(1,23),(6,28)],options={'maxiter':7})
 lead(res.x,True)
