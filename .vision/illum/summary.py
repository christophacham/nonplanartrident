import numpy as np,sys
def run(pref,head,sc):
 t=np.load('illum/'+pref+str(sc)+head+'.npz');a=t['stats'];p=t['mask'];ring=t['ring']
 for label,ix in [('upper',3),('pair',5),('full',7)]:
  w=a[:,:ix];b=(w>.00001).sum(1);z=w.sum(1)
  if sc==2:
   print(head,sc,label,'1,2,2wR,min2wR',np.round(100*np.array([(b[p]>=1).mean(),(b[p]>=2).mean(),((b+(ring>0))[p]>=2).mean(),np.min((((b+(ring>0))>=2)&p).sum(1)/p.sum(1))]),2))
  else:
   m=np.array([b.shape[1]*len(b)]*2)
   print(head,sc,label,'1,2,2 by view, p5:95',np.round([100*(b>0).mean(),100*(b>=2).mean(),*(100*((b>=2)[:,None,:]&p).sum((0,2))/p.sum((0,2))),np.percentile(z,5)/np.percentile(z,95)],2))
if __name__=='__main__':
 for head in ['cpap','4010']:
  for sc in (0,1,2,3,4):run(sys.argv[1],head,sc)
