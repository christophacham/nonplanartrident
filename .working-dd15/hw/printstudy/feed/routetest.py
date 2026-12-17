import numpy as np,os
from scipy.special import comb
d=np.fromfile(os.environ['WEB']+'/public/hardware/loom.bin','<f4').reshape(2,122,65,3)[:,:121]
def bez(a,b,c,d):
 t=np.linspace(0,1,41)[None,:,None]
 return (a[:,None,:]*(1-t)**3+3*b[:,None,:]*(1-t)**2*t+3*c[:,None,:]*t*t*(1-t)+d[:,None,:]*t**3)
def calc(offset,dx,dz):
 x=np.repeat(np.arange(11),11)*25-125;z=39.2-(np.tile(np.arange(11),11)*25-125)
 end=np.column_stack([x,x*0+241.071,z]);start=end*0+[-1.75,245.22,-142]
 mid=np.column_stack([offset+x*.5,x*0+360,(z-142)/2])
 h=np.column_stack([x*.2+dx,x*0,z*.22+dz])
 lo=x*0.+275;hi=lo+255
 for i in range(12):
  mid[:,1]=(lo+hi)/2
  a=bez(start,start+[0,0,85],mid-h,mid)
  b=bez(mid,mid+h,end+[0,108,0],end)
  pts=np.concatenate([a,b[:,1:]],1)
  length=np.linalg.norm(np.diff(pts,axis=1),axis=-1).sum(1)
  hi=np.where(length>510,mid[:,1],hi)
  lo=np.where(length>510,lo,mid[:,1])
 step=np.diff(pts,axis=1);t=step/np.linalg.norm(step,axis=-1)[:,:,None]
 r=np.linalg.norm(step[:,1:],axis=-1)/np.linalg.norm(np.diff(t,axis=1),axis=-1)
 def clearance(p):
  v=np.sum((pts[:,::2,None]-p[:,None,:])**2,axis=-1)
  a=v.min(axis=(1,2))**.5
  return (a.min().round(2),np.sum(a<12),np.unravel_index(v.argmin(),v.shape))
 print(offset,dx,dz,'L',length.min().round(2),length.max().round(2),'R',np.min(r).round(1),'max X',pts[...,0].max().round(1),'H',mid[:,1].min().round(1),mid[:,1].max().round(1),'hose',clearance(d[0]),'wire',clearance(d[1]))
for vals in [(75,24,45),(80,-75,55),(60,-68,56),(45,-88,50),(60,-100,35),(48,-90,32),(55,-84,40),(50,-95,27),(42,-78,23)]:
 calc(*vals)
