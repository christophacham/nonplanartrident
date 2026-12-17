from geometry import *
from gap_estimate import estimate
import csv
def grid(t,d):
 p=[pose(i,j) for i,j in zip(t,d)]
 R=np.array([a for a,b,c in p]);pb=np.array([c for a,b,c in p])-np.array([195.,155.8,-261.285])
 S=((pb[:,:,:2]-BASE[:,:2]-[0,-85])*DIR).sum(2)
 return R,pb,S
def mags(S,H=70):
 xs=np.arange(-12,29,.5)
 vals=[]
 for dim,br in [((80,10,3),1.30),((60,15,5),1.23)]:
  pull=[estimate(2.9,19.25+x,dim,br*(1-.0012*(H-20)),9) for x in xs]
  vals.append(np.interp(S,xs,pull))
 return vals
# Six equilibrium equations for normal and transverse reactions at three straight slides
def reactions(t,d,xy=(0,0),load=1.,cable=0,dt=None):
 R,ball,S=grid(t,d)
 base=ball[:,0]+R@np.array([120.,85.,0.])
 z=np.array([0.,0.,1.])
 vv=np.tile(z,(len(ball),3,1))
 lateral=np.tile(np.column_stack((-DIR[:,1],DIR[:,0],np.zeros(3))),(len(ball),1,1))
 G=np.concatenate((vv,lateral),axis=1)
 A=np.concatenate((G,np.cross(np.concatenate((ball,ball),axis=1),G)),axis=2).transpose(0,2,1)
 fw=np.zeros_like(base);mw=fw.copy()
 maxacc=0
 for x,y,h,m in [(i*254/sqrt(12),j*254/sqrt(12),41.,.50) for i in [-1,1] for j in [-1,1]]+[(*xy,145.7,load),(0.,115.,34.,0.)]:
  pos=base+R@np.array([x,y,h])
  acc=np.zeros_like(pos)
  if dt:
   acc=(np.roll(pos,-1,axis=0)+np.roll(pos,1,axis=0)-2*pos)/dt**2/1000
   maxacc=max(maxacc,np.linalg.norm(acc,axis=1).max())
  f=m*(acc+9.81*z)
  if h==34.:f-=cable*z
  fw+=f;mw+=np.cross(pos,f)
 W=np.c_[fw,mw]
 sol=np.linalg.solve(A,W[...,None])[...,0]
 assert np.max(np.abs((A@sol[...,None])[...,0]-W))<1e-7
 N=sol[:,:3];T=sol[:,3:]
 return N,T,S,maxacc,ball
def study():
 a,d=np.meshgrid(np.arange(0,30.01,.5),np.arange(360));a=a.ravel();d=d.ravel()
 limits=[];ms=mags(grid(a,d)[2])
 examples=[]
 for name,xy,kg,cab in [('Bed only',(0,0),0,0),('Centre',(0,0),1,0),('Rear corner',(100,100),1,0),('Front corner',(100,-100),1,0),('Rear plus cable',(100,100),1,3)]:
  n,t,s,_,b=reactions(a,d,xy,kg,cab)
  for lim in [0,10,15,20,25,30]:
   f=(a==lim)
   idx=np.unravel_index(np.argmin(n[f]),n[f].shape)
   margins=[(n-abs(t)*sqrt(31.25)/5+M)[f].min() for M in ms]
   limits.append([name,lim,d[f][idx[0]],LABELS[idx[1]],n[f].min(),n[f].max(),*margins])
  if name=='Rear corner':
   for j,M in enumerate([0,*ms]):
    outs=a[np.min(n+M,axis=1)<=0]
    print('Lift threshold',j,outs.min(initial=99))
   for idx in range(0,len(d),61):
    k=idx+60;examples.append([a[k],d[k],*s[k],*n[k],*ms[0][k],*ms[1][k]])
 sav('Statics.csv',['Case','Tilt','Worst heading','Lowest mount','Min reaction N','Peak reaction N','N42 minimum margin N','N38 minimum margin N'],limits)
 sav('30 degree corner.csv',['Tilt','Heading']+[q+' '+k for q in ['Slide mm','Reaction N','N42 N','N38 N'] for k in LABELS],examples)
 results=[]
 for a0 in [10,20,30]:
  a=np.ones(720)*a0;d=np.arange(720)*.5
  ms=mags(grid(a,d)[2])
  for rate in [15,45,90,180]:
   for xy in [(0,0),(100,100)]:
    dt=.5/rate
    n,t,s,acc,b=reactions(a,d,xy,1.,0.,dt)
    demand=n-abs(t)*sqrt(31.25)/5
    speed=abs(np.roll(b[:,:,2],-1,axis=0)-b[:,:,2]).max()/dt
    results.append([a0,rate,'Centre' if xy[0]==0 else 'Corner',speed,acc,n.max(),n.min(),*(np.min(demand+m) for m in ms)])
 sav('Circular motion.csv',['Tilt','Heading rate deg per s','Part','Peak Z speed mm per s','Peak point acceleration m per s2','Max vertical N','Min vertical N','80 margin N','60 margin N'],results)
def sav(file,header,data):
 with open(file,'w') as h:
  w=csv.writer(h);w.writerow(header)
  for row in data:w.writerow([round(float(a),4) if not isinstance(a,str) else a for a in row])
if __name__=='__main__':study()
