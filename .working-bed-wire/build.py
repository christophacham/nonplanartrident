from base import *
from flex import ds,bend,seg
def staticparts():
 # Static bay tails. No implied controller pin assignments.
 yield 'Bay boot',rod((-269.95,373.3,-523.8),(-269.95,373.3,-531),4.7),black
 starts=[(-269.40,371.73),(-269.62,375.15),(-272.34,373.10),(-267.5,372.7),(-267.31,374.4)]
 for j,((x,y),r,title) in enumerate(zip(starts,[1.14,1.14,1.14,.6,.6],['PE','Heater N','Heater L','Sensor A','Sensor B'])):
  if j<3:p=[(x,y,-531),(x,y,-540-6*j),(-260.+(j==2)*4,y,-548-6*j),(-240.,357-j*3,-548-6*j),(-220.,357-j*3,-548-6*j)]
  else:p=[(x,y,-531),(x,y,-537-(j-3)*1.8),(-253.,y,-541.-(j-3)*2),(-253.,339.,-541.-(j-3)*2),(-253.,330.,-541.-(j-3)*2)]
  yield 'Bay tail '+title,tube(p,r),teal
 for z in [-396.,-412.,-332.,-341.]:
  x=-305 if z<-380 else -248
  back=380.9 if x==-305 else 373.7
  p=cq.Workplane(obj=box((x-6.96,358.9,z-1.25),(x+6.96,back,z+1.25))).edges('|Z and <Y').fillet(3.8).edges('|Z and >Y').fillet(.5).val()
  u=cq.Workplane(obj=box((x-6.11,359.75,z-2),(x+6.11,back-.85,z+2))).edges('|Z and <Y').fillet(2.95).edges('|Z and >Y').fillet(.2).val()
  yield 'Fixed tie' if z<-380 else 'Moving tie',p.cut(u),black
def cad():
 return list(plateitems())+list(staticparts())
def controls(r,o,h,d):
 a=r@[-253.,282.,-312.]+o;b=np.array([-248.,335.55,-372.5+h])
 u=r[:,1];v=np.array([0,1,0]);w=(b-a)*[0,1,1];n=np.linalg.norm(w);k=(n-80)/40
 m=(a+b)*.5+np.array([-d,1.28-1.84*k,.07+6.76*k])
 t=w/n*(21.6-.33*k)+np.array([-.33-5.34*k,-8.22-8.15*k,-9.91])
 return [a,a+u*(24.44-1.37*k),m-t,m,m+t,b-v*(26.69-5.89*k),b]
def lead(r,o,h,verbose=False):
 def loop(x,N=12):
  p=controls(r,o,h,x)
  return np.vstack([seg(p[:4],N),seg(p[3:],N)[1:]])
 lo=0;hi=92
 for i in range(12):
  mid=(lo+hi)/2
  if ds(loop(mid))<132.4:lo=mid
  else:hi=mid
 z=-281+h*.5
 tail=loop((lo+hi)/2,16)
 t=np.linspace(0.,np.pi/2,13)
 hook=np.stack([0*t-248,335.55+28.5*np.sin(t),h-344-28.5*np.cos(t)],axis=1)
 t=np.linspace(0.,np.pi,25)
 arch=np.stack([-276.5+28.5*np.cos(t),t*0+364.05,z+28.5*np.sin(t)],axis=1)
 def vertical(a,b):return np.linspace(a,b,math.ceil(ds(np.stack([a,b]))/5)+1)[1:-1]
 end=seg([[-305.,364.05,-418],[-305,364.05,-448],[-269.95,373.3,-456],[-269.95,373.3,-488]],16)
 v=np.vstack([tail,hook[1:],vertical(hook[-1],arch[0]),arch,vertical(arch[-1],end[0]),end,[-269.95,373.3,-496],[-269.95,373.3,-505],[-269.95,373.3,-515],[-269.95,373.3,-523.8]])
 return v
if __name__=='__main__':
 items=cad();export(items,'24 Heated bed wiring','24 Heated bed wiring.step')
 for i in range(4):
  a=lead(*reference(i));print(i,'Length',ds(a),'bend',bend(a))
