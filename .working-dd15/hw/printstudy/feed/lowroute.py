import numpy as np
def bez(a,b,c,d):
 t=np.linspace(0,1,25)[None,:,None]
 return (a[:,None,:]*(1-t)**3+3*b[:,None,:]*(1-t)**2*t+3*c[:,None,:]*(1-t)*t*t+d[:,None,:]*t**3)
def length(p):return np.linalg.norm(np.diff(p,axis=1),axis=-1).sum(1)
def run(x,z,leng,offset,A,B,side,forward,F):
 tip=np.column_stack([x,x*0+233.2,z])
 end=tip+[0,16,0];start=tip*0+[-2.643,245.221,-199]
 apex=(start+end)*.5+[offset,0,forward]
 h=(end-start)*.23+[side,0,F];h[:,1]=0
 lo=x*0.+264;hi=lo+220
 for i in range(13):
  apex[:,1]=(lo+hi)/2
  a=bez(start,start+[-.101428*A,0,A],apex-h,apex)
  b=bez(apex,apex+h,end+[0,B,0],end)
  p=np.concatenate([a,b[:,1:]],1)
  L=length(p)
  hi=np.where(L>leng,apex[:,1],hi)
  lo=np.where(L>leng,lo,apex[:,1])
 step=np.diff(np.concatenate([p,tip[:,None]],axis=1),axis=1)
 l=np.linalg.norm(step,axis=2)
 r=(l[:,1:]+l[:,:-1])/2/np.linalg.norm(np.diff(step/l[:,:,None],axis=1),axis=-1)
 print(leng,offset,A,B,side,forward,F,'R',np.percentile(r.min(1),[0,10,50]).round(1),'H',np.percentile(apex[:,1],[0,50,100]).round(1),'L',L.min().round(1),L.max().round(1),'under',np.max(p[:,:,1][p[:,:,2]<-182]).round(1),'X',np.max(abs(p[:,:,0])).round(1))
 return p
x,z=np.loadtxt('actual.txt').T
x=x[::11];z=z[::11]
for v in [(415,10,108,76,0,20,12),(409,15,88,92,0,7,13),(440,36,86,92,0,12,16),(420,23,78,85,0,18,24),(416,0,80,83,0,36,12),(428,0,72,90,0,42,12),(426,10,76,87,0,32,25),(437,5,70,90,0,28,32),(462,5,73,99,0,31,30)]:run(x,z,*v)
